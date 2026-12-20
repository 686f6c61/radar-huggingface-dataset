# Comfy-Org/Comfy-Tatami

## Resumen

Comfy Tatami es un conjunto de cinco LoRA para ComfyUI que convierten una imagen de textura en mapas de material PBR: basecolor, normal, height, roughness y ambient occlusion. Lo desarrolla Comfy Org (con Alexis Rolland como autor citado) y se publica bajo licencia Apache 2.0. Cada LoRA se ha ajustado a partir de los LoRA de Marigold v2 para el modelo base Qwen-Image-Edit-2509, de modo que el pipeline reutiliza las VAEs y los embeddings de condicionamiento de Marigold v2 en lugar de introducir un backbone nuevo.

El problema que resuelve es la generacion automatica de mapas PBR coherentes a partir de una unica textura, una tarea habitual en pipelines de videojuegos, visualizacion arquitectonica y render offline. El repo pesa 29,9 GB e incluye tanto los cinco LoRA como el modelo de difusion cuantizado a int8 (`qwen_image_edit_2509_int8_convrot.safetensors`), los embeddings de condicionamiento y las VAEs necesarias. Su relevancia actual radica en que permite obtener un set PBR completo dentro de ComfyUI sin entrenar modelos propios y con una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 128) sobre el modelo de difusion Qwen-Image-Edit-2509, con VAEs y embeddings de condicionamiento de Marigold v2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Modelo base en int8 (`qwen_image_edit_2509_int8_convrot.safetensors`); LoRA entrenados sobre base en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file, LoRA, embeddings y VAE) |

## Arquitectura y entrenamiento

Comfy Tatami no es un modelo unico sino cinco adaptadores LoRA de rango 128 entrenados sobre Qwen-Image-Edit-2509 en precision de 4 bits, cada uno partiendo del LoRA correspondiente de Marigold v2 (depth Log-stage2 para AO y height, albedo para basecolor y roughness, normals para normal). El pipeline combina el modelo de difusion con las VAEs y los embeddings de condicionamiento de Marigold v2: por ejemplo, AO y height usan la VAE `marigold_v2_depth_log_stage2_vae.safetensors` y el embedding `marigold_v2_depth_conditioning.safetensors`, mientras que basecolor y roughness usan la VAE de albedo y su embedding.

El entrenamiento parte de renders cenitales de 2048 px generados en Blender, de los que se toma un recorte nativo aleatorio de 1024 px con volteos y rotaciones de 90 grados aleatorios. El dataset combina 3.543 materiales de Quixel Megascans (publicados en Fab con licencia que permite uso comercial y de IA) y 2.869 materiales de MatSynth; basecolor y AO solo usan Megascans, mientras que normal, height y roughness usan ambos. La optimizacion emplea batch size 1, learning rate 5e-5 con 100 pasos de warmup y decaimiento lineal hasta 5e-6. Las funciones de perdida combinan L1, perdida de gradiente de imagen y perdida de caracteristicas DINOv3 (peso 0,2 en todos los casos), con pesos de gradiente variables: 1,74 para AO y basecolor, 5 para height y 0,75 para normal. Los pasos de entrenamiento van de 6.000 (normal) a 13.000 (height).

## Capacidades

- Generacion de mapas PBR a partir de una textura: basecolor, normal, height, roughness y ambient occlusion.
- Estimacion de profundidad y altura en escala logaritmica normalizada por muestra (LoRA de height).
- Estimacion de normales de superficie y oclusion ambiental.
- Generacion de mapas en escala de grises (AO y roughness) y en color (basecolor).
- Integracion nativa en ComfyUI como nodos de difusion de archivo unico.
- Procesamiento de recortes de 1024 px derivados de renders de 2048 px.
- No dispone de capacidades de texto, tool calling, agentes ni vision general: es un pipeline de imagen a imagen.

## Casos de uso

