# AXERA-TECH/Qwen-Image-2.1-AX8860

## Resumen

Qwen-Image-2.1-AX8860 es un paquete de inferencia completo, publicado por AXERA-TECH, que permite ejecutar el modelo de generación de imágenes Qwen-Image-2.1 sobre el acelerador NPU AX8860 de la propia firma. No se trata de los pesos originales del modelo en formato estándar, sino de un despliegue ya compilado: incluye todos los AXModel compilados, los pesos cuantizados y los binarios aarch64 (`axdiffusion-cli` y `axdiffusion-server`). El repositorio ocupa 14,5 GB y acumula 506 descargas en Hugging Face.

El modelo subyacente cubre dos tareas: texto-a-imagen (`txt2img`) y edición de imágenes con una a tres imágenes de referencia (`edit`). La arquitectura combina un DiT de 7B parámetros con 32 bloques de flujo único, un codificador de texto Qwen3-VL-8B y un VAE de imagen con submuestreo 16×. Todo el pipeline (codificador de texto, codificador visual, DiT y VAE) se ejecuta sobre los 4 núcleos NPU del AX8860.

Su relevancia práctica está en que demuestra la viabilidad de servir un modelo de difusión de 7B en hardware NPU de borde con latencias medibles: 64,25 s para una imagen de 1024×1024 a 40 pasos sin CFG, y 17,35 s con un LoRA de destilación de 8 pasos. Además, expone una API HTTP compatible con OpenAI Images y A1111, lo que facilita integrarlo en herramientas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de 7B (32 bloques de flujo único, hidden 4096, 32 cabezas × 128, SwiGLU 12288, RoPE de 3 ejes (16, 56, 56), atención causal por bloques con caché KV de prefijo) + codificador de texto Qwen3-VL-8B + VAE de imagen 16× (64 canales latentes) |
| Parametros totales | DiT 7B; codificador de texto Qwen3-VL-8B; VAE no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como tokens de texto; límite de tokens latentes objetivo de (W/16)×(H/16) ≤ 16896 |
| Tipos de cuantizacion | Codificador de texto: FP8 (torre de lenguaje), ViT en BF16; DiT: NVFP4 en capas lineales, BF16 en norm/embedding/modulación; VAE: BF16 completo |
| Idiomas soportados | No declarados formalmente; la model card muestra ejemplos de prompts y renderizado de texto en chino e inglés |
| Licencia | no disponible |
| Formato de pesos | AXModel compilados para NPU AX8860, más pesos cuantizados; LoRA en `.safetensors` |

## Arquitectura y entrenamiento

El componente generativo es un Diffusion Transformer (DiT) de 7B parámetros organizado en 32 bloques de flujo único, con dimensión oculta de 4096, 32 cabezas de atención de 128 dimensiones cada una, capa SwiGLU de 12288 y modulación temporal compartida por todas las capas. Usa RoPE de tres ejes con configuración (16, 56, 56) y atención causal por bloques con caché KV de prefijo, lo que permite reutilizar el prefijo (texto más referencias) entre pasos de muestreo. El codificador de texto es Qwen3-VL-8B, del que se toma la hidden state antes del final norm y se recorta automáticamente el prefijo del system prompt; en tareas de edición, las imágenes de referencia se codifican además mediante el ViT. El VAE aplica un submuestreo de 16× con 64 canales latentes y admite codificación y decodificación por bloques.

El muestreo por defecto es FlowMatch con shift dinámico a 40 pasos y sin CFG. Con un LoRA de destilación de 8 pasos se puede reducir a 8 pasos. La cuantización es agresiva para encajar en la NPU: FP8 en la torre de lenguaje, NVFP4 en las capas lineales del DiT y BF16 en normas, embeddings, modulación y VAE completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card se centra en el despliegue y no en el entrenamiento.

## Capacidades

