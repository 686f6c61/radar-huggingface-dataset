# deorbit/Qwen4-35B-A3B-FP8-FLARE-GB10-C32

## Resumen
Qwen4-35B-A3B-FP8-FLARE-GB10-C32 es un paquete de despliegue experimental publicado por el usuario deorbit en Hugging Face, no un modelo entrenado desde cero. Empaqueta el checkpoint Qwen/Qwen4-35B-A3B-FP8 (un modelo multimodal image-text-to-text de la familia Qwen4, con arquitectura MoE de 35 000 millones de parametros totales y 3 000 millones activos, según su denominacion A3B) en formato FP8 y lo prepara para servirse con el motor Hyperflare ("flare") sobre una unica estacion NVIDIA DGX Spark con GPU GB10 y 128 GB de memoria unificada.

El paquete incluye los pesos completos sin recuantizar (expertos enrutados en E4M3 con escalas por bloque en FP32, tabla de embeddings n-gram en E4M3), el codificador de vision y la capa MTP (multi-token prediction) usada para decodificacion especulativa, ademas de kernels compilados, grafos CUDA y estado inicial para el despliegue gb10-tp1 (tensor parallel 1). Ocupa 60,5 GB en disco y esta configurado para 32 ranuras de peticiones concurrentes con una ventana de contexto declarada de 1 048 576 tokens.

Su relevancia es acotada pero informativa: demuestra como llevar un modelo MoE multimodal de ~35B en FP8 a hardware de escritorio de gama alta (DGX Spark) con decodificacion especulativa, aunque el propio autor advierte que el paquete es experimental, no validado y que ha fallado una de sus propias comprobaciones funcionales. No es una release oficial de Qwen, NVIDIA ni Hyperflare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con capa MTP para decodificacion especulativa; pesos base en FP8 (E4M3) |
| Parametros totales | 35 000 millones (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3 000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | 1 048 576 tokens configurados (nunca ejercitados según el autor) |
| Tipos de cuantizacion | FP8 E4M3 en expertos enrutados y tabla de embeddings n-gram; escalas por bloque en FP32; cache KV en FP8 E4M3 con escala 1.0; no se recuantizo ningun peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un `model.safetensors` raiz, 41 ficheros en `weights/`, 4 en `deployments/gb10-tp1/rank-0/`); empaquetado propietario del motor flare |
| Hardware objetivo | 1 x NVIDIA DGX Spark (GB10, 128 GB), tensor parallel 1 |
| Ranuras de concurrencia | 32 (`--max-concurrency 32`) |
| Tamano en disco | 60 505 819 427 bytes (46 ficheros) |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (commit 4d35041fcd017a5608bd83bb65388757919d029c) |
| Firma | Clave de desarrollo personal, namespace `local-development`; SHA-256 `a71739dfd9952f73ca4b923fe2b0232ac2fd801a669486416b6834cd69321c7e` |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer MoE multimodal de Qwen con 35 000 millones de parametros totales y 3 000 millones activos por token, que procesa texto e imagen (pipeline `image-text-to-text`). Incluye un codificador de vision y una capa MTP (multi-token prediction) que actua como cabecera de borrador para decodificacion especulativa. El paquete conserva todos los parametros del checkpoint original, incluida esa capa, sin recuantizacion: los expertos enrutados mantienen los valores E4M3 publicados con escalas por bloque en FP32, y la tabla de embeddings n-gram conserva sus valores E4M3.

El autor no aporta detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, ya que no entreno el modelo. La innovacion tecnica del paquete es el pipeline de exportacion: motores parcheados (hyperflare-recipes en `0708b36c...`, FlashInfer en `5a8ceed8...` y el motor flare en `c513e46a...`, con cambios locales para expertos enrutados FP8, tabla de embeddings FP8 residente, geometria Qwen4 en kernels existentes y correccion de filas con padding en un paso scatter compartido), CUDA 13.0, configuracion `--max-concurrency 32 --prefill-chunk-size 256 --autotune-effort off` y valores por defecto de MTP (5 tokens de borrador, 128 filas especulativas). El codigo parcheado no esta publicado.

