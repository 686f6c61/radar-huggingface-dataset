# bclownin/ancient-corpus-technical-report

## Resumen

`bclownin/ancient-corpus-technical-report` es un informe técnico publicado en Hugging Face por el autor `bclownin`, no un modelo de pesos. Consolida la arquitectura, la curación de datos, las recetas de entrenamiento, la gobernanza de derechos y los resultados de evaluación de la *Ancient Corpus Collection*, un conjunto de proyectos centrados en el modelado de lenguas antiguas (egipcio antiguo, acadio, griego antiguo, latín, copto, siríaco, etc.).

El documento describe dos líneas de trabajo: un decodificador entrenado desde cero de 201,8 M de parámetros (`ancient-corpus-v10`, con memoria de n-gramas hasheada *Engram* y exportaciones ONNX/WebGPU para navegador) y una familia de adaptadores LoRA para traducción hacia inglés y alemán sobre modelos base abiertos de 3B, 8B y 12B (`ancient-translator-*`). También documenta un *harness* de evaluación independiente y notas de reproducibilidad.

Su relevancia radica en que expone con detalle poco habitual las decisiones de ingeniería (presupuesto exacto de parámetros, BPC por lengua, tasas de memorización literal, límites medidos de decodificación) y en que separa explícitamente el modelado histórico en la lengua original de la traducción moderna, dos tareas con requisitos muy distintos.

## Especificaciones técnicas

Este repositorio no contiene un modelo desplegable, sino un informe. La tabla recoge los datos del artefacto y, en filas adicionales, las especificaciones del modelo principal descrito en el informe (`ancient-corpus-v10`).

| Parámetro | Valor |
|---|---|
| Tipo de artefacto | Informe técnico (Markdown), no modelo de pesos |
| Arquitectura (modelo descrito) | Transformer decoder con atención híbrida local/global y memoria Engram de n-gramas hasheada |
| Parámetros totales (`ancient-corpus-v10`) | 201.768.456 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; ventana local de 1.024 en 18 capas y 6 capas globales en índices 3, 7, 11, 15, 19 y 23 |
| Tipos de cuantización | ONNX `q4_b16_asym` (339,9 MB) para WebGPU; el informe no detalla otras |
| Idiomas soportados | No disponible como campo de metadatos; el corpus `r5` cubre acadio, latín, griego antiguo, egipcio, copto, siríaco, nórdico antiguo y sánscrito |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible para este repositorio (solo informe); los modelos referenciados usan safetensors, adaptadores LoRA y ONNX |

## Arquitectura y entrenamiento

El decodificador `ancient-corpus-v10` (`QualityDecoder`) tiene 24 capas, anchura 768, FFN de 2048 con SwiGLU, GQA con 12 cabezas de consulta y 4 de clave/valor (`d_head = 64`), RMSNorm con `eps = 1e-5` y embeddings de entrada/salida ligados (32.768 × 768 = 25.165.824 parámetros). Combina 18 capas de ventana deslizante local (ventana 1.024, RoPE `theta = 10.000`) con 6 capas globales (RoPE `theta = 1.000.000`). La memoria Engram añade 25.570.056 parámetros (25.166.848 en tablas) con órdenes de n-gramas (2, 3), 4 cabezas por orden, `d_head = 64` y cubos primos (32.771, 65.537), inyectada tras el bloque 0 mediante compuerta sigmoide dependiente del contexto y una ShortConv causal con kernel 4. El presupuesto total es exacto: 151.031.808 (bloques) + 25.165.824 (embeddings ligados) + 25.570.056 (Engram) + 768 (norm final).

El preentrenamiento `r5` (congelado el 2026-11-19) usó 481.670 filas, 46.224.122 palabras y 91.189.888 tokens BPE con vocabulario `ancient-v10-bpe-32768`, sin fuentes con licencias NC/ND. El modelo base alcanza 1,4979 BPC en 6.827 documentos de test retenidos. El SFT conversacional `v10-chat` (Run 2) se entrenó 3 épocas (519 pasos, `lr = 5e-5`) con las tablas Engram congeladas y un 20 % de repetición del objetivo `r5`, sobre 2.284 conversaciones codificadas (880.282 tokens supervisados) con plantilla a nivel de byte `@@\n` / `>>\n` / `<<\n` y `EOS_ID = 0`; el desplazamiento de retención macro fue de +0,0258 BPC. La decodificación voraz falla (17 de 27 bucles literales), por lo que se recomienda muestreo con `temperature=0.7`, `top_p=0.9`, `rep_penalty=1.15`, `no_repeat_ngram=4` y `max_new=256`.

Para la línea de traducción se optó por adaptadores LoRA de rango bajo sobre modelos de instrucciones abiertos: `FT1b` sobre `ibm-granite/granite-4.2-3b`, `FT2-G8` sobre `ibm-granite/granite-4.2-8b`, `FT2-G12` sobre `google/gemma-4-12b-it`, un adaptador de CPT+SFT en acadio de rango 32 (`variant/b3b-akkadian-cpt`) y un punto de control combinado en BF16 sobre `openbmb/MiniCPM5-2B`. Los conjuntos de datos de ajuste se agrupan en `mix-v5`.

