# GreenBitAI/Qwen4-35B-A3B-4bit-paged

## Resumen

GreenBitAI/Qwen4-35B-A3B-4bit-paged es una version cuantizada a 4 bits del modelo MoE Qwen/Qwen4-35B-A3B de Qwen, empaquetada para ejecutarse con `gbx_lm` en Mac con Apple Silicon (desde 8 GB de memoria) y en NVIDIA DGX Spark (GB10). El modelo base tiene 35.000 millones de parametros totales con 3.000 millones activos por token y una ventana de contexto de 1 millon de tokens, y esta version conserva el truncated de texto, la torre de vision y capacidades de entrada de imagen y video.

La peculiaridad del empaquetado es la paginacion de expertos: los expertos enrutados se almacenan en un contenedor propio (`experts.bin`, 16,88 GiB en 4 bits) que se pagina entre memoria y disco, mientras el tronco (atencion, atencion lineal, expertos compartidos, embeddings, hyper-connections e indexador) se mantiene en 8 bits. Incluye ademas una tabla n-gram (`ple-q4.rows`, 10,73 GiB en 4 bits) y una cabeza de borrador MTP en 4 bits para decodificacion especulativa, mas un borrador DFlash 2 opcional.

Es relevante porque permite ejecutar un modelo de 35B con contexto de 1M en hardware de consumo (un Mac con 8 GB o mas) manteniendo, segun el autor, una divergencia KL de 0,03 a 0,08 frente a la build de 8 bits. La limitacion principal es que no usa `mlx-lm` ni formatos estandar: requiere un binario firmado `gbx_lm` y no hay `pip install`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion lineal; tronco con hyper-connections e indexador |
| Parametros totales | 35B (segun el modelo base Qwen4-35B-A3B; no verificado en esta build) |
| Parametros activos | 3B por token (modelo base) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | Expertos enrutados: 4 bits con grupo 64; tronco y torre de vision: 8 bits (vision en BF16); cabeza de salida, tabla n-gram, cabeza de borrador MTP y DFlash 2: 4 bits. Cache de conversacion con `prompt_cache_key` a 4 bits (~8 GiB para 1M tokens); resto a 16 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor propio de `gbx_lm`: `experts.bin`, `model.safetensors`, `ple-q4.rows`, `mtp/`, `dflash/`; no compatible con `mlx-lm` |

Tamano total del repositorio: 34,2 GB. Distribucion declarada por el autor: expertos 16,88 GiB; tronco, cabeza de salida y torre de vision 3,41 GiB; tabla n-gram 10,73 GiB; cabeza de borrador 0,45 GiB; DFlash 2 0,38 GiB; total 31,9 GiB.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros con 3B activos por token y contexto de 1M tokens. Esta build mantiene la arquitectura completa pero aplica cuantizacion diferenciada por componente: los expertos enrutados se guardan en 4 bits con tamano de grupo 64, mientras que el tronco (atencion, atencion lineal, expertos compartidos, embeddings, hyper-connections e indexador) permanece en 8 bits, la cabeza de salida en 4 bits y la torre de vision en BF16 tal cual se publico. El autor justifica esta asignacion afirmando que, medido sobre la misma arquitectura, las proyecciones de hyper-connection en 4 bits son la principal fuente de perdida de calidad, mientras que la cabeza de salida y la tabla n-gram no pierden calidad medible a 4 bits.

La build integra ademas una tabla n-gram en 4 bits (`ple-q4.rows`), una cabeza de borrador MTP en 4 bits para decodificacion especulativa con el borrador propio de Qwen, y un borrador DFlash 2 opcional (solo se carga cuando se solicita). No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO), que corresponden al modelo Qwen original y no a esta cuantizacion.

## Capacidades