## Capacidades
- Generacion de texto y razonamiento: las comprobaciones del autor incluyen una peticion de razonamiento y aritmetica basica, ambas superadas.
- Procesamiento de imagenes: verificadas dos imagenes sinteticas (roja y azul) en el pipeline image-text-to-text.
- Tool calling / function calling: una llamada a herramienta y una continuacion tras resultado de herramienta pasan las comprobaciones funcionales.
- Salida estructurada: la comprobacion de JSON pasa.
- Manejo de Unicode y texto multilingue a nivel de codificacion: la comprobacion de Unicode pasa; los idiomas soportados no estan documentados.
- Recuperacion (retrieval): dos comprobaciones de recuperacion superadas.
- Decodificacion especulativa mediante capa MTP (5 tokens de borrador).
- Concurrencia de hasta 32 peticiones simultaneas con cache KV compartida de 4 108 288 posiciones de token.

## Casos de uso
- Servicio multimodal en una unica DGX Spark: el paquete esta dimensionado para caber en los 128 GB de memoria unificada del dispositivo (116 GiB en uso con el servidor cargado y 8 GiB de reserva), lo que permite desplegar un MoE de 35B con vision en una estacion de sobremesa sin cluster.
- Prototipado de agentes con tool calling: las comprobaciones de llamada a herramienta y continuacion tras resultado pasan, por lo que sirve para validar flujos de agente de un solo paso sobre hardware local antes de migrar a infraestructura validada.
- Extraccion de informacion de documentos con imagen: al ser image-text-to-text, puede procesar capturas, formularios escaneados o diagramas y devolver JSON estructurado (comprobacion JSON superada), adecuado para pipelines internos de digitalizacion.
- Evaluacion de decodificacion especulativa: con la capa MTP activa (5 tokens de borrador, 128 filas), es un banco de pruebas para medir el efecto de la especulacion en latencia sobre GB10, aunque las cifras publicadas son diagnosticos cortos.
- Pruebas de concurrencia y capacidad: con 32 ranuras y 4,1 millones de posiciones KV, permite estudiar el comportamiento bajo carga de un servidor local; los resultados de marcadores (31/32 a 32 clientes) documentan fallos intermitentes que conviene reproducir.
- Laboratorio de cuantizacion FP8: al conservar los pesos E4M3 originales y usar cache KV en FP8, sirve para estudiar el impacto de la cache KV de baja precision en la calidad de salida, un efecto que el autor declara no medido.
- Desarrollo offline en entornos aislados: el servidor arranca con `--offline` en unos 26 segundos desde disco local, util para escenarios sin conectividad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo aporta diagnosticos cortos de throughput con peticiones de conteo de 128 tokens, sampling no-thinking (temperatura 0.7, top-p 0.8, penalizacion de presencia 1.5, semilla 23), que incluyen tiempo de peticion y prefill, no tasa de decodificacion sostenida:

| Clientes simultaneos | Tokens/s de salida (todos los clientes) | Marcadores correctos |
|---|---:|---|
| 1 | 50 | 1/1 |
| 4 | 136 | 4/4 |
| 8 | 226 | 8/8 |
| 16 | 328 | 16/16 |
| 32 | 469 | 31/32 |

Estas cifras corresponden solo a la primera sesion. En sesiones posteriores los marcadores fallaron mas: 13/16 y 15/16 a 16 clientes, 7/8 a 8 clientes, y 3 marcadores erroneos mas una respuesta truncada a ocho tokens en una repeticion a 32 clientes. El autor advierte que estas cifras no son resultados de rendimiento cualificados.

