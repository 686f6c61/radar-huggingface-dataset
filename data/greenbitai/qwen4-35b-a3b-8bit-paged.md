# GreenBitAI/Qwen4-35B-A3B-8bit-paged

## Resumen
GreenBitAI/Qwen4-35B-A3B-8bit-paged es una cuantizacion de 8 bits del mixto de expertos Qwen4-35B-A3B de Qwen (35.000 millones de parametros totales, 3.000 millones activos y 1M tokens de contexto), empaquetada para ejecutarse con el binario gbx_lm en Apple Silicon o en NVIDIA DGX Spark. El modelo combina un tronco transformer con los expertos enrutados empaquetados aparte (8-bit, grupo 64) y una tabla de n-gramas 8-bit, de modo que los expertos y las filas de n-gramas pueden paginarse desde disco cuando la memoria es escasa.

La propuesta resuelve un problema practico: ejecutar un MoE de esta escala con ventana de 1M de tokens en un Mac de 24 GB o mas sin despliegue CUDA tradicional. Incluye torre de vision en BF16, una cabeza de borrador propia (mtp) para decodificacion especulativa y un segundo borrador DFlash 2 en 4 bits, lo que lo convierte en un candidato para inferencia multimodal (imagen y video) con contexto largo y requisitos de memoria controlados.

Es relevante ahora por su enfoque de "expert paging": el modelo ocupa lo que la memoria permite y lee del disco el resto, manteniendo velocidad completa cuando cabe entero (como en un DGX Spark de 128 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen4_moe); tronco con attention, linear attention, shared experts, hyper-connections y torre de vision |
| Parametros totales | 35B (35.000 millones, segun el nombre y la model card) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8-bit grupo 64 (expertos, tronco, tabla de n-gramas, draft head mtp); 4-bit (draft DFlash 2); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + binarios propios de gbx_lm (experts.bin, ple-q4.rows, mtp/, dflash/) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un mixture-of-experts con 35B parametros totales y 3B activos, disenado para 1M tokens de contexto. Su tronco combina modulos de atencion estandar y atencion lineal, expertos compartidos, hyper-connections y embeddings/output head, ademas de una torre de vision para entrada multimodal imagen-texto (y video). GreenBitAI no entrena el modelo: lo cuantiza a 8 bits (grupo 64) y lo reorganiza para paginacion de expertos en disco. Los componentes quedan separados en ficheros con tamanos concretos: expertos enrutados 31,88 GiB, tronco y torre de vision 3,65 GiB, tabla de n-gramas 20,27 GiB, cabeza mtp 0,85 GiB y borrador DFlash 2 0,38 GiB, para un total de 57,0 GiB.

La innovacion tecnica es la inferencia paginada: un golpe de memoria fija lo que cabe y lee desde disco los expertos y filas de n-gramas segun los tokens los necesitan. Ademas, el modelo sirve como referencia de calidad para la version de 4 bits (31,9 GiB): tras 4.000 y 32.000 tokens de codigo y 128 tokens de continuacion, las predicciones de la version 4-bit divergen de esta en 0,03 y 0,08 de KL. La cabeza de borrador mtp y el borrador DFlash 2 habilitan decodificacion especulativa. No se detalla si el base modelo empleo RLHF/DPO ni la composicion de su dataset de entrenamiento.

## Capacidades
- Generacion de texto con contexto muy largo (hasta 1M tokens).
- Razonamiento y matemáticas propios de un modelo Qwen de este tipo (no se detallan metricas).
- Generacion de codigo; la model card menciona continuacion de codigo como caso de evaluacion.
- Entrada multimodal imagen-texto: imagenes en base64 (`image_url`) y video por `video_url` o parte `video` de Qwen (URL, GIF, WebP, APNG; mp4/mov con ffmpeg segun plataforma).
- Decodificacion especulativa mediante cabeza mtp (8-bit) y borrador DFlash 2 (4-bit).
- Inferencia con API compatible con OpenAI (servidor local en el puerto 11688).
- Cache de conversacion a 4 bits cuando se usa `prompt_cache_key` y system message (1M tokens en ~8 GiB, mas ~1,5 GiB de cache del borrador).
- Capacidad multilingüe: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible explicitamente en la model card.

