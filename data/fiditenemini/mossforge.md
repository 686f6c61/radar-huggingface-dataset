# FiditeNemini/MossForge

## Resumen

MossForge es un paquete de pesos y utilidades para macOS que reúne todo lo necesario para ejecutar el modelo de difusión MOSS-Image (desarrollado originalmente por OpenMOSS-Team) dentro de la aplicación nativa MossForge. No es un modelo nuevo, sino un espejo curado de pesos de terceros (MOSS-Image SFT y Base, text encoder Qwen3.5-9B, VAE FLUX.2, LoRAs turbo, LoRA destripe, LoRAs de control, y modelos auxiliares de grounding y segmentación) organizado según la estructura de carpeta `models/` que espera la aplicación.

El paquete resuelve un problema práctico: la instalación manual de un pipeline de difusión moderno (DiT + text encoder + VAE + LoRA + extractores de mapas de control + modelos de segmentación) es compleja y propensa a errores de nombres y versiones. MossForge lo simplifica con un archivo `mossforge-manifest.json` que permite descargar grupos opcionales de pesos y verificar el SHA-256 de cada archivo. El grupo `essentials` (15,5 GB) basta para generar imágenes en 4 pasos con la variante Turbo.

Es relevante ahora porque el parque de Apple Silicon (M2/M3/M4) puede ejecutar pipelines de difusión de alta calidad de forma local mediante MLX y Core ML, y este paquete ofrece una vía reproducible y verificada para hacerlo. El repositorio ocupa 62,8 GB en total, incluyendo todos los grupos opcionales, y está distribuido bajo licencias permisivas (Apache-2.0 en su mayoría, MIT para el modelo de lineart).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión DiT (transformer de difusión) con text encoder Qwen3.5-9B y VAE FLUX.2; paquete de pesos para la app MossForge (MLX/Core ML) |
| Parámetros totales | No disponible (el paquete contiene múltiples modelos: DiT MOSS-Image SFT/Base bf16 ~10,2 GB cada uno, text encoder Qwen3.5-9B int8 ConvRot, VAE, LoRAs y modelos auxiliares) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 ConvRot (text encoder), bf16 (DiT y LoRAs), f16 (Depth Anything V2 Small para Core ML), safetensors de precisión variada en controlnets y segmentación |
| Idiomas soportados | No disponibles (modelo de generación de imágenes; el text encoder Qwen3.5-9B soporta múltiples idiomas) |
| Licencia | Apache-2.0 (mayoría de archivos); MIT para el modelo de lineart |
| Formato de pesos | safetensors, .mlpackage (Core ML), .mfmeta.json (sidecars de MossForge), tokenizer de Qwen3.5-9B |

## Arquitectura y entrenamiento

MOSS-Image es un modelo de difusión basado en transformer de difusión (DiT) para generación de imágenes, con un pipeline que combina un codificador de texto Qwen3.5-9B (cuantizado a int8 ConvRot en este paquete), un VAE FLUX.2 (`flux2-vae.safetensors`) y el modelo de difusión principal en dos variantes: SFT y Base, ambas en bf16.

El paquete MossForge no entrena modelos propios, pero sí fusiona y cuantiza algunos pesos: por ejemplo, el LoRA turbo de akhaliq (v2.0, 4 pasos) se fusiona en el SFT bf16 en fp32 y después se convierte a int8 ConvRot, produciendo un modelo que funciona con el sampler Euler estándar en 4 pasos con CFG 1. El resto de pesos (LoRAs de lodestones 8 pasos DMD, destripe de nynxz, student turbo de VisualInference, LoRAs de control de thedeoxen) se mantiene sin cambios respecto a sus fuentes originales.

Los datos de entrenamiento del MOSS-Image original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Sí se documentan innovaciones prácticas del paquete: perfiles de paso (4 steps Turbo, perfil de alta calidad de 15 pasos que combina un LoRA student con el modelo SFT completo, y 50 pasos completos), y una técnica de eliminación de rayas verticales (destripe) aplicada como LoRA de 2 MB que reduce las rayas un 36–93% en paisajes lisos en pruebas del autor.

## Capacidades

