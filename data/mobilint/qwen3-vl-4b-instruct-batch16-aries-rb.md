# mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rb

## Resumen

Qwen3-VL-4B-Instruct-Batch16-aries-rb es una compilación específica del modelo multimodal Qwen3-VL-4B-Instruct de Qwen, preparada por Mobilint para ejecutarse sobre su acelerador NPU aries-rb. No es un modelo entrenado desde cero: el repositorio contiene pesos cuantizados y compilados (ficheros `.mxq` para decoder y encoder de visión, además de un `model.safetensors`) junto con el runtime necesario para cargarlo mediante la librería `transformers-mblt`.

El modelo resuelve el problema de desplegar un modelo visión-lenguaje de 4.000 millones de parámetros en hardware de borde con memoria y cómputo restringidos, manteniendo una retención de precisión del 95,33% frente al modelo en coma flotante en el benchmark MMMU. La variante emplea un esquema de inferencia `global8`, batch de runtime de 16 y una ventana de secuencia máxima de 1024 tokens con caché de hasta 4096 tokens.

Es relevante porque muestra el patrón actual de publicación de checkpoints optimizados para NPUs propietarias por parte de fabricantes de silicio, con cuantización mixta por proyección (4 y 8 bits en pesos, 8 y 16 bits en activaciones), artefactos de compilación trazables por SHA-256 y evaluación reproducible frente al modelo de referencia. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) de Qwen3-VL, compilado para NPU aries-rb; componente decoder y componente vision separados |
| Parametros totales | 391.315.456 según metadatos del Hub (tamaño de pesos indexados); el modelo base se denomina 4B, dato no reconciliado en la información disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Secuencia máxima de 1024 tokens; caché máxima de 4096 tokens; longitudes de caché de prefill [1024, 2048, 3072] |
| Tipos de cuantizacion | Cuantización mixta por proyección en pesos (4 u 8 bits) y activaciones (8 o 16 bits); decoder: query/key/output/head/ffn a 4 bits, value y router a 8 bits; vision: todas las proyecciones a 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (`model.safetensors`), compilados `.mxq` (`decoder.mxq`, `encoder.mxq`), manifiesto `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un modelo multimodal de tipo visión-lenguaje que procesa texto e imágenes y genera texto. En este repositorio, Mobilint separa el grafo en dos componentes compilados para la NPU aries-rb: `decoder` (el modelo de lenguaje) y `vision` (el codificador de imágenes). El decoder usa un esquema de inferencia `global8`, batch de runtime 16, tamaño de chunk de prefill 256, modo de núcleo `auto` y clústeres objetivo `0:0` y `0:1`. El componente de visión usa esquema `all` con modo `global8`. No hay sobrescrituras de ancho de bits por capa.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen3-VL-4B-Instruct y no se reproducen aquí. Lo que sí documenta la model card es el proceso de compilación post-entrenamiento: checkpoint concreto del upstream (`Qwen/Qwen3-VL-4B-Instruct@ebb281ec70b05090aa6165b016eac8ec08e71b17`), dataset de calibración propio de Mobilint, identificador de variante `llm-b16-s1024-c4k-cut3-global8-visdef`, ejecución `20261225T191354Z-2ea13357` y evaluación con `transformers-mblt` 0.1.0.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Comprensión de imágenes y respuesta a preguntas visuales de opción múltiple, evaluada en MMMU.
- Conversación multi-turno con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de vídeo: el repositorio incluye `video_preprocessor_config.json`.
- Ejecución en modo batch de tamaño 16 sobre NPU.
- Etiquetas think disponibles en el modelo base según su familia; no se documentan explícitamente en esta model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la etiqueta de idiomas del repositorio.

## Casos de uso

- Inspección visual en línea de producción: el modelo analiza imágenes de cámara y responde preguntas sobre defectos o contenido. Es adecuado porque la compilación está orientada a un NPU de bajo consumo energético y con batch de 16, lo que permite procesar lotes de imágenes en el borde sin enviar datos a la nube.
- Atención al cliente con adjuntos: el sistema recibe capturas o fotos del usuario y responde con contexto de hasta 1024 tokens por turno y caché de 4096. El tamaño de 4B y la cuantización mixta reducen el coste de servir conversaciones concurrentes.
- Extracción de información de documentos escaneados: el modelo lee formularios o recibos y devuelve campos estructurados. El codificador de visión a 8 bits mantiene suficiente precisión para OCR y lectura de tablas simple.
- Moderación de contenido visual: clasificación y descripción de imágenes subidas por usuarios en un servicio con requisitos de privacidad. La inferencia local en NPU evita el tráfico de datos sensibles a proveedores externos.
- Asistente accesible embebido: dispositivo que describe escenas o lee texto en imágenes para personas con discapacidad visual. La ventana de 1024 tokens y el procesamiento de vídeo permiten respuestas breves y continuas.
- Prototipado de aplicaciones multimodales con `transformers`: integración directa mediante `AutoModelForImageTextToText` y `transformers-mblt`, útil para validar pipelines antes de portar a producción en hardware aries-rb.
- Evaluación comparativa de cuantización: el repositorio sirve como referencia para medir la pérdida de precisión de una compilación NPU frente al modelo en float, con protocolo MMMU documentado.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluación | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| mmmu | mmmu/mmmu-val-choice-loglikelihood@1 | mmmu/validation/all-847 | 847 | Acc | 0.5065 | 0.5313 | 95,33% |

La precisión se midió sobre la celda sin batch `llm-s1024-c16k-cut3-all-visdef`, que según la model card produce salidas bit-exactas respecto a la celda desplegada en este repositorio (`llm-b16-s1024-c4k-cut3-global8-visdef`). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros de texto) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador NPU Mobilint aries-rb, con clústeres `0:0` y `0:1`. No se indica VRAM de GPU porque el despliegue no está pensado para GPU convencional.
- Tamaño de artefactos: `decoder.mxq` con 2.206.243.946 bytes (aproximadamente 2,2 GB), `encoder.mxq` con 429.329.306 bytes (aproximadamente 429 MB), `model.safetensors` con 1.565.262.056 bytes (aproximadamente 1,56 GB) y tamaño total del repo de 13,9 GB.
- GPU recomendadas: no disponible; el checkpoint está compilado para NPU aries-rb.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en RTX 4090 u otras GPU.
- Opciones de despliegue: `pip install transformers-mblt` y carga con `AutoModelForImageTextToText` y `AutoProcessor` con `trust_remote_code=True`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se indica batch de runtime de 16, chunk de prefill de 256 y longitudes de caché de prefill [1024, 2048, 3072].

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Batch16-aries-rb (este) | 391.315.456 según metadatos; base 4B | 1024 tokens de secuencia, caché 4096 | Imagen-texto a texto | Apache 2.0 | Hub, requiere NPU aries-rb y transformers-mblt |
| Qwen/Qwen3-VL-4B-Instruct (upstream) | 4B (según denominación del base) | no disponible en la información proporcionada | Imagen-texto a texto | Apache 2.0 | Hub, ejecutable en GPU con transformers estándar |
| Otras compilaciones de movilint para aries-rb | no disponible | no disponible | no disponible | Apache 2.0 en los casos visibles | Hub |

La comparación directa con alternativas de terceros no está disponible en la información proporcionada. La diferencia principal frente al upstream es la cuantización mixta y la compilación para NPU, con una retención de 0,5065 frente a 0,5313 en MMMU (95,33%).

## Limitaciones y advertencias

- La ejecución está acoplada al hardware aries-rb y a la librería `transformers-mblt` 0.1.0; no se garantiza portabilidad a GPU u otras NPU.
- La secuencia máxima de 1024 tokens es reducida para tareas de documentos largos, y la caché máxima de 4096 limita conversaciones prolongadas.
- El repositorio solo declara inglés como idioma; el rendimiento en castellano no está evaluado.
- La cuantización a 4 bits en las proyecciones query, key, output, head y FFN del decoder introduce pérdida de precisión: 4,67% de caída en MMMU respecto al modelo en coma flotante.
- Los datos publicados de evaluación se limitan a MMMU (847 muestras); no hay evidencia de rendimiento en tareas de texto, código o matemáticas.
- El modelo base puede alucinar contenido visual o textual; no se documentan mitigaciones específicas en esta compilación.
- Requiere `trust_remote_code=True` y código personalizado (`proxy_qwen3_vl.py`, tipo `mobilint-qwen3_vl`), con la superficie de seguridad que implica cargar código remoto.
- Licencia Apache 2.0 con atribución y aviso del upstream; no se conceden derechos adicionales sobre el modelo base.
- No se documentan sesgos conocidos del modelo base en esta model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-4B-Instruct-Batch16-aries-rb
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Commit del checkpoint base: `ebb281ec70b05090aa6165b016eac8ec08e71b17`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-VL-4B-Instruct_CalibrationDataset/tree/9282e7a84cab78c743bc99acd3a56d0d03cb5e7b
- Texto de licencia del upstream: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
