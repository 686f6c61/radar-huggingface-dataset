# lvladikov/ComfyUI-Nodes-and-Workflows

## Resumen

ComfyUI Nodes and Workflows es una coleccion de workflows y nodos personalizados para ComfyUI, publicada por el usuario lvladikov bajo licencia Apache 2.0. No se trata de un modelo de lenguaje en si, sino de un paquete de aplicaciones y nodos (denominado LVNodes) que orquestan distintos modelos generativos dentro de ComfyUI: generacion de imagen (Krea 2, Z-Image, Kandinsky ImageSR, DFlow), generacion de musica (MiniMax Music 3), descripcion de imagenes (Image2Text con Qwen3-VL) y chat multi-turno con modelos de lenguaje (LLM Chat).

El repositorio se distribuye a traves de la libreria MLX y esta orientado a ejecutar modelos de lenguaje en Apple Silicon dentro de ComfyUI, ademas de ofrecer ediciones para Comfy Cloud y ComfyUI local con PyTorch. La propuesta principal es unificar en un mismo proyecto nodos compartidos para distintos modelos, con vistas de aplicacion simplificadas y grafos completos accesibles.

La relevancia actual del proyecto radica en su enfoque practico: permite ejecutar modelos de lenguaje y vision-lenguaje sobre MLX en Mac con aceleracion notable frente a la ruta nativa de ComfyUI, admite modelos de mezcla de expertos que ComfyUI no puede ejecutar y ofrece flujos de trabajo listos para produccion de imagen y musica. El tamano del repositorio es de 0.0 GB y no se especifican parametros, contexto ni arquitectura de un modelo concreto, ya que agrega multiples modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agregador de workflows y nodos para multiples modelos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int6, int4, bf16 (segun la model card, para los modelos de lenguaje cargados via MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo contiene workflows y nodos; los pesos pertenecen a los modelos referenciados) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia. Es un conjunto de nodos personalizados (LVNodes) y workflows para ComfyUI que integran modelos de terceros: Krea 2 (Turbo y Raw), Z-Image (Turbo y Base), MiniMax Music 3, Kandinsky ImageSR 2.0 (version podada a 2.7B y version oficial de 4.5B), DFlow 2B con LoRA de destilacion en 4 pasos, SeedVR2 1.4B y Qwen3-VL para Image2Text. La capa de ejecucion de modelos de lenguaje se apoya en MLX (mlx-lm y mlx-vlm) para Apple Silicon.

No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el autor no entrena modelos base. La innovacion tecnica destacable es la integracion de ComfyUI con MLX: los nodos Load CLIP y Generate Text de ComfyUI pueden ejecutarse sobre MLX sin modificar el workflow, incluyendo imagenes y archivos int8/int6/int4 que ComfyUI reconstruiria capa por capa o no podria ejecutar en GPUs de Apple. El nodo Load LLM (MLX) admite carpetas de modelos de mlx-vlm o mlx-lm, incluidos modelos de mezcla de expertos.

## Capacidades

- Generacion de texto e inferencia de modelos de lenguaje dentro de ComfyUI mediante MLX en Mac.
- Chat multi-turno con respuestas en streaming, formato Markdown y diagramas Mermaid.
- Soporte de vision: imagenes pegadas permanecen en la conversacion para modelos con capacidad visual.
- Descripcion de imagenes (Image2Text) con Qwen3-VL, generando prompts reutilizables para text-to-image.
- Generacion de imagen con Krea 2 (Turbo de 4 pasos y Raw sin destilar) y Z-Image (Turbo y Base).
- Generacion de musica completa con voces y letras, o instrumentales, mediante MiniMax Music 3.
- Upscaling con Kandinsky ImageSR (x2 y x4 en una pasada por tile) y SeedVR2 1.4B.
- Upscalers sin modelo (ICBI, Lanczos) para Krea 2 y Z-Image.
- Soporte de modelos de mezcla de expertos (por ejemplo, Qwen3.6-35B-A3B) que ComfyUI no puede ejecutar.
- Expansión de snippets (`*tm topic`) a prompts completos y herramientas web (noticias, busqueda, paginas, imagenes, videos, meteorologia) con confirmacion previa.

## Casos de uso

