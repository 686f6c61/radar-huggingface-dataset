# FINAL-Bench/POCKET-Image-Zimage

## Resumen

POCKET-Image-Zimage es una compilación cuantizada a 4 bits (NF4) del modelo de difusión texto-a-imagen Z-Image, desarrollado originalmente por Tongyi-MAI (Alibaba) y empaquetado por FINAL-Bench/VIDRAFT para inferencia en dispositivos con VRAM limitada. El objetivo es claro: reducir los 23,3 GB de VRAM que exige la versión bf16 hasta unos 8,6 GB (o 4,5 GB con offload a CPU), manteniendo una calidad visual equiparable al modelo base según el autor.

El modelo conserva los 3.174 millones de parámetros del Z-Image original, pero almacena el transformer y el text encoder en NF4 mediante bitsandbytes, dejando el VAE en fp16. El resultado son aproximadamente 6 GB en disco, lo que permite generar imágenes fotorrealistas en GPUs de consumo e incluso en CPU (a través de una build separada del mismo autor).

Es relevante ahora porque democratiza la generación de imágenes de alta calidad en hardware modesto, y porque la familia POCKET incluye un pipeline orientado a la generación de texto dentro de la imagen (incluido coreano) que el autor presenta como su rasgo diferencial. La licencia Apache-2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (base Z-Image), transformer + text encoder + VAE |
| Parámetros totales | 3.174.629.239 (~3,17 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | NF4 4-bit (bitsandbytes) para transformer y text encoder; VAE en fp16; build alternativa int8 con optimum-quanto (~13,4 GB) |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del Z-Image original de Tongyi-MAI, un pipeline de difusión texto-a-imagen implementado en la librería diffusers bajo la clase `ZImagePipeline` (con variantes `ZImageImg2ImgPipeline` y `ZImageInpaintPipeline`). La compilación POCKET no reentrena el modelo: aplica cuantización post-entrenamiento NF4 de bitsandbytes sobre el transformer y el text encoder, manteniendo el VAE en fp16 para preservar la fidelidad de la decodificación de imagen.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste fino por preferencias del modelo base. La innovación técnica destacable de esta build es la propia cuantización NF4 con offload opcional a CPU, que reduce el footprint entre 2,7 y 5 veces respecto a bf16. El autor menciona además que la funcionalidad de texto perfecto en coreano y multilingüe se entrega a través del pipeline POCKET-Image, no únicamente con estos pesos.

## Capacidades

- Generación de imágenes texto-a-imagen fotorrealistas a partir de prompts en inglés y coreano.
- Pipelines adicionales de imagen-a-imagen (img2img) e inpainting mediante las clases correspondientes de diffusers.
- Generación de texto dentro de la imagen (rótulos, carteles), con especial énfasis del autor en caracteres coreanos correctos a través del pipeline POCKET-Image.
- Inferencia en dispositivos de baja VRAM (desde ~8,6 GB, o ~4,5 GB con offload a CPU).
- Ejecución en CPU sin GPU mediante la build separada POCKET-Zimage-CPU.
- Compatibilidad con el ecosistema diffusers (carga con `from_pretrained`, control de `num_inference_steps`).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de imagen).

## Casos de uso

- Generación de imágenes en portátiles con GPU de consumo: con ~8,6 GB de VRAM o ~4,5 GB con offload, un portátil con una RTX 4060/4070 puede generar imágenes fotorrealistas sin depender de la nube.
- Prototipado rápido de assets visuales: equipos de diseño pueden iterar prompts en local con 20 pasos de inferencia y obtener resultados equiparables al modelo bf16, agilizando el ciclo creativo.
- Edición de imágenes con img2img e inpainting: sustituir o retocar regiones concretas de una fotografía usando `ZImageInpaintPipeline` sobre hardware modesto.
- Generación de carteles y rótulos con texto en coreano o inglés: el pipeline POCKET-Image está orientado a renderizar caracteres legibles dentro de la imagen, útil para mockups de marketing.
- Despliegue en entornos sin GPU: la build POCKET-Zimage-CPU permite generar imágenes en servidores o estaciones de trabajo sin CUDA (reportado ~46 s por imagen en CPU).
- Aplicaciones de privacidad sensible: al ejecutarse en local, evita enviar prompts o imágenes de referencia a servicios en la nube, adecuado para datos confidenciales.
- Integración en flujos de automatización con diffusers: scripts de generación por lotes en pipelines de contenido, aprovechando la API estándar de la librería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de footprint y consumo: ~6 GB en disco, desde ~8,6 GB de VRAM (≈4,5 GB con offload), pico medido de recarga + generación de ~10,9 GB de VRAM, y una reducción de tamaño de 2,7 a 5 veces frente a bf16, con calidad "a la par" del modelo base según el autor (sin cifras objetivas).

