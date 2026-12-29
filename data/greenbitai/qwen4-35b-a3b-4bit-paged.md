# GreenBitAI/Qwen4-35B-A3B-4bit-paged

## Resumen

GreenBitAI/Qwen4-35B-A3B-4bit-paged es una cuantizacion de 4 bits con paginacion de expertos del modelo MoE Qwen/Qwen4-35B-A3B de Qwen, con 35.000 millones de parametros totales y 3.000 millones activos, empaquetada especificamente para ejecutarse con `gbx_lm` en Mac con Apple Silicon o en un NVIDIA DGX Spark. El objetivo es hacer viable un MoE de gran tamano y 1M de tokens de contexto en equipos de escritorio con memoria limitada, leyendo expertos y filas de la tabla n-gram desde disco cuando la RAM no alcanza.

La distribucion separa el trunk (atencion, atencion lineal, expertos compartidos, embeddings, hyper-connections, indexador, cabeza de salida y torre de vision) a 8 bits en `safetensors`, mientras que los expertos enrutados, la tabla n-gram y las cabezas de borrador (draft head y DFlash 2) van a 4 bits en contenedores propios. El total del repositorio es de 34,2 GB (31,9 GiB declarados en la model card). Es relevante porque demuestra que un modelo multimodal texto-imagen-video con contexto de un millon de tokens puede correr en un Mac de 16 GB con paginacion selectiva, algo impracticable con pesos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (qwen4_moe) con atencion y atencion lineal, hyper-connections, indexador de contexto |
| Parametros totales | 35B (declarados en el nombre del modelo base) |
| Parametros activos | 3B (declarados en el nombre del modelo base) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | 4 bits (group 64 en expertos; tabla n-gram; cabeza de salida; draft head; DFlash 2); 8 bits en trunk; BF16 en vision tower |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors + contenedores propios de `gbx_lm` (binarios expertos, tabla n-gram, directorios de cabezas de borrador) |
| Libreria | gbx-lm (binario firmado, sin `pip install`) |
| Tamano total | 31,9 GiB declarados / 34,2 GB en repositorio |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: enrutamiento disperso con 35B de parametros totales y 3B activos por token, combinando capas de atencion completa con capas de atencion lineal, un indexador para el manejo del contexto largo, hyper-connections y expertos compartidos. La version cuantizada conserva el trunk a 8 bits porque, segun la model card, las proyecciones hyper-connection a 4 bits son la principal fuente de perdida de calidad en este arquitectura, mientras que la cabeza de salida y la tabla n-gram no muestran perdida medible a 4 bits. La torre de vision se mantiene en BF16 tal como se publico.

La model card reporta una validacion de la cuantizacion midiendo divergencia KL del siguiente token tras 4.000 y 32.000 tokens de codigo fuente: 0,03 y 0,08 respectivamente frente a la version de 8 bits (`Qwen4-35B-A3B-8bit-paged`, 57,0 GiB). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (composicion del dataset, numero de tokens, RLHF/DPO). La cuantizacion incluye dos cabezas de borrador a 4 bits (draft head de Qwen y DFlash 2) y una tabla n-gram que sugiere soporte de decodificacion especulativa o asistida por n-gramas.

## Capacidades

- Generacion de texto con contexto de 1M de tokens.
- Razonamiento y generacion de codigo (modelo base MoE de Qwen de 35B/3B activos).
- Multimodalidad texto-imagen: pipeline `image-text-to-text`, con torre de vision en BF16.
- Soporte de entrada de video: partes `video_url` (estilo vLLM) o parte `video` nativa de Qwen con frames y `fps`.
- Paginacion de expertos y tabla n-gram desde disco para operar con poca RAM (`GBX_PAGING=off` fuerza residencia en memoria).
- Servidor con API compatible con OpenAI en el puerto 11688.
- Caché de conversaciones a 4 bits con `prompt_cache_key` y mensaje de sistema (estilo Codex/Claude Code): ~8 GiB para 1M de tokens, mas ~1,5 GiB de cache del draft head.
- Interfaz de linea de comandos (`gbx_lm generate`) con soporte de `--images`.
- No hay informacion disponible sobre tool calling, function calling o modo de pensamiento explicito en la informacion proporcionada.

## Casos de uso

