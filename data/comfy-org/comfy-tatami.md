# Comfy-Org/Comfy-Tatami

## Resumen

Comfy Tatami es un conjunto de cinco LoRAs para Qwen-Image-Edit-2509, desarrollado por Comfy Org (con Alexis Rolland como autor principal), que convierte una imagen de textura en mapas de material PBR: basecolor, normal, height, roughness y ambient occlusion (AO). Cada LoRA se ha afinado a partir del LoRA correspondiente de Marigold v2 (huawei-bayerlab/marigold-v2-0), reutilizando el VAE y el condicionamiento de embeddings de su tarea base.

El modelo resuelve un problema concreto en pipelines de gráficos 3D y videojuegos: la generación automática de mapas PBR coherentes a partir de una única textura de entrada, sin necesidad de herramientas de autoría manual. Es relevante ahora porque el pipeline image-to-image de Qwen-Image-Edit-2509 combinado con los LoRAs de Marigold v2 permite estimar propiedades físicas de materiales con un coste de inferencia reducido y con licencia Apache 2.0, y porque el dataset de entrenamiento incluye materiales de Quixel Megascans cuya licencia se ha actualizado para permitir uso comercial y de IA.

El repositorio ocupa 29,9 GB e incluye el modelo de difusión base en formato int8 (`qwen_image_edit_2509_int8_convrot.safetensors`), los cinco LoRAs, los embeddings de condicionamiento y los VAE de Marigold v2. La librería de destino es `diffusion-single-file` y el pipeline es `image-to-image`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (image-to-image) sobre Qwen-Image-Edit-2509 con LoRAs de Marigold v2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | int8 (modelo base `qwen_image_edit_2509_int8_convrot.safetensors`); LoRAs en safetensors |
| Idiomas soportados | no disponible (modelo de imagen; sin texto de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusion-single-file, LoRAs, embeddings y VAE) |
| Tamano del repo | 29,9 GB |
| Pipeline | image-to-image |
| Modelo base | huawei-bayerlab/marigold-v2-0, Qwen/Qwen-Image-Edit-2509 |
| Descargas | 597.470 |
| Likes | 364 |

## Arquitectura y entrenamiento

Comfy Tatami no es un modelo único sino un conjunto de cinco LoRAs (rango 128) que se aplican sobre el modelo de difusión Qwen-Image-Edit-2509 en su variante int8. Cada LoRA parte del LoRA publicado de Marigold v2 para su tarea base: AO y height parten del LoRA de depth (Log-stage2), basecolor y roughness del LoRA de albedo, y normal del LoRA de normals. Cada tarea utiliza su VAE y su embedding de condicionamiento correspondientes, según la tabla del model card.

El entrenamiento se realizó sobre renders cenitales de 2048 px de cada material generados en Blender, con recortes aleatorios nativos de 1024 px, volteos y rotaciones de 90°. El dataset combina 3.543 materiales de Quixel Megascans y 2.869 materiales de MatSynth (gvecchio/MatSynth). La optimización usó batch size 1, learning rate 5e-5 con 100 pasos de warmup y decaimiento lineal hasta 5e-6, sobre el modelo base cuantizado a 4 bits. Las funciones de pérdida combinan L1, gradiente de imagen y pérdida de características de DINOv3 (peso 0,2 en todas las tareas). El número de pasos varía por mapa: 10.000 para AO y basecolor, 13.000 para height, 6.000 para normal y 8.000 para roughness. Height se entrena sobre log-height normalizado por muestra, con peso de gradiente 5; normal usa peso de gradiente 0,75; el resto, 1,74.

## Capacidades

- Generación de mapas PBR a partir de una textura de entrada: basecolor, normal, height, roughness y ambient occlusion.
- Procesamiento image-to-image dentro de ComfyUI mediante el pipeline de Qwen-Image-Edit-2509.
- Estimación de profundidad y normales heredada de los LoRAs de Marigold v2 (tareas base de depth y normals).
- Estimación de albedo heredada del LoRA de albedo de Marigold v2.
- Integración con flujos de trabajo de ComfyUI mediante carpetas estándar (`diffusion_models`, `embeddings`, `loras`, `vae`).
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo de imagen.

## Casos de uso