- Generación de imágenes a partir de texto (`txt2img`) en múltiples proporciones y resoluciones: 512×512, 768×1344, 1344×768, 1024×1024, 1536×1536 y 2048×2048, con la restricción de que ancho y alto sean múltiplos de 32 y el lado menor no baje de 384.
- Edición de imágenes con una a tres imágenes de referencia (`edit`), incluyendo instrucciones de modificación que preservan el resto del contenido.
- Renderizado de texto dentro de la imagen, con soporte explícito de caracteres chinos e ingleses (ejemplo de la model card: un cartel de neón con "QWEN IMAGE 2.1" y una placa con "山水茶舍").
- Carga dinámica de LoRA en línea desde archivos `.safetensors`, con soporte de rango hasta 64 y hasta 128, y apilamiento de varios LoRA con escala configurable.
- Caché persistente de LoRA en disco (`.qi21lora`) y caché residente en memoria NPU controlada con `--lora-cache N`.
- Servicio HTTP con endpoints compatibles con OpenAI Images (`/v1/images/generations`, `/v1/images/edits`, `/v1/models`) y con A1111/SD WebUI (`/sdapi/v1/txt2img`, `/sdapi/v1/img2img`, `/sdapi/v1/sd-models`, `/sdapi/v1/loras`, `/sdapi/v1/options`, `/sdapi/v1/samplers`).
- Cola de tareas asíncrona con `POST /v1/jobs`, consulta de estado, streaming de eventos por SSE (`/v1/jobs/{id}/events`), borrado y consulta de cola.
- Interfaz web integrada servida en la raíz del servicio, con reemplazo en caliente del directorio mediante `--web-dir`.
- Selección automática de la variante AXModel según la longitud efectiva de secuencia (texto + referencias + tokens latentes objetivo), con 12 variantes de prefill y 24 de target × prefix.
- Salida de métricas por generación en una línea JSON con tiempos por etapa (`load_s`, `cmm_used_gib`, `vision`, `text_encoder`, `vae_encode`, `lora`, `dit_setup`, `dit_prefill`, `dit_target`, `dit`, `vae`, `png`, `total`).

## Casos de uso

- Generación de ilustraciones para catálogos de producto en lote: el servicio HTTP con cola asíncrona permite encolar cientos de prompts y recuperar las imágenes por URL, con la ventaja de que el proceso mantiene el modelo residente en NPU y evita recargas de 14,5 s entre peticiones.
- Edición iterativa de imágenes de marketing: usando `--task edit` con una imagen de referencia y un prompt de modificación, se puede cambiar un elemento concreto (por ejemplo, unas gafas por una visera) manteniendo el resto del encuadre, gracias a la codificación de referencias por ViT y a la atención con prefijo cacheado.
- Prototipado rápido de interfaces gráficas: el endpoint compatible con A1111 permite conectar la NPU a herramientas como Automatic1111 o ComfyUI sin reescribir la integración, útil para equipos que ya tienen flujos de trabajo basados en esa API.
- Generación de carteles y rótulos con texto legible: la capacidad de renderizar texto en chino e inglés hace viable producir señalética, carteles de neón o placas con texto integrado, un caso históricamente débil en modelos de difusión.
- Personalización de estilo mediante LoRA: cargar un LoRA de estilo o de destilación de 8 pasos en tiempo de ejecución permite alternar entre generación de calidad (40 pasos, 64,25 s) y generación rápida (8 pasos, 17,35 s) sin reiniciar el proceso, con recarga en 0,44 s si la caché está en disco.
- Despliegue en entornos de borde sin GPU dedicada: al ejecutarse íntegramente en los 4 núcleos NPU del AX8860, el paquete es adecuado para dispositivos empotrados o servidores de bajo consumo donde no hay una GPU NVIDIA disponible.
- Automatización de tareas de retoque por lotes: la API de edición con múltiples referencias (hasta tres) permite aplicar transformaciones coherentes sobre un conjunto de imágenes que comparten un sujeto, usando las referencias adicionales para mantener la identidad visual.

## Benchmarks y rendimiento

Los datos de la model card son mediciones en placa con `bench.sh`, en un AX8860 con 4 núcleos NPU, un prompt y una imagen, sin CFG, con el proceso residente y en estado estacionario.

