# k3dani/Qwen4-35B-A3B-hu-FP8

## Resumen

Qwen4-35B-A3B-hu-FP8 (v2) es un ajuste fino no oficial en húngaro del modelo Qwen/Qwen4-35B-A3B-FP8, desarrollado por un equipo independiente bajo el identificador k3dani. El modelo parte del checkpoint FP8 del Qwen4-35B-A3B original y le aplica un LoRA en húngaro (rango 64, alfa 128) sobre 310 módulos BF16, además de un parche multilingüe en la capa `lm_head` de LPFchan que elimina la aparición de caracteres chinos en respuestas que no son en chino. El resultado se distribuye como un único checkpoint FP8 con el mismo diseño de shards que el modelo base.

El modelo resuelve un problema concreto: el Qwen4-35B-A3B base no produce húngaro de calidad suficiente y tiende a filtrar tokens en chino en respuestas en otros idiomas. Con este ajuste, el autor reporta que la calidad del húngaro generado se acerca a la de Qwen3.6-35B-A3B en pruebas ciegas (3,10 frente a 3,07), con la mitad de errores de contenido en 300 tareas y menos errores de artículos y ortografía. Es un artefacto de investigación orientado a la evaluación y el despliegue en húngaro, no una versión oficial de Qwen.

El modelo tiene 35B parámetros totales con 3B activos (arquitectura MoE), soporta entrada de imagen y texto, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors y FP8. Su relevancia actual radica en que demuestra que se puede adaptar un MoE grande en FP8 con un LoRA de bajo rango entrenado en una única GPU GB10, sin reentrenar los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con Gated DeltaNet y módulo MTP |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint principal); LoRA separado disponible para otras cuantizaciones |
| Idiomas soportados | húngaro (hu), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8, 33 shards, 75,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos que combina atención con Gated DeltaNet (una variante de atención lineal) y un módulo MTP (Multi-Token Prediction) para decodificación especulativa. La adaptación en húngaro se hizo con un LoRA de rango 64 y alfa 128 aplicado sobre 310 módulos BF16: las proyecciones de atención `q/k/v/o`, las proyecciones del Gated DeltaNet (`in_proj_qkv/z/a/b` y `out_proj`) y las proyecciones `gate/up/down` del experto compartido. El LoRA se fusiona como W + (α/r)·BA en esos tensores BF16, de modo que solo cambian 7 de los 33 shards. Los expertos enrutados (en FP8), los embeddings, la tabla de n-gramas, el módulo MTP y los pesos de visión son idénticos byte a byte al modelo base. Además, se fusionó a escala 1.0 el parche multilingüe `lm_head` v3.0 de LPFchan, que elimina tokens chinos residuales en respuestas no chinas; como el módulo MTP no tiene su propio `lm_head`, los tokens de borrador también usan la cabeza corregida.

El entrenamiento usó 22.976 filas y 17,9 millones de tokens durante 1 época (1.436 pasos), con tasa de aprendizaje 1e-4, longitud máxima de 6.144 tokens, acumulación de gradiente 16, dropout LoRA 0,05 y 84,7 millones de parámetros entrenables. Se entrenó directamente sobre el checkpoint FP8 con los expertos enrutados congelados, en una única NVIDIA GB10 (DGX Spark). Los datos combinan tres fuentes: texto corrido en húngaro de legislación pública, Wikipedia y web (pérdida sobre los primeros 1.024 tokens de cada fragmento); 2.112 ejemplos de chat en húngaro nuevos en la v2 (cartas, explicaciones, resúmenes, reescritura, preguntas sobre un documento y escritura libre), con pérdida solo en el turno final del asistente y respuestas generadas por un modelo Qwen mayor, filtradas por un juez ciego con puntuación de 4 o 5 sobre 5, sin errores de contenido y con verificación factual limpia; y ejemplos de tool calling en húngaro generados por código con empresas ficticias. En 862 ejemplos, el objetivo de entrenamiento incluye también el razonamiento del modelo base para el mismo prompt. No se usaron datos de clientes ni de usuarios. La parte redistribuible (legislación, Wikipedia y ejemplos de tool calling) se publica como `k3dani/hu-qwen4-lora-open-subset`; los ejemplos de chat no se redistribuyen por la licencia de las respuestas.

## Capacidades

- Generación de texto en húngaro e inglés, con calidad de húngaro cercana a Qwen3.6-35B-A3B según las pruebas ciegas del autor.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think), con temperatura de muestreo 0,6, top_p 0,95 y top_k 20 en las evaluaciones.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), ya que los pesos de visión se conservan del modelo base.
- Tool calling y function calling en húngaro, con ejemplos de entrenamiento generados por código.
- Tareas de chat en húngaro: cartas, explicaciones, resúmenes, reescritura, preguntas sobre un documento adjunto y escritura libre.
- Capacidad multilingüe limitada a húngaro e inglés; el parche `lm_head` suprime tokens chinos en respuestas no chinas.
- Decodificación especulativa mediante el módulo MTP del modelo base, que usa la cabeza `lm_head` corregida.
- Extracción de datos de facturas (evaluada con temperatura 0 en el conjunto de evaluación del autor).

## Casos de uso