- Generación automática de materiales PBR para videojuegos: a partir de una textura de entrada se obtienen los cinco mapas necesarios para un shader PBR estándar, reduciendo el trabajo manual de autoría en motores como Unreal o Unity.
- Pipelines de asset production en estudios 3D: el conjunto de LoRAs se integra en ComfyUI para procesar lotes de texturas y producir mapas normal, height, roughness y AO de forma consistente.
- Reconstrucción de materiales a partir de fotografías: una textura capturada con cámara o escaneada se convierte en un conjunto de mapas PBR utilizables en renders offline.
- Prototipado rápido de entornos virtuales: para escenas de arquitectura o visualización, se generan materiales coherentes sin pasar por herramientas de autoría.
- Enriquecimiento de datasets de materiales: los LoRAs permiten derivar mapas PBR de texturas existentes para entrenar otros modelos o para aumentar datasets de gráficos.
- Flujos de conversión de assets heredados: texturas basecolor de baja calidad pueden completarse con height, normal y roughness estimados para su uso en motores modernos.
- Investigación en estimación de propiedades físicas: los LoRAs de Marigold v2 y sus derivados sirven como base para experimentos de estimación de albedo, profundidad y normales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base se distribuye en int8 y el repositorio completo ocupa 29,9 GB, por lo que se requiere una GPU con al menos 16-24 GB de VRAM para cargar el modelo de difusión int8 junto con los VAE y embeddings.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo base (Qwen-Image-Edit-2509 en int8) se recomiendan GPUs de gama alta (A100, H100, RTX 4090 o similares).
- Cabe en GPU consumer: no confirmado; el modelo base int8 y los VAE adicionales hacen probable que requiera GPUs con 24 GB o más.
- Opciones de despliegue: ComfyUI (librería `diffusion-single-file`), con carpetas específicas para `diffusion_models`, `embeddings`, `loras` y `vae`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy Tatami | LoRAs sobre Qwen-Image-Edit-2509 | no disponible | no aplica (imagen) | apache-2.0 | Hugging Face, 597.470 descargas |
| Marigold v2 (huawei-bayerlab) | Modelo base de estimación de profundidad/normales/albedo | no disponible | no aplica (imagen) | no disponible en la información | Hugging Face |
| Qwen-Image-Edit-2509 | Modelo de edición de imagen | no disponible | no aplica (imagen) | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros detallados de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en texturas de materiales; no es un modelo de propósito general de generación de imagen.
- El entrenamiento se realizó sobre renders cenitales de 2048 px con recortes de 1024 px; el rendimiento en texturas con perspectivas o resoluciones muy distintas puede degradarse.
- Los LoRAs de basecolor y AO se entrenaron solo con Megascans (3.543 materiales), mientras que normal, height y roughness incluyen también MatSynth (2.869 materiales); puede haber diferencias de calidad entre mapas.
- La licencia Apache 2.0 del repositorio no cubre necesariamente los modelos base (Qwen-Image-Edit-2509 y Marigold v2), cuyas licencias deben verificarse por separado antes de uso comercial.
- El dataset de Quixel Megascans se usa bajo la licencia actualizada de Epic Games que permite uso comercial y de IA; conviene confirmar los términos vigentes.
- Riesgo de alucinación en mapas estimados: los mapas height, normal y roughness son predicciones, no medidas físicas, y pueden contener artefactos.
- No se han publicado benchmarks que permitan comparar la calidad de los mapas generados frente a alternativas.
- El repositorio requiere descargar el modelo base int8 y los VAE de Marigold v2, lo que implica un consumo de almacenamiento y VRAM considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Comfy-Org/Comfy-Tatami
- Ejemplos: https://huggingface.co/Comfy-Org/Comfy-Tatami/tree/main/examples
- Marigold v2: https://huggingface.co/huawei-bayerlab/marigold-v2-0
- Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Dataset MatSynth: https://huggingface.co/datasets/gvecchio/MatSynth
- Quixel Megascans en Fab: https://www.fab.com/search?listing_types=material&sellers=o-cbf5bbfdb340d6a839b5520cb31328&is_free=1
- Comfy Org: https://comfy.org/
- ComfyUI (GitHub): https://github.com/Comfy-Org/ComfyUI
- Descarga de Comfy Desktop: https://comfy.org/download
- Comfy Cloud: https://wbd.comfy.org/
