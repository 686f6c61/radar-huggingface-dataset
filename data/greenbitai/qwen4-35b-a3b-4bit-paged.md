# GreenBitAI/Qwen4-35B-A3B-4bit-paged

## Resumen

Qwen4-35B-A3B-4bit-paged es una cuantizacion empaquetada del modelo Qwen4-35B-A3B de Alibaba Qwen, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, ventana de contexto de 1 millon de tokens y capacidad multimodal de entrada imagen-texto. La publica GreenBitAI, un proyecto independiente centrado en compresion de pesos y ejecucion eficiente en hardware de consumo, no el autor del modelo original.

El paquete resuelve un problema concreto: hacer viable un MoE de 35B en maquinas con memoria limitada, mediante paginacion de expertos desde disco. Los expertos enrutados se guardan en 4 bits (grupo de 64) y se cargan bajo demanda, mientras el tronco (atencion, atencion lineal, expertos compartidos, embeddings, hyper-connections, indexer) se mantiene en 8 bits por ser el mas sensible a la cuantizacion. El total ocupa 31,5 GiB frente a los 56,7 GiB de la variante de 8 bits.

La relevancia actual es doble: demuestra que un MoE de 35B con contexto de 1M puede correr en un Mac de 16 GB (en unos 10 GiB de memoria) o entero en un DGX Spark de 128 GB, y lo hace con un runtime propio, `gbx_lm`, un binario firmado sin dependencias de Python. Incluye ademas vision tower, soporte de video, cabecera draft para decodificacion especulativa y modo de razonamiento opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida, hyper-connections e indexer; vision tower multimodal |
| Parametros totales | 3.271.923.603 (pesos en safetensors); 35B nominales segun el modelo base |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Expertos enrutados 4 bits (grupo 64); tronco 8 bits; cabecera de salida 4 bits; vision tower BF16; tabla n-gram 4 bits; cabecera draft 4 bits; cache de sesion 4 bits (indexer 8 bits a partir de 128k tokens) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tronco), `experts.bin` (expertos), `ple-q4.rows` (tabla n-gram), `mtp/` (cabecera draft); contenedor propio de `gbx_lm`, no compatible con mlx-lm |
| Tamano del repo | 33,8 GB (31,5 GiB efectivos) |
| Libreria de ejecucion | gbx-lm v0.8.9 o superior |
| Plataformas | macOS 15+ en Apple Silicon (arm64); Linux arm64 en NVIDIA DGX Spark (GB10), glibc 2.39+ |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que combina atencion clasica con atencion lineal, hyper-connections e indexer, ademas de un vision tower para entrada imagen-texto. GreenBitAI no reentrena el modelo: redistribuye una cuantizacion del checkpoint original de Qwen con una politica de precision diferenciada por modulo. Los expertos enrutados van a 4 bits con grupo de 64; el tronco se mantiene a 8 bits porque, segun mediciones del propio autor sobre la misma arquitectura, las proyecciones de hyper-connections a 4 bits son la principal fuente de perdida de calidad; la cabecera de salida y la tabla n-gram no pierden nada medible a 4 bits.

La innovacion tecnica principal es la paginacion de expertos: el runtime llena la memoria disponible y lee del disco el resto de expertos y filas n-gram a medida que los tokens los necesitan. La cantidad retenida en memoria se decide al cargar el modelo segun la RAM del equipo, sin configuracion manual. Se incluye una cabecera draft (MTP) de 0,45 GiB para decodificacion especulativa y una tabla n-gram de 10,73 GiB. El autor reporta que, alimentado con 128 tokens tras 4.000 y 32.000 tokens de codigo fuente, las predicciones del siguiente token quedan a 0,03 y 0,08 de divergencia KL respecto a la build de 8 bits. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (desactivado por defecto; se activa por peticion).
- Procesamiento de imagenes como partes `image_url` de la API OpenAI, tanto por URL http(s) como por data URL base64.
- Procesamiento de video mediante partes `video_url` (estilo vLLM) o la parte `video` nativa de Qwen, con muestreo a 2 fotogramas por segundo y un maximo de 32 fotogramas; GIF, WebP y APNG se leen directamente, y mp4 requiere `ffmpeg` instalado.
- Contexto largo de hasta 1 millon de tokens, con cache de sesion a 4 bits (unos 8 GiB para una conversacion de 1M de tokens, mas 1,5 GiB de cache de la cabecera draft).
- Servidor compatible con la API de OpenAI en el puerto 11688 por defecto, con endpoint `/v1/chat/completions`.
- Ejecucion en modo CLI mediante `gbx_lm generate`, con soporte de `--images` y `--prompt`.
- Decodificacion especulativa mediante cabecera draft incluida.
- Paginacion de expertos configurable: `GBX_PAGING=off` fuerza mantener los expertos en memoria.

