# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion en 4 bits con formato MLX del modelo multimodal Qwen3-VL de 32B en su variante Instruct, previamente sometida a "abliteration" (supresion de la direccion de rechazo) por el usuario huihui-ai y convertida a MLX por divinetribe. Resuelve el problema de ejecutar un modelo vision-language de gran tamano completamente en local sobre Apple Silicon, sin depender de APIs en la nube ni de claves de acceso, con un peso en disco de unos 17 GB y un requisito practico de 32 GB de memoria unificada.

La relevancia actual radica en que Qwen3-VL es una de las familias de modelos vision-language de pesos abiertos mas capaces en su clase de tamano, con ventana de contexto de 256 K tokens nativa (262 K en la practica) y soporte de imagen unica, multiples imagenes y video. Esta build concreta anade la abliteracion, que elimina el sesgo de rechazo del modelo base para consultas benignas pero sensibles, algo util en investigacion de seguridad, moderacion de contenido, OCR de documentos no convencionales y flujos donde el andamiaje de seguridad del modelo original introduce ruido. Segun la model card, es la primera cuantizacion en formato MLX de un Qwen3-VL abliterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL densa, multimodal image-text-to-text (transformer) |
| Parametros totales | 32B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 K tokens nativa, 262 K en la practica |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 (heredada de Qwen3-VL-32B-Instruct) |
| Formato de pesos | MLX safetensors |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Tamano en disco | ~17 GB (repo de 19.6 GB) |
| Libreria | mlx / mlx-vlm 0.4.4 |
| Modelo base | huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated (BF16) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen3-VL-32B-Instruct, un transformer denso multimodal de 32B parametros que acepta texto e imagenes y produce texto. Qwen3-VL emplea una ventana de contexto de 256 K tokens, la misma que la serie Qwen3 solo texto, y sustituye el esquema T-RoPE por marcas de tiempo textuales explicitas para el procesamiento de video, lo que permite ingestar video mediante frames individuales con referencia temporal. La model card no detalla la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO en el modelo original; esa informacion no esta disponible en el material proporcionado.

La transformacion especifica de esta variante es doble. Primero, huihui-ai aplica abliteration, es decir, la proyeccion de la direccion de rechazo segun el metodo de Arditi et al. (2024), que suprime la tendencia del modelo a rechazar consultas benignas pero consideradas sensibles. Segundo, divinetribe convierte los pesos BF16 resultantes a MLX safetensors en cuantizacion 4-bit affine con group size 64 usando mlx-vlm 0.4.4, optimizando la inferencia para Apple Silicon. La model card advierte explicitamente de que la abliteracion no es una mejora general de capacidades, sino solo la supresion del comportamiento de rechazo.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de texto e imagenes.
- Comprension de imagen unica: preguntas y respuestas visuales sobre una imagen dada.
- Razonamiento sobre multiples imagenes: comparacion de diagramas, resumen de capturas de pantalla en lote.
- Comprension de video mediante ingestion frame a frame, apoyada en las marcas de tiempo textuales de Qwen3-VL.
- OCR y extraccion de texto de documentos e imagenes.
- Conversacion multiturno con ventana de contexto de 256 K tokens.
- Ejecucion local en Apple Silicon sin conexion a la nube, sin claves de API y sin telemetria.
- Servidor local compatible con la API de OpenAI para mensajes de vision (chat completions).
- Comportamiento sin rechazos ante consultas benignas pero sensibles, gracias a la abliteracion.
- No se documentan en el material disponible capacidades de tool calling, function calling, agentes, audio ni modo de razonamiento extendido para esta variante.

## Casos de uso

