# Chungulus/Qwen4-35B-A3B-MLX-3bit-Group32

## Resumen

Qwen4-35B-A3B-MLX-3bit-Group32 es una cuantizacion de 3 bits en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, preparada por el usuario Chungulus. El modelo base es una arquitectura MoE (mixture of experts) con capacidades de vision y lenguaje, disenada para tareas image-text-to-text. Esta version concreta reduce el peso del modelo original a aproximadamente 30,4 GB mediante cuantizacion de grupo de 32 elementos, manteniendo el codificador visual y el drafter MTP nativo incluido en el paquete.

El interes de esta publicacion radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware Apple Silicon a traves del framework MLX, algo que con los pesos originales en bfloat16 resultaria inviable en equipos de consumo. La cuantizacion a 3 bits con grupo de 32 busca un equilibrio entre reduccion de memoria y preservacion de calidad, aunque implica una perdida de precision que conviene evaluar en cada caso de uso.

Cabe senalar que el repositorio no incluye informacion sobre idiomas soportados ni resultados de evaluacion, y que el numero de parametros reportado en safetensors (55.964.637.075) no coincide con la denominacion "35B-A3B" del modelo base, probablemente porque el conteo incluye el codificador visual y otros componentes. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con codificador visual; formato MLX |
| Parametros totales | 55.964.637.075 (segun safetensors; la denominacion del modelo base es 35B-A3B) |
| Parametros activos | no disponible (la denominacion A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con grupo de 32 (Group32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con drafter MTP en `mtp-drafter/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con un codificador visual, orientada a tareas image-text-to-text. Esta version cuantizada conserva tanto el codificador visual como el drafter MTP nativo (multi-token prediction) incluido en el subdirectorio `mtp-drafter/`, lo que sugiere soporte para decodificacion especulativa. Los ajustes de cuantizacion de los tensores quedan registrados en `config.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base utilizo RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la presencia del drafter MTP y la propia cuantizacion MLX.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text) gracias al codificador visual retenido.
- Razonamiento y generacion de codigo: presumible por la familia Qwen, aunque no confirmado en la informacion disponible.
- Decodificacion especulativa mediante el drafter MTP incluido.
- Ejecucion en Apple Silicon a traves de MLX y MLX-VLM.
- Soporte de tool calling y agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el paquete de 30,4 GB permite cargar un MoE multimodal en equipos con memoria unificada suficiente, usando MLX-VLM para generar respuestas sobre imagenes y texto sin depender de la nube.
- Prototipado de asistentes visuales: gracias al codificador visual retenido, se puede construir un asistente que describa imagenes o responda preguntas sobre ellas en un entorno de desarrollo local.
- Experimentacion con cuantizacion: util para investigadores que quieran medir el impacto de la cuantizacion a 3 bits con grupo de 32 frente a los pesos originales en tareas concretas.
- Generacion de texto asistida por drafter MTP: el drafter incluido permite probar tecnicas de decodificacion especulativa para reducir latencia en la generacion.
- Desarrollo de pipelines image-text-to-text: integrable mediante la libreria MLX en scripts de Python para procesar lotes de imagenes con descripciones o preguntas asociadas.
- Evaluacion comparativa de modelos MoE multimodales: sirve como referencia practica para comparar calidad y velocidad frente a otras cuantizaciones del mismo modelo base en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 30,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada para cargar los pesos; el margen adicional para el contexto y el codificador visual depende de la configuracion.
- Hardware objetivo: equipos Apple Silicon con memoria unificada amplia (por ejemplo, configuraciones de 64 GB o superiores), dado el tamano del paquete.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente, ya que el formato es MLX y esta pensado para Apple Silicon; para CUDA habria que recurrir a otras cuantizaciones del modelo base.
- Cabe en GPU de consumo: no disponible para el formato MLX; en el ecosistema Apple depende de la memoria unificada del equipo.
- Opciones de despliegue: MLX y MLX-VLM (con soporte Qwen4 en la rama indicada); llama.cpp, vLLM, Ollama o TGI no se mencionan para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-3bit-Group32 | 55.964.637.075 (safetensors) | no disponible | MLX safetensors 3-bit | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (denominacion) | no disponible | safetensors originales | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 3 bits con grupo de 32 puede degradar la calidad respecto a los pesos originales; conviene validar en la tarea concreta antes de usarla en produccion.
- No hay informacion sobre sesgos conocidos del modelo base ni de esta version cuantizada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas.
- Idiomas soportados no documentados; no se garantiza un comportamiento adecuado en castellano.
- El paquete esta atado al ecosistema MLX y a una version concreta de MLX-VLM con soporte Qwen4; la portabilidad a otros frameworks no esta garantizada.
- El tokenizador original requiere el Python del checkpoint fuente fijado, segun la model card.
- Aunque la licencia es Apache 2.0 y permite uso comercial, deben respetarse los terminos de redistribucion indicados en `LICENSE`.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-3bit-Group32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
