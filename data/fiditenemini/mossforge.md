# FiditeNemini/MossForge

## Resumen

MossForge es un paquete de pesos para macOS que reúne todo lo necesario para ejecutar el modelo de generación de imágenes MOSS-Image del equipo OpenMOSS dentro de la aplicación nativa MossForge. No se trata de un modelo nuevo: es un espejo organizado de pesos de terceros, dispuestos con la estructura exacta de la carpeta `models/` que espera la aplicación, junto con un manifiesto (`mossforge-manifest.json`) que permite descargar grupos de archivos y verificar su integridad mediante SHA-256.

El repositorio ocupa 62,2 GB e incluye los modelos de difusión MOSS-Image SFT y Base en bf16, el codificador de texto Qwen3.5-9B en int8 ConvRot, el VAE de FLUX.2, LoRAs turbo de 4 y 8 pasos, LoRAs de control tipo ControlNet, y modelos auxiliares de grounding y segmentación para la función "Find region". La librería declarada es MLX y la licencia global es Apache-2.0, con la excepción del modelo de lineart, que es MIT.

Su relevancia es práctica: facilita el despliegue local en Apple Silicon de un pipeline de difusión completo con cuantización int8, aceleración por pasos reducidos y herramientas de edición por región, sin necesidad de montar manualmente cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (DiT) MOSS-Image con codificador de texto Qwen3.5-9B y VAE FLUX.2 |
| Parametros totales | No disponible (tamaños por grupo: essentials 15,5 GB; SFT 10,2 GB; Base 10,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 ConvRot (codificador de texto y modelo SFT fusionado con LoRA de 4 pasos); bf16 para los modelos de difusión |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (lineart: MIT) |
| Formato de pesos | safetensors, Core ML (.mlpackage), tokenizer de Qwen3.5-9B |

## Arquitectura y entrenamiento

MossForge no entrena ningún modelo: empaqueta pesos existentes. El núcleo es MOSS-Image, un modelo de difusión con arquitectura DiT (Diffusion Transformer) publicado por OpenMOSS Team en dos variantes, SFT y Base, ambas en bf16. El pipeline se completa con un codificador de texto Qwen3.5-9B cuantizado a int8 con el esquema ConvRot, un VAE de FLUX.2 (`flux2-vae.safetensors`) y un tokenizador de Qwen3.5-9B.

Sobre esa base se añaden LoRAs de destilación para reducir pasos de muestreo: el LoRA de 4 pasos de akhaliq (v2.0) y los LoRAs de 8 pasos de lodestones para SFT y Base. El paquete incluye además una variante propia de MossForge en la que el LoRA de 4 pasos de akhaliq se fusiona en fp32 dentro del modelo SFT bf16 y luego se cuantiza a int8 ConvRot, pensada para ejecutarse con Euler estándar, 4 pasos y CFG 1. Para control espacial se incluyen LoRAs de control (canny, depth, pose, lineart, scribble, normal) de thedeoxen y extractores de mapas de control: Depth Anything V2 Small en Core ML, HED y lineart. La función "Find region" se apoya en `caption_grounding_2B` (fine-tune de Qwen3.5-2B) para cajas y en `WeVisOne-VL-4B` de Tencent para contornos, con el `mask_decoder.pt` convertido a safetensors sin modificar los pesos.

## Capacidades

- Generación de imágenes a partir de texto mediante MOSS-Image SFT y Base.
- Muestreo acelerado: LoRAs turbo de 4 pasos (SFT) y 8 pasos (SFT y Base).
- Control condicionado por mapas: canny, depth, pose, lineart, scribble y normal.
- Extracción automática de mapas de control: profundidad (Depth Anything V2 Small en Core ML), bordes HED y lineart.
- Edición y localización por región ("Find region") con detección de cajas y segmentación de contornos.
- Carga dinámica de pesos y LoRAs adicionales en `models/`, detectados automáticamente por la aplicación.
- Verificación de integridad de archivos mediante SHA-256 a través del manifiesto.
- Ejecución nativa en macOS con MLX y Core ML.
- No disponible: tool calling, agentes, razonamiento multi-paso, visión general, audio o modo thinking.

## Casos de uso

- Generación de ilustraciones en local en Apple Silicon: la aplicación MossForge descarga el grupo `essentials` (15,5 GB) y produce imágenes con el modelo SFT en bf16, sin depender de servicios en la nube.
- Prototipado rápido con 4 pasos: usando la variante int8 ConvRot con el LoRA de akhaliq fusionado, se obtienen imágenes con Euler estándar, 4 pasos y CFG 1, lo que reduce el tiempo por imagen en equipos con GPU integrada.
- Control de composición por profundidad o pose: los LoRAs de control combinados con Depth Anything V2 Small permiten condicionar la generación a un mapa de profundidad o a un esqueleto de pose extraído de una imagen de referencia.
- Edición por región: la función "Find region" emplea `caption_grounding_2B` para localizar objetos mediante cajas y `WeVisOne-VL-4B` para obtener contornos, facilitando modificaciones localizadas sobre una imagen existente.
- Flujos de lineart y bocetos: con el extractor `lineart_coarse` (MIT) y el LoRA de lineart se pueden convertir bocetos en ilustraciones acabadas.
- Integración en pipelines de diseño: al exponer los pesos en safetensors y Core ML con una estructura de carpetas fija, es posible automatizar la carga de variantes SFT o Base y de LoRAs propios dentro de scripts de la aplicación.
- Evaluación comparativa de variantes: el paquete incluye SFT y Base en bf16, lo que permite comparar ambos modelos con el mismo codificador de texto y VAE en un entorno reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 62,2 GB para el repositorio completo; el grupo `essentials` por sí solo ocupa 15,5 GB.
- VRAM/memoria unificada estimada: no disponible de forma explícita; como referencia, el grupo `essentials` (15,5 GB) más un modelo de difusión bf16 de 10,2 GB sugiere un mínimo práctico en torno a 26-30 GB de memoria unificada para cargar todo simultáneamente.
- GPU recomendadas: no disponible; el paquete está orientado a macOS con MLX y Core ML, es decir, Apple Silicon.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: aplicación nativa MossForge para macOS (lectura de `mossforge-manifest.json` y verificación SHA-256); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la variante de 4 pasos con CFG 1 está pensada para reducir el coste de muestreo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MossForge (paquete) | Bundle de pesos MOSS-Image para macOS | No disponible | No disponible | Apache-2.0 (lineart MIT) | Hugging Face, librería MLX |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo de difusión original | No disponible | No disponible | Apache-2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Image-Base | Modelo de difusión original | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Comfy-Org/MOSS-Image | Repack para ComfyUI | No disponible | No disponible | Apache-2.0 | Hugging Face |

La diferencia principal frente a los modelos originales es que MossForge no aporta pesos nuevos, sino una organización lista para la aplicación MossForge, con cuantización int8 del codificador de texto, LoRAs turbo y de control, y modelos auxiliares de grounding y segmentación.

## Limitaciones y advertencias

- Es un espejo no oficial de pesos de terceros; no está afiliado ni respaldado por OpenMOSS.
- Cada archivo conserva su licencia original: Apache-2.0 en general y MIT para el modelo de lineart; conviene revisar cada componente antes de uso comercial.
- No se documentan idiomas soportados ni longitud de contexto del codificador de texto.
- No hay benchmarks publicados que permitan estimar calidad frente a otros modelos de difusión.
- El paquete está orientado a macOS con MLX y Core ML; no se indica soporte para otras plataformas.
- El tamaño de 62,2 GB exige espacio en disco considerable y descarga por grupos para no cargar todo el repositorio.
- No se especifican requisitos mínimos de memoria ni latencias, por lo que el rendimiento real en Apple Silicon debe medirse en cada equipo.
- La variante fusionada int8 ConvRot con LoRA de 4 pasos está pensada para Euler, 4 pasos y CFG 1; usarla con otros parámetros puede degradar el resultado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FiditeNemini/MossForge
- Perfil del autor: https://huggingface.co/FiditeNemini
- MOSS-Image SFT (OpenMOSS-Team): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- MOSS-Image Base (OpenMOSS-Team): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repack Comfy-Org/MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
- Tokenizador Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- LoRA 8 pasos SFT (lodestones): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- LoRA 8 pasos Base (lodestones): https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd
- LoRA 4 pasos SFT (akhaliq): https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Caption grounding 2B (ostris): https://huggingface.co/ostris/caption_grounding_2B
- WeVisOne-VL-4B (Tencent): https://huggingface.co/tencent/WeVisOne-VL-4B
- LoRAs de control MOSS-Image (thedeoxen): https://huggingface.co/collections/thedeoxen/moss-image-control-6af2cf72de45d025aae24f88
- Depth Anything V2 Small Core ML (Apple): https://huggingface.co/apple/coreml-depth-anything-v2-small
- Annotators (lllyasviel): https://huggingface.co/lllyasviel/Annotators
- Informative drawings (GitHub): https://github.com/carolineec/informative-drawings
