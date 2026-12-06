# mlboydaisuke/gemma-4-E4B-it-Foundry-Local

## Resumen

Gemma 4 E4B it Foundry Local es un paquete de cuantizacion del modelo google/gemma-4-E4B-it, publicado por el usuario mlboydaisuke en formato ONNX Runtime GenAI y empaquetado para su uso con Foundry Local 0.13.0 en Windows 11. El modelo base es un modelo multimodal de Google (entrada y salida any-to-any, con codificadores de vision y audio ademas del decodificador de texto) del que esta ficha solo puede describir lo que el paquete ONNX expone: un decodificador cuantizado a int4, embeddings y codificadores de vision y audio en int8.

El paquete resuelve un problema de despliegue local: permite ejecutar Gemma 4 E4B en GPUs de consumo y en CPU bajo Windows sin depender de PyTorch ni de un entorno Python completo, usando ONNX Runtime GenAI como motor de inferencia. Se distribuye en dos carpetas, `cuda-int4-8k` (7,2 GB, contexto de 8.192 tokens) y `cpu-int4` (7,5 GB, contexto de 131.072 tokens), y se registro en Foundry Local con la tarea vision-language-chat.

Es relevante ahora porque demuestra el flujo de exportacion con Mobius 0.1.0 y cuantizacion con Olive 0.13.0 aplicado a un modelo multimodal de ultima generacion, con mediciones de velocidad y de concordancia frente a la referencia en transformers 5.22.1 en bf16 sobre el mismo portatil. El autor reporta 58,8 tokens/s con contexto de 8K en una RTX 5080 Laptop y 88-91 tokens/s en la ventana de chat, con 20 de 24 claves correctas en la prueba de concordancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal any-to-any; el paquete ONNX incluye decodificador, embedding, codificador de vision y codificador de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens en `cuda-int4-8k`; 131.072 tokens en `cpu-int4` |
| Tipos de cuantizacion | decodificador int4 (RTN, block 32 en CUDA; int8 compute en CPU); embedding, vision y audio int8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime GenAI), con `genai_config.json`, tokenizer y procesadores |
| Tamano del repo | 14,6 GB |
| Tamano de los paquetes | `cuda-int4-8k`: 7,2 GB; `cpu-int4`: 7,5 GB |
| Libreria | onnxruntime-genai |
| Pipeline | any-to-any |
| Modelo base | google/gemma-4-E4B-it |
| Herramientas de exportacion | Mobius 0.1.0, Olive 0.13.0 (recetas de olive-recipes Gemma 4 E2B) |
| Descargas | 105 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base google/gemma-4-E4B-it en la informacion proporcionada. El paquete ONNX revela que el modelo es multimodal: contiene cuatro sesiones de ONNX Runtime GenAI (decoder, embedding, vision encoder y audio encoder), lo que implica entrada de imagen y audio ademas de texto, y una salida any-to-any. El decodificador se cuantiza a int4 mediante RTN con block 32 en la variante CUDA, mientras que la variante CPU usa int4 con computo int8; las partes de embedding, vision y audio se mantienen en int8.

La innovacion tecnica documentada es el propio pipeline de exportacion y cuantizacion: Mobius 0.1.0 para generar los grafos ONNX y Olive 0.13.0 para cuantizar, siguiendo las recetas de Gemma 4 E2B de olive-recipes. El autor incluye una validacion de concordancia frente a transformers 5.22.1 en bf16 con 24 prompts fijos, decodificacion greedy y 48 tokens nuevos: las cuatro configuraciones medidas pasan 20 de 20 claves, el texto coincide con la referencia en 13 de 24 prompts y el primer token coincide en 22 de 24 (delta absoluto maximo de 34,4). El autor atribuye las diferencias de texto a los pesos int4 del decodificador, ya que un decodificador fp16 alcanza 22 de 24. No se documentan datos de entrenamiento, numero de tokens ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 8.192 tokens en la variante CUDA y 131.072 en la variante CPU.
- Procesamiento de imagen mediante codificador de vision ONNX (tarea registrada como vision-language-chat en Foundry Local).
- Procesamiento de audio mediante codificador de audio ONNX, coherente con el pipeline any-to-any del modelo base.
- Respuesta a preguntas factuales simples: el ejemplo de la model card consulta la capital de Japon con `foundry complete`.
- Ejecucion local sin cuenta de Hugging Face: la primera ejecucion descarga el modelo directamente.
- Inferencia en GPU NVIDIA (CUDA), en WebGPU (cualquier GPU compatible) y en CPU.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, modo thinking ni capacidades multilingues especificas.

