# mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rb

## Resumen

Qwen3-VL-2B-Instruct-Batch16-aries-rb es una compilación del modelo multimodal Qwen3-VL-2B-Instruct de Qwen, adaptada por Mobilint para ejecutarse sobre su NPU aries-rb. El repositorio no contiene los pesos en precisión completa, sino los artefactos compilados (`decoder.mxq` y `encoder.mxq`) junto con el manifiesto de ejecución y los archivos de configuración que carga el runtime de transformación.

El modelo resuelve tareas de imagen-texto a texto: comprensión de imágenes y generación de respuestas conversacionales a partir de una entrada visual y textual. Su relevancia está en que permite desplegar un VLM de aproximadamente 2B de parámetros en un acelerador específico con cuantización de 4 y 8 bits, preservando una retención del 94,40 % en MMMU respecto al modelo en coma flotante.

La variante está compilada con una longitud máxima de secuencia de 1024 tokens, caché de hasta 4096 tokens, batch de ejecución de 16 y esquema de inferencia `global8` sobre los clusters `0:0` y `0:1`. La licencia se mantiene en Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de visión y decodificador textual); arquitectura exacta detallada en el modelo base, no especificada en la model card |
| Parametros totales | 313.524.224 (pesos completos en metadatos del Hub); el repositorio compilado ocupa 7,5 GB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima de 4096 tokens; longitudes de caché de prefill 1024, 2048 y 3072 |
| Tipos de cuantizacion | Pesos de 4 y 8 bits en decodificador (query 4, key 4, value 8, output 4, router 8, FFN up/gate/down 4); pesos de 8 bits en visión; activaciones de 8 y 16 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (1.254.097.128 bytes) y artefactos compilados `.mxq` (`decoder.mxq`, `encoder.mxq`) para el runtime de Mobilint |

## Arquitectura y entrenamiento

Se trata de una compilación cuantizada de Qwen3-VL-2B-Instruct para la NPU aries-rb. La card describe el checkpoint upstream fijado a `Qwen/Qwen3-VL-2B-Instruct@e2378df056d88153dc44616229fa371fcb87e236` y una variante compilada denominada `llm-b16-s1024-c4k-cut3-global8-visdef`. El decodificador usa cuantización heterogénea: proyecciones de query, key, output y FFN a 4 bits de peso, value y router a 8 bits, con activaciones entre 8 y 16 bits. El codificador de visión usa 8 bits en peso y 8 o 16 bits en activación. No hay sobrescritura de bits por capa.