- Investigacion de seguridad y moderacion de contenido: el modelo puede analizar imagenes y texto sin el sesgo de rechazo del modelo base, lo que permite probar clasificadores de moderacion y estudiar respuestas del modelo ante contenido limite sin la contaminacion que introduce el andamiaje de seguridad original.
- OCR de documentos no convencionales en local: documentos escaneados, formularios o capturas se procesan integramente en el Mac, sin que el contenido salga del equipo ni quede registrado en APIs de vision en la nube.
- Revision de documentos en flujos sensibles a cumplimiento: analisis de NDAs, registros medicos o material bajo confidencialidad sobre un equipo de 32 GB o mas de memoria unificada, con cero transmision de datos externa.
- Razonamiento multiimagen en ingenieria: comparacion de dos diagramas de arquitectura, deteccion de cambios entre versiones de una interfaz o resumen de una coleccion de capturas dentro de la ventana de 256 K tokens.
- Analisis de video por frames: extraccion de frames e ingestion secuencial con marcas de tiempo para resumir o etiquetar contenido audiovisual sin infraestructura GPU dedicada.
- Asistente visual integrado en herramientas locales de desarrollo: mediante el servidor compatible con OpenAI en `localhost:8080`, el modelo se conecta a cualquier cliente que use el formato de mensajes de vision, ejecutandose 100% en local en Apple Silicon.
- Prototipado de productos multimodales sin costes de API: permite iterar sobre prompts y flujos de vision-language en un MacBook de 32 GB antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni evaluaciones especificas de vision, y la cuantizacion a 4 bits altera las metricas del modelo BF16 original, por lo que no se extrapolan resultados del modelo base.

## Requisitos de hardware

- Memoria: el repo pesa 19.6 GB y en disco ocupa unos 17 GB; la model card indica que funciona comodamente en un Mac con 32 GB de memoria unificada y con agilidad en equipos de 64 GB o mas.
- Hardware objetivo: Apple Silicon (chip de Apple con memoria unificada), unico soporte del formato MLX; no es directamente desplegable en GPU NVIDIA sin reconvertir el formato.
- Cabe en consumidor: si, en Mac con 32 GB o mas (por ejemplo, MacBook de 32 GB); no se recomienda en equipos de 16 GB.
- Motores de despliegue: mlx-vlm en Python, el modulo de linea de comandos `mlx_vlm.generate` y el servidor `mlx_vlm.server` con endpoint compatible OpenAI. No aplica vLLM, TGI, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica de forma cualitativa que es "snappy" en equipos de 64 GB o mas.

## Comparativa con modelos similares

| Modelo | Modalidad | Tamano en disco | Contexto | Abliteracion | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | Texto + imagen | ~17 GB | 262 K | Si | MLX safetensors | Apache 2.0 | Primera build MLX de un Qwen3-VL abliterado, segun la model card |
| Huihui-Qwen3-VL-32B-Instruct-abliterated | Texto + imagen | BF16 (mayor) | 262 K | Si | safetensors (BF16) | Apache 2.0 | Fuente BF16 de esta cuantizacion; no es formato MLX |
| Builds MLX de Qwen3-VL (mlx-community, lmstudio-community) | Texto + imagen | 3-bit a 8-bit | 262 K | No | MLX | Apache 2.0 | Cubren varias cuantizaciones, sin abliteracion |
| gemma-4-31b-it-abliterated-4bit-mlx (mismo autor) | Texto | ~17 GB | no disponible | Si | MLX | no disponible | Solo texto; la model card lo recomienda para coding diario en Mac de 32 GB |
| Hermes-4-14B-abliterated-4bit-mlx (mismo autor) | Texto | ~8 GB | no disponible | Si | MLX | no disponible | Solo texto; orientado a Mac de 16 GB y tool use |

## Limitaciones y advertencias

- La abliteracion suprime el comportamiento de rechazo, lo que aumenta el riesgo de producir contenido que el modelo original bloquearia; es responsabilidad del usuario evaluar la idoneidad del uso.
- La abliteracion no mejora capacidades: puede degradar ligeramente la calidad en tareas generales respecto al modelo Instruct sin modificar.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el material no publica evaluaciones de fidelidad ni tasas de error.
- La model card declara solo idioma ingles en los metadatos; el rendimiento en castellano y otros idiomas no esta documentado.
- La cuantizacion a 4 bits introduce perdida de precision frente al BF16 de origen; no se han publicado metricas comparativas.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA.
- La licencia Apache 2.0 heredada permite uso comercial, pero la model card recuerda que el usuario sigue vinculado a la licencia upstream de Qwen3-VL.
- El recuento de parametros de 32B procede de la denominacion del modelo y esta sin verificar, segun los propios metadatos.
- No se documentan en el material capacidades de tool calling, agentes ni modo de razonamiento extendido, por lo que no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Equipo Qwen en Hugging Face: https://huggingface.co/Qwen
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
- AirGap AI (mencionado en la model card): https://nicedreamzwholesale.com/airgap/
