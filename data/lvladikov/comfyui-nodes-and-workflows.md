# lvladikov/ComfyUI-Nodes-and-Workflows

## Resumen

ComfyUI-Nodes-and-Workflows es un repositorio de la cuenta lvladikov en Hugging Face que agrupa una coleccion de workflows y nodos personalizados para ComfyUI, junto con el paquete de nodos propios denominado LVNodes. No es un modelo de lenguaje en sentido estricto, sino un proyecto de infraestructura y aplicaciones que orquesta modelos de terceros: Krea 2 (Turbo y Raw), Z-Image (Turbo y Base), MiniMax Music 3, Image2Text, LLM Chat, DFlow, Kandinsky ImageSR y SeedVR2, entre otros.

El proyecto destaca por ofrecer tres ediciones de sus aplicaciones principales (Comfy Cloud, ComfyUI local con PyTorch y Apple MLX), de modo que los mismos grafos funcionan tanto en GPU NVIDIA como en Apple Silicon. Una de sus aportaciones tecnicas mas relevantes es la ejecucion de modelos de lenguaje sobre Apple MLX directamente desde los ficheros de ComfyUI (Load CLIP y Generate Text), incluyendo cuantizaciones int8, int6 e int4 que ComfyUI no puede ejecutar de forma nativa en GPU de Apple.