- Generación de imágenes texto-a-imagen con el pipeline MOSS-Image (SFT y Base) en resoluciones como 1024×1024.
- Generación rápida en 4 pasos mediante el LoRA Turbo de akhaliq (fusionado en el modelo int8 ConvRot) o el perfil de alta calidad de 15 pasos con el LoRA student de VisualInference.
- Eliminación de rayas verticales (destripe) con el LoRA de nynxz, activada por defecto en los modelos SFT estándar dentro de MossForge.
- Condicionamiento por mapas de control (ControlNet-style): LoRAs para canny, depth, pose, lineart, scribble y normal; extractores incluidos (Depth Anything V2 Small en Core ML, HED, lineart).
- Localización de regiones ("Find region"): grounding con `caption_grounding_2B` (fine-tune de Qwen3.5-2B) para cajas delimitadoras y segmentación con `WeVisOne-VL-4B` (de Tencent) para contornos.
- Edición de imágenes limitada: el perfil de alta calidad no puede editar imágenes; el grupo `find-region` habilita la funcionalidad de edición/región.
- Gestión de pesos: descarga de grupos opcionales con verificación SHA-256 mediante `mossforge-manifest.json`.
- Soporte de LoRAs adicionales: MossForge detecta automáticamente pesos y LoRAs añadidos manualmente a `models/`.

## Casos de uso

- Generación local de imágenes en macOS: un desarrollador o creativo con un Mac con Apple Silicon instala MossForge, descarga el grupo `essentials` (15,5 GB) y genera imágenes en 4 pasos sin depender de servicios en la nube; el paquete incluye la estructura y los sidecars que la app espera.
- Prototipado de pipelines de control: para probar mapas de profundidad, pose o bordes, se instalan los LoRAs de control (1,9 GB) y los extractores (Depth Anything V2 Small en Core ML, HED, lineart), permitiendo experimentar con condicionamiento espacial de forma local y reproducible.
- Limpieza de imágenes generadas: para producciones donde aparecen rayas verticales en cielos, paredes o fondos de estudio, el LoRA destripe (2 MB) las reduce un 36–93% sin coste visible en tiempo de inferencia; resulta adecuado porque es un ajuste de solo 2 MB aplicado por defecto a los modelos SFT.
- Edición y segmentación por regiones: con el grupo `find-region` (14,3 GB), que incluye `caption_grounding_2B` y `WeVisOne-VL-4B`, se pueden generar cajas y máscaras para editar regiones concretas de una imagen; es la base para flujos de inpainting o selección de objetos.
- Automatización de flujos de trabajo en CI o scripts: el formato de manifiesto con verificación SHA-256 permite construir instalaciones reproducibles de pesos en máquinas de desarrollo, útil para equipos que necesitan entornos de generación de imágenes idénticos y auditables.
- Evaluación comparativa de variantes (SFT vs. Base, Turbo vs. 15 pasos vs. 50 pasos): los distintos grupos permiten medir calidad y latencia; por ejemplo, un 1024×1024 tarda unos 40 s con el perfil de alta calidad en un M2 Ultra (incluyendo carga), frente a 16 s con el Turbo y más de 3 minutos con 50 pasos, según las pruebas del autor.
- Aplicaciones de diseño y contenido visual en local sin subir datos a terceros: la combinación de DiT bf16, VAE FLUX.2 y text encoder cuantizado permite generar imágenes de forma privada en un equipo macOS, con la ventaja de que todos los componentes tienen licencias Apache-2.0 o MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las únicas métricas cualitativas del autor son: reducción de rayas del 36–93% (cinco de seis escenas al menos al 67%) con el LoRA destripe; y tiempos de generación en un M2 Ultra de aproximadamente 40 s para 1024×1024 con el perfil de 15 pasos (incluyendo carga), 16 s con el Turbo y más de 3 minutos con 50 pasos.

## Requisitos de hardware