- Chat asistente local en Mac: el nodo LLM Chat mantiene el modelo y el contexto de cada conversacion cargados, de modo que una pregunta de seguimiento empieza en una fraccion de segundo, adecuado para prototipado rapido sin salir de ComfyUI.
- Generacion de imagenes por lotes: los workflows de Krea 2 Turbo (4 pasos) permiten producir imagenes rapidamente en Comfy Cloud, ComfyUI local o Apple MLX, con un conmutador de modelo que carga solo el elegido.
- Creacion de musica con letra: MiniMax Music 3 permite describir una cancion en lenguaje natural ("una cancion animada sobre una chica bailando bajo la lluvia") y el Prompt LLM genera titulo, estilo, duracion, caption estructurado y letra; tambien admite caption y letra propios.
- Descripcion de imagenes para reutilizar como prompt: Image2Text con Qwen3-VL describe cualquier imagen con detalle suficiente para reutilizar la respuesta como prompt de text-to-image, unas 3 veces mas rapido en Mac.
- Upscaling de imagenes generadas: Kandinsky ImageSR 2.7B podado o SeedVR2 1.4B permiten reescalar x2 y x4 con menor consumo de VRAM (2.17 GB en int8, unos 2 GB menos) en GPUs con recursos limitados.
- Ejecucion de modelos de lenguaje en Apple Silicon: modelos como Qwen3.8 27B int4 a 24 tokens/s o Gemma 4 E4B a 66 tokens/s (frente a 1.6 de la ruta nativa de ComfyUI) hacen viable el uso interactivo en Mac.
- Automatizacion de flujos de imagen con LoRA destilada: DFlow 2B con la LoRA de 4 pasos reduce de 100 pasadas de modelo a 4 por imagen, util para iteracion rapida en pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta cifras de rendimiento de inferencia en Apple MLX:

| Modelo y configuracion | Throughput (tokens/s) | Notas |
|---|---|---|
| Qwen3.8 27B int4 | 24 | Via MLX en Mac |
| Gemma 4 E4B | 66 | Ruta nativa de ComfyUI: 1.6 tokens/s |
| Qwen3.6-35B-A3B (MoE) | 82 | Modelo que ComfyUI no puede ejecutar |
| Kandinsky ImageSR int8 | hasta 2x mas rapido | En ComfyUI v0.16 o posterior |

## Requisitos de hardware

- VRAM estimada: no disponible de forma general; Kandinsky ImageSR int8 requiere 2.17 GB (unos 2 GB menos que la version completa).
- GPU recomendadas: NVIDIA (CUDA) para los nodos PyTorch; Apple Silicon (MPS/MLX) para los nodos MLX; Comfy Cloud como alternativa gestionada.
- Cabe en GPU de consumo: si, segun los modelos concretos; Kandinsky ImageSR int8 esta pensado para GPUs con menos VRAM.
- Opciones de despliegue: ComfyUI local (v0.27 o posterior para los kernels int8), Comfy Cloud, Apple MLX (mlx-lm, mlx-vlm).
- Latencia y throughput: 24 tokens/s (Qwen3.8 27B int4), 66 tokens/s (Gemma 4 E4B), 82 tokens/s (Qwen3.6-35B-A3B) en Mac; hasta el doble de velocidad en Kandinsky ImageSR con ComfyUI v0.16 o posterior.

## Comparativa con modelos similares

No disponible. El repositorio es un agregador de workflows y nodos, no un modelo comparable directamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: no dispone de pesos, parametros ni dataset propios; su calidad depende de los modelos de terceros que integra.
- LLM Chat es solo local: Comfy Cloud no puede cargar su vista de chat ni mantener una conversacion entre ejecuciones.
- Los nodos MLX requieren Apple Silicon; los nodos PyTorch requieren NVIDIA o Apple MPS segun el caso.
- Algunos nodos dependen de versiones concretas de ComfyUI (v0.27 o posterior para int8; v0.16 o posterior para el doble de velocidad).
- Las herramientas web piden confirmacion antes de conectarse a internet; el comportamiento sin conexion no se detalla.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible, pero aplicable a los modelos de lenguaje subyacentes.
- Licencia Apache 2.0 para el repositorio; las licencias de los modelos referenciados (Krea 2, Z-Image, MiniMax Music 3, Qwen3-VL, etc.) deben verificarse por separado antes de uso comercial.
- Idiomas soportados no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lvladikov/ComfyUI-Nodes-and-Workflows
- Kandinsky ImageSR 2.0 Prune 2.7B: https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B
- DFlow2 4-step LoRA: https://huggingface.co/lvladikov/DFlow2-Distill-4steps-eDMD-LADD-LoRA
- SeedVR2 1.4B: https://huggingface.co/lvladikov/SeedVR2-1.4B
- Krea 2 Turbo 2-step LoRA: https://huggingface.co/lvladikov/Krea2-Turbo-Distill-2step-LoRA
- dflow_2b (modelo base): https://huggingface.co/data-archetype/dflow_2b