En cuanto al entrenamiento, esta compilación no realiza entrenamiento adicional: se apoya en el checkpoint de Qwen y en un conjunto de calibración publicado por Mobilint (`Qwen3-VL-2B-Instruct_CalibrationDataset`, revisión `3416ecb6fcabeb1eb9dd0a4808424b3a6d47303f`). El proceso de compilación usa `transformers-mblt` 0.8.0. La configuración del decodificador fija `maxSequenceLength` en 1024, `maxCacheLength` en 4096, `maxCoreDataLength` en 256 y un tamaño de chunk de prefill de 256, con batch de ejecución de 16 y modo de núcleo `auto`. No se detalla en la información disponible la composición del dataset de entrenamiento original ni detalles de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`).
- Comprensión y razonamiento visual básico, evaluado en MMMU.
- Conversación multi-turno con ventana de secuencia finita (1024 tokens) y caché de hasta 4096.
- Procesamiento de música y vídeo a nivel de preprocesado: el repositorio incluye `video_preprocessor_config.json`.
- Soporte en inglés únicamente según el metadato `en`.
- Ejecución por lotes fija de 16 entradas en la NPU.
- Compatibilidad con tool calling, agentes o decodificación especulativa: no disponible en la información proporcionada.

## Casos de uso

- Inspección visual en línea de producción: clasificación y respuesta automática sobre imágenes de lote capturadas por cámara, aprovechando el batch de 16 fijos para encadenar lotes.
- Asistencia en documentación técnica: transcripción y preguntas sobre capturas de pantalla o diagramas con salida en inglés, usando la ventana de entrada de 1024 tokens.
- Atención al cliente con adjuntos visuales: respuestas a preguntas sobre productos a partir de fotografías del usuario, con conversaciones cortas limitadas a 1024 tokens de entrada.
- Verificación automatizada de etiquetas y embalajes en cintas transportadoras: detección de errores mediante pregunta-respuesta visual y salida estructurada en inglés.
- Moderación de contenido con imagen: revisión por lotes de publicaciones que combinan texto e imagen, con evaluación por lotes para reducir coste por unidad.
- Enriquecimiento de catálogos: generación automática de descripciones de producto a partir de imágenes, en inglés, para catálogos con alto volumen.
- Prototipado de asistentes visuales en dispositivo: despliegue heredado de prototipos Qwen3-VL-2B-Instruct sobre hardware aries-rb para aplicaciones con lote fijo y contexto corto.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| MMMU | `mmmu/mmmu-val-choice-loglikelihood@1` | `mmmu/validation/all-847` | 847 | Accuracy | 0,4179 | 0,4427 | 94,40 % |

La evaluación se mide sobre `llm-s1024-c16k-cut3-all-visdef`, que comparte puntos de compilación con la celda de despliegue `llm-b16-s1024-c4k-cut3-global8-visdef` y da salidas bit-exactas según la card. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU aries-rb de Mobilint (clusters `0:0` y `0:1`), no GPU de consumo estándar.
- VRAM: no se proporciona estimación en VRAM; el repositorio pesa 7,5 GB y el artefacto del decodificador `decoder.mxq` ocupa 969.220.260 bytes (≈0,97 GB).
- GPU recomendadas: no disponible; la ejecución está orientada al NPU aries-rb.
- GPU de consumo: no aplica ni consta en la información disponible.
- Opciones de despliegue: `transformers-mblt` 0.8.0 con `transformers` (`AutoModelForImageTextToText` y `AutoProcessor` con `trust_remote_code=True`) y el runtime de Mobilint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rb | 313.524.224 pesos completos en metadatos | 1024 secuencia / 4096 caché | Apache 2.0 | inglés | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (upstream) | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face |
| No disponible | — | — | — | — | — |

La única alternativa identificable en la información proporcionada es el modelo upstream Qwen/Qwen3-VL-2B-Instruct, del cual esta compilación es una variante cuantizada para NPU. No hay datos de parámetros exactos, contexto ni benchmarks comparativos publicados en la información disponible.

## Limitaciones y advertencias

- El modelo está compilado para el hardware aries-rb; no es portable a GPU convencional sin los artefactos `.mxq` y el runtime de Mobilint.
- La longitud máxima de secuencia es de 1024 tokens, muy inferior a la de otros modelos de la misma familia; los prompt y conversaciones deben acortarse en consecuencia.
- El batch de ejecución está fijado en 16; no se garantiza funcionamiento con otros tamaños de lote.
- Los idiomas soportados se limitan al inglés según el metadato; no hay soporte declarado de castellano.
- La cuantización a 4/8 bits introduce una pérdida del 5,6 % en MMMU respecto a coma flotante; otras tareas pueden degradarse de manera no medida.
- Riesgo de alucinación en respuestas visuales: no se ha evaluado en el repositorio.
- Licencia Apache 2.0: uso comercial permitido con atribución; conviene conservar avisos del upstream.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- El repositorio incluye código personalizado (`proxy_qwen3_vl.py`) ejecutado con `trust_remote_code=True`; audítelo antes de desplegarlo en entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-Batch16-aries-rb
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Checkpoint upstream fijado: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/e2378df056d88153dc44616229fa371fcb87e236
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-VL-2B-Instruct_CalibrationDataset/tree/3416ecb6fcabeb1eb9dd0a4808424b3a6d47303f
- Licencia (texto upstream): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