El repositorio tiene 186 descargas, 20 likes y un tamano declarado de 0,0 GB, lo que confirma que se trata de codigo, grafos y documentacion, no de pesos de modelo. Su relevancia actual radica en que unifica en un solo proyecto flujos de generacion de imagen, musica, vision-lenguaje y chat con modelos de lenguaje, con soporte cruzado entre ecosistemas PyTorch y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de workflows y nodos personalizados para ComfyUI (LVNodes), no un modelo unico |
| Parametros totales | No disponible (el repo no contiene pesos; 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como spec del repo; el proyecto soporta ficheros int8, int6 e int4 de ComfyUI en MLX, y una version int8 del upscaler Kandinsky ImageSR (2,17 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (repo de codigo y grafos); consume pesos safetensors y cuantizaciones de ComfyUI |
| Libreria | mlx |
| Pipeline declarado | text-to-image |
| Tamano del repositorio | 0,0 GB |
| Fecha de creacion | 2026-10-03 |
| Ultima actualizacion | 2026-12-22 |
| Descargas / likes | 186 / 20 |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios ni publica pesos: es una capa de orquestacion sobre ComfyUI. Su arquitectura interna se organiza en aplicaciones (cada una con vista App, grafo completo y notas explicativas de cada entrada) y en el paquete de nodos LVNodes, que comparten las distintas apps. Las aplicaciones cubiertas son Krea 2 (Turbo y Raw), Z-Image (Turbo y Base), MiniMax Music 3, Image2Text, LLM Chat, DFlow MLX, DFlow LoRA, Kandinsky ImageSR (PyTorch y MLX), SeedVR2 1.4B distill y upscalers nativos sin modelo como ICBI.

Tecnicamente, la innovacion principal es la ejecucion de modelos de lenguaje sobre Apple MLX desde los propios ficheros de ComfyUI: los nodos Load CLIP y Generate Text funcionan sin modificar el workflow, incluyendo imagenes, a partir de ficheros bf16 o de las cuantizaciones int8, int6 e int4 de ComfyUI, que de otro modo ComfyUI reconstruiria capa por capa en cada token o no podria ejecutar en GPU de Apple. La model card cita cifras de rendimiento de ejemplo: Qwen3.8 27B en int4 a 24 tokens/s y Gemma 4 E4B a 66 tokens/s. Tambien se documentan optimizaciones como el streaming del transformer de Kandinsky ImageSR cuando no cabe junto al trabajo de VAE de un tile, con hasta el doble de velocidad en ComfyUI v0.16 o posterior, y la decodificacion de DFlow con su decodificador de imagen dinac3_96.

## Capacidades

- Generacion de imagen texto-a-imagen mediante Krea 2 (Turbo y Raw) y Z-Image (Turbo y Base), en tres ediciones: Comfy Cloud, ComfyUI local con PyTorch y Apple MLX.
- Generacion de musica texto-a-musica con MiniMax Music 3.
- Descripcion de imagenes (image-to-text) con Image2Text, basado en la plantilla Qwen3-VL de ComfyUI y con un system prompt orientado a reutilizar la respuesta como prompt de texto-a-imagen; aproximadamente 3 veces mas rapido en Mac.
- Chat multi-turno dentro de ComfyUI mediante LLM Chat, con streaming de respuestas, renderizado de Markdown y diagramas Mermaid, imagenes pegadas que persisten en la conversacion para modelos de vision, y expansion de fragmentos (`*tm topic`) a prompts completos.
- Herramientas web en LLM Chat (noticias, busqueda, paginas, imagenes, videos, meteorologia) con confirmacion previa antes de salir a internet.
- Ejecucion de modelos de lenguaje sobre Apple MLX desde los nodos Load CLIP y Generate Text de ComfyUI, sin cambios en el workflow.
- Reescalado de imagen con Kandinsky ImageSR (x2 y x4 en una sola pasada del transformer por tile) y con SeedVR2 1.4B distill, mas upscalers nativos sin modelo como ICBI.
- Soporte de LoRA para DFlow (DFlow2 4-step LoRA, que reduce a 4 pasadas del modelo por imagen en lugar de 100) y para Krea 2 Turbo (LoRA de destilacion en 2 pasos).
- Compatibilidad con cualquier modelo de vision-lenguaje que ComfyUI o mlx-vlm puedan ejecutar en Image2Text.

## Casos de uso

- Generacion de imagenes en produccion con ComfyUI local: los grafos de Krea 2 y Z-Image permiten montar un pipeline texto-a-imagen en GPU NVIDIA con PyTorch, usando los LoRA de destilacion (2 pasos en Krea 2 Turbo, 4 pasos en DFlow2) para reducir el numero de pasadas del modelo por imagen.
- Generacion de imagenes en Mac con Apple Silicon: las ediciones MLX de Krea 2, Z-Image y MiniMax Music 3 permiten ejecutar los mismos flujos en un Mac sin GPU NVIDIA, aprovechando la ejecucion MLX nativa.
- Prototipado rapido en Comfy Cloud: las ediciones Cloud de las tres apps principales permiten probar el grafo completo antes de desplegarlo en local, aunque con limitaciones (por ejemplo, LLM Chat no esta disponible en Cloud).
- Descripcion automatica de imagenes para reutilizar como prompt: Image2Text con Qwen3-VL y un system prompt especifico devuelve descripciones lo bastante detalladas como para alimentar directamente un flujo de texto-a-imagen, lo que sirve para construir datasets de captions o para image-to-image guiado por texto.
- Asistente conversacional dentro de ComfyUI: LLM Chat mantiene conversaciones multi-turno con streaming, Markdown, Mermaid e imagenes persistentes, y en Mac conserva el modelo y el contexto de cada chat cargados, de modo que un turno de seguimiento arranca en una fraccion de segundo.
- Generacion de musica para bandas sonoras o prototipos: MiniMax Music 3 permite generar audio musical desde texto dentro del mismo entorno de ComfyUI, sin salir del grafo.
- Escalado de imagenes generadas: Kandinsky ImageSR (x2 y x4 en una pasada por tile) y SeedVR2 1.4B distill ofrecen reescalado de calidad cercana a modelos de 7B con menos memoria y tiempo; ICBI aporta un reescalado sin modelo, puro calculo, adecuado para fotos generadas con bordes limpios.
- Inferencia de LLM en Mac desde ComfyUI: los nodos Load CLIP y Generate Text ejecutan modelos de lenguaje en MLX a partir de ficheros bf16 o cuantizados int8/int6/int4, lo que permite usar ComfyUI como front-end de inferencia de LLM en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cifras puntuales de rendimiento de inferencia, que se recogen aqui como datos del autor y no como benchmarks comparativos:

| Medicion | Valor declarado |
|---|---|
| Qwen3.8 27B int4 en Apple MLX | 24 tokens/s |
| Gemma 4 E4B en Apple MLX | 66 tokens/s |
| Image2Text en Mac (MLX) | aproximadamente 3 veces mas rapido que en ComfyUI |
| Kandinsky ImageSR con streaming del transformer | hasta 2 veces mas rapido en ComfyUI v0.16 o posterior |
| Kandinsky ImageSR 2.7B pruneado frente al modelo oficial 4.5B | 0,55x la memoria de los pesos y 0,68x el tiempo por tile |
| DFlow2 4-step LoRA | 4 pasadas del modelo por imagen en lugar de 100 |

## Requisitos de hardware

- No aplica VRAM de un modelo unico: el consumo depende del modelo de terceros que se cargue en cada workflow (Krea 2, Z-Image, MiniMax Music 3, Qwen3-VL, DFlow, Kandinsky ImageSR, SeedVR2, LLM en MLX).
- GPU recomendadas: NVIDIA con PyTorch para las ediciones locales de ComfyUI; Apple Silicon con MPS o MLX para las ediciones de Mac. La model card no especifica modelos concretos de GPU (A100, H100, RTX 4090, etc.).
- Kandinsky ImageSR dispone de una version int8 de 2,17 GB pensada para GPU con menos VRAM, con aproximadamente 2 GB menos de consumo; los nodos mantienen el transformer en GPU cuando cabe junto al trabajo de VAE de un tile y lo transmiten en streaming cuando no.
- SeedVR2 1.4B distill se presenta como alternativa mas ligera y rapida que modelos de cerca de 7B para reescalado.
- Los upscalers nativos (ICBI) no requieren descarga de modelo ni GPU dedicada, al ser puro calculo.
- Opciones de despliegue: ComfyUI local (PyTorch), Comfy Cloud y Apple MLX; la libreria declarada del repo es mlx. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo las cifras citadas en la seccion de benchmarks (24 tokens/s para Qwen3.8 27B int4, 66 tokens/s para Gemma 4 E4B, arranque de turno de seguimiento en una fraccion de segundo en LLM Chat en Mac).

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con parametros y contexto comparables, sino una coleccion de workflows y nodos para ComfyUI; no se han proporcionado alternativas equivalentes en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo: no tiene pesos, parametros, contexto ni benchmarks propios; cualquier evaluacion de calidad depende del modelo de terceros que se cargue en cada workflow.
- LLM Chat es solo local: Comfy Cloud no puede cargar su vista de chat ni conservar una conversacion entre ejecuciones.
- Las herramientas web de LLM Chat requieren confirmacion antes de salir a internet; en entornos automatizados esto puede bloquear el flujo si no se gestiona.
- Las cifras de rendimiento (tokens/s, factores de velocidad) son declaraciones del autor en la model card y no benchmarks reproducibles publicados.
- La compatibilidad de Kandinsky ImageSR con los kernels int8 de ComfyUI exige ComfyUI v0.27 o posterior; el streaming del transformer rinde mejor en v0.16 o posterior, y los nodos funcionan en versiones anteriores a v0.18.
- Los nodos DFlow LoRA requieren dflow_2b 1.1 o posterior; versiones anteriores fallan con un error de dispositivo. Con dflow_2b 0.7 o posterior hay que fijar `self_attention_gain_mode` en `fixed` en el DFlow Guider.
- El proyecto se actualiza con frecuencia y algunos ficheros se sobrescriben con la misma version final (por ejemplo, el LoRA de 2 pasos de Krea 2 Turbo), por lo que conviene volver a descargarlos.
- Licencia Apache 2.0 para el codigo del repositorio; las licencias de los modelos de terceros que ejecuta (Krea 2, Z-Image, MiniMax Music 3, Qwen3-VL, etc.) no se detallan en la informacion disponible y deben verificarse por separado antes de uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica, al no tratarse de un modelo con model card de comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lvladikov/ComfyUI-Nodes-and-Workflows
- dflow_2b: https://huggingface.co/data-archetype/dflow_2b
- DFlow2 4-step LoRA: https://huggingface.co/lvladikov/DFlow2-Distill-4steps-eDMD-LADD-LoRA
- Kandinsky ImageSR 2.0 Prune 2.7B: https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B
- SeedVR2 1.4B: https://huggingface.co/lvladikov/SeedVR2-1.4B
- Krea 2 Turbo 2-step LoRA: https://huggingface.co/lvladikov/Krea2-Turbo-Distill-2step-LoRA
- Documentacion de nodos incluida en el repo (rutas relativas): LVNodes/ComfyUI-DFlow-MLX/README.md, LVNodes/ComfyUI-DFlow-LoRA/README.md, LVNodes/ComfyUI-Kandinsky-ImageSR/README.md, LVNodes/ComfyUI-Kandinsky-ImageSR-MLX/README.md, LVNodes/ComfyUI-Native-Upscalers/README.md, Krea-2/README.md, Z-Image/README.md, Minimax-Music3/README.md, Image2Text/README.md, LLMChat/README.md