- Atención al cliente en húngaro: el modelo gestiona conversaciones multi-turno en húngaro con calidad cercana a Qwen3.6-35B-A3B, adecuado para soporte en mercados húngaros donde el modelo base filtraba caracteres chinos.
- Generación de documentos administrativos en húngaro: redacción de cartas, explicaciones y resúmenes con menos errores de artículos y ortografía que el modelo base, según las pruebas del autor.
- Extracción de datos de facturas: el autor evalúa el modelo en extracción de facturas con temperatura 0, lo que indica uso en pipelines de digitalización documental en húngaro.
- Asistentes con tool calling en húngaro: los ejemplos de entrenamiento con empresas ficticias permiten integrar el modelo en agentes que llaman a funciones en húngaro.
- Preguntas sobre documentos adjuntos: el modelo responde a preguntas sobre un documento proporcionado, útil para sistemas de consulta documental en húngaro.
- Despliegue en vLLM con FP8: el checkpoint mantiene el diseño de shards del base y es compatible con vLLM, lo que facilita servir el modelo en producción con cuantización FP8.
- Evaluación de investigación en húngaro: el autor publica un conjunto de evaluación de alucinación legal (`hu-knowledge-hallucination`) y un subconjunto abierto de datos, útil para reproducir resultados.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación que comienza con "Qwen4-35" pero está truncada en la información proporcionada, por lo que no se pueden extraer los resultados numéricos completos. Los datos disponibles en el texto son:

- Prueba ciega de calidad del húngaro: 3,10 para este modelo frente a 3,07 para Qwen3.6-35B-A3B.
- 300 tareas: la mitad de errores de contenido que la versión anterior, con menos errores de artículos y ortografía.
- Comprobación de memorización con 1.293 sondas de 64 tokens y generación codiciosa de 128 tokens:

| Grupo de sondas | Sondas | Tokens coincidentes medios (base / v1 / v2) | Continuaciones con ≥ 50 tokens coincidentes | Coincidencia más larga (base / v1 / v2) |
|---|---:|---|---:|---|
| Texto web en entrenamiento | 553 | 2,1 / 2,3 / 2,3 | 0 | 34 / 34 / 34 |
| Legislación en entrenamiento | 163 | 2,4 / 4,5 / 4,0 | 0 | 16 / 34 / 17 |
| Texto web fuera de entrenamiento (control) | 577 | 2,7 / 2,7 / 2,7 | 0 | 49 / 49 / 49 |

No se han publicado resultados completos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 75,2 GB en safetensors FP8, por lo que la inferencia en FP8 requiere al menos esa cantidad de VRAM más overhead; no se dispone de una estimación oficial de VRAM en la información proporcionada.
- El autor entrenó y evaluó en una única NVIDIA GB10 (DGX Spark), lo que indica que el modelo cabe en ese hardware con vLLM.
- No cabe en GPU de consumo estándar (RTX 4090 de 24 GB) en FP8 sin cuantización adicional; el LoRA separado `k3dani/Qwen4-35B-A3B-hu-LoRA` permite aplicar el ajuste sobre otras cuantizaciones más pequeñas.
- Opciones de despliegue: vLLM (con FP8 y `--enable-lora` para el LoRA separado), transformers; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en húngaro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-FP8 (v2) | 35B totales / 3B activos | no disponible | 3,10 en prueba ciega | Apache 2.0 | Hugging Face, FP8 safetensors |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible | Inferior; filtra caracteres chinos | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales / 3B activos (según nombre) | no disponible | 3,07 en prueba ciega | no disponible | no disponible |
| Qwen4-35B-A3B-hu-FP8 v1 | 35B totales / 3B activos | no disponible | Inferior a v2; eliminaba caracteres chinos | Apache 2.0 | Hugging Face, revision `v1` |

## Limitaciones y advertencias

- Es un ajuste no oficial: no es una versión de Qwen ni está respaldado por el equipo de Qwen.
- Punto débil declarado: la reescritura (parafraseo) en húngaro.
- No usar para hechos legales sin fuente: el autor lo advierte explícitamente.
- Contaminación en evaluación legal: el texto completo de las ocho leyes húngaras usadas en la evaluación `hu-knowledge-hallucination` estaba en los datos de entrenamiento, por lo que los resultados en el conjunto principal no son una prueba de conocimiento legal; las 50 preguntas de control provienen de leyes no incluidas.
- La comprobación de memorización muestra una pequeña señal de aprendizaje en legislación (4,0 tokens coincidentes medios frente a 2,4 del base), aunque sin continuaciones de 50 o más tokens coincidentes.
- Los ejemplos de chat no se redistribuyen por la licencia de las respuestas generadas por un modelo Qwen mayor.
- El contexto máximo de inferencia no está especificado; el entrenamiento usó 6.144 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el parche `lm_head` de LPFchan tienen sus propias condiciones que deben verificarse.
- Los expertos enrutados permanecen en FP8 y congelados, por lo que la adaptación solo afecta a atención, Gated DeltaNet y experto compartido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- LoRA separado: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-LoRA
- Parche multilingüe `lm_head` de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Subconjunto abierto de datos: https://huggingface.co/datasets/k3dani/hu-qwen4-lora-open-subset
- Evaluación de alucinación legal en húngaro: https://github.com/k3net/docai-evals/tree/master/evals/hu-knowledge-hallucination
- arXiv referenciado en los tags: 2503.21500
