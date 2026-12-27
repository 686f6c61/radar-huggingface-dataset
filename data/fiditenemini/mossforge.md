# FiditeNemini/MossForge

## Resumen
MossForge es un paquete de pesos y recursos para macOS que reúne todo lo necesario para ejecutar el modelo de generación de imágenes MOSS-Image (OpenMOSS Team) dentro de la aplicación nativa MossForge, desarrollada por FiditeNemini. No se trata de un modelo nuevo: es un espejo organizado de pesos de terceros con un manifiesto JSON (`mossforge-manifest.json`) que permite descargar grupos seleccionados y verificar la integridad de cada archivo mediante SHA-256.

El paquete se estructura según la carpeta `models/` de MossForge e incluye modelos de difusión (DiT) en bf16 para las variantes SFT y Base, un codificador de texto Qwen3.5-9B en int8 ConvRot con su tokenizador, el VAE de FLUX.2, LoRAs de aceleración (4 y 8 pasos), LoRAs de control estilo ControlNet, extractores de mapas de control (profundidad Core ML, HED, lineart) y módulos auxiliares de grounding y segmentación para la función "Find region".

Es relevante porque facilita el despliegue local en Apple Silicon (librería MLX y Core ML) de un pipeline completo de generación y edición de imágenes guiada por texto, control estructural y regiones, con todos los componentes empaquetados y versionados. El repositorio ocupa 62,2 GB e incluye tanto pesos bf16 como conversiones int8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (DiT) + codificador de texto Qwen3.5-9B + VAE FLUX.2; LoRAs de aceleración y control; módulos auxiliares de grounding y segmentación |
| Parámetros totales | No disponible (el paquete agrupa múltiples modelos; el codificador de texto es Qwen3.5-9B, el grounding es de 2B y la segmentación de 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (DiT SFT y Base), int8 ConvRot (Qwen3.5-9B y variante SFT fusionada con LoRA 4-step), Core ML F16 (Depth Anything V2 Small) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (excepto el modelo lineart: MIT) |
| Formato de pesos | safetensors (DiT, VAE, LoRA, text encoder), Core ML (`.mlpackage`), ficheros auxiliares `.mfmeta.json` y manifiesto JSON |

## Arquitectura y entrenamiento
MossForge no entrena modelos propios; empaqueta pesos de terceros para el pipeline de MOSS-Image. El componente principal es un modelo de difusión basado en DiT en dos variantes (SFT y Base) en bf16, procedentes de `Comfy-Org/MOSS-Image` como reempaquetado de `OpenMOSS-Team/MOSS-Image-SFT`. El texto se codifica con Qwen3.5-9B en int8 ConvRot y su tokenizador oficial; la decodificación al espacio de píxeles usa el VAE de FLUX.2 (`ae.safetensors`). Los LoRAs de aceleración (akhaliq 4 pasos y lodestones 8 pasos, basados en DMD) reducen el número de pasos de muestreo.

El paquete añade componentes para control y edición: LoRAs de control estilo ControlNet (canny, depth, pose, lineart, scribble, normal) de thedeoxen; extractores de mapas de control (Depth Anything V2 Small en Core ML F16, HED y lineart coarse); y módulos para "Find region" consistentes en `caption_grounding_2B` (fine-tune de Qwen3.5-2B para cajas) y `WeVisOne-VL-4B` (para contornos, con su `mask_decoder` convertido). Una de las variantes del DiT SFT fusiona el LoRA 4-step de akhaliq en fp32 y se cuantiza a int8 ConvRot para ejecutarse con Euler estándar en 4 pasos y CFG 1. No hay información sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades
- Generación de imágenes a partir de texto mediante el DiT MOSS-Image (variantes SFT y Base).
- Muestreo acelerado con LoRAs de 4 pasos (akhaliq) y 8 pasos (lodestones), incluida una variante int8 fusionada que funciona con Euler y CFG 1.
- Generación condicionada por mapas de control: canny, profundidad, pose, lineart, scribble y normal.
- Extracción local de mapas de control: profundidad mediante Depth Anything V2 Small (Core ML), HED y lineart coarse.
- Función "Find region": localización de regiones mediante cajas (caption grounding 2B) y contornos (WeVisOne-VL-4B).
- Codificación de texto con Qwen3.5-9B (int8) y tokenizador incluido.
- Ejecución en macOS sobre Apple Silicon mediante MLX y Core ML.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode.

## Casos de uso
- Generación de ilustraciones y conceptos en local en macOS: usar el DiT SFT con el LoRA de 4 pasos para obtener imágenes en cuatro pasos de muestreo, reduciendo el coste de cómputo en Apple Silicon.
- Control estructural de composición: emplear los LoRAs de control y los extractores (depth, canny, pose) para reproducir la geometría de una imagen de referencia en una generación nueva.
- Edición por regiones: combinar "Find region" (grounding 2B y WeVisOne-VL-4B) con el pipeline de difusión para seleccionar y modificar zonas concretas de una imagen existente.
- Prototipado de pipelines de difusión: el empaquetado con manifiesto y SHA-256 permite reproducir entornos de investigación con versiones fijadas de pesos y LoRAs.
- Aplicaciones de diseño asistido: generar variantes consistentes mediante control de línea o boceto (lineart, scribble) sin depender de servicios en la nube.
- Integración en la app MossForge: primera ejecución guiada que descarga solo los grupos necesarios (`essentials` por defecto, 15,5 GB) y amplía después con pesos y LoRAs adicionales en `models/`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Repositorio completo: 62,2 GB en disco; grupo `essentials` por defecto: 15,5 GB; opcionales de 10,2 GB (SFT o Base), 1,2 GB por LoRA turbo, 14,3 GB (Find region), 1,9 GB (LoRAs de control).
- VRAM/unified memory estimada para inferencia: no disponible de forma explícita; el peso del DiT bf16 ronda 10,2 GB, el codificador Qwen3.5-9B int8 y el VAE se suman al pipeline, por lo que se requiere memoria unificada amplia en Apple Silicon.
- GPUs recomendadas: Apple Silicon con MLX/Core ML (plataforma objetivo declarada). No se indican modelos concretos de chip ni cantidades mínimas de memoria.
- Compatibilidad con GPU de consumo: orientado a Apple Silicon; compatibilidad con GPUs NVIDIA no indicada en el paquete.
- Opciones de despliegue: aplicación nativa MossForge (macOS), librería MLX y Core ML. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de este tipo.
- Latencia y throughput: no disponibles; la variante int8 fusionada con LoRA 4-step y Euler CFG 1 está pensada para reducir pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos/contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MossForge (este paquete) | Paquete de recursos para MOSS-Image en macOS | 62,2 GB, múltiples componentes; varias cuantizaciones (bf16, int8, F16) | Apache-2.0 (lineart MIT) | Hugging Face (4 descargas) y GitHub del autor |
| OpenMOSS-Team/MOSS-Image-SFT y MOSS-Image-Base | Modelos base de MOSS-Image | Pesos bf16 del DiT (10,2 GB cada variante) | Apache-2.0 | Hugging Face (OpenMOSS-Team) |
| Comfy-Org/MOSS-Image | Reempaquetado para ComfyUI | DiT y text encoder en formatos de ComfyUI | Apache-2.0 | Hugging Face (Comfy-Org) |
| lodestones/MOSS-Image SFT/Base 8-steps-dmd y akhaliq/MOSS-Image-SFT-4-steps | LoRAs de aceleración | 1,2 GB cada uno | Apache-2.0 | Hugging Face |

MossForge se diferencia de los anteriores por empaquetar y versionar el conjunto para MLX/Core ML en macOS, con manifiesto y verificación SHA-256, e incluir control, grounding y segmentación. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias
- Es un espejo no oficial de pesos de terceros, no afiliado ni respaldado por OpenMOSS; la mantenibilidad depende del autor.
- Cada archivo conserva su licencia original: Apache-2.0 en general, pero el modelo de lineart (`lineart_coarse.safetensors`) es MIT, lo que debe revisarse según el uso.
- No se especifican idiomas soportados ni longitud de contexto en el repositorio; la cobertura multilingüe del pipeline depende del codificador Qwen3.5-9B, no documentada aquí.
- Riesgo de alucinación visual inherente a los modelos de difusión: las imágenes generadas pueden no reflejar fielmente la consigna sin control adicional.
- La variante int8 ConvRot y los LoRAs de 4 y 8 pasos reducen la fidelidad frente a bf16 con más pasos; conviene validar calidad antes de producción.
- Destinado a macOS con MLX y Core ML; no está documentado para despliegue en Linux, CUDA u otros entornos.
- Los módulos auxiliares (grounding, segmentación, extractores de control) añaden memoria y complejidad al pipeline; el grupo Find region por sí solo ocupa 14,3 GB.
- Sin benchmarks públicos en la información disponible; no hay valores de latencia, throughput ni calidad comprobables.

## Enlaces
- Hugging Face (repo principal): https://huggingface.co/FiditeNemini/MossForge
- GitHub de MossForge: https://github.com/FiditeNemini/MossForge
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Reempaquetado Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Tokenizador Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- LoRA 8 pasos SFT (lodestones): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- LoRA 8 pasos Base (lodestones): https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd
- LoRA 4 pasos SFT (akhaliq): https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Caption grounding 2B: https://huggingface.co/ostris/caption_grounding_2B
- WeVisOne-VL-4B: https://huggingface.co/tencent/WeVisOne-VL-4B
- Colección de LoRAs de control de MOSS-Image (thedeoxen): https://huggingface.co/collections/thedeoxen/moss-image-control-6af2cf72de45d025aae24f88
- Depth Anything V2 Small Core ML (apple): https://huggingface.co/apple/coreml-depth-anything-v2-small
- Annotators de lllyasviel (HED y lineart): https://huggingface.co/lllyasviel/Annotators
- Repositorio informative-drawings: https://github.com/carolineec/informative-drawings
