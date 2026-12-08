# AXERA-TECH/Qwen-Image-2.1-AX8860

## Resumen

Qwen-Image-2.1-AX8860 es un paquete de inferencia completo del modelo de generación y edición de imágenes Qwen-Image-2.1, publicado por AXERA-TECH y optimizado para ejecutarse sobre el acelerador NPU AX8860 (arquitectura aarch64, 4 núcleos NPU). El repositorio incluye todos los pesos cuantizados en formato AXModel, los binarios precompilados `axdiffusion-cli` y `axdiffusion-server`, y los ficheros de configuración necesarios para ejecutar tanto texto-a-imagen como edición con 1 a 3 imágenes de referencia sin depender de GPUs.

El modelo base es un difusor de 7B parámetros con arquitectura DiT de 32 bloques de flujo único (single-stream blocks), hidden de 4096, 32 cabezas de atención de 128 dimensiones, SwiGLU de 12288 y RoPE de 3 ejes `(16, 56, 56)`. Emplea un text encoder Qwen3-VL-8B y un VAE de 16× de downsampling con 64 canales latentes. La cuantización es agresiva: FP8 para la torre de lenguaje del text encoder, NVFP4 para las capas lineales del DiT y BF16 para normas, embeddings y VAE.

La relevancia de esta publicación es que demuestra la viabilidad de ejecutar un difusor de 7B para generación de imágenes de alta resolución (hasta 2048×2048 y múltiples relaciones de aspecto) en hardware NPU de bajo consumo, con latencias medidas en placa (64,25 s para 1024×1024 a 40 pasos, 17,35 s con LoRA de 8 pasos) y una API HTTP compatible con OpenAI Images y A1111/SD WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 32 bloques de flujo único, atención causal por bloques con caché KV de prefijo, RoPE 3 ejes (16, 56, 56) |
| Parametros totales | 7B (DiT); text encoder Qwen3-VL-8B; VAE 16× downsampling, 64 canales latentes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia latente máxima de 16896 tokens objetivo + prefijo; 12档 Prefill de 1536 a 21504, 24档 Target×Prefix de 1024 a 16896) |
| Tipos de cuantizacion | Text encoder FP8 (ViT BF16); DiT lineales NVFP4, norm/embedding/modulación BF16; VAE BF16 |
| Idiomas soportados | no disponible (soporta renderizado de texto en chino e inglés según ejemplos de la model card) |
| Licencia | no disponible |
| Formato de pesos | AXModel (compilado para NPU AX8860); LoRA en safetensors |

## Arquitectura y entrenamiento

El componente generativo es un Diffusion Transformer de 7B con 32 bloques de flujo único, hidden 4096, 32 cabezas de 128 dimensiones, SwiGLU de 12288 y modulación temporal compartida en todas las capas. Usa RoPE de 3 ejes con frecuencias `(16, 56, 56)` y atención causal por bloques con caché KV de prefijo, lo que permite reutilizar el prefijo (texto + referencias) entre pasos de muestreo. El sampler es FlowMatch con shift dinámico, 40 pasos por defecto y sin CFG, con soporte de LoRA de destilación de 8 pasos. La edición multi-referencia (1 a 3 imágenes) pasa las referencias por un ViT y las inyecta junto al texto en el prefijo del DiT.

El text encoder es Qwen3-VL-8B, del que se toma el hidden inmediatamente anterior al final norm y se recorta automáticamente el prefijo del system prompt. El VAE tiene 16× de downsampling, 64 canales latentes y soporta codificación y decodificación por bloques (tiling). La cuantización se distribuye por módulo: FP8 en la torre de lenguaje, NVFP4 en las lineales del DiT y BF16 en normas, embeddings y modulación. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de imágenes texto-a-imagen (`txt2img`) con resolución configurable, múltiples relaciones de aspecto y hasta 2048×2048.
- Edición de imágenes con 1 a 3 referencias (`edit`), incluyendo sustitución de objetos y atributos descritos en el prompt.
- Renderizado de texto dentro de la imagen en chino e inglés (ejemplo de cartel de neón con "QWEN IMAGE 2.1").
- Soporte de LoRA en línea en formato safetensors, con rangos ≤64 y ≤128, apilamiento de múltiples LoRA y caché persistente en disco (`.q21lora`) y en memoria NPU.
- Modo de 8 pasos mediante LoRA de destilación, reduciendo el coste de inferencia aproximadamente 3,7× frente a 40 pasos.
- Servicio HTTP compatible con OpenAI Images API (`/v1/images/generations`, `/v1/images/edits`, `/v1/models`) y A1111/SD WebUI (`/sdapi/v1/txt2img`, `/sdapi/v1/img2img`, etc.).
- Cola de tareas asíncrona con SSE (`/v1/jobs`, `/v1/jobs/{id}/events`) para integración en pipelines.
- Interfaz web integrada accesible en `http://<dispositivo>:18500/` con reemplazo en caliente del directorio web.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de imagen).

## Casos de uso

