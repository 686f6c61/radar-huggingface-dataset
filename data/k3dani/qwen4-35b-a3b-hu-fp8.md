# k3dani/Qwen4-35B-A3B-hu-FP8

## Resumen

Qwen4-35B-A3B-hu-FP8 (v2) es un fine-tune no oficial en húngaro del modelo Qwen/Qwen4-35B-A3B-FP8, desarrollado por un equipo independiente bajo el usuario k3dani. El modelo parte de un checkpoint FP8 de arquitectura MoE (35B parámetros totales, 3B activos) y le añade una LoRA en húngaro de rango 64 fusionada sobre 310 módulos BF16, junto con un parche multilingüe del `lm_head` de LPFchan que elimina la aparición de caracteres chinos en respuestas no chinas.

La relevancia del modelo radica en que aborda un problema concreto y bien documentado: los modelos Qwen tienden a filtrar tokens en chino en contextos no chinos, y su rendimiento en húngaro suele ser inferior al de modelos más grandes. Esta versión v2 incorpora 2.112 ejemplos de chat en húngaro filtrados con un juez LLM ciego (solo se conservan respuestas con puntuación 4-5 sobre 5, sin errores de contenido y con verificación factual limpia), lo que según los autores sitúa la calidad de redacción en húngaro al nivel de Qwen3.6-35B-A3B en sus pruebas ciegas (3,10 frente a 3,07) con la mitad de errores de contenido.

El modelo está pensado como artefacto de investigación y se distribuye con licencia Apache-2.0. La LoRA por separado está disponible en otro repositorio para su uso con `--enable-lora` en vLLM o para otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con Gated DeltaNet y módulo MTP; vision encoder incluido |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 6.144 tokens) |
| Tipos de cuantizacion | FP8 (checkpoint base y expertos enrutados); LoRA entrenada en BF16 |
| Idiomas soportados | húngaro (hu), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, 75,2 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint FP8 `Qwen/Qwen4-35B-A3B-FP8` (revisión `4d35041`), de arquitectura MoE con 35B parámetros totales y 3B activos. La adaptación húngara consiste en una LoRA de rango 64 con α=128 aplicada sobre 310 módulos BF16: atención `q/k/v/o`, proyecciones del Gated DeltaNet (`in_proj_qkv/z/a/b` y `out_proj`) y `gate/up/down` del experto compartido. La LoRA se fusiona como W + (α/r)·BA en esos tensores BF16, de modo que 7 de los 33 shards cambian. Los expertos enrutados (en FP8), los embeddings, la tabla n-gram, el módulo MTP y los pesos de visión son idénticos byte a byte al modelo base. Sobre `lm_head.weight` se fusiona a escala 1.0 el parche multilingüe v3.0 de LPFchan (Apache-2.0), que evita la fuga de tokens chinos; el módulo MTP no tiene `lm_head` propio, por lo que los draft tokens usan también la cabeza corregida.

El entrenamiento se realizó directamente sobre el checkpoint FP8 con los expertos enrutados congelados en FP8, en una NVIDIA GB10 (DGX Spark). Se usaron 22.976 filas, 17,9 millones de tokens, 1 época (1.436 pasos), learning rate 1e-4, longitud máxima 6.144 tokens, acumulación de gradiente 16, dropout de LoRA 0,05 y 84,7 millones de parámetros entrenables. Los datos combinan: (1) texto húngaro de legislación pública, Wikipedia y web, con la pérdida en los primeros 1.024 tokens de cada extracto; (2) 2.112 ejemplos nuevos de chat en húngaro (cartas, explicaciones, resúmenes, reescritura, preguntas sobre un documento y escritura libre), con la pérdida solo en el turno final del asistente, respuestas generadas por un modelo de la familia Qwen mayor y filtradas mediante juez LLM ciego; en 862 ejemplos el objetivo de entrenamiento incluye también el razonamiento del modelo base para el mismo prompt; (3) ejemplos de tool calling en húngaro generados por código con empresas ficticias. No se usaron datos de clientes ni de usuarios. La parte redistribuible del dataset se publica como `k3dani/hu-qwen4-lora-open-subset`; los ejemplos de chat no se redistribuyen por la licencia de las respuestas.

## Capacidades

- Generación de texto en húngaro e inglés, con especial atención a la calidad de redacción en húngaro (según los autores, al nivel de Qwen3.6-35B-A3B en pruebas ciegas).
- Razonamiento con modo thinking (etiquetas think), activado por defecto en las evaluaciones.
- Comprensión de imagen y texto (pipeline `image-text-to-text`; los pesos de visión son los del modelo base).
- Tool calling / function calling en húngaro, con ejemplos de entrenamiento generados por código.
- Preguntas sobre documentos suministrados (document QA) y resúmenes.
- Escritura de cartas, explicaciones, reescritura y escritura libre.
- Capacidades multilingües limitadas a húngaro e inglés; el parche de `lm_head` evita la fuga de caracteres chinos en respuestas no chinas.
- Compatible con endpoints y con vLLM (`endpoints_compatible` en los tags).

## Casos de uso