## Requisitos de hardware
- VRAM/memoria: una DGX Spark con 128 GB de memoria unificada; con el servidor cargado y 8 GiB de reserva de host se ocupaban unos 116 GiB. El servidor reporta 56,3 GiB de pesos, 60,01 GiB de almacenamiento de runtime cargado, 47,95 GiB de cache y 4 108 288 posiciones KV compartidas.
- GPU recomendadas: exclusivamente NVIDIA DGX Spark (GB10) con tensor parallel 1; no se ha probado en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el formato del paquete y el motor flare; el autor no documenta alternativas.
- Disco: 60,5 GB para el paquete; conviene liberar la cache de ficheros antes de arrancar (el autor no confirma si es imprescindible).
- Despliegue: motor flare con una build capaz de cargar el paquete; el autor solo lo ejecuto en su propia build de contenedor no publicada y no ha probado si una build publica lo carga. Comando: `flare run PACKAGE/model.safetensors --offline --memory-limit=-8G --kv-cache-limit concurrency --max-concurrency 32 --host 127.0.0.1 --port PORT`.
- Latencia y throughput: arranque en unos 26 segundos desde disco local; throughput agregado de 50 a 469 tokens/s segun concurrencia (ver tabla), con la salvedad de que son diagnosticos cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deorbit/Qwen4-35B-A3B-FP8-FLARE-GB10-C32 | 35B totales / 3B activos | 1 048 576 configurados, no ejercitados | Paquete flare (safetensors + kernels) | Apache 2.0 | Hugging Face, 0 descargas, experimental |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / 3B activos | no disponible en la informacion | safetensors FP8 | Apache 2.0 | Hugging Face, checkpoint de referencia |
| Checkpoint BF16 de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible en la informacion | safetensors BF16 | Apache 2.0 | Referencia de calidad citada por el autor, sin comparacion medida |

No se dispone de datos de rendimiento comparables entre estas variantes; el autor declara no haber establecido la paridad numerica con la implementacion oficial ni la calidad frente al checkpoint BF16.

## Limitaciones y advertencias
- Paquete experimental y no validado: ha fallado una de las comprobaciones del propio autor (marcadores por ranura) y no ha sido revisado ni respaldado por Qwen, NVIDIA ni Hyperflare.
- Fallo de marcadores: con 32 clientes, 31 de 32 respuestas correctas en la primera sesion, pero 3 marcadores erroneos y una respuesta truncada a ocho tokens en una repeticion; a 16 clientes, 13/16 y 15/16 en sesiones posteriores. La causa no esta establecida: la variacion de sampling (temperatura 0.7 con penalizacion de presencia) explica parte, pero no se ha descartado un defecto numerico o de estado bajo carga. No se han hecho pruebas con decodificacion greedy.
- Las comprobaciones de marcador solo verifican el prefijo de la respuesta; algunas respuestas que pasaron contaban mal (por ejemplo, repitiendo `SLOT01 SLOT02 SLOT03` en lugar de numeros), por lo que los recuentos de exito sobrestiman la correccion.
- No establecido: paridad numerica con la implementacion oficial en todo el modelo, calidad frente al checkpoint BF16, carga sostenida y funcionamiento en contextos largos. El limite de 1 048 576 tokens esta configurado pero nunca se ejercito.
- Dependencia de una build de flare no publicada: no se ha probado si una build publica carga el paquete, lo que bloquea la reproducibilidad.
- Memoria: ocupa unos 116 GiB de los 128 GB de la Spark, dejando poco margen para otros procesos; conviene liberar la cache de ficheros antes de arrancar.
- Cache KV en FP8 (E4M3, escala 1.0): el efecto sobre la calidad de salida no se ha medido.
- Firma con clave de desarrollo personal (namespace `local-development`), no con clave de publicador; requiere la entrada de confianza correspondiente.
- Idiomas soportados no documentados; sesgos conocidos no disponibles en la informacion.
- Licencia Apache 2.0 permite uso comercial del paquete, pero el estado experimental y los fallos documentados desaconsejan produccion sin validacion propia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces
- Repositorio del paquete: https://huggingface.co/deorbit/Qwen4-35B-A3B-FP8-FLARE-GB10-C32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Perfil de firma publica: `development-publisher.json` en la rama `gb10` del repositorio
- Otros enlaces (papers, blogs, repos de Hyperflare, FlashInfer o NVIDIA DGX Spark): no disponibles en la informacion proporcionada