- Generacion de texto y razonamiento con ventana de contexto de hasta 1M tokens.
- Capacidades multimodales de entrada: imagen a texto y video a texto (pipeline `image-text-to-text`).
- Entrada de imagenes mediante partes `image_url` con data URL base64 en la API compatible con OpenAI.
- Entrada de video como parte `video_url` o parte `video` de Qwen (URL o lista de fotogramas con `fps`); GIF, WebP y APNG se leen directamente, y en Mac tambien mp4 y mov; en DGX Spark mp4 y otros formatos requieren `ffmpeg`.
- API compatible con OpenAI servida en el puerto 11688 por defecto.
- Cache de conversacion con `prompt_cache_key` y mensaje de sistema (estilo Codex y Claude Code), almacenada a 4 bits.
- Decodificacion especulativa mediante cabeza de borrador MTP y borrador DFlash 2 opcional.
- Paginacion de expertos configurable (`GBX_PAGING=off` mantiene los expertos en memoria).
- Ejecucion hibrsubtitulada: Mac Apple Silicon (macOS 15.0 o superior, desde 8 GB de memoria) y NVIDIA DGX Spark (arm64, glibc 2.39+, CUDA 13).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en Mac: el modelo puede mantener conversaciones largas con cache a 4 bits (1M tokens en ~8 GiB) y una cabeza de borrador MTP que reduce la latencia de decodificacion, adecuado para flujos tipo Codex o Claude Code en un Mac con 16-32 GB.
- Analisis de imagenes en local: la torre de vision en BF16 y la API compatible con OpenAI permiten enviar imagenes en base64 desde un cliente existente sin subir fotos a la nube.
- Procesamiento de video con marcos y `fps`: la entrada `video` de Qwen acepta listas de fotogramas, util para resumen y descripcion de clips en un DGX Spark con ffmpeg instalado.
- Razonamiento sobre documentos extensos: el contexto de 1M tokens permite pasar libros tecnicos, repositorios o actas completas en una sola peticion sin fragmentacion.
- Despliegue en DGX Spark (128 GB): al caber el modelo completo en memoria, se obtiene la maxima velocidad y calidad de respuesta para entornos de desarrollo internos.
- Prototipado en Mac de 8 GB: la paginacion de expertos permite cargar el modelo en memoria reducida manteniendo, segun el autor, la misma calidad de respuesta a costa de velocidad.
- Evaluacion de modelos MoE cuantizados: comparar la build de 4 bits (31,9 GiB) con la de 8 bits (57,0 GiB, tambien publicada) para medir el impacto de la cuantizacion en tareas propias (el autor reporta KL de 0,03 y 0,08 tras 4.000 y 32.000 tokens de codigo).
- Servidor local de API: `gbx_lm --model ...` expone un endpoint OpenAI en la red local, util para integrar el modelo en herramientas que ya hablan ese protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo aportado por el autor es la divergencia KL de las predicciones de siguiente token frente a la build de 8 bits: 0,03 tras 4.000 tokens de codigo fuente y 0,08 tras 32.000 tokens, con 128 tokens de entrada.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 34,2 GB; el autor declara un total empaquetado de 31,9 GiB (expertos 16,88 GiB, tronco y vision 3,41 GiB, tabla n-gram 10,73 GiB, borradores 0,83 GiB).
- Mac: Apple Silicon (arm64, sin build para Intel), macOS 15.0 o superior, gbx-lm v0.8.9 o superior; desde 8 GB de memoria con gbx-lm v0.8.14 o superior. La memoria disponible al cargar decide el modo: si el modelo cabe, se mantiene en memoria a plena velocidad; si no, se pagina y es mas lento con la misma calidad de respuesta.
- GPU recomendada en Linux: exclusivamente NVIDIA DGX Spark (GB10) con 128 GB, donde el modelo se mantiene completo en memoria; otras maquinas Linux no estan soportadas.
- GPU consumer (RTX 4090, A100, H100): no soportadas en la informacion disponible; el unico backend Linux es DGX Spark.
- Opciones de despliegue: exclusivamente el binario `gbx_lm` (descarga desde GitHub Releases, firmado y notarizado en macOS). No hay `pip install`; no es compatible con llama.cpp, Ollama, vLLM, TGI ni `mlx-lm` (el contenido del repositorio no es un formato que `mlx-lm` lea).
- Cache: una conversacion con `prompt_cache_key` a 4 bits ocupa unos 8 GiB para 1M tokens, mas unos 1,5 GiB para la cache de la cabeza de borrador; sin `prompt_cache_key` la cache es a 16 bits, tres veces mayor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen4-35B-A3B-4bit-paged | 35B totales, 3B activos | 1M | 4 bits (expertos, cabeza, n-gram, borradores), 8 bits (tronco), BF16 (vision) | apache-2.0 | Hugging Face, 446 descargas |
| GreenBitAI/Qwen4-35B-A3B-8bit-paged | 35B totales, 3B activos | 1M | 8 bits (tronco), mayor tamanio: 57,0 GiB | apache-2.0 (modelo base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | BF16 (pesos originales) | Apache 2.0 | Hugging Face |

Otras alternativas de la misma categoria (MoE cuantizados para hardware consumer): no disponible en la informacion proporcionada. La build de 8 bits y el modelo base se documentan en la model card; no se dispone de numeros de rendimiento comparativos.

## Limitaciones y advertencias

- No es compatible con herramientas estandar: ni llama.cpp, ni Ollama, ni vLLM, ni `mlx-lm`; solo funciona con el binario `gbx_lm`, lo que ata el despliegue a macOS 15+ (arm64) o a NVIDIA DGX Spark.
- Restriccion de hardware severa en Linux: otras maquinas con GPU no estan soportadas.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue sin evaluacion propia.
- Riesgo de alucinacion: no se declara en la informacion disponible; como cualquier MoE cuantizado a 4 bits, debe validarse en el dominio de uso.
- Perdida de calidad de cuantizacion: segun el autor, las proyecciones de hyper-connection en 4 bits son la principal fuente de degradacion, por lo que el tronco se mantiene en 8 bits; el autor reporta KL de 0,03-0,08 frente a la build de 8 bits, pero no se ofrecen benchmarks de tareas (MMLU, HumanEval, GSM8K).
- Rendimiento dependiente de la memoria: en Mac con poca RAM el modelo se pagina y es mas lento; `GBX_PAGING=off` fuerza a mantener los expertos en memoria pero puede no caber.
- Seguridad de medios: por defecto no se cargan archivos locales ni URLs de video; hay que habilitarlos via `GBX_ALLOWED_LOCAL_MEDIA_PATH` y `GBX_ALLOWED_MEDIA_DOMAINS`.
- Formato de video limitado: mp4/mov en DGX Spark requieren `ffmpeg` instalado; GIF, WebP y APNG se leen directamente.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero sin garantias del editor; el recuento de parametros no esta verificado y no debe usarse para inferir tamanio de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 8 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Repositorio y binarios `gbx_lm`: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