- Generación de imágenes en producción sobre hardware NPU de bajo consumo: el paquete permite desplegar un difusor de 7B en un dispositivo AX8860 con 13,09 GiB de memoria NPU residente, sin GPU dedicada, adecuado para entornos de borde o servidores con restricciones energéticas.
- Edición de producto con múltiples referencias: usar `--task edit` con 1 a 3 imágenes para sustituir atributos (por ejemplo, gafas por visor ciberpunk) manteniendo el resto de la escena, con latencia medida de 91,67 s a 40 pasos.
- Generación rápida de borradores con LoRA de 8 pasos: 17,35 s por imagen 1024×1024 permite iterar en flujos de diseño o prototipado donde el coste de 40 pasos sería prohibitivo.
- Integración en pipelines existentes de Stable Diffusion: la compatibilidad con A1111/SD WebUI (`/sdapi/v1/txt2img`, `/sdapi/v1/img2img`) permite sustituir el backend sin reescribir clientes.
- Servicio de imágenes con API compatible OpenAI: desplegar `axdiffusion-server` y consumir `/v1/images/generations` desde aplicaciones que ya usan el SDK de OpenAI, con cola asíncrona para cargas variables.
- Personalización de estilo mediante LoRA en línea: cargar LoRA de estilo o personaje en safetensors sin recompilar el modelo, con recarga desde caché en 0,44 s y conmutación casi instantánea en el servidor (`--lora-cache`).
- Cartelería y señalética con texto renderizado: generar carteles con texto en chino o inglés (por ejemplo, rótulos de neón) gracias a la capacidad de renderizado de texto del modelo.
- Generación de imágenes en múltiples relaciones de aspecto para redes sociales: `768×1344` (9:16) y `1344×768` (16:9) con selección automática de档位 según la longitud efectiva de secuencia.

## Benchmarks y rendimiento

Resultados medidos en placa AX8860 (4 núcleos NPU, un prompt, una imagen, sin CFG, proceso residente):

| Prueba | Resultado |
|---|---|
| 1024×1024 txt2img, 40 pasos, extremo a extremo (estable) | 64,25 s (primera vez 65,13 s) |
| 1024×1024 txt2img, 40 pasos, desglose TE / DiT / VAE / PNG | 0,09 s / 61,28 s / 2,81 s / 0,21 s |
| 1024×1024 txt2img, 8 pasos con LoRA (estable) | 17,35 s (TE 0,09 s / DiT 14,39 s / VAE 2,79 s) |
| LoRA en línea (rank 128): construcción en frío / recarga desde caché / acierto residente | 7,62 s / 0,44 s / 0,00 s |
| 1024×1024 edición (1 referencia), 40 pasos, extremo a extremo | 91,67 s (primera vez 95,07 s) |
| Edición 40 pasos, desglose ViT / TE / VAE enc / DiT / VAE dec | 0,80 s / 0,52 s / 0,93 s / 86,49 s / 2,79 s |
| Codificación de texto (T2I / edición 1-ref) | 0,09 s / 0,52 s |
| Decodificación VAE 1024×1024 | 2,79–2,81 s |
| Carga en frío / memoria NPU residente | 14,49–14,89 s / 13,09 GiB (pico T2I 14,08 GiB; 8 pasos LoRA 14,63 GiB; edición 1-ref 18,00 GiB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de generación de imágenes.

## Requisitos de hardware

- Acelerador NPU AX8860 con 4 núcleos y al menos 13,09 GiB de memoria NPU residente; pico de 18,00 GiB en edición con 1 referencia.
- No cabe en GPUs de consumo convencionales: los pesos están compilados en formato AXModel para NPU AX8860 y los binarios son aarch64 precompilados; no se distribuyen pesos en safetensors del modelo base ni GGUF.
- Despliegue mediante `axdiffusion-cli` (CLI, una imagen por invocación o `--repeat N`) o `axdiffusion-server` (HTTP persistente con API OpenAI/A1111, cola de trabajos y web integrada).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un difusor ni a este formato propietario).
- Latencia medida: 64,25 s por imagen 1024×1024 a 40 pasos; 17,35 s con LoRA de 8 pasos; 91,67 s por edición con 1 referencia a 40 pasos. Throughput no publicado.
- Tamaño del repositorio: 14,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Cuantización / formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen-Image-2.1-AX8860 (este) | 7B DiT + Qwen3-VL-8B TE | hasta 2048×2048, múltiples ratios | NVFP4/FP8/BF16, AXModel | no disponible | NPU AX8860 |
| Qwen-Image (modelo base) | no disponible en la información | no disponible | no disponible | no disponible | GPU |
| FLUX.1 (comparativa genérica) | no disponible en la información | no disponible | no disponible | no disponible | GPU |
| Stable Diffusion 3.5 (comparativa genérica) | no disponible en la información | no disponible | no disponible | no disponible | GPU |

No se dispone en la información proporcionada de datos verificables de modelos comparables (parámetros, contexto, benchmarks, licencia) para establecer una comparativa cuantitativa rigurosa. Los modelos base de referencia (Qwen-Image, FLUX.1, SD 3.5) se citan solo como categoría y sus datos no están confirmados en esta ficha.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; verificar antes de desplegar en producción.
- Idiomas soportados no documentados más allá de los ejemplos en chino e inglés de la model card; el rendimiento en otros idiomas no está verificado.
- El paquete está atado al hardware AX8860 y a binarios aarch64 precompilados; no es portable a GPU ni a otras NPU sin recompilación.
- Riesgo de alucinación visual y de renderizado incorrecto de texto en prompts complejos; no se documentan métricas de fidelidad (FID, CLIP score) en la información disponible.
- Los benchmarks de latencia son de placa única con un prompt y una imagen, sin CFG; el throughput con concurrencia no está medido.
- El modo de 8 pasos depende de un LoRA de destilación concreto; sin él, la latencia sube a ~64 s por imagen.
- La edición con 1 referencia eleva el pico de memoria NPU a 18,00 GiB, por encima del residente de 13,09 GiB; planificar la memoria en despliegues con edición.
- No se documentan sesgos conocidos del modelo base en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen-Image-2.1-AX8860
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repos, demos) asociados a esta publicación.
