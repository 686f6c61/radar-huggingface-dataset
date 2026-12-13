# finraph/Llama-3.2-3B-Instruct-abliterated-4bit

## Resumen

Llama-3.2-3B-Instruct-abliterated-4bit es una cuantizacion en 4 bits para MLX del modelo huihui-ai/Llama-3.2-3B-Instruct-abliterated, que a su vez deriva del Llama 3.2 3B Instruct de Meta. El autor de esta publicacion es el usuario finraph, que se limita a empaquetar los pesos en formato MLX de 4 bits para su ejecucion eficiente en hardware Apple Silicon. El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con aproximadamente 3.210 millones de parametros, y mantiene la licencia comunitaria Llama 3.2.

El interes de esta ficha reside en dos particularidades: por un lado, la tecnica de "abliteration", que elimina selectivamente la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo a peticiones que el modelo original declinaria; por otro, la cuantizacion a 4 bits en MLX, que reduce el peso del repositorio a 1,8 GB y permite ejecutar el modelo en Macs con memoria unificada modesta. Es relevante ahora para quienes trabajan con modelos locales sin censura en entornos Apple y necesitan un checkpoint ligero y listo para `mlx-lm`.

La model card publicada es minima: no incluye datos de entrenamiento, benchmarks ni detalles sobre el proceso de abliteration. Todo lo que se sabe del modelo procede del repositorio base y de las convenciones de la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 (~3,21 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Llama 3.2 3B original soporta 128 000 tokens) |
| Tipos de cuantizacion | 4 bits en formato MLX (unica variante publicada en este repo) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | llama3.2 (licencia comunitaria de Meta) |
| Formato de pesos | safetensors cuantizados para MLX |
| Tamano del repositorio | 1,8 GB |
| Libreria | mlx |
| Modelo base | huihui-ai/Llama-3.2-3B-Instruct-abliterated |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm pre-atencion y pre-MLP, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo original de Meta fue entrenado con un volumen de tokens no especificado en la informacion disponible y posteriormente ajustado con instrucciones y tecnicas de alineacion (SFT y RLHF con preferencias humanas) para producir la variante Instruct.

Sobre esa base, huihui-ai aplico la tecnica de abliteration: se calcula la direccion media de rechazo en las activaciones de las capas intermedias y se resta de los pesos de proyeccion correspondientes, de modo que el modelo pierde la tendencia a declinar peticiones sin reentrenar. Esta publicacion de finraph no modifica el modelo mas alla de la cuantizacion: convierte los pesos a 4 bits con las herramientas de MLX, lo que reduce el tamano del repositorio a 1,8 GB. No se dispone de informacion sobre el esquema exacto de cuantizacion (bits por grupo, calibracion) ni sobre perdida de calidad asociada.

## Capacidades

- Generacion de texto conversacional multi-turno en el estilo Instruct de Llama 3.2.
- Razonamiento basico, respuesta a preguntas y resumen de documentos.
- Generacion de codigo y explicaciones tecnicas a nivel de modelo de 3B.
- Reduccion de rechazos: al estar abliterado, responde a peticiones que el modelo alineado original declinaria.
- Capacidad multilingue heredada de Llama 3.2, aunque no se documenta en la informacion disponible.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.
- No dispone de vision ni audio (es un modelo exclusivamente de texto).

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo de 3B cuantizado a 4 bits con `mlx-lm` en un MacBook con 8-16 GB de memoria unificada para experimentar con generacion de texto sin depender de la nube.
- Investigacion sobre alineacion y rechazo: comparar las respuestas del modelo abliterado con las del Llama 3.2 3B Instruct original para estudiar como cambia el comportamiento ante peticiones sensibles.
- Generacion de texto creativo sin filtros editoriales: redaccion de ficcion, guiones o dialogos donde el modelo alineado tiende a autocensurarse, siempre con supervision humana.
- Asistente personal offline: chat local para resumen de notas, reescritura de textos y respuesta a preguntas sobre documentos cortos, aprovechando la ventana de contexto de la familia Llama 3.2.
- Educacion y experimentacion con cuantizacion: estudiar el impacto de la cuantizacion a 4 bits en MLX comparando salidas con el checkpoint en precision completa.
- Pruebas de pipelines de inferencia: banco de pruebas ligero para validar integraciones con `mlx-lm` antes de escalar a modelos mayores o a otros backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base, y tampoco se documenta la degradacion introducida por la cuantizacion a 4 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 2 GB para los pesos en 4 bits, mas overhead de contexto y KV cache; con 8 GB de memoria unificada deberia ser suficiente para contextos moderados.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), ya que el formato es MLX y no es directamente compatible con CUDA.
- GPU NVIDIA: no utilizable de forma nativa con este checkpoint; seria necesario reconvertir los pesos a GGUF o a safetensors estandar.
- Despliegue: `mlx-lm` es la via principal; tambien puede integrarse en aplicaciones Python que usen MLX. No es compatible con vLLM, TGI ni llama.cpp en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finraph/Llama-3.2-3B-Instruct-abliterated-4bit | ~3,21 B | no disponible | 4 bits MLX | llama3.2 | Hugging Face, 0 descargas |
| huihui-ai/Llama-3.2-3B-Instruct-abliterated | ~3,21 B | no disponible | precision completa | llama3.2 | Hugging Face (modelo base) |
| meta-llama/Llama-3.2-3B-Instruct | ~3,21 B | 128 000 tokens | multiples | llama3.2 | Hugging Face (oficial) |

La diferencia principal frente al modelo base de huihui-ai es el formato: este checkpoint ocupa 1,8 GB y esta pensado para MLX, mientras que el original requiere mas memoria y no esta optimizado para Apple Silicon. Frente al Llama 3.2 3B Instruct oficial, la diferencia es el comportamiento abliterado y la cuantizacion, no la arquitectura.

## Limitaciones y advertencias

- La abliteration elimina el mecanismo de rechazo, lo que implica que el modelo puede generar contenido danino, ofensivo o ilegal; no debe desplegarse en produccion orientada al publico sin filtros externos.
- Riesgo elevado de alucinacion, agravado por el tamano de 3B y por la cuantizacion a 4 bits.
- La cuantizacion a 4 bits puede degradar la coherencia y el razonamiento respecto al modelo en precision completa; no se documenta la magnitud de la perdida.
- La model card no especifica idiomas soportados ni datos de entrenamiento; el rendimiento multilingue es incierto.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia comunitaria de Meta antes de cualquier despliegue.
- El repositorio no tiene descargas ni likes, y la model card es practicamente vacia: no hay garantia de mantenimiento ni soporte por parte del autor.
- El formato MLX limita el despliegue a hardware Apple; no es portable a CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finraph/Llama-3.2-3B-Instruct-abliterated-4bit
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.2-3B-Instruct-abliterated
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
