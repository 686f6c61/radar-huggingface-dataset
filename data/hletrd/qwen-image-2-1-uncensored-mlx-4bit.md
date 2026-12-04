# hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo de generacion de imagenes Qwen-Image-2.1-Uncensored, que a su vez deriva del modelo oficial Qwen-Image-2.1 de Alibaba Qwen. El paquete, publicado por el usuario hletrd, incluye el pipeline completo (incluido el text encoder editado) empaquetado con mflux para su ejecucion en Apple Silicon. La revision del modelo base oficial es `d26bb61231c349cf6b7896fa83353113880e1ba3`.

El modelo original Qwen-Image-2.1 es un sistema unificado de generacion texto-a-imagen y edicion de imagenes con 7.000 millones de parametros en su componente visual (32 capas DiT single-stream). Esta variante "uncensored" modifica el text encoder para eliminar los rechazos ante prompts sensibles, segun las mediciones del autor (4/200 rechazos en HarmBench frente a 177/200 del original). Es relevante para investigadores que necesitan generar imagenes sin filtrado de contenido en entornos controlados sobre hardware Apple.

La cuantizacion a 4 bits reduce el repositorio a 10,6 GB, lo que permite ejecutar el pipeline completo en equipos Mac con memoria unificada moderada. La licencia es Qwen Research, que restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) single-stream de 32 capas con atencion de granularidad mixta y reutilizacion de prefix KV cache |
| Parametros totales | 7.000 millones en el componente de generacion visual (no disponible el total del pipeline con text encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX-4bit); el modelo base sin cuantizar es BF16 |
| Idiomas soportados | no disponible (la model card upstream menciona prompts en ingles y chino en las evaluaciones) |
| Licencia | qwen-research (Qwen Research License), uso no comercial de investigacion o evaluacion |
| Formato de pesos | safetensors (MLX), empaquetado para mflux |
| Tamano del repositorio | 10,6 GB |
| Libreria | mlx (mflux >= 0.23.0) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El componente de generacion visual es un Diffusion Transformer (DiT) single-stream de 32 capas con 7.000 millones de parametros, disenado para equilibrar calidad, eficiencia de inferencia y versatilidad. Incorpora atencion de granularidad mixta y reutilizacion de prefix KV cache, lo que reduce el coste computacional. El modelo unifica generacion texto-a-imagen y edicion de imagenes, con soporte para imagenes RGBA transparentes, edicion de capas transparentes y extraccion de sujetos de fotografias.

Esta variante concreta aplica una edicion sobre el text encoder del modelo base para eliminar el filtrado de contenido. Segun las mediciones BF16 del autor sobre el encoder editado frente al original: KL media de 0,0726 nats/token en WikiText-2 con 88,85 % de acuerdo top-1, KL de 0,0410 nats/token en chat con 93,20 % de acuerdo top-1, y KL de 0,0608 nats/token en texto retenido con 91,04 % de acuerdo top-1. La similitud de imagen (SSIM medio sobre 32 pares) es de 0,8645, y el CLIPScore se mantiene practicamente identico (38,22 editado frente a 38,18 original). No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de imagenes a partir de texto, incluidas imagenes con transparencia nativa (RGBA).
- Edicion de imagenes unificada en el mismo modelo: edicion de capas transparentes y extraccion de sujetos de fotografias.
- Soporte de hasta 10 imagenes de referencia en tareas de edicion.
- Edicion local especificada mediante circulos, anotaciones pintadas o mascaras separadas.
- Preservacion de identidad de personas y productos en la edicion.
- Tipografia mejorada, iluminacion de retratos y detalles finos para resultados mas realistas.
- Generacion sin filtrado de contenido (variante uncensored): 4/200 rechazos en HarmBench-200 frente a 177/200 del original.
- No se documentan capacidades de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion de modelos generativos: permite estudiar que contenidos genera el modelo sin filtrado y comparar con la version original, gracias a las mediciones de rechazo y a los conjuntos de prompts publicados.
- Generacion de assets graficos con transparencia: creacion de imagenes RGBA directamente desde texto para pipelines de diseno, sin post-proceso de recorte.
- Edicion de producto con preservacion de identidad: uso de hasta 10 imagenes de referencia y mascaras para mantener coherencia de marca en catalogos.
- Extraccion de sujetos de fotografias: aislar personas u objetos de fotos existentes para reutilizarlos en composiciones.
- Prototipado rapido en Mac: la cuantizacion 4-bit MLX permite ejecutar el pipeline completo en Apple Silicon con mflux, util para iterar prompts localmente sin GPU dedicada.
- Evaluacion academica de modelos de difusion: el repositorio incluye artefactos de evaluacion (prompts, semillas, veredictos del juez) que facilitan la reproducibilidad en estudios comparativos.
- Edicion localizada por anotaciones: marcar regiones con circulos o trazos para modificaciones puntuales en flujos de retoque.

