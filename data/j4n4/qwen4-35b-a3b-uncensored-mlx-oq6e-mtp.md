# j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ6e-MTP

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ6e-MTP es una cuantizacion MLX en precision mixta del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen/Qwen4-35B-A3B. Lo publica el usuario j4n4 en Hugging Face y esta pensado para ejecucion en hardware Apple Silicon mediante la libreria MLX. El modelo conserva la arquitectura MoE del original (35B parametros totales, 3B activos), ademas del encoder de vision, la tabla de embeddings n-gram PLE y la cabeza de prediccion multi-token (MTP).

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco habitual (oQ6e, con asignacion de bits por capa guiada por sensibilidad e imatrix), y por otro preserva capacidades que las cuantizaciones convencionales suelen sacrificar, como la vision y la decodificacion especulativa mediante MTP. El checkpoint completo ocupa 48,72 GB (45,37 GiB) en memoria si se mantiene la tabla n-gram residente, y baja a 30,80 GB (28,68 GiB) si se activa el offload a SSD.

El modelo es de tipo image-text-to-text, esta liberado bajo licencia Apache 2.0 y requiere `trust_remote_code=True` porque incluye ficheros Python propios para el tokenizador y el procesador de chat. Es, por tanto, una opcion orientada a desarrolladores con Macs de gama alta que quieran un modelo multimodal sin censura con contexto largo y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con encoder de vision y cabeza MTP |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el backbone de lenguaje) |
| Parametros activos | 3B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (precision mixta: affine 6-bit grupo 64, n-gram affine 6-bit grupo 32, affine 8-bit grupo 64 y 128, BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, al que se anaden tres componentes: una tabla de embeddings n-gram PLE de 20,48B parametros logicos (17,92 GB), un encoder de vision de 0,447B parametros y una cabeza de prediccion multi-token (MTP) de 0,859B parametros. La MTP permite decodificacion especulativa, es decir, proponer varios tokens por paso y verificarlos, lo que incrementa el throughput en inferencia. El checkpoint es una cuantizacion, no un reentrenamiento: no se han publicado detalles sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

La cuantizacion oQ6e se realizo con oMLX v0.8.5 mediante cuantizacion por streaming con `preserve_mtp=True`. El proceso mide la sensibilidad de cada capa sobre los pesos BF16 originales y asigna bits por grupo; despues cuantiza con una importance matrix (1024 muestras x 512 tokens, `oqe_code_multilingual`) aplicando busqueda de clipping ponderada y refit por minimos cuadrados ponderados (LSQ). La tabla n-gram se cuantiza bajo su propia politica de offload, con un minimo de 4 bits y fuera del presupuesto de bits residente. El resultado es un bpw efectivo de 6,665 para el backbone de lenguaje y 6,859 para el checkpoint completo. Los tensores no cuantizados, escalas y sesgos se almacenan en BF16.

## Capacidades

- Generacion de texto y razonamiento sobre el backbone MoE de 35B/3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision preservado.
- Decodificacion especulativa mediante la cabeza MTP, que acelera la generacion.
- Contexto extendido mediante la tabla de embeddings n-gram PLE, con opcion de offload a SSD.
- Modelo "uncensored" / "abliterated": el autor declara que se ha eliminado el alineamiento de rechazo del modelo original.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir imagenes y texto y responder en local sobre Apple Silicon, sin enviar datos a la nube, gracias al encoder de vision y a los pesos MLX.
- Generacion de texto creativo sin filtros: el caracter uncensored/abliterated lo hace adecuado para escritura de ficcion, guiones o contenido que los modelos alineados rechazan, siempre que el usuario asuma la responsabilidad legal y etica.
- Procesamiento de documentos largos: la tabla n-gram PLE y el contexto extendido permiten trabajar con documentos extensos, y el offload a SSD reduce la presion de memoria en equipos con RAM limitada.
- Investigacion sobre cuantizacion: sirve como referencia practica de la tecnica oQ6e y del impacto de la precision mixta guiada por imatrix en un MoE multimodal.
- Prototipado de pipelines image-text-to-text: util para experimentar con descripcion de imagenes, VQA o extraccion de informacion de capturas y diagramas en un entorno MLX.
- Evaluacion de decodificacion especulativa: la cabeza MTP preservada permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en hardware Apple.
- Despliegue de agentes locales con contexto largo: si se confirma el soporte de tool calling, el modelo podria orquestar tareas multi-paso en local; este extremo no esta verificado en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 48,72 GB (45,37 GiB) con la tabla n-gram residente en memoria; 30,80 GB (28,68 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de runtime se suman a estas cifras.
- Hardware objetivo: Apple Silicon con MLX. Para la configuracion residente se necesita un Mac con al menos 64 GB de memoria unificada; para el modo con offload, un equipo con 32-36 GB podria ser suficiente, aunque no se especifica oficialmente.
- GPU NVIDIA (A100, H100, RTX 4090): no aplicable directamente, ya que el formato es MLX y no GGUF ni safetensors estandar de PyTorch.
- Cabe en GPU de consumo: no en el sentido habitual; esta pensado para memoria unificada de Apple Silicon, no para VRAM dedicada.
- Opciones de despliegue: oMLX (con ajuste `qwen4_ple_ssd_offload` para el offload de la tabla n-gram) y el stack MLX. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP deberia mejorar el throughput frente a decodificacion autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ6e-MTP | 35B totales / 3B activos (56,8B logicos con n-gram) | no disponible | Apache 2.0 | MLX safetensors oQ6e | Cuantizacion MLX con vision y MTP preservados |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Apache 2.0 (segun upstream) | safetensors BF16 | Modelo base sin cuantizar, mismo caracter uncensored |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original alineado, sin modificaciones uncensored |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored/abliterated: se ha eliminado el alineamiento de rechazo, por lo que puede generar contenido ofensivo, ilegal o danino. Requiere supervision humana y filtros externos en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una cuantizacion de 6 bits, puede degradarse ligeramente respecto al BF16 original.
- Requiere `trust_remote_code=True`: el tokenizador y el procesador de chat ejecutan codigo Python incluido en el repositorio (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`), lo que implica un riesgo de seguridad si no se audita.
- Exclusivo de MLX: no es portable a ecosistemas CUDA sin reconversion; el despliegue en servidores NVIDIA no es directo.
- Consumo de memoria elevado: 45,37 GiB residentes, con KV cache adicional; en Macs de 32 GB solo es viable con offload a SSD, lo que introduce latencia.
- Idiomas soportados y contexto maximo no documentados: no se puede garantizar el comportamiento en lenguas distintas del ingles o chino sin evaluacion previa.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin alineamiento recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni evidencia de calidad mas alla de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ6e-MTP
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