## Casos de uso

- Asistente conversacional local en Windows 11: la ventana de chat incluida en el repositorio john-rocky/gemma-4-e4b-on-foundry-local arranca con `chat.cmd`, instala el runtime CUDA 13 con pip y responde a conversaciones multi-turno sin enviar datos a la nube; es adecuado por su instalacion de un solo comando y por el conteo de endpoints TCP/UDP que muestra la propia ventana.
- Procesamiento de documentos con imagen en puesto de trabajo: al incluir codificador de vision y registrarse con la tarea vision-language-chat, el paquete puede recibir imagenes junto al texto a traves de la API REST de Foundry Local en `/catalogs/local/v1`, util para extraer o describir contenido visual en local.
- Transcripcion o comprension de audio en local: el codificador de audio ONNX permite integrar el modelo en flujos que reciben audio ademas de texto, sin depender de servicios externos.
- Prototipado de aplicaciones ONNX Runtime GenAI: al estar exportado con Mobius y cuantizado con Olive, sirve como referencia reproducible para validar que un pipeline de cuantizacion int4 conserva el comportamiento del modelo en bf16, usando la prueba de 24 prompts y 20 claves del autor.
- Despliegue en equipos sin GPU dedicada: la carpeta `cpu-int4` funciona con CPUExecutionProvider y alcanza 12 tokens/s en un Core Ultra 9 386H (579 tokens en 47,9 s), lo que permite ejecutar el modelo en portatiles de oficina con contexto de hasta 131.072 tokens.
- Integracion en aplicaciones Windows mediante Foundry Local: el registro con `foundry model register`, `foundry model load` y `foundry complete` permite invocar el modelo desde scripts de PowerShell o servicios REST locales, adecuado para automatizaciones internas que requieren privacidad.
- Evaluacion comparativa de backends: las mediciones del autor (CUDA, WebGPU, CPU) permiten decidir el backend segun el hardware disponible antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de velocidad y de concordancia propias:

| Medicion | Entorno | Resultado |
|---|---|---|
| Decodificacion, contexto 8K, int4 | Foundry Local 0.13.0, RTX 5080 Laptop, Windows 11 build 26200.6899 | 58,8 tokens/s |
| Decodificacion tras actualizacion de Windows el mismo dia | mismo equipo | 32 tokens/s |
| Chat con CUDA (16 GB o mas) | ONNX Runtime GenAI 0.19.0, RTX 5080 Laptop | 88-91 tokens/s en seis respuestas; una respuesta de 634 tokens en 7,1 s |
| Chat con WebGPU | Intel GPU del portatil, `-Device webgpu -Adapter 1` | 18 tokens/s (186 tokens en 11,2 s) |
| Chat con CPU | Core Ultra 9 386H, `-Device cpu` | 12 tokens/s (579 tokens en 47,9 s) |
| Concordancia con referencia bf16 | 24 prompts, greedy, 48 tokens nuevos | 20/20 PASS en claves; texto identico 13/24; primer token identico 22/24 (delta maximo 34,4) |
| Concordancia con decodificador fp16 | misma prueba | 22/24 en texto |

El autor advierte que todas las mediciones se hicieron en un unico portatil (MSI Stealth 16 AI+, Windows 11 Home 25H2, build 26200.9711, 2026-11-16) y en ningun otro equipo. La primera ejecucion desde una carpeta vacia tardo 64,3 minutos y ocupo 8,8 GB de disco; el siguiente arranque abrio la ventana en 2,9 s y el modelo estuvo listo 7,9 s despues del comando.

## Requisitos de hardware