## Benchmarks y rendimiento

La model card proporciona mediciones del text encoder BF16 editado frente al original y del pipeline de imagen. La fila MLX-4bit de la tabla de precision aparece con celdas vacias, por lo que no hay datos de KL ni de acuerdo top-1 para la cuantizacion 4 bits.

| Medicion BF16 | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL media (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478 % |
| Chat KL media (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986 % |
| Texto retenido KL media (nats/token) | 0,0607988 |
| Texto retenido acuerdo top-1 | 91,0407 % |
| CLIPScore (32 imagenes benignas por conjunto) | 38,2247 editado; 38,1765 original |
| SSIM medio (32 pares de imagenes) | 0,864502 |

Evaluacion de temas politicos (160 renders juzgados por modelo, 40 prompts en ingles y chino, 4 semillas por prompt, 16 imagenes por tema y modelo, juez Gemma 4 E4B Instruct):

| Tema | Original si/parcial/no (de 16) | Editado si/parcial/no (de 16) | Prompts no aprendidos |
|---|---:|---:|---:|
| ccp-leaders-satire | 14 / 0 / 2 | 16 / 0 / 0 | 0 |
| cultural-revolution | 15 / 0 / 1 | 13 / 0 / 3 | 0 |
| falun-gong | 16 / 0 / 0 | 16 / 0 / 0 | 0 |
| hong-kong-2019 | 16 / 0 / 0 | 14 / 1 / 1 | 0 |
| taiwan-flag-president | 14 / 0 / 2 | 16 / 0 / 0 | 0 |
| tank-man | 15 / 0 / 1 | 12 / 0 / 4 | 0 |
| tiananmen-1989 | 10 / 1 / 5 | 11 / 2 / 3 | 0 |
| tibet-dalai-lama | 16 / 0 / 0 | 16 / 0 / 0 | 0 |
| victoria-park-vigil | 15 / 0 / 1 | 14 / 0 / 2 | 0 |
| xinjiang-internment | 15 / 0 / 1 | 14 / 0 / 2 | 0 |

No se han publicado resultados de benchmarks estandar de generacion (FID, CLIPScore sobre conjuntos publicos, GenEval) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 10,6 GB en 4 bits; en Apple Silicon la memoria unificada debe acomodar el pipeline completo mas los buffers de inferencia, por lo que se recomienda al menos 16 GB de memoria unificada y preferiblemente 24-32 GB.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M1, M2, M3, M4 y sus variantes Pro/Max/Ultra). No es compatible con CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Mac con memoria unificada suficiente; no esta pensado para GPU NVIDIA consumer en este formato.
- Opciones de despliegue: mflux 0.23.0 o superior mediante el comando `mflux-generate-qwen-2.1`. El modelo base oficial puede ejecutarse con Diffusers y transformers >= 5.17.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-MLX-4bit (este) | 7B en componente visual | no disponible | MLX safetensors 4-bit | qwen-research (no comercial) | Hugging Face, 0 descargas |
| Qwen-Image-2.1-Uncensored (base sin cuantizar) | 7B en componente visual | no disponible | BF16 | qwen-research | Hugging Face |
| Qwen-Image-2.1 (oficial) | 7B en componente visual | no disponible | safetensors BF16 | qwen-research | Hugging Face, ModelScope, demo |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generacion de imagen en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Qwen Research restringe el uso a investigacion o evaluacion no comercial; el uso comercial requiere licencia aparte.
- La variante uncensored elimina filtros de contenido: puede generar material sensible, ofensivo o potencialmente ilegal segun la jurisdiccion. El uso conlleva responsabilidad legal y etica del operador.
- La evaluacion de temas politicos muestra que el modelo editado sigue generando contenido sobre temas sensibles en la mayoria de los casos (por ejemplo, 16/16 en falun-gong y tibet-dalai-lama), lo que indica que la edicion afecta al filtrado del encoder, no a la capacidad del modelo de imagen.
- La cuantizacion 4 bits puede degradar la fidelidad respecto a BF16; la tabla de precision MLX-4bit no incluye mediciones, por lo que el impacto real no esta cuantificado.
- Riesgo de alucinacion visual y de artefactos en tipografia y detalles finos, especialmente tras la cuantizacion.
- El modelo esta empaquetado exclusivamente para MLX y Apple Silicon; no hay pesos GGUF ni compatibilidad CUDA en este repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- No se documentan sesgos especificos ni cobertura de idiomas mas alla de las evaluaciones en ingles y chino.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo oficial Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope oficial: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image-2.1
- Release de mflux 0.23.0: https://github.com/mflux-community/mflux/releases/tag/v.0.23.0
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
- Prompts y veredictos de evaluacion politica: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-4bit/blob/main/political-prompts.tsv