- Asistente local de programacion en Mac: con 1M de tokens de contexto, el modelo puede indexar repositorios completos y mantener conversaciones largas en el editor o en una CLI de agente, sin salir del equipo del desarrollador.
- Analisis de imagen en local: la torre de vision integrada y el servidor OpenAI-compatible permiten enviar capturas o fotografias como `data:` URL base64 en un flujo de chat local sin depender de servicios externos.
- Procesamiento de video en DGX Spark: los 128 GB de RAM del DGX Spark permiten mantener el modelo completo y recibir frames o URLs de video con `fps` para tareas de descripcion y extraccion de informacion.
- Documentacion tecnica de contexto largo: con la cache de 4 bits (~8 GiB por 1M de tokens), es viable procesar transcripciones o manuales enteros en un solo prompt, algo adecuado porque el diseno MoE de 3B activos_bound el coste por token.
- Prototipos de agentes multi-paso en MacBook Pro de 16 GB: la paginacion de expertos reduce el uso a unos 10 GiB, permitiendo correr agentes de codigo locales con memoria limitada aunque con mayor latencia.
- Investigacion de cuantizacion: el par 4bit-paged / 8bit-paged es util como banco de pruebas para medir el efecto de la profundidad de cuantizacion y la paginacion en redes MoE con KL divergence como metrica.
- Evaluacion de capacidades multimodales en Apple Silicon: dado que `mlx-lm` no lee estos contenedores y `gbx_lm` es el runtime unico, sirve como referencia para medir rendimiento de gbx_lm frente a otras herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta divergencias KL del siguiente token frente a la version de 8 bits (0,03 y 0,08 tras 4.000 y 32.000 tokens de codigo), lo que mide fidelidad de cuantizacion pero no calidad absoluta.

## Requisitos de hardware

- Mac con Apple Silicon (arm64), macOS 15 o superior, minimo 16 GB de RAM; con 16 GB la model card indica que corre en aproximadamente 10 GiB mediante paginacion. No hay build para Intel.
- NVIDIA DGX Spark (GB10) con arm64, glibc 2.39 o superior, driver con soporte CUDA 13; en DGX Spark (128 GB) el modelo se mantiene completo en memoria.
- No se declara soporte para Linux generico con GPU x86 ni para A100, H100 o RTX 4090.
- Tamano de pesos: 31,9 GiB en el paquete cuantizado (trunk 3,41 GiB, expertos 16,88 GiB, tabla n-gram 10,73 GiB, draft head 0,45 GiB, DFlash 2 0,38 GiB).
- Memoria de contexto: ~8 GiB para 1M tokens en cache de 4 bits, mas ~1,5 GiB del draft head, cuando se usa `prompt_cache_key` con mensaje de sistema; otros casos se guardan en 16 bits con tres veces ese uso.
- Despliegue: `gbx_lm` (binario unico, sin Python), expone API OpenAI-compatible en el puerto 11688 por defecto (`--host 127.0.0.1` para acotar). No compatible con vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible.
- Latencia y throughput: la model card promete velocidad completa cuando modelo y tabla n-gram caben en memoria, y lectura desde disco cuando se pagina; no se publican cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros (Total / Activos) | Contexto | Cuantizacion | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen4-35B-A3B-4bit-paged | 35B / 3B | 1M | 4-bit expertos, 8-bit trunk, BF16 vision | Apache 2.0 | gbx_lm (Mac Apple Silicon, DGX Spark) |
| GreenBitAI/Qwen4-35B-A3B-8bit-paged | 35B / 3B | 1M | 8-bit general | Apache 2.0 | gbx_lm; 57,0 GiB, mismo runtime |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1M | Pesos originales (BF16 segun torre de vision) | Apache 2.0 | Modelo base; requiere runtime con soporte Qwen4 MoE |
| Modelos Mixtral / Qwen3-MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks ni de otros modelos cuantizados de esta arquitectura publicados en la informacion proporcionada para una comparativa de rendimiento.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato no lo lee `mlx-lm`; solo funciona con `gbx_lm`, y en Linux unicamente sobre NVIDIA DGX Spark (GB10). Otros equipos Linux, GPUs x86 o Mac Intel no estan soportados.
- La paginacion de expertos y de la tabla n-gram desde disco reduce la velocidad cuando la memoria es insuficiente; las cifras de rendimiento no se publican, por lo que hay que validar latencia en el hardware destino.
- Cuantizacion a 4 bits en expertos: aunque la divergencia KL medida frente a 8 bits es baja (0,03 y 0,08 en los puntos de prueba), la evaluacion publicada cubre solo codigo y dos puntos de contexto; no hay evaluacion general de degeneracion en tareas de razonamiento o idiomas no ingleses.
- Idiomas soportados: no disponibles en la ficha; no se garantiza comportamiento multilingue mas alla del modelo base.
- Riesgo de alusionacion inherente a modelos de lenguaje; no hay evaluacion de tasas de error publicada.
- Limitaciones de contexto de la cache: 1M de tokens en cache de 4 bits solo con `prompt_cache_key` y mensaje de sistema; otros casos van a 16 bits y triplican el uso de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime `gbx_lm` deben cumplir sus respectivas condiciones; `gbx_lm` se distribuye como binario firmado sin codigo en el repositorio del modelo.
- El servidor expone la API por defecto a toda la red local (puerto 11688); en produccion conviene fijar `--host 127.0.0.1` o aislar la red.
- El modelo no descarga imagenes ni videos de la web por defecto: las URLs locales y remotas estan deshabilitadas y solo se habilitan con variables `GBX_ALLOWED_LOCAL_MEDIA_PATH` y `GBX_ALLOWED_MEDIA_DOMAINS`.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version de 8 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio y releases de `gbx_lm`: https://github.com/GreenBitAI/gbx-lm