## Capacidades

- Generación de texto en registro histórico en latín y griego antiguo, con fidelidad de alfabeto medida en 74 de 75 indicaciones (29/30 en griego, 45/45 en latín).
- Modelado de secuencias en ocho lenguas antiguas documentadas en el corpus `r5`.
- Memoria de n-gramas hasheada (Engram) para capturar colocaciones y fórmulas repetidas sin aumentar el contexto.
- Adaptadores de traducción de seis idiomas antiguos (egipcio, acadio, griego antiguo, latín, copto y siríaco) a inglés y alemán.
- Ejecución en navegador mediante ONNX y WebGPU (exportación `q4_b16_asym` de 339,9 MB, 6,4–6,8 tokens/s).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible; el propio informe indica que `v10-chat` no es un modelo de preguntas y respuestas.
- Capacidades multimodales (visión, audio): no disponibles.
- Evaluación reproducible mediante un *harness* independiente (`CE1`, `CE1b`, `Bible`, `hits_excluded`, `compare_kshot`).

## Casos de uso

- Análisis de variación diacrónica en corpus latinos y griegos: el modelo puntúa perplejidad (BPC) por documento y registra marcas de fecha, lo que permite ordenar textos por arcaísmo sin depender de anotación manual.
- Demostración en navegador de posesión de textos históricos: la exportación ONNX/WebGPU de 339,9 MB se ejecuta en cliente, de modo que la unidad completa puede mostrarse en un sitio educativo sin servidor ni coste de API.
- Investigación sobre memorización en corpus pequeños: el informe documenta tasas de reproducción literal (73 tokens de coincidencia máxima frente a umbral de 200; 0,717 % de tasa de memorización de fragmentos de 8 palabras o más en el punto de control MiniCPM5), condición necesaria para evaluar riesgos de copyright en corpus de dominio público.
- Asistente de traducción especializada para epigrafistas: los adaptadores LoRA de 3B a 12B traducen inscripciones acadias, griegas o latinas hacia inglés o alemán conservando el vocabulario técnico, y pueden desplegarse sobre una base ya validada en instrucciones.
- Higiene de datos para equipos de ingeniería: la metodología descrita (congelado de corpus `r5`, prohibición de fuentes NC/ND, verificación de derechos de dominio público con ítems bíblicos) sirve como plantilla de gobernanza para proyectos de modelos entrenados sobre fuentes históricas.
- Construcción de hábitos de evaluación comparativa: el *harness* `ancient-translator-eval` permite reproducir pruebas con reconstrucción determinista del conjunto de datos, útil para comparar adaptadores o bases distintas bajo reglas idénticas.
- Prototipado de modelos pequeños en hardware de consumo: con 201,8 M de parámetros en cuantización Q4 (339,9 MB) y contexto de 2.048, el modelo cabe en una GPU de gama media o en un portátil para experimentos de preentrenamiento a baja escala.

## Benchmarks y rendimiento

| Modelo / línea | Métrica | Resultado |
|---|---|---|
| `ancient-corpus-v10` (`v10-r5-base-202m`) | BPC global (6.827 documentos retenidos) | 1,4979 [1,4479–1,5669] |
| `ancient-corpus-v10` | BPC por lengua: acadio / latín / griego / egipcio | 1,0822 / 1,3566 / 1,5172 / 2,4897 |
| `ancient-corpus-v10` | BPC por lengua: copto / siríaco / nórdico antiguo / sánscrito | 2,6246 / 2,6578 / 2,7915 / 3,4197 |
| `v10-chat` (Run 2) | Desplazamiento de retención macro en `dev` | +0,0258 BPC [0,0249–0,0267] |
| `v10-chat` | Fidelidad de alfabeto con muestreo (`sample_rp`) | 74/75 (griego 29/30, latín 45/45) |
| `v10-chat` | Filas con repetición de palabra > 0,5 | 3/75 |
| `v10-chat` | Parada por EOS | 49/75 (26/75 alcanzan el tope de 256 tokens) |
| `v10-chat` | Reproducción literal (`T345`) | `NO_FLAG`: coincidencia máxima exacta de 73 tokens frente a umbral de 200; 0/1.900 recuerdos de objetivo propio |
| `ancient-translator-minicpm5-2b-greco-roman` | Tasa de memorización de fragmentos `>= 8` palabras | 0,717 % |
| ONNX WebGPU `q4_b16_asym` | Velocidad de decodificación | 6,4–6,8 tokens/s (paridad 27/27 frente a CPU en Node, GPU R9700) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para `ancient-corpus-v10`: aproximadamente 340 MB en Q4 (ONNX `q4_b16_asym`); en BF16 rondaría los 400 MB de pesos más activaciones para contexto de 2.048.
- GPU recomendadas: para el decodificador de 201,8 M basta cualquier GPU con soporte WebGPU o CUDA; el informe cita una R9700 ejecutando WebGPU a 6,4–6,8 tokens/s. Para los adaptadores de traducción sobre bases de 3B, 8B y 12B se requieren, respectivamente, del orden de 6–8 GB, 16 GB y 24 GB en BF16.
- Cabe en GPU de consumo: sí, en todas las gamas para el decodificador de 201,8 M; el adaptador de 3B cabe en una RTX 4060 Ti de 16 GB y el de 8B en una RTX 4090; el de 12B en BF16 exige una RTX 4090 o A6000 con cuantización parcial.
- Opciones de despliegue: ONNX Runtime con WebGPU o CPU, llama.cpp/Ollama para los adaptadores sobre bases GGUF, vLLM o TGI para los modelos base de 3B a 12B con LoRA cargado. El informe no especifica configuraciones de servidor.
- Latencia y throughput: 6,4–6,8 tokens/s en WebGPU con cuantización Q4; el resto de cifras no está disponible.

