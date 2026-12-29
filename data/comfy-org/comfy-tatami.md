# Comfy-Org/Comfy-Tatami

## Resumen

Comfy Tatami es un conjunto de cinco LoRA para ComfyUI que convierten una imagen de textura (render cenital en alta resolucion) en mapas de material PBR: basecolor, normal, height, roughness y ambient occlusion (AO). Lo publica Comfy-Org bajo licencia Apache 2.0 y se distribuye como un unico repositorio de 29,9 GB en formato `diffusion-single-file` (safetensors) con pesos auxiliares (VAE y embeddings de condicionamiento).

Tecnicamente no es un modelo independiente, sino un fine-tuning de LoRA (rank 128) sobre los LoRA de Marigold v2 para el modelo de edicion de imagen Qwen-Image-Edit-2509. Cada mapa usa el VAE y el embedding de condicionamiento de su tarea base heredada de Marigold v2, de modo que el flujo de trabajo de dibujo de mapas se mantiene y solo se sustituye el LoRA. Esta orientado a la produccion de graficos 3D y entornos: artistas tecnicos de videojuegos, VFX y simulaciones que necesitan meter activos escaneados o texturas existentes en pipelines modernos con PBR.

Su relevancia actual se apoya en la combinacion de un entrenamiento con datos de alta calidad (Megascans y MatSynth) y una licencia permisiva (Apache 2.0) con uso comercial permitido, algo poco habitual en modelos de estimacion de materiales PBR. A fecha de actualizacion, el repositorio acumula 992.398 descargas y 489 likes, lo que indica una adopcion amplia dentro de la comunidad de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion (Marigold v2) para Qwen-Image-Edit-2509; imagen a imagen |
| Parametros totales | No disponible (repo de 29,9 GB; el LoRA es rank 128 sobre base cuantizada a 4 bits; el checkpoint de difusion `qwen_image_edit_2509_int8_convrot` viene aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion de imagen; entrada de 1024 px nativos en entrenamiento) |
| Tipos de cuantizacion | Entrenado con base de 4 bits; checkpoint del modelo de difusion suministrado en `int8_convrot` |
| Idiomas soportados | No disponibles (tarea de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos concretos del repositorio:

| Elemento | Cantidad |
|---|---|
| LoRAs | 5 (`ao`, `basecolor`, `height`, `normal`, `roughness`) |
| VAE | 3 (`albedo_vae`, `depth_log_stage2_vae`, `normals_vae`) |
| Embeddings de condicionamiento | 3 (`albedo_conditioning`, `depth_conditioning`, `normals_conditioning`) |
| Checkpoint base | 1 (`qwen_image_edit_2509_int8_convrot.safetensors`) |

## Arquitectura y entrenamiento

Cada una de las cinco LoRAs se inicializa a partir del LoRA de Marigold v2 correspondiente a su tarea base: AO y height parten del LoRA de profundidad (Log-stage2), basecolor y roughness del LoRA de albedo, y normal del LoRA de normales. El modelo de difusion subyacente es Qwen-Image-Edit-2509, una arquitectura de difusion de edicion de imagen. Las LoRAs se entrenaron con rango 128 sobre una base cuantizada a 4 bits, batch size 1 y tasa de aprendizaje 5e-5 con 100 pasos de calentamiento y decaimiento lineal hasta 5e-6.

La entrada de entrenamiento son renders cenitales de 2048 px generados en Blender, de los que se recorta una ventana aleatoria nativa de 1024 px con volteos y rotaciones de 90 grados. La composicion del dataset combina 3.543 materiales de Quixel Megascans (publicados en Fab) y 2.869 materiales de MatSynth. La basecolor y la AO se entrenaron solo con Megascans; normal, height y roughness con Megascans mas MatSynth. Las funciones de perdida combinaron L1, gradiente de imagen y una perdida de caracteristicas DINOv3 con pesos variables (por ejemplo, 1/1,74/0,2 en AO y basecolor; 1/5/0,2 en height; 1/0,75/0,2 en normal). Numero de pasos: AO 10.000, basecolor 10.000, height 13.000, normal 6.000, roughness 8.000.

## Capacidades

- Estimacion de mapas PBR a partir de una textura/imagen: basecolor, normal, height, roughness y ambient occlusion.
- Generacion de mapas individuales por tarea: cada LoRA se usa con el VAE y el embedding de condicionamiento de su tarea base de Marigold v2.
- Edicion de imagen de alta resolucion: entrenado con recortes nativos de 1024 px a partir de renders de 2048 px.
- Integracion directa en ComfyUI mediante los nodos de Marigold v2 y la sustitucion del LoRA.
- Compatibilidad con texturas con rotaciones y volteos (aumentos aplicados en entrenamiento), lo que permite mapas orientados en cualquier direccion.
- No tiene capacidades de texto, tool calling, agentes, razonamiento ni multilingues: es una tarea unicamente de imagen.

## Casos de uso

- Produccion de graficos 3D para videojuegos: a partir de una textura de escaneado o una imagen cenital, generar normal, height y roughness listos para introducir en el motor (Unreal, Unity) y evitar autorado manual.
- Reconstruccion de activos escaneados: los fotogramas o renders cenitales de un escaneo se convierten en mapas PBR coherentes para un pipeline PBR con motor de rendering.
- VFX y simulaciones: generar roughness y AO realistas para materiales de escenas de gran escala (superficies de agua, magma, muros de ladrillo) con el fin de mejorar la iluminacion basada en imagen.
- Creacion de packs de materiales en Fab o tiendas de activos: la licencia Apache 2.0 permite uso comercial, lo que encaja con publicar texturas y mapas derivados de los resultados.
- Automatizacion en ComfyUI: encadenar el flujo de Marigold v2 con las LoRAs para procesar lotes de texturas de una carpeta y exportar los cinco mapas generados por cada una.
- Materiales para Blender en produccion: generar los mapas y aplicarlos a materiales PBR en escenas de Blender; los renders de entrenamiento provienen de Blender, lo que alinea la distribucion de entrada.
- Prototipado rapido de mejoras visuales en entornos virtuales o gemelos digitales: estimar roughness/AO sin capturas fisicas para pruebas de render.
- Docencia y estudio de estimacion de materiales: el repositorio permite reproducir el pipeline (Marigold v2 + LoRA) y comparar resultados por mapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (PSNR, SSIM, LPIPS, FID ni comparativas numericas) para los cinco mapas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El checkpoint suministrado de Qwen-Image-Edit-2509 es `int8_convrot`; el repo completo ocupa 29,9 GB.
- GPU recomendadas: no disponible. Dado que es un flujo de difusion con un checkpoint int8 y modelos auxiliares (VAE, embeddings) mas LoRAs de rank 128, se recomienda GPU con suficiente VRAM para cargar el checkpoint int8 en memoria; el detalle exacto no esta documentado.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: ComfyUI (oficial), con los ficheros colocados en `models/diffusion_models`, `models/embeddings`, `models/loras` y `models/vae` segun la estructura de carpetas de la model card. Otras opciones (llama.cpp, vLLM, TGI) no aplican por ser difusion de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy Tatami (Comfy-Org) | LoRA + Marigold v2 sobre Qwen-Image-Edit-2509, 5 mapas PBR | Recortes nativos de 1024 px | No disponible | Apache 2.0 | Hugging Face, 992.398 descargas |
| Marigold v2 (huawei-bayerlab) | Modelo base de estimacion de profundidad/alb/normales y LoRAs | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Qwen-Image-Edit-2509 (Qwen) | Modelo de difusion de edicion de imagen | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Herramientas de IA para materiales PBR (alternativas genericas) | No disponible | No disponible | No disponible | No disponible | No disponible |

Confianza: la comparativa es estructural; no hay cifras de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena con Megascans y MatSynth, lo que puede sesgar los mapas hacia materiales presentes en esos datasets.
- Riesgo de alucinacion: es un modelo generativo de difusion; los mapas pueden contener detalles plausibles pero no presentes en la textura original. Se recomienda revision visual.
- Limitaciones de contexto o idioma: no tiene capacidad de texto; su resolucion de entrenamiento es de 1024 px nativos, con renders de 2048 px. El comportamiento fuera de ese rango no esta documentado.
- Restricciones de licencia: Apache 2.0 para el repositorio; los datos de entrenamiento incluyen Quixel Megascans, cuya licencia fue actualizada para permitir uso comercial y de IA segun la model card (aviso en X.com de Quixel Tools). No obstante, conviene verificar los terminos en cada uso productivo.
- Caveat importante: el repositorio no contiene un modelo autonomo; requiere el checkpoint `qwen_image_edit_2509_int8_convrot.safetensors`, los VAE y embeddings de Marigold v2 y las dependencias de ComfyUI. Cualquier error al emparejar mapa, VAE y embedding (ver tabla de la model card) degrada los resultados.
- Uso en produccion: la model card no publica benchmarks ni limite de licencia de la obra derivada; para uso comercial conviene documentar la procedencia de los materiales y los terminos de los datasets.
- No usar en produccion con resoluciones o tipos de textura fuera de la distribucion de entrenamiento sin validacion previa.

## Enlaces

- Repositorio: https://huggingface.co/Comfy-Org/Comfy-Tatami
- Modelo base Marigold v2: https://huggingface.co/huawei-bayerlab/marigold-v2-0
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Dataset MatSynth: https://huggingface.co/datasets/gvecchio/MatSynth
- Busqueda de materiales de Quixel Megascans en Fab: https://www.fab.com/search?listing_types=material&sellers=o-cbf5bbfdb340d6a839b5520cb31328&is_free=1
- Aviso de Quixel Tools sobre licencia de Megascans: https://x.com/quixeltools/status/2118346475528994821?s=46
- Ejemplos del repositorio: https://huggingface.co/Comfy-Org/Comfy-Tatami/tree/main/examples
- ComfyUI (documentacion): https://docs.comfy.org/
- Comfy (web oficial): https://comfy.org/