- Creacion de materiales para videojuegos: a partir de una textura basecolor escaneada, el pipeline genera normal, height, roughness y AO coherentes con la misma iluminacion, listos para importar en Unreal Engine o Unity.
- Visualizacion arquitectonica y render offline: convertir texturas fotograficas de paredes, suelos o fachadas en sets PBR completos para motores como Blender Cycles o V-Ray sin modelado manual.
- Generacion de assets para comercios de materiales: producir rapidamente variantes de un material (por ejemplo, ladrillo romano o magma) con todos sus mapas para catalogos digitales.
- Prototipado rapido en pipelines de arte: sustituir el trabajo manual de derivacion de mapas en fases de concepto, dejando el ajuste fino para produccion.
- Automatizacion de bibliotecas de texturas: procesar por lotes miles de imagenes de un catalogo y generar los cinco mapas por material dentro de un flujo de ComfyUI.
- Investigacion en vision por computador: usar los LoRA como linea base para estimacion de propiedades de materiales y comparar con Marigold v2 original.
- Efectos y simulacion de terrenos: el mapa de height permite generar desplazamientos y geometria a partir de texturas planas en escenarios de agua, nieve o roca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo completo ocupa 29,9 GB; el modelo de difusion base cuantizado a int8 es el componente principal.
- VRAM estimada: no disponible de forma explicita; por el tamano del modelo int8 y el pipeline de difusion, se requiere una GPU con al menos 16-24 GB para inferencia comoda a 1024 px.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encajan GPU de gama alta como RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: previsiblemente si en RTX 4090 y modelos con 24 GB o mas; no confirmado para GPU de 8-12 GB.
- Opciones de despliegue: ComfyUI (formato diffusion-single-file), con los archivos colocados en `models/diffusion_models`, `models/embeddings`, `models/loras` y `models/vae`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy Tatami | 5 LoRA sobre Qwen-Image-Edit-2509 + Marigold v2 | no disponible | no aplica | Apache 2.0 | Hugging Face (Comfy-Org) |
| Marigold v2 | Modelo de estimacion de profundidad/normales/albedo | no disponible | no aplica | no disponible | Hugging Face (huawei-bayerlab) |
| Qwen-Image-Edit-2509 | Modelo de edicion de imagen | no disponible | no aplica | no disponible | Hugging Face (Qwen) |

Comfy Tatami se diferencia de Marigold v2 en que anade los mapas de roughness, height y AO especificos para materiales PBR y los empaqueta como LoRA listos para ComfyUI, mientras que Marigold v2 se orienta a tareas genericas de estimacion (profundidad, normales, albedo). Frente a Qwen-Image-Edit-2509, Comfy Tatami no es un modelo general de edicion sino un conjunto de adaptadores especializados en mapas de material.

## Limitaciones y advertencias

- Es un pipeline de imagen a imagen: no procesa texto ni tiene capacidades de razonamiento, codigo o agentes.
- Los LoRA estan entrenados sobre recortes de 1024 px de renders cenitales de 2048 px; texturas con perspectiva, iluminacion dura o resoluciones muy distintas pueden degradar la calidad.
- Basecolor y AO solo se entrenaron con Megascans (3.543 materiales), mientras que normal, height y roughness usan tambien MatSynth; puede haber diferencias de dominio entre mapas.
- El modelo base se distribuye cuantizado a int8 y los LoRA se entrenaron sobre una base en 4 bits, lo que puede introducir perdida de fidelidad frente a una inferencia en precision completa.
- Riesgo de alucinacion en texturas fuera de distribucion (materiales organicos, translucidos o con patrones poco frecuentes).
- La licencia Apache 2.0 cubre el repo, pero el uso de los datos de Quixel Megascans depende de la licencia de Fab/Epic Games, que segun la model card permite uso comercial y de IA.
- No hay datos publicados de benchmarks ni de requisitos exactos de VRAM, por lo que el dimensionamiento debe validarse en el entorno de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Comfy-Org/Comfy-Tatami
- Ejemplos: https://huggingface.co/Comfy-Org/Comfy-Tatami/tree/main/examples
- Marigold v2: https://huggingface.co/huawei-bayerlab/marigold-v2-0
- Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Dataset MatSynth: https://huggingface.co/datasets/gvecchio/MatSynth
- Busqueda de materiales Quixel Megascans en Fab: https://www.fab.com/search?listing_types=material&sellers=o-cbf5bbfdb340d6a839b5520cb31328&is_free=1
- Anuncio de licencia de Quixel Megascans: https://x.com/quixeltools/status/2118346475528994821?s=46
- Comfy: https://comfy.org/
- Descarga de Comfy Desktop: https://comfy.org/download
- Documentacion oficial de ComfyUI: https://docs.comfy.org/
- ComfyUI Portable para Windows: https://docs.comfy.org/installation/comfyui_portable_windows
- ComfyUI France: https://comfyui.fr/