## Casos de uso

- Asistencia sobre repositorios completos: con 1M de tokens de contexto se puede cargar un arbol de codigo extenso y hacer preguntas transversales sobre el, manteniendo la conversacion en unos 8 GiB de cache.
- Analisis de documentos largos con imagenes: informes con graficos, capturas o diagramas se envian como partes `image_url` junto al texto, aprovechando el vision tower en BF16.
- Revision de video tecnico: clips de hasta 32 fotogramas muestreados a 2 fps para inspeccionar grabaciones de pantalla, demos de producto o material de vigilancia, con `ffmpeg` instalado en el host.
- Prototipado local en Mac: desarrolladores con un Mac de 16 GB pueden levantar un endpoint compatible con OpenAI en unos 10 GiB de memoria y conectar sus herramientas existentes sin cambiar el codigo cliente.
- Despliegue en DGX Spark: con 128 GB el modelo se mantiene entero en memoria, lo que permite servir peticiones concurrentes con el modelo completo residente y sin latencia de paginacion.
- Agentes con razonamiento multi-paso: el modo de pensamiento activable por peticion permite separar consultas rapidas (sin thinking) de tareas que requieren cadena de razonamiento, ajustando coste y latencia.
- Generacion asistida por n-gram: la tabla n-gram de 10,73 GiB acelera la decodificacion en dominios con alta repetitividad, como generacion de codigo boilerplate o plantillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta divergencia KL respecto a la build de 8 bits: 0,03 tras 4.000 tokens de contexto y 0,08 tras 32.000 tokens, con 128 tokens de entrada en ambos casos.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa 31,5 GiB; en un Mac de 16 GB corre en unos 10 GiB gracias a la paginacion; en un DGX Spark de 128 GB se mantiene entero en memoria.
- Mac: macOS 15.0 o superior, chip Apple Silicon arm64 (no hay build para Intel), 16 GB de memoria como minimo. El binario esta firmado con Developer ID y notarizado.
- Linux: exclusivamente NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13. No se requiere toolkit de CUDA.
- GPU de consumo: no hay soporte documentado para RTX 4090, A100 ni H100; el runtime solo cubre Apple Silicon y DGX Spark.
- Opciones de despliegue: `gbx_lm` (binario unico, sin `pip install`), que sirve una API compatible con OpenAI en el puerto 11688. No es compatible con vLLM, llama.cpp, Ollama ni TGI, y los contenedores no son un formato que lea `mlx-lm`.
- Almacenamiento: los pesos se descargan en el primer uso a `~/.libra/cache/models`; se puede redirigir con `HF_HOME` y autenticar con `HF_TOKEN`.
- Latencia y throughput: no disponible. El autor indica que donde modelo y tabla n-gram caben en memoria se ejecuta a plena velocidad, y que en Macs pequenos se pagina; no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-paged (esta ficha) | 35B totales / 3B activos | 1M | 4 bits expertos, 8 bits tronco | Apache 2.0 | gbx_lm en Apple Silicon y DGX Spark |
| Qwen4-35B-A3B-8bit-paged (GreenBitAI) | 35B totales / 3B activos | 1M | 8 bits | Apache 2.0 | gbx_lm en Apple Silicon y DGX Spark; 56,7 GiB |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 1M | BF16 original | Apache 2.0 | Ecosistema Qwen estandar |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un formato estandar: requiere el binario `gbx_lm` y no funciona con mlx-lm, vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en infraestructura existente.
- Soporte de plataformas muy restringido: solo Apple Silicon con macOS 15+ y DGX Spark con Linux arm64. No hay build para Intel, ni para GPUs NVIDIA de consumo o de centro de datos convencionales.
- La paginacion de expertos desde disco introduce latencia dependiente del almacenamiento; el rendimiento en Macs con poca memoria no se cuantifica en la documentacion.
- La cuantizacion a 4 bits de los expertos y de la tabla n-gram implica una divergencia respecto a la build de 8 bits (KL de 0,03 a 4.000 tokens y 0,08 a 32.000); no se documenta el impacto en tareas de razonamiento o codigo mas alla de esas mediciones.
- El acceso a video local y a dominios web esta desactivado por defecto y requiere variables de entorno (`GBX_ALLOWED_LOCAL_MEDIA_PATH`, `GBX_ALLOWED_MEDIA_DOMAINS`); mp4 necesita `ffmpeg` instalado aparte.
- El modo de pensamiento esta desactivado por defecto, lo que puede degradar el rendimiento en tareas de razonamiento si el cliente no lo solicita explicitamente.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base; la model card no los documenta.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen y conviene verificar las condiciones del checkpoint original.
- El numero de descargas (198) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad; conviene evaluar la calidad en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 8 bits del mismo autor: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Releases del runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
