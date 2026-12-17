# Comfy-Org/Comfy-Tatami

## Resumen

Comfy Tatami es un conjunto de cinco LoRA para el modelo de difusion Qwen-Image-Edit-2509, desarrollado por Comfy-Org y afinado a partir de los LoRA de Marigold v2. Su funcion es convertir una imagen de textura en mapas de material PBR: basecolor, normal, height, roughness y ambient occlusion (AO). Cada mapa dispone de su propio LoRA, que se usa en lugar del LoRA de Marigold v2 de la tarea base correspondiente, junto con el VAE y el embedding de condicionamiento de esa tarea.

El modelo resuelve un problema concreto del pipeline de creacion de materiales 3D: derivar de forma automatica mapas PBR coherentes a partir de una textura, lo que acelera la produccion de assets para videojuegos, renderizado y diseno de producto. Es relevante porque se integra directamente en ComfyUI como archivos safetensors de un solo fichero y porque el entrenamiento se realizo sobre un corpus amplio de materiales reales (Megascans y MatSynth), con licencia Apache 2.0.

El repositorio tiene un tamano de 29,9 GB e incluye los cinco LoRA, los embeddings de condicionamiento, los VAE de Marigold v2 y el modelo de difusion base en cuantizacion int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion Qwen-Image-Edit-2509 (base Marigold v2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | int8 (modelo base `qwen_image_edit_2509_int8_convrot.safetensors`); LoRA en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |
| Tamano del repo | 29,9 GB |
| Rango LoRA | 128 |
| Resolucion de entrenamiento | crops nativos de 1024 px sobre renders de 2048 px |
| Modelo base | huawei-bayerlab/marigold-v2-0, Qwen/Qwen-Image-Edit-2509 |

## Arquitectura y entrenamiento

Comfy Tatami no es un modelo autonomo, sino un conjunto de cinco adaptadores LoRA de rango 128 entrenados sobre el modelo base Qwen-Image-Edit-2509 en cuantizacion de 4 bits. Cada LoRA parte del LoRA publicado de Marigold v2 para su tarea base: el LoRA de profundidad (Log-stage2) para AO y height, el LoRA de albedo para basecolor y roughness, y el LoRA de normales para normal. La inferencia requiere emparejar cada LoRA con el VAE y el embedding de condicionamiento de su tarea.

El entrenamiento uso crops aleatorios nativos de 1024 px extraidos de renders cenitales de 2048 px generados en Blender, con volteos y rotaciones de 90 grados aleatorios. El dataset combina 3.543 materiales de Quixel Megascans y 2.869 materiales de MatSynth; basecolor y AO se entrenaron solo con Megascans, mientras que normal, height y roughness usaron ambos corpus. La optimizacion empleo batch size 1, learning rate 5e-5 con 100 pasos de warmup y decaimiento lineal hasta 5e-6. Las funciones de perdida combinan L1, perdida de gradiente de imagen y perdida de caracteristicas DINOv3 (peso 0,2 en todos los casos), con pesos especificos por mapa: AO y basecolor con L1 (1) y gradiente (1,74); height con L1 (1) y gradiente (5); normal con L1 (1) y gradiente (0,75); roughness con la misma configuracion que basecolor. Los pasos de entrenamiento fueron 10.000 para AO y basecolor, 13.000 para height, 6.000 para normal y 8.000 para roughness.

## Capacidades

- Generacion de mapas PBR a partir de una textura: basecolor, normal, height, roughness y ambient occlusion.
- Estimacion de profundidad y normales mediante los LoRA de Marigold v2 subyacentes.
- Integracion nativa en ComfyUI como archivos diffusion-single-file.
- Procesamiento de texturas con resolucion de entrenamiento de 1024 px (crops de renders de 2048 px).
- Ejecucion de cada mapa de forma independiente seleccionando el LoRA, el VAE y el embedding correspondientes.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo de difusion de imagen.

## Casos de uso

- Produccion de materiales para videojuegos: a partir de una textura de escaneo o render se generan los cinco mapas PBR en un solo flujo de ComfyUI, reduciendo el trabajo manual de autoría de materiales en motores como Unreal o Unity.
- Renderizado arquitectonico y visualizacion de producto: el mapa de normales y el de roughness permiten obtener respuestas de iluminacion realistas sin modelar cada superficie a mano.
- Conversion de texturas 2D a activos 3D listos para motor: el pipeline de cinco LoRA cubre el conjunto completo de mapas que exige un material estandar, evitando herramientas externas.
- Prototipado rapido de assets en estudios pequenos: con renders cenitales de Blender como entrada, el modelo produce mapas coherentes con la iluminacion del render original.
- Automatizacion de bibliotecas de materiales: procesar por lotes cientos de texturas de Megascans o MatSynth para poblar un catalogo PBR normalizado.
- Investigacion en vision por computador: el modelo sirve como referencia para evaluar estimacion de albedo, normales y profundidad con los LoRA de Marigold v2 y el backbone Qwen-Image-Edit-2509.
- Edicion de materiales existentes: al estar basado en Qwen-Image-Edit-2509, el flujo permite partir de una textura y regenerar mapas concretos (por ejemplo, solo roughness o solo AO) sin rehacer el resto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base se distribuye en int8 (`qwen_image_edit_2509_int8_convrot.safetensors`) y los LoRA se entrenaron sobre una base en 4 bits, lo que sugiere que la inferencia es viable en GPU de consumo con cuantizacion, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el repo ocupa 29,9 GB en disco, aunque la inferencia solo carga el modelo base int8, los LoRA y los VAE necesarios para cada mapa.
- Opciones de despliegue: ComfyUI (Comfy Desktop, ComfyUI Portable para Windows y Comfy Cloud), con los ficheros colocados en `models/diffusion_models`, `models/embeddings`, `models/loras` y `models/vae`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy Tatami | 5 LoRA sobre Qwen-Image-Edit-2509 (base Marigold v2) | no disponible | no aplica | apache-2.0 | Hugging Face, ComfyUI |
| Marigold v2 | Modelo de estimacion de profundidad/normales/albedo | no disponible | no aplica | no disponible | Hugging Face (huawei-bayerlab) |
| Qwen-Image-Edit-2509 | Modelo de edicion de imagen | no disponible | no aplica | no disponible | Hugging Face (Qwen) |

La comparativa se limita a los modelos base citados en la model card; no se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un conjunto de LoRA, no un modelo autonomo: requiere Qwen-Image-Edit-2509, los VAE de Marigold v2 y los embeddings de condicionamiento para funcionar.
- La resolucion de entrenamiento es de 1024 px sobre crops de renders de 2048 px; no hay datos sobre el comportamiento con texturas de mayor resolucion o con imagenes que no sean renders cenitales.
- No se han publicado benchmarks que permitan evaluar la calidad de los mapas generados frente a alternativas.
- El dataset de entrenamiento procede de Megascans y MatSynth; el sesgo hacia esos tipos de materiales puede afectar a texturas atipicas.
- La licencia Apache 2.0 del repositorio no cubre necesariamente los modelos base (Marigold v2 y Qwen-Image-Edit-2509), cuyas condiciones deben verificarse por separado antes de uso comercial.
- El uso comercial de los materiales de Quixel Megascans esta permitido segun la model card (Epic Games actualizo la licencia para permitir uso comercial y de IA), pero conviene confirmar los terminos vigentes.
- No dispone de capacidades de texto, razonamiento ni agentes; su ambito es exclusivamente la generacion de mapas PBR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/Comfy-Tatami
- Ejemplos: https://huggingface.co/Comfy-Org/Comfy-Tatami/tree/main/examples
- Marigold v2: https://huggingface.co/huawei-bayerlab/marigold-v2-0
- Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Dataset MatSynth: https://huggingface.co/datasets/gvecchio/MatSynth
- Busqueda de materiales gratuitos de Quixel Megascans en Fab: https://www.fab.com/search?listing_types=material&sellers=o-cbf5bbfdb340d6a839b5520cb31328&is_free=1
- Comfy: https://comfy.org/
- Descarga de Comfy Desktop: https://comfy.org/download
- Documentacion oficial de ComfyUI: https://docs.comfy.org/
- ComfyUI Portable para Windows: https://docs.comfy.org/installation/comfyui_portable_windows
- Comunidad francófona de ComfyUI: https://comfyui.fr/
