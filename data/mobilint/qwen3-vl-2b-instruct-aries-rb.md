# mobilint/Qwen3-VL-2B-Instruct-aries-rb

## Resumen

Qwen3-VL-2B-Instruct-aries-rb es una compilación cuantizada del modelo multimodal Qwen3-VL-2B-Instruct de Qwen, publicada por Mobilint para su acelerador NPU aries-rb. El repositorio no contiene un modelo entrenado desde cero, sino los artefactos compilados (decoder y encoder en formato `.mxq`) que el runtime de Mobilint carga para ejecutar inferencia imagen-texto-a-texto sobre ese hardware. Los pesos que quedan en safetensors corresponden al encoder de visión y a ficheros de soporte, con un total de 313.524.224 parámetros según los metadatos del Hub.

El modelo resuelve el despliegue de un VLM de 2B en entornos con NPU de bajo consumo en lugar de GPU, manteniendo la licencia Apache 2.0 del modelo upstream. Es relevante porque demuestra la ruta de portabilidad de Qwen3-VL a aceleradores propietarios con cuantización mixta (4 y 8 bits en pesos, 8 y 16 bits en activaciones) y con una retención de precisión medida frente al modelo en punto flotante: 94,40% en MMMU (0,4179 en NPU frente a 0,4427 en float sobre 847 muestras).

La variante compilada fija una longitud máxima de secuencia de 1024 tokens y una caché máxima de 16384, con un batch de ejecución de 1 en el decodificador. El repositorio se actualizó el 26 de diciembre de 2026 y acumula 573 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-language) compilado para NPU aries-rb; etiqueta `mobilint-qwen3_vl` |
| Parametros totales | 313.524.224 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens de secuencia máxima; caché máxima de 16384; longitudes de caché de prefill [4096, 8192, 12288] |
| Tipos de cuantizacion | Pesos de 4 y 8 bits y activaciones de 8 y 16 bits en el decoder; 8 bits de peso y 8/16 bits de activación en el encoder de visión (formato `.mxq`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo upstream, sin derechos adicionales) |
| Formato de pesos | `.mxq` (decoder y encoder compilados), `model.safetensors`, tokenizer y configuraciones JSON |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-2B-Instruct, un transformer multimodal que procesa imagen y texto para producir texto. Mobilint no reentrena el modelo: lo compila para el NPU aries-rb con una configuración de cuantización efectiva distinta por proyección. En el decodificador, query, key, output, head, ffn.up, ffn.gate y ffn.down usan pesos de 4 bits, mientras que value y router usan 8 bits; las activaciones van a 8 bits en query, key, value, head y router, y a 16 bits en output, ffn.up, ffn.gate y ffn.down. El encoder de visión usa 8 bits en todos los pesos y 8 o 16 bits en activaciones. No hay sobrescritura de bits por capa.