- VRAM estimada: 7,2 GB de pesos para `cuda-int4-8k`; el autor indica que la ruta CUDA se activa con 15.000 MiB de memoria o mas (una tarjeta de 16 GB).
- GPU recomendadas: NVIDIA con 16 GB o mas para la ruta CUDA (medido en RTX 5080 Laptop); cualquier GPU compatible con WebGPU para la ruta WebGPU; CPU para la ruta `cpu-int4`.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5080 Laptop; con menos memoria el chat recurre a WebGPU.
- Opciones de despliegue: Foundry Local 0.13.0 con CUDAExecutionProvider o CPUExecutionProvider, ONNX Runtime GenAI 0.19.0, la ventana de chat del repositorio john-rocky/gemma-4-e4b-on-foundry-local y descarga directa con `hf download`.
- Requisitos de software: Windows 11 x64, Python 3.12 de 64 bits (probado con 3.12.10), driver NVIDIA para CUDA 13 (probado con 591.74; el minimo no se ha verificado). Foundry Local carga el runtime CUDA 12 y cuDNN 9 desde el PATH del demonio y no los descarga.
- Latencia y throughput: 58,8 tokens/s con contexto 8K en Foundry Local (32 tras la actualizacion de Windows), 88-91 tokens/s en la ventana de chat con CUDA, 18 tokens/s con WebGPU y 12 tokens/s con CPU.
- Nota de despliegue: la ruta documentada de carpeta de cache de Foundry Local (con `inference_model.json` y `foundry cache cd`) no listo estos paquetes con la CLI 0.13.0; es necesario `foundry model register`. Los modelos locales registrados responden en `/catalogs/local/v1`; `/v1` devuelve HTTP 404.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para establecer una comparativa con cifras. La unica comparacion documentada es interna al propio paquete:

| Variante | Contexto | Pesos | Backend | Rendimiento medido |
|---|---|---|---|---|
| `cuda-int4-8k` | 8.192 tokens | 7,2 GB | CUDA EP | 58,8 tokens/s (Foundry Local); 88-91 tokens/s en chat |
| `cpu-int4` | 131.072 tokens | 7,5 GB | CPU EP | 12 tokens/s en Core Ultra 9 386H |
| Referencia bf16 | no disponible | no disponible | transformers 5.22.1 | 13/24 texto identico; 22/24 con decodificador fp16 |

## Limitaciones y advertencias

- La cuantizacion int4 del decodificador altera las salidas: el texto solo coincide con la referencia bf16 en 13 de 24 prompts, aunque las claves se aciertan en 20 de 20. Para tareas sensibles a la fidelidad exacta, valorar el decodificador fp16.
- No hay informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion especificos; el modelo base es de Google y esta ficha no puede verificar su comportamiento.
- La ventana de contexto depende del paquete: 8.192 tokens en `cuda-int4-8k` frente a 131.072 en `cpu-int4`; no se puede asumir el contexto largo en la ruta CUDA.
- El rendimiento medido corresponde a un unico portatil y a una unica sesion; el propio autor reporta una caida de 58,8 a 32 tokens/s tras una actualizacion de Windows el mismo dia, lo que indica variabilidad del entorno.
- La ruta CUDA requiere CUDA 12 y cuDNN 9 disponibles en el PATH del demonio de Foundry Local; no se descargan automaticamente.
- El registro mediante la ruta de cache documentada de Foundry Local no funciono con la CLI 0.13.0; hay que usar `foundry model register`, y los endpoints locales estan en `/catalogs/local/v1`, no en `/v1`.
- El autor no ha verificado la version minima del driver NVIDIA compatible con CUDA 13.
- La licencia del paquete es apache-2.0, pero no se detallan en la informacion disponible las restricciones de la licencia del modelo base google/gemma-4-E4B-it para uso comercial; conviene consultarla antes de produccion.
- El paquete esta pensado para Windows 11 x64; no se documenta soporte para Linux ni macOS.
- El repositorio tiene 105 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/gemma-4-E4B-it-Foundry-Local
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de la ventana de chat y scripts: https://github.com/john-rocky/gemma-4-e4b-on-foundry-local
- README de la ventana de chat: https://github.com/john-rocky/gemma-4-e4b-on-foundry-local/blob/main/chat/README.md
- Herramienta de exportacion Mobius: https://github.com/onnxruntime/mobius
- Recetas de cuantizacion Olive para Gemma 4 E2B: https://github.com/microsoft/olive-recipes/tree/main/google-gemma-4-E2B-it
