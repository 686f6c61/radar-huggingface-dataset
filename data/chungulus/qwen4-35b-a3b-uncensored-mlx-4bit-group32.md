# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-4bit-Group32

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit-Group32 es una conversion cuantizada a 4 bits con MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado sin censura de la familia Qwen4 en su variante MoE de 35B de parametros totales con 3B activos. El autor de esta conversion es Chungulus, que publica el paquete en formato MLX para su ejecucion en hardware Apple Silicon mediante la libreria MLX y MLX-VLM. El modelo conserva el codificador de vision y el drafter MTP nativo, por lo que mantiene la pipeline image-text-to-text del modelo base.

La relevancia de esta publicacion es doble: por un lado, ofrece una ruta de despliegue local en Mac para un modelo MoE de gran tamano con capacidades multimodales y decodificacion especulativa integrada; por otro, elimina los filtros de alineacion del modelo original, lo que lo hace atractivo para investigacion sobre comportamiento de modelos sin censura, pero tambien incrementa los riesgos de contenido inapropiado en produccion.

Se trata de una cuantizacion de grupo 32 (Group32), con pesos en safetensors y configuracion de cuantizacion registrada en config.json. El inventario de parametros reportado por safetensors es de 55.964.637.075 parametros, cifra que no coincide con el nombre comercial "35B-A3B" y que conviene tratar con cautela hasta validar la configuracion del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con vision encoder y drafter MTP; familia qwen4_moe |
| Parametros totales | 55.964.637.075 (segun safetensors; el nombre del modelo indica 35B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit Group32 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, con un codificador de vision que permite entrada image-text-to-text y un drafter MTP (multi-token prediction) nativo incluido en el subdirectorio `mtp-drafter/`, lo que habilita decodificacion especulativa para acelerar la generacion. La variante "Uncensored" implica un ajuste fino orientado a eliminar los rechazos y filtros de alineacion del modelo original, aunque no se dispone de detalles sobre el dataset de ajuste, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO.

Esta publicacion concreta no entrena el modelo: aplica cuantizacion de 4 bits con agrupacion de 32 en MLX sobre los pesos del checkpoint OpenUncensored, conservando el codificador de vision y el drafter. La configuracion de cuantizacion por tensor queda registrada en `config.json`. El autor indica que el inventario de parametros y las sumas de verificacion de los ficheros fueron verificados, pero no se aportan datos sobre composicion del dataset, tokens de entrenamiento ni proceso de alineacion del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones en formato chat.
- Procesamiento de imagenes junto con texto (image-text-to-text) gracias al vision encoder conservado.
- Decodificacion especulativa mediante el drafter MTP incluido, orientada a reducir latencia.
- Ejecucion local en hardware Apple Silicon a traves de MLX y MLX-VLM.
- Comportamiento sin censura: el ajuste del modelo base elimina los rechazos por contenido, lo que permite generar respuestas que el modelo original bloquearia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como varian las respuestas de un MoE multimodal cuando se eliminan los filtros de seguridad, comparando con el modelo original en tareas controladas.
- Despliegue local en Mac para prototipado: gracias al formato MLX 4-bit, un equipo Apple Silicon con memoria unificada suficiente puede ejecutar un MoE de gran tamano sin GPU dedicada, usando `mlx_vlm.generate` con `--trust-remote-code`.
- Generacion de descripciones de imagenes en pipelines internos: el codificador de vision conservado permite tareas image-to-text en entornos de investigacion donde no se requiere filtrado de contenido.
- Evaluacion de decodificacion especulativa: el drafter MTP incluido permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en MLX.
- Experimentos de cuantizacion: la configuracion Group32 documentada en config.json sirve como referencia para comparar calidad y velocidad frente a otras granularidades de cuantizacion.
- Generacion creativa sin restricciones: escritura de ficcion o guiones en entornos controlados donde se necesita un modelo que no rechace tematicas sensibles.
- Benchmarking de MoE multimodal en Apple Silicon: permite medir latencia y consumo de memoria de un MoE con 3B activos en hardware consumer de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 37,3 GB en 4-bit, por lo que se necesita memoria unificada libre de al menos ~40 GB para cargar los pesos, mas overhead de KV cache y vision encoder.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (por ejemplo, configuraciones de 64 GB o superiores); no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta); no es compatible con CUDA.
- Opciones de despliegue: MLX y MLX-VLM (version con soporte Qwen4 indicada por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible; el drafter MTP puede reducir latencia en decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chungulus/Qwen4-35B-A3B-Uncensored-MLX-4bit-Group32 | 35B totales / 3B activos (55,96B segun safetensors) | no disponible | image-text-to-text | Apache 2.0 | Hugging Face, formato MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (modelo base) | 35B totales / 3B activos | no disponible | image-text-to-text | Apache 2.0 | Hugging Face, pesos completos |
| Qwen4-35B-A3B original (familia Qwen) | 35B totales / 3B activos | no disponible | image-text-to-text | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el ajuste elimina los filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, agravado por la ausencia de alineacion.
- Idiomas soportados no documentados; se desconoce el rendimiento fuera del ingles y el chino.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- Discrepancia entre el nombre comercial (35B) y el recuento de parametros de safetensors (55,96B); conviene validar la configuracion antes de dimensionar el hardware.
- Requiere `--trust-remote-code` y una version especifica de MLX-VLM con soporte Qwen4, lo que anade riesgo de seguridad y de compatibilidad.
- Solo ejecutable en MLX (Apple Silicon); no hay soporte para CUDA, vLLM ni llama.cpp en este paquete.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a `LICENSE` para los terminos de redistribucion; el contenido generado sigue siendo responsabilidad del usuario.
- Sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad sobre la calidad de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-4bit-Group32
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision del modelo base referenciada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