La compilación se realizó sobre el checkpoint `Qwen/Qwen3-VL-2B-Instruct@e2378df056d88153dc44616229fa371fcb87e236` con la variante `llm-s1024-c16k-cut3-all-visdef` y el run `20261221T171145Z-8fa9012f`, empleando un dataset de calibración específico publicado por Mobilint y la librería `transformers-mblt 0.8.0`. El decodificador opera en modo `single` sobre el core `0:0:0` con batch 1 y tamaño de chunk de prefill de 256; el encoder de visión usa modo `global8` sobre los clusters `0:0` y `0:1`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo upstream en la información proporcionada.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Comprensión visual y respuesta a preguntas sobre imágenes, según el modelo base Qwen3-VL-2B-Instruct.
- Conversación multiturno con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de vídeo: el repositorio incluye `video_preprocessor_config.json`, lo que indica soporte de preprocesado de vídeo en el pipeline.
- Razonamiento y generación de código y matemáticas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta compilación.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inspección visual en el borde: desplegar el modelo en un dispositivo con NPU aries-rb para clasificar o describir imágenes en local, sin GPU, con un presupuesto de 1024 tokens de secuencia.
- Moderación de contenido visual: analizar imágenes subidas por usuarios y generar etiquetas o descripciones para filtrar contenido, aprovechando el batch 1 y la baja latencia esperada de un NPU.
- Asistencia a personas con discapacidad visual: describir escenas o leer texto en imágenes en un dispositivo portátil con NPU, con la ventaja de no requerir conexión a la nube.
- Extracción de información de documentos escaneados: convertir capturas o fotos de formularios en texto estructurado, siempre que el contenido quepa en la ventana de 1024 tokens.
- Automatización de inventario y control de calidad: procesar fotos de productos en una línea de producción para detectar defectos o clasificar artículos mediante prompts de texto.
- Prototipado de agentes multimodales en hardware propietario: validar pipelines de visión-lenguaje sobre aries-rb antes de escalar a modelos mayores, usando `transformers-mblt` como capa de integración.
- Análisis de fotogramas de vídeo: usar el preprocesador de vídeo incluido para resumir o etiquetar clips cortos en aplicaciones de vigilancia o deporte.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| MMMU | mmmu/mmmu-val-choice-loglikelihood@1 | mmmu/validation/all-847 | 847 | Acc | 0,4179 | 0,4427 | 94,40% |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb (decoder en core `0:0:0`, encoder de visión en clusters `0:0` y `0:1`). No es un modelo pensado para ejecutarse en GPU estándar con los ficheros `.mxq`.
- El repositorio ocupa 11,3 GB; los artefactos compilados principales son `decoder.mxq` (1.050.565.175 bytes) y `encoder.mxq` (420.852.531 bytes), más `model.safetensors` (1.254.097.128 bytes).
- VRAM estimada para inferencia en GPU: no disponible. El modelo no está compilado para CUDA.
- GPU recomendadas: no aplica; se requiere el NPU aries-rb y el runtime de Mobilint.
- Opciones de despliegue: `transformers-mblt` (instalación con `pip install transformers-mblt`) y carga mediante `AutoModelForImageTextToText` y `AutoProcessor` con `trust_remote_code=True`. vLLM, llama.cpp, Ollama y TGI no están soportados en la información disponible.
- Latencia y throughput: no disponibles. El decodificador está compilado para batch 1, longitud máxima de secuencia 1024 y chunk de prefill de 256, lo que limita el paralelismo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/Qwen3-VL-2B-Instruct-aries-rb | 313.524.224 | 1024 (secuencia compilada), cache 16384 | MMMU val: 0,4179 (NPU) frente a 0,4427 (float) | Apache 2.0 | Hugging Face, 573 descargas |
| Qwen/Qwen3-VL-2B-Instruct | no disponible en la informacion | no disponible en la informacion | MMMU val: 0,4427 (float, misma seleccion) | Apache 2.0 | Hugging Face (upstream) |
| Otras compilaciones NPU de VLMs de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La longitud máxima de secuencia del decodificador compilado es de 1024 tokens, muy inferior a la ventana típica de los modelos de su clase; las entradas y conversaciones largas se truncarán o fallarán.
- El decodificador está compilado para batch 1; no se asegura throughput en escenarios de alto volumen sin usar la celda de batch alternativa (`llm-b16-s1024-c4k-cut3-global8-visdef`), que reduce la caché a 4k.
- La cuantización introduce una pérdida medible: 94,40% de retención en MMMU (2,48 puntos porcentuales de precisión perdidos). En tareas más sensibles la degradación puede ser mayor y no está documentada.
- El modelo solo se ejecuta con `transformers-mblt` y el NPU aries-rb; no es portable a GPU ni a otros aceleradores con los ficheros incluidos.
- Los idiomas soportados no están declarados en el repositorio; el comportamiento multilingüe debe validarse empíricamente.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen3-VL-2B-Instruct: no se han publicado evaluaciones de sesgo ni de seguridad en esta compilación.
- La licencia Apache 2.0 se mantiene de upstream sin derechos adicionales; no hay restricciones comerciales adicionales documentadas, pero conviene revisar la model card original de Qwen.
- El código personalizado (`custom_code`, `proxy_qwen3_vl.py`) requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; audítelo antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/Qwen3-VL-2B-Instruct-aries-rb
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Checkpoint upstream empleado: `Qwen/Qwen3-VL-2B-Instruct@e2378df056d88153dc44616229fa371fcb87e236`
- Dataset de calibración: https://huggingface.co/datasets/mobilint/Qwen3-VL-2B-Instruct_CalibrationDataset/tree/3416ecb6fcabeb1eb9dd0a4808424b3a6d47303f
- Texto de licencia (upstream): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
