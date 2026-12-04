# miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Q8-GGUF es una cuantización GGUF de tipo "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B, publicado por el usuario miaomiao1233. El modelo base lo desarrolla el equipo Qwen de Alibaba, y esta variante aplica una edición ortogonal rank-2 sobre los pesos del modelo oficial para eliminar la direccion de rechazo, manteniendo el resto de la arquitectura intacta. Se distribuye en formato GGUF Q8_0 para su uso con llama.cpp.

La relevancia de esta ficha es doble. Por un lado, documenta una practica creciente en la comunidad open source: la modificacion binaria in-place de pesos cuantizados para alterar el comportamiento de alineacion sin reentrenar. Por otro, ilustra las capacidades del modelo base Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) multimodal con vision, modo de razonamiento configurable y decodificacion especulativa mediante cabezas MTP.

El repositorio ocupa 63,6 GB e incluye el modelo principal Q8_0, el codificador visual en BF16, dos cabezas MTP (Q8_0 y Q4_K_M) y el fichero de la base de rechazo utilizada para la edicion. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con cabezas MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (~55,5B) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 262.144 tokens (256K) con KV en f16; 98.304 tokens (96K) con KV q8_0 en GPU de 40 GB |
| Tipos de cuantizacion | Q8_0 (modelo principal); BF16 (codificador visual); Q8_0 y Q4_K_M (cabezas MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (modelo base original) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 55,5B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Incorpora un codificador visual (mmproj en BF16) que habilita la entrada de imagenes, una tabla de embeddings por capa de tipo n-gram de 20,5B de parametros (`per_layer_token_embd`) y cabezas MTP (multi-token prediction) que permiten decodificacion especulativa. Tambien soporta un modo de razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`).

Esta variante concreta no reentrena el modelo. Aplica una edicion binaria in-place sobre 78 tensores Q8_0 que escriben en la residual, en las capas 8 a 33 (`ssm_out`, `attn_output`, `ffn_down_shexp`, `ffn_down_exps`, 7,15 GiB en total). Cada tensor se desquantiza a FP32, se edita con la formula `W' = W - 1.5 * B (B^T W)` usando una base ortogonal rank-2 dual (modo thinking y no-thinking) y se requantiza a Q8_0. Los 804 tensores restantes de los 882 totales quedan byte a byte identicos, incluidos los enrutadores MoE, el codificador visual, las cabezas MTP y las capas 0-7 y 34-39. La divergencia KL medida frente al BF16 original es de 0,0359.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (niveles `off`, `low`, `high`, `xhigh`).
- Comprension de imagenes mediante el codificador visual BF16 (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidad heredada del modelo base; sin datos de benchmark publicados en esta ficha).
- Soporte de tool calling y function calling a traves de plantilla Jinja (`--jinja`).
- Razonamiento multi-paso y uso como agente, con formato de razonamiento estilo deepseek.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante cabezas MTP (hasta 3 tokens de borrador por paso).
- Comportamiento sin rechazo (abliterated) en los modos thinking y no-thinking.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como responde el modelo base cuando se elimina la direccion de rechazo, comparando con la version oficial en las mismas prompts. Util para equipos de red teaming que necesitan un modelo que no se niegue a generar contenido para analisis de riesgos.
- Despliegue local en estaciones de trabajo con GPU de 40-96 GB: el formato GGUF Q8_0 con llama.cpp permite servir el modelo con contexto de 96K o 256K segun la VRAM, sin necesidad de infraestructura en la nube.
- Procesamiento de documentos con imagenes: el codificador visual BF16 permite extraer informacion de capturas, diagramas o formularios en pipelines de digitalizacion, combinando entrada de imagen y texto en una sola llamada.
- Generacion de codigo en produccion: el soporte de tool calling y la plantilla Jinja permiten integrarlo en pipelines de CI/CD o asistentes de IDE, con decodificacion especulativa MTP para reducir latencia.
- Agentes autonomos multi-paso: el modo de razonamiento con esfuerzo configurable y la ventana de contexto larga (hasta 256K) permiten mantener historiales de conversacion extensos y cadenas de herramientas sin truncar.
- Atencion al cliente automatizada: la ventana de 96K-256K y el soporte multi-turno permiten gestionar conversaciones largas con contexto de historial, aunque el caracter "uncensored" desaconseja su uso directo en produccion orientada al publico sin capas adicionales de moderacion.
- Analisis de imagenes medicas o tecnicas en entornos controlados: el modelo puede describir y clasificar contenido visual, siempre que el caso de uso no requiera garantias regulatorias que este modelo no ofrece.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva proporcionada es la divergencia KL frente al modelo BF16 original (0,0359) y el ratio medio del componente de rechazo tras la edicion (0,4993 frente al objetivo 0,5000).

## Requisitos de hardware

- VRAM para el modelo principal Q8_0: 55,32 GiB solo para los pesos. El codificador visual anade 0,84 GiB y la cabeza MTP entre 1,20 y 1,88 GiB.
- GPU de 96 GB (por ejemplo, RTX PRO 6000 Blackwell): configuracion completa con KV en f16, contexto de 256K y MTP Q8_0.
- GPU de 40 GB (por ejemplo, A100-40GB): todas las capas MoE en GPU, contexto de 96K con KV q8_0, tabla `per_layer_token_embd` en CPU (`-ot per_layer_token_embd=CPU`) y MTP Q4_K_M.
- No cabe en GPU de consumo de 24 GB (RTX 4090) en Q8_0; seria necesario recurrir a cuantizaciones menores no incluidas en este repositorio.
- Despliegue mediante llama.cpp mainline (`llama-server`). No se documentan opciones para vLLM, TGI u Ollama en esta ficha.
- Throughput y latencia: no disponibles. La decodificacion especulativa MTP con hasta 3 tokens de borrador esta pensada para reducir la latencia en generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Q8-GGUF (esta ficha) | 55,5B totales / ~3B activos | 256K (f16 KV) | Si | Apache 2.0 | GGUF Q8_0 |
| Qwen/Qwen4-35B-A3B (oficial) | 55,5B totales / ~3B activos | 256K | Si | Apache 2.0 | safetensors / GGUF |
| ggml-org/Qwen4-35B-A3B-GGUF (oficial) | 55,5B totales / ~3B activos | 256K | Si | Apache 2.0 | GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 55,5B totales / ~3B activos | no disponible | Si | Apache 2.0 | safetensors |

La diferencia principal frente a las versiones oficiales es la eliminacion del rechazo mediante edicion de pesos, con una divergencia KL de 0,0359 respecto al BF16. Frente a la version safetensors de OpenUncensored, esta variante ofrece el modelo ya cuantizado en GGUF y lista para llama.cpp, a cambio de una posible perdida adicional por la requantizacion Q8_0 de los tensores editados.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los mecanismos de rechazo. Esto puede producir respuestas a solicitudes que el modelo original rechazaria, con implicaciones legales y eticas segun la jurisdiccion y el uso.
- La edicion in-place sobre pesos Q8_0 introduce una divergencia respecto al BF16 original (KL 0,0359) que puede degradar ligeramente la calidad en tareas sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de esta variante.
- Idiomas soportados no documentados en la informacion disponible; no se puede garantizar el rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad de moderar las salidas en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria de la calidad de la edicion.
- La configuracion de 256K de contexto requiere GPU de 96 GB; en 40 GB el contexto se reduce a 96K y parte de los embeddings se descargan a CPU, lo que afecta al rendimiento.
- No se documentan resultados de benchmarks que permitan comparar la calidad de esta variante con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/miaomiao1233/Qwen4-35B-A3B-Uncensored-Q8-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Base de rechazo utilizada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