## Requisitos de hardware

- VRAM estimada: desde ~8,6 GB para inferencia completa; ~4,5 GB con offload a CPU; pico medido de recarga + generación de ~10,9 GB.
- Comparativa de referencia: la versión bf16 del modelo base requiere 23,3 GB de VRAM.
- GPU recomendadas: tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100) para margen cómodo; GPUs de 8 GB pueden funcionar con offload.
- Cabe en GPU de consumo: sí, con la configuración adecuada (offload si la VRAM es de 8 GB).
- Opciones de despliegue: diffusers con bitsandbytes (CUDA, requisito para NF4); build int8 con optimum-quanto para Apple Silicon y CPU; build POCKET-Zimage-CPU para ejecución sin GPU.
- Latencia y throughput: no disponible para GPU; el autor reporta ~46 s por imagen en la build de CPU.
- Almacenamiento: ~6 GB en disco para esta build.

## Comparativa con modelos similares

| Modelo | Parámetros | VRAM mínima | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| POCKET-Image-Zimage (esta ficha) | ~3,17 B | ~8,6 GB (~4,5 GB con offload) | Apache-2.0 | safetensors NF4 | Cuantización on-device de Z-Image |
| Tongyi-MAI/Z-Image (base) | ~3,17 B | 23,3 GB (bf16) | Apache-2.0 | safetensors | Modelo original sin cuantizar |
| POCKET-Zimage-CPU | no disponible | 0 GB GPU (6,4 GB RAM) | Apache-2.0 | no disponible | Variante para CPU del mismo autor |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otros modelos texto-a-imagen de la misma categoría.

## Limitaciones y advertencias

- La cuantización NF4 puede introducir degradaciones sutiles de calidad frente a bf16; el autor afirma paridad, pero no aporta métricas objetivas.
- Riesgo de alucinación visual: los modelos de difusión pueden generar texto ilegible, anatomías incorrectas o detalles incoherentes con el prompt.
- El soporte de idiomas declarado se limita a inglés y coreano; el rendimiento en otros idiomas (incluido el castellano) no está documentado.
- La funcionalidad estrella de texto coreano perfecto depende del pipeline POCKET-Image, no solo de estos pesos; usar únicamente este repositorio puede no reproducir ese resultado.
- Requiere bitsandbytes y CUDA para la cuantización NF4; en Apple Silicon o CPU hay que recurrir a la build int8 con optimum-quanto o a la build específica de CPU.
- Sesgos conocidos: no documentados en la información disponible; los modelos de difusión suelen heredar sesgos de sus datasets de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Z-Image y de los datasets subyacentes.
- No apta para tareas de texto, razonamiento o agentes: es exclusivamente un modelo de generación de imagen.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FINAL-Bench/POCKET-Image-Zimage
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
- Build para CPU: https://huggingface.co/FINAL-Bench/POCKET-Zimage-CPU
- Demo en CPU (Space): https://huggingface.co/spaces/FINAL-Bench/POCKET-Zimage-CPU
- Studio del pipeline POCKET-Image: https://huggingface.co/spaces/FINAL-Bench/POCKET-Image-Studio
- Colección POCKET Models: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Colección Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family-699987b1f652864af0122193
- Colección Aether Foundation: https://huggingface.co/collections/FINAL-Bench/aether-foundation-model-6a5c7f2fa1a4165c0414e53a
- Colección VKAE Accelerated: https://huggingface.co/collections/FINAL-Bench/vkae-accelerated-6a47231d7e7999dd8227675a
- POCKET-35B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- POCKET-KR-GGUF: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- POCKET-KR-MLX: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN-GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- POCKET-Qwen3.8-Flash-Next-GGUF: https://huggingface.co/FINAL-Bench/POCKET-Qwen3.8-Flash-Next-GGUF
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