| Prueba | Resultado |
|---|---|
| 1024×1024 txt2img, 40 pasos, extremo a extremo (estado estacionario) | 64,25 s (primera ejecución 65,13 s) |
| 1024×1024 txt2img, 40 pasos, desglose TE / DiT / VAE / PNG | 0,09 s / 61,28 s / 2,81 s / 0,21 s |
| 1024×1024 txt2img, 8 pasos con LoRA, total estacionario | 17,35 s (TE 0,09 s / DiT 14,39 s / VAE 2,79 s) |
| LoRA en línea (rango 128): primera construcción en frío / recarga desde caché en nuevo proceso / acierto residente | 7,62 s / 0,44 s / 0,00 s |
| 1024×1024 edición con 1 referencia, 40 pasos, total estacionario | 91,67 s (primera ejecución 95,07 s) |
| 1024×1024 edición, desglose ViT / TE / VAE encode / DiT / VAE decode | 0,80 s / 0,52 s / 0,93 s / 86,49 s (setup 0,32 s) / 2,79 s |
| Codificación de texto (T2I / edición con 1 referencia) | 0,09 s / 0,52 s |
| Decodificación VAE 1024×1024 | 2,79–2,81 s |
| Carga en arranque en frío / memoria NPU residente | 14,49–14,89 s / 13,09 GiB (pico T2I 14,08 GiB, 8 pasos LoRA 14,63 GiB, edición con 1 referencia 18,00 GiB) |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, evaluaciones humanas) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador NPU AX8860 de AXERA con 4 núcleos. El paquete no está pensado para GPU genérica; los binarios son aarch64 y los pesos están compilados como AXModel.
- Memoria NPU: 13,09 GiB en estado residente; pico de 14,08 GiB en texto-a-imagen, 14,63 GiB con LoRA de 8 pasos y 18,00 GiB en edición con una referencia. Con tres referencias el consumo no está documentado.
- VRAM en GPU: no aplica, al ser un despliegue específico de NPU; no se proporcionan estimaciones para CUDA.
- GPU recomendadas: no disponibles; el paquete no incluye pesos en formato estándar para ejecutar en A100, H100 o RTX 4090.
- Opciones de despliegue: `axdiffusion-cli` para uso por línea de comandos y `axdiffusion-server` para servicio HTTP persistente con interfaz web integrada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: con una sola petición, 64,25 s por imagen de 1024×1024 a 40 pasos y 17,35 s a 8 pasos. El throughput en concurrencia no está documentado; la existencia de una cola de trabajos asíncrona sugiere procesamiento secuencial o limitado por la NPU.
- Arranque en frío: 14,49–14,89 s para cargar el modelo en memoria NPU, lo que hace recomendable mantener el proceso residente para cargas de trabajo repetidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones de licencia que permitan una comparación rigurosa con otros modelos de difusión. La comparación se limita a aspectos estructurales conocidos.

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-AX8860 | DiT 7B + TE 8B | Tokens latentes hasta 16896; hasta 2048×2048 | no disponible | Paquete NPU AX8860 en Hugging Face |
| Modelos de difusión de propósito general (p. ej. familias SDXL o Flux) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No se han publicado en la información proporcionada resultados comparativos frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El paquete está atado al hardware AX8860: los AXModel compilados y los binarios aarch64 no son portables a GPU NVIDIA, AMD ni a otras NPU sin un proceso de recompilación y recuantización.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base Qwen-Image-2.1 y de este paquete antes de usarlo en producción.
- No se declaran los idiomas soportados formalmente; los ejemplos de la model card usan chino e inglés, y no hay evidencia de calidad en castellano.
- No hay benchmarks de calidad publicados (fidelidad al prompt, coherencia, sesgos). Los únicos datos son tiempos de ejecución.
- Riesgo de alucinación visual y de errores en el renderizado de texto: aunque el modelo genera texto en la imagen, no se documenta su tasa de acierto ni los límites de longitud o tipografía.
- En edición, reutilizar el mismo seed y tamaño que la imagen de referencia provoca que el modelo reproduzca la referencia sin aplicar el cambio; la model card advierte explícitamente de ello.
- El consumo de memoria NPU en edición con tres referencias no está documentado y podría superar los 18,00 GiB medidos con una sola referencia.
- La latencia de 64,25 s por imagen a 40 pasos limita el uso interactivo; para aplicaciones en tiempo real es necesario el LoRA de 8 pasos o reducir resolución.
- La ausencia de CFG por defecto puede afectar a la fidelidad al prompt en casos complejos; no se documenta el efecto de activarlo.
- El repositorio tiene 0 likes y 506 descargas, lo que indica una validación comunitaria todavía escasa.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen-Image-2.1-AX8860
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