## Comparativa con modelos similares

La categoría es poco poblada. El propio informe menciona los siguientes puntos de comparación dentro de la colección; se comparan por familia y parámetros.

| Modelo | Parámetros | Contexto | Uso | Licencia |
|---|---|---|---|---|
| `ancient-corpus-v10` | 201,8 M | 2.048 | Modelado en lengua original | Apache-2.0 |
| `ancient-translator-granite-3b` (LoRA sobre Granite 4.2 3B) | ~3B base | no disponible | Traducción a inglés/alemán | Apache-2.0 |
| `ancient-translator-granite-8b` (LoRA sobre Granite 4.2 8B) | ~8B base | no disponible | Traducción a inglés/alemán | Apache-2.0 |
| `ancient-translator-gemma-12b` (LoRA sobre Gemma 4 12B-it) | ~12B base | no disponible | Traducción a inglés/alemán | Apache-2.0 |
| `ancient-translator-minicpm5-2b-greco-roman` | ~2B | no disponible | Línea base de investigación | Apache-2.0 |

No se dispone de datos comparativos frente a modelos de terceros especializados en lenguas antiguas en la información proporcionada.

## Limitaciones y advertencias

- `v10-chat` no es un modelo de preguntas y respuestas: genera prosa en el registro de la lengua solicitada, no respuestas factuales verificadas.
- La decodificación voraz produce bucles literales en 17 de 27 casos; solo es utilizable con la configuración de muestreo recomendada.
- El entrenamiento de SFT degrada la retención del modelo base en +0,0258 BPC en `dev`, por lo que existe un compromiso medible entre capacidad conversacional y calidad de modelado.
- La tasa de memorización de fragmentos de 8 palabras o más es de 0,717 % en el punto de control MiniCPM5; aunque el informe la considera propia de una línea base de investigación, no equivale a riesgo nulo de reproducción literal.
- El contexto máximo de entrenamiento es de 2.048 tokens, insuficiente para pasajes extensos o traducciones largas sin segmentación.
- El corpus de preentrenamiento excluye fuentes con licencias NC/ND, pero la información disponible no detalla la licencia de cada fuente individual.
- No hay datos sobre sesgos conocidos, comportamiento en lenguas no presentes en el corpus ni evaluación de toxicidad.
- Los modelos de traducción son adaptadores LoRA: heredan las limitaciones, los filtros de seguridad y la licencia del modelo base, por lo que conviene revisar las condiciones de `granite-4.2`, `gemma-4-12b-it` y `MiniCPM5-2B` antes de uso comercial.
- La verificación de fidelidad de alfabeto se limita a 75 indicaciones, muestra pequeña que no permite inferir robustez en producción.

## Enlaces

- Informe técnico: https://huggingface.co/bclownin/ancient-corpus-technical-report
- Repositorio de código: https://github.com/b-clown-code/ancient-text-research
- Modelo `ancient-corpus-v10`: https://huggingface.co/bclownin/ancient-corpus-v10
- Adaptador `ancient-translator-granite-3b`: https://huggingface.co/bclownin/ancient-translator-granite-3b
- Adaptador `ancient-translator-granite-8b`: https://huggingface.co/bclownin/ancient-translator-granite-8b
- Adaptador `ancient-translator-gemma-12b`: https://huggingface.co/bclownin/ancient-translator-gemma-12b
- Adaptador `ancient-translator-minicpm5-2b-greco-roman`: https://huggingface.co/bclownin/ancient-translator-minicpm5-2b-greco-roman
- Conjunto y *harness* de evaluación: https://huggingface.co/datasets/bclownin/ancient-translator-eval
- Modelo base `ibm-granite/granite-4.2-3b`: https://huggingface.co/ibm-granite/granite-4.2-3b
- Modelo base `ibm-granite/granite-4.2-8b`: https://huggingface.co/ibm-granite/granite-4.2-8b
- Modelo base `google/gemma-4-12b-it`: https://huggingface.co/google/gemma-4-12b-it
- Modelo base `openbmb/MiniCPM5-2B`: https://huggingface.co/openbmb/MiniCPM5-2B