## Casos de uso
- Asistente de codigo local en un Mac con 24 GB o mas: el modelo puede generar y continuar codigo en ventanas muy largas dejando paginado el exceso en disco, util para repositorios grandes sin servidor en nube.
- Analisis de imagenes mediante API OpenAI-compatible: acepta imagenes en base64 y devuelve descripciones o respuestas delimitadas por prompt, aprovechando la torre de vision BF16.
- Analisis de video con extraccion de frames: recibe video por URL o lista de frames con fps y permite resumir o responder preguntas sobre clip, adecuado para revisiones de material audiovisual.
- Servidor local para clientes tipo Codex o Claude Code: expone `/v1/chat/completions` y mantiene cache de conversacion a 4 bits para no consumir memoria en sesiones de 1M tokens.
- Investigacion con MoE en Apple Silicon: la paginacion de expertos permite reproducir un 35B-A3B sin GPU CUDA y experimentar con cuantizacion 8-bit vs 4-bit.
- Despliegue en NVIDIA DGX Spark (128 GB): al caber el modelo completo, se obtiene velocidad sin paginacion y API OpenAI-compatible para un equipo de desarrollo.
- Evaluacion de calidad de cuantizacion: sirve como referencia 8-bit para medir la deriva de variantes 4-bit en tareas de continuacion de codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria total de pesos: 57,0 GiB en el repo (61,2 GB de tamano de repo).
- Mac: macOS 15.0 o posterior, Apple Silicon (arm64), minimo 24 GB de memoria recomendado; sin build Intel. En Mac menores, expertos y tabla de n-gramas se paginan desde disco.
- DGX Spark (GB10, 128 GB): el modelo cabe entero en memoria y se ejecuta sin paginacion.
- Sin versiones de GPU NVIDIA de consumo soportadas anunciadas; Linux solo en DGX Spark con CUDA 13 y glibc 2.39 o superior.
- Despliegue con binario `gbx_lm` (v0.8.9 o posterior); no es compatible con `mlx-lm` ni requiere `pip install`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; se indica que con el modelo en memoria rinde a velocidad completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen4-35B-A3B-8bit-paged | 35B totales / 3B activos | 1M | 8-bit (grupo 64) | apache-2.0 | Hugging Face, binario gbx_lm |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | BF16 (original) | apache-2.0 | Hugging Face |
| GreenBitAI/Qwen4-35B-A3B-4bit-paged | 35B totales / 3B activos | 1M | 4-bit (31,9 GiB) | apache-2.0 | Hugging Face, binario gbx_lm |

## Limitaciones y advertencias
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada; cualquier modelo generativo presenta riesgo de alucinacion en codigo y respuestas de vision.
- Idiomas soportados no documentados en esta ficha.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar la documentacion del base modelo Qwen4-35B-A3B.
- Restriccion de plataforma: solo Apple Silicon (macOS 15+) y NVIDIA DGX Spark (arm64, CUDA 13); no funciona en GPU x86 convencionales.
- Formato propietario gbx_lm: no compatible con `mlx-lm` ni con los formatos GGUF/safetensors estandar de otros runners.
- La paginacion desde disco reduce memoria pero puede degradar latencia cuando hay muchos fallos de pagina.
- El servidor recibe imagenes inline en base64; por defecto no descarga contenido de la web ni lee rutas locales (requiere `GBX_ALLOWED_LOCAL_MEDIA_PATH` y `GBX_ALLOWED_MEDIA_DOMAINS`).
- mp4/mov requieren `ffmpeg` instalado (no se incluye); el video en DGX Spark siempre necesita ffmpeg.
- El parametro del repositorio es sin verificar; no inferir VRAM a partir de el.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Binario gbx-lm (releases): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
