# GreenBitAI/Qwen4-35B-A3B-4bit-paged

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) desarrollado por Qwen que combina 35.000 millones de parametros totales con 3.000 millones activos por token y una ventana de contexto de 1 millon de tokens. GreenBitAI publica aqui una version cuantizada a 4 bits con paginacion de expertos (expert paging), disenada para ejecutarse en Apple Silicon y en NVIDIA DGX Spark mediante `gbx_lm`, un binario firmado que no requiere instalacion de Python.

La compilacion ocupa 31,5 GiB en total: el tronco (atencion, atencion lineal, expertos compartidos, embeddings, hiperconexiones, indexador y torre de vision) se mantiene a 8 bits, los expertos enrutados y la tabla de n-gramas a 4 bits, y la cabeza de borrador (draft head) a 4 bits. La paginacion permite que el modelo funcione en Macs de 16 GB leyendo expertos y filas de n-gramas desde disco cuando no caben en memoria.

Es relevante porque demuestra unMoE de 35B con contexto de 1M ejecutandose en hardware de consumo y en un equipo de escritorio para IA, con soporte de imagen, video y decodificacion especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion lineal, hiperconexiones e indexador; torre de vision |
| Parametros totales | 35B (recuento no verificado, segun el autor) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4 bits (expertos, tabla de n-gramas, cabeza de salida, draft head); 8 bits (tronco); BF16 (torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + contenedores propios de gbx_lm (`experts.bin`, `ple-q4.rows`, `mtp/`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token. La build cuantizada conserva el tronco a 8 bits (incluyendo proyecciones de hiperconexion, expertos compartidos, embeddings, indexador y torre de vision) porque, segun mediciones del autor sobre la misma arquitectura, las proyecciones de hiperconexion a 4 bits son la principal fuente de perdida de calidad. Los expertos enrutados se cuantizan a 4 bits con grupo 64 y se paginan desde disco; la cabeza de salida y la tabla de n-gramas (`ple-q4.rows`, 10,73 GiB) tambien van a 4 bits sin perdida medible. La torre de vision se mantiene en BF16 tal como se publico.

La cuantizacion se valido por divergencia KL: alimentado con 128 tokens tras 4.000 y 32.000 tokens de codigo fuente, las predicciones de siguiente token quedan a 0,03 y 0,08 de KL respecto a la build de 8 bits (56,7 GiB). El modelo incorpora una cabeza de borrador (draft head, `mtp/`) para decodificacion especulativa, con su propia cache de unos 1,5 GiB. La cache de sesion se mantiene a 4 bits y, desde gbx-lm v0.8.10, el indexador pasa a 8 bits mas alla de 128k tokens; una conversacion de 1M tokens consume unos 8 GiB adicionales. No se dispone de datos sobre el corpus de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas (heredadas del modelo base Qwen4-35B-A3B).
- Comprension de imagen: entrada multimodal via `image_url` en base64 o flag `--images` en CLI.
- Comprension de video: partes `video_url` o `video` (URL, o lista de fotogramas con `fps`); GIF, WebP y APNG directos, mp4 mediante `ffmpeg`.
- Ventana de contexto de 1M de tokens, con cache de sesion a 4 bits y indexador a 8 bits por encima de 128k.
- Decodificacion especulativa mediante cabeza de borrador (`mtp/`) propia.
- Servidor con API compatible con OpenAI en el puerto 11688.
- Paginacion de expertos y de filas de n-gramas desde disco para entornos con memoria limitada.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac con 16 GB: el modelo corre en unos 10 GiB paginando expertos y n-gramas desde disco, lo que permite un asistente conversacional privado sin conexion ni GPU dedicada.
- Analisis de documentos extensos: la ventana de 1M tokens permite cargar libros completos, expedientes o bases de codigo enteras y hacer preguntas sobre ellos en una sola conversacion.
- Revision de codigo en repositorios grandes: con 1M de contexto y una divergencia KL de 0,08 frente a 8 bits tras 32k tokens de codigo, es adecuado para tareas de analisis sobre ficheros extensos sin trocear.
- Descripcion y analisis de imagenes: la torre de vision en BF16 permite tareas de captioning, OCR o inspeccion visual via API compatible con OpenAI o CLI.
- Procesado de video corto: soporte nativo de `video_url` y listas de fotogramas con `fps` para resumir o anotar clips.
- Despliegue en DGX Spark (128 GB): al caber el modelo completo en memoria, elimina la paginacion y ofrece velocidad plena con API OpenAI-compatible para multiples clientes en red local.
- Prototipado de agentes con razonamiento de multiples pasos: la ventana de 1M y la decodificacion especulativa permiten trazas largas sin perder contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo del autor es la divergencia KL frente a la build de 8 bits: 0,03 tras 4.000 tokens de codigo y 0,08 tras 32.000 tokens.

## Requisitos de hardware

- Tamanos de la build: 31,5 GiB totales (expertos 16,88 GiB, tronco 3,41 GiB, tabla n-gramas 10,73 GiB, draft head 0,45 GiB). La build de 8 bits alternativa ocupa 56,7 GiB.
- Apple Silicon: macOS 15.0 o superior, arm64, minimo 16 GB de RAM (con poco mas en ejecucion); con 16 GB el modelo corre en unos 10 GiB paginando expertos y n-gramas. No hay build para Intel.
- NVIDIA DGX Spark (GB10, 128 GB): el modelo cabe entero y no se pagina; requiere arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver con soporte CUDA 13.
- Memoria adicional: cache de sesion a 4 bits (unos 8 GiB para 1M tokens) mas unos 1,5 GiB de cache de la cabeza de borrador.
- Opciones de despliegue: `gbx_lm` (binario firmado, sin `pip install`), servidor OpenAI-compatible en el puerto 11688, `GBX_PAGING=off` para forzar expertos en memoria. No es compatible con `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Latencia y throughput: no disponible (la model card remite a "las velocidades de abajo", no incluidas en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Formato | Ejecucion |
|---|---|---|---|---|---|---|---|
| GreenBitAI/Qwen4-35B-A3B-4bit-paged | 35B | 3B | 1M | 4 bits / 8 bits | Apache 2.0 | safetensors + gbx_lm | gbx_lm (Mac 16 GB+, DGX Spark) |
| GreenBitAI/Qwen4-35B-A3B-8bit-paged | 35B | 3B | 1M | 8 bits | Apache 2.0 | safetensors + gbx_lm | gbx_lm (56,7 GiB) |
| Qwen/Qwen4-35B-A3B | 35B | 3B | 1M | BF16 | no disponible | safetensors | no disponible |

Datos de benchmarks comparativos: no disponible.

## Limitaciones y advertencias

- El formato no es compatible con `mlx-lm` ni con el resto del ecosistema habitual; solo funciona con el binario `gbx_lm` (v0.8.9 o superior), lo que limita su integracion en stacks existentes.
- En Linux solo esta soportado NVIDIA DGX Spark (GB10); otras maquinas Linux no funcionan todavia.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir tamanos de pesos o VRAM.
- El tronco a 8 bits y la torre de vision en BF16 elevan el peso total: la build no es un 4-bit puro.
- La paginacion en Mac de 16 GB introduce latencia dependiente de disco; no se han publicado cifras de throughput.
- La divergencia KL de 0,08 tras 32k tokens de codigo implica pequenas perdidas frente a la build de 8 bits.
- Idiomas soportados: no disponible.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El servidor expone la API a toda la red local por defecto (puerto 11688); usar `--host 127.0.0.1` para restringirlo.
- Las URLs locales y remotas de imagen o video estan bloqueadas por defecto; hay que autorizar directorios o dominios explicitamente (`GBX_ALLOWED_LOCAL_MEDIA_PATH`, `GBX_ALLOWED_MEDIA_DOMAINS`).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen debe verificarse si se requiere redistribucion.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 8 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Binario gbx_lm (releases): https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