- Atención al cliente en húngaro: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 6.144 tokens de entrenamiento y tool calling en húngaro, adecuado para agentes de soporte que consultan sistemas internos mediante function calling.
- Generación de documentos administrativos en húngaro: redacción de cartas, explicaciones y resúmenes con calidad de redacción evaluada por los autores al nivel de Qwen3.6-35B-A3B, útil para herramientas de productividad en oficinas públicas o empresas húngaras.
- Document QA en húngaro: el modelo responde preguntas sobre un documento suministrado, capacidad entrenada explícitamente en v2; adecuado para asistentes de lectura de contratos o informes.
- Tool calling en producción: los ejemplos de entrenamiento con empresas ficticias permiten integrar el modelo en pipelines que invocan APIs externas en húngaro, con la ventaja de que el parche de `lm_head` reduce la fuga de tokens chinos que rompería parsers.
- Investigación sobre mitigación de contaminación lingüística: el repositorio documenta un protocolo de memorización con 1.293 sondas y un aviso de contaminación en el eval `hu-knowledge-hallucination`, lo que lo convierte en un caso de estudio reproducible para equipos que evalúan fine-tunes.
- Evaluación comparativa de fine-tunes en lenguas de baja recursos: al publicar la LoRA por separado (`k3dani/Qwen4-35B-A3B-hu-LoRA`) y el subconjunto abierto del dataset, permite reproducir el entrenamiento y comparar con v1 (tag `v1`).
- Asistente multimodal en húngaro: al conservar los pesos de visión del base, puede usarse para descripción de imágenes o extracción de información de facturas (el autor menciona extracción de facturas con temperatura 0 en sus evaluaciones).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona pruebas ciegas propias (puntuación 3,10 frente a 3,07 de Qwen3.6-35B-A3B en redacción húngara, con la mitad de errores de contenido en 300 tareas) y un protocolo de memorización con 1.293 sondas cuyos resultados se resumen a continuación, pero no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

Resultados del control de memorización (64 tokens de prefijo, 128 tokens generados de forma greedy):

| Grupo de sondas | Sondas | Tokens coincidentes medios (base / v1 / v2) | Continuaciones con ≥ 50 tokens coincidentes | Coincidencia más larga (base / v1 / v2) |
|---|---:|---|---:|---|
| Texto web en datos de entrenamiento | 553 | 2,1 / 2,3 / 2,3 | 0 | 34 / 34 / 34 |
| Legislación en datos de entrenamiento | 163 | 2,4 / 4,5 / 4,0 | 0 | 16 / 34 / 17 |
| Texto web fuera de entrenamiento (control) | 577 | 2,7 / 2,7 / 2,7 | 0 | 49 / 49 / 49 |

## Requisitos de hardware

- El repositorio ocupa 75,2 GB en safetensors FP8 (33 shards). El tamaño de pesos y la VRAM no deben inferirse del recuento de parámetros sin verificar.
- El entrenamiento se realizó en una NVIDIA GB10 (DGX Spark) con los expertos enrutados congelados en FP8, lo que indica que el fine-tune cabe en un dispositivo de gama DGX Spark.
- Para inferencia en FP8 se recomienda GPU con soporte FP8 nativo (H100, GB10); no se dispone de datos de VRAM exacta para otras configuraciones.
- Opciones de despliegue: vLLM (el autor usa vLLM en FP8 para todas las evaluaciones; la LoRA separada admite `--enable-lora`), transformers (`revision="v1"` para la versión anterior), y vLLM `--revision v1`.
- No se dispone de datos de latencia ni throughput estimados en la información proporcionada.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en húngaro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hu-FP8 (v2) | 35B totales / 3B activos | no disponible (entrenamiento a 6.144) | 3,10 en prueba ciega propia; mitad de errores de contenido que v1 | Apache-2.0 | Hugging Face (k3dani) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B / 3B | no disponible | Filtra caracteres chinos en respuestas no chinas; peor húngaro que v2 según el autor | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3.6-35B-A3B | no disponible | no disponible | 3,07 en la misma prueba ciega; referencia de producción del autor | no disponible | no disponible |
| Qwen4-35B-A3B-hu-FP8 (v1) | 35B / 3B | no disponible | Eliminó caracteres chinos pero peor húngaro que Qwen3.6 | Apache-2.0 | Hugging Face, tag `v1` |

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento de Qwen ni está respaldado por el equipo Qwen.
- Punto débil declarado por el autor: la reescritura (parafraseo) en húngaro.
- No debe usarse para hechos jurídicos sin fuente: el autor lo advierte explícitamente.
- Contaminación documentada: el texto completo de las ocho leyes húngaras usadas en el eval `hu-knowledge-hallucination` estaba en los datos de entrenamiento, por lo que los resultados en el conjunto principal de ese eval no miden conocimiento jurídico; solo las 50 preguntas de control provienen de leyes no vistas.
- Los ejemplos de chat del dataset no se redistribuyen por la licencia de las respuestas generadas por un modelo de la familia Qwen; solo se publica el subconjunto abierto (legislación, Wikipedia y tool calling).
- Riesgo de alucinación: el autor recomienda no usar el modelo para hechos jurídicos sin fuente; no hay evaluación de alucinación más allá del eval mencionado.
- Idiomas limitados a húngaro e inglés; no se garantiza comportamiento en otras lenguas.
- El parche de `lm_head` reduce pero no necesariamente elimina por completo la fuga de tokens chinos; el autor lo describe como que "detiene" los tokens chinos sueltos.
- La longitud de contexto del modelo base no está indicada en la información disponible; el entrenamiento usó 6.144 tokens como máximo.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y la LoRA de LPFchan tienen sus propias condiciones que deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- LoRA separada: https://huggingface.co/k3dani/Qwen4-35B-A3B-hu-LoRA
- Parche multilingüe de `lm_head` (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dataset abierto: https://huggingface.co/datasets/k3dani/hu-qwen4-lora-open-subset
- Eval de alucinación jurídica en húngaro: https://github.com/k3net/docai-evals/tree/master/evals/hu-knowledge-hallucination
- Artículo referenciado en los tags: arxiv:2503.21500