- VRAM/unified memory estimada: el grupo `essentials` ocupa 15,5 GB en disco; el modelo DiT bf16 son 10,2 GB, el text encoder Qwen3.5-9B int8 ConvRot y el VAE FLUX.2 completan el conjunto. En Apple Silicon se comparte memoria unificada, por lo que se recomienda al menos 16–18 GB de memoria unificada para las variantes bf16 y algo menos si se usa el perfil int8 ConvRot fusionado.
- GPU recomendadas: Apple Silicon M2 Ultra (medidos los tiempos citados); no se especifican GPU NVIDIA en la información disponible, ya que el paquete está orientado a MLX/Core ML en macOS.
- ¿Cabe en GPU consumer? Sí, en equipos Apple Silicon con suficiente memoria unificada; no hay dato para GPU NVIDIA discrete.
- Opciones de despliegue: la aplicación nativa MossForge para macOS (motor MLX); el repositorio indica compatibilidad con el repack `Comfy-Org/MOSS-Image`, lo que sugiere uso también en ComfyUI, aunque no se documenta explícitamente.
- Latencia y throughput: en M2 Ultra, 16 s (Turbo 4 pasos), ~40 s (perfil 15 pasos, incluyendo carga) y >3 minutos (50 pasos) para 1024×1024.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de difusión (por ejemplo, FLUX.1, SDXL o familia Qwen-Image), y no hay benchmarks que permitan una tabla comparativa rigurosa.

## Limitaciones y advertencias

- Calidad de SFT 4 pasos: el modo Turbo puede producir texturas repetidas, según las pruebas del autor; para evitarlo existe el perfil de alta calidad de 15 pasos (0,6 GB adicionales más el SFT bf16).
- Rayas verticales: MOSS-Image SFT deja rayas verticales tenues en zonas lisas (cielos, paredes, fondos) que se ven más al aclarar o graduar el color; se mitigan con el LoRA destripe, pero no se eliminan completamente.
- Perfil de alta calidad limitado: no puede editar imágenes y no mostró ganancias claras sobre modelos fusionados (merged), según el autor.
- Dependencia de la app MossForge: el paquete está diseñado para la app MossForge (versión 0.2.28 o posterior para el destripe y el perfil HQ). Sin esa aplicación, los sidecars `.mfmeta.json` y el manifiesto son menos útiles, aunque los pesos son safetensors estándar.
- Licencias: la mayoría de archivos son Apache-2.0, salvo el modelo de lineart (MIT). Es imprescindible revisar la procedencia de cada grupo si se redistribuye; el propio README indica que cada archivo conserva su licencia original.
- Idiomas y sesgos del text encoder: no se detallan los idiomas soportados por Qwen3.5-9B en este paquete ni se documentan sesgos; al tratarse de un modelo de generación de imágenes, la alucinación se manifiesta como artefactos visuales o fidelidad baja al prompt, no como texto inventado.
- Repositorio de terceros con pocas descargas (10) y sin validación independiente de los resultados del autor: los tiempos y porcentajes de mejora son afirmaciones de la model card, no benchmarks verificados.
- Tamaño: 62,8 GB totales si se descargan todos los grupos; requiere planificación de espacio en disco y ancho de banda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FiditeNemini/MossForge
- Código de MossForge: https://github.com/FiditeNemini/MossForge
- Modelo base MOSS-Image SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repack de Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Text encoder Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- LoRA turbo 8 pasos SFT (lodestones): https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
- LoRA turbo 8 pasos Base (lodestones): https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd
- LoRA destripe (nynxz): https://huggingface.co/nynxz/MOSS-Image
- LoRA student turbo (VisualInference): https://huggingface.co/VisualInference/MOSS-Image-SFT-Turbo-MLX
- LoRA 4 pasos (akhaliq): https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Grounding caption (ostris): https://huggingface.co/ostris/caption_grounding_2B
- Segmentación WeVisOne-VL-4B (Tencent): https://huggingface.co/tencent/WeVisOne-VL-4B
- LoRAs de control (thedeoxen): https://huggingface.co/collections/thedeoxen/moss-image-control-6af2cf72de45d025aae24f88
- Depth Anything V2 Small para Core ML (apple): https://huggingface.co/apple/coreml-depth-anything-v2-small
- ControlNetHED (lllyasviel, referenciado en la model card): https://github.com/lllyasviel/ControlNet
