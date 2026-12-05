# ernie-research/HiUni

## Resumen

HiUni es un modelo multimodal unificado desarrollado por ernie-research que combina en un unico checkpoint cuatro capacidades: comprension de imagenes, generacion texto-a-imagen, edicion de imagenes y chat de texto. Se inicializa a partir de Qwen3-VL-4B-Instruct y mantiene un backbone Transformer denso de 4B parametros compartido entre tareas, al que anade modulos especificos de generacion (0,9B parametros) que suman 5.398.665.281 parametros totales segun los pesos en safetensors.

La innovacion principal es la operacion en un "espacio visual compartido": un ViT alineado con el lenguaje y el backbone denso procesan tanto entrada como salida visual, y la generacion se resuelve en la salida mediante una Pixel Diffusion Head que predice pixeles RGB directamente, con un mecanismo llamado HiGate que preserva el detalle fino. Esto evita depender de un VAE o de un decodificador latente separado, y permite generar hasta 2048 x 2048 pixeles.

Es relevante ahora porque propone una arquitectura unificada que no sacrifica la calidad de comprension del modelo base (75,56 de media en siete benchmarks frente a 75,61 del Qwen3-VL-4B-Instruct original) mientras anade generacion y edicion de alta resolucion en el mismo conjunto de pesos. La licencia no esta disponible en la informacion proporcionada, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT alineado con lenguaje + Transformer denso + Pixel Diffusion Head |
| Parametros totales | 5.398.665.281 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se recomienda bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (6 shards por checkpoint) y checkpoint distribuido Megatron |
| Backbone compartido | 4B parametros |
| Modulos especificos de generacion | 0,9B parametros |
| Resolucion maxima de generacion | 2048 x 2048 (checkpoint HiUni); 1024 x 1024 (HiUni Base) |
| Salida de imagen | difusion directa en espacio de pixeles RGB |
| dtype recomendado | bfloat16 |
| EMA | decay 0,95, actualizada cada 50 pasos hasta el paso 8.000 del SFT final |

## Arquitectura y entrenamiento

HiUni parte de Qwen3-VL-4B-Instruct y reorganiza el modelo en tres piezas: un ViT alineado con el lenguaje, un backbone Transformer denso de 4B parametros que actua como columna vertebral compartida y una Pixel Diffusion Head en la salida que concentra el computo especifico de generacion. La generacion de imagen se realiza por difusion directamente en espacio de pixeles RGB (no en un espacio latente comprimido), y el modulo HiGate se encarga de preservar los detalles finos de pixel. El mismo checkpoint sirve para las cuatro capacidades sin cambiar de pesos.

El repositorio publica dos checkpoints: HiUni, la version principal, y HiUni Base, entrenada sin datos sinteticos y con resolucion recomendada de 1024 x 1024. Los pesos liberados usan EMA con decay 0,95, inicializada desde el checkpoint de hot-start y actualizada cada 50 pasos hasta el paso 8.000 de la ejecucion final de SFT. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; la model card solo menciona una etapa de SFT y el uso de datos sinteticos en la variante principal.

## Capacidades

- Comprension de imagenes (image-text-to-text) con calidad practicamente identica al Qwen3-VL-4B-Instruct de partida.
- Generacion texto-a-imagen por difusion en espacio de pixeles, hasta 2048 x 2048 en el checkpoint HiUni.
- Edicion de imagenes (image-to-image) en el mismo checkpoint.
- Renderizado de texto dentro de la imagen generada, con resultados destacados en LongText ZH (0,963) y EN (0,954).
- Chat de texto multi-turno heredado del modelo base.
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni modos de razonamiento extendido (thinking mode).

## Casos de uso

- Generacion de ilustraciones y material grafico: el modelo produce imagenes de hasta 2048 x 2048 con un unico checkpoint, util para prototipado rapido de assets visuales sin encadenar un LLM y un modelo de difusion separados.
- Edicion fotografica asistida: al soportar image-to-image en el mismo peso que la comprension, permite flujos de "describe y edita" donde el modelo interpreta la imagen de entrada y aplica la modificacion solicitada.
- Generacion de creatividades con texto integrado: los resultados en renderizado de texto (LongText EN 0,954, ZH 0,963) lo hacen adecuado para banners, carteles y mockups donde el texto debe ser legible.
- Asistentes multimodales de investigacion: sirve como base para estudiar modelos unificados de comprension y generacion, ya que expone checkpoints en formato Hugging Face y Megatron para fine-tuning.
- Pipelines de aumento de datos visuales: la variante HiUni Base, entrenada sin datos sinteticos, puede emplearse para generar imagenes de entrenamiento controladas por prompt en dominios concretos.
- Evaluacion comparativa de arquitecturas unificadas: al mantener la calidad de comprension del Qwen3-VL-4B-Instruct, permite aislar el coste de anadir generacion a un backbone existente en experimentos academicos.
- Sistemas bilingues ingles-chino de contenido visual: para productos dirigidos a esos dos mercados, cubre comprension, generacion y edicion con un solo modelo.

## Benchmarks y rendimiento

| Benchmark | HiUni | Referencia |
|---|---|---|
| Media en siete benchmarks de comprension | 75,56 | 75,61 (Qwen3-VL-4B-Instruct) |
| Qwen-Image-Bench (global) | 47,98 | no disponible |
| LongText ZH | 0,963 | no disponible |
| LongText EN | 0,954 | no disponible |
| ImgEdit | 3,66 | no disponible |
| GEdit CN | 6,70 | no disponible |
| GEdit EN | 6,81 | no disponible |

Los resultados de edicion (ImgEdit y GEdit) se evaluaron con un juez GPT-5.2. No se detallan en la informacion proporcionada los benchmarks individuales que componen la media de comprension ni comparativas completas con otros modelos unificados.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 11-12 GB solo para pesos (5,4B parametros x 2 bytes), mas overhead de activaciones y del decodificador de difusion; el repo ocupa 64,8 GB porque incluye dos checkpoints y formatos Megatron.
- GPU recomendadas: A100 40/80 GB o H100 para generacion a 2048 x 2048 y lotes grandes; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 a resoluciones moderadas.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en GPUs de 16 GB con cuantizacion, aunque no se documentan recetas de cuantizacion en la informacion disponible.
- Despliegue: la model card solo documenta carga via transformers con `trust_remote_code=True`, `attn_implementation="sdpa"` y sharding multi-GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generacion de imagen usa 25 pasos por defecto con guidance_scale 4,0 y shift 4,0 en el ejemplo oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia |
|---|---|---|---|---|
| HiUni | 5,4B (4B backbone + 0,9B generacion) | no disponible | Comprension, T2I, edicion, chat | no disponible |
| Qwen3-VL-4B-Instruct | 4B | no disponible | Comprension y chat | no disponible en esta ficha |
| Modelos unificados de difusion latente tipo Janus/Emu | no disponible | no disponible | Comprension y generacion | no disponible |

La comparativa cuantitativa con alternativas unificadas no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base Qwen3-VL-4B-Instruct, sobre el que HiUni iguala la comprension (75,56 frente a 75,61) anadiendo generacion y edicion.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Solo soporta ingles y chino; no hay evidencia de calidad en castellano.
- El contenido generado o editado puede contener imprecisiones, artefactos no deseados o sesgos, segun advierte la propia model card.
- El modelo esta orientado a investigacion sobre multimodalidad unificada, no a uso comercial directo.
- Requiere `trust_remote_code=True` por el codigo de modelado personalizado; en produccion debe revisarse el codigo o fijarse una revision concreta.
- No se documentan la longitud de contexto, los tipos de cuantizacion ni el rendimiento en tool calling, lo que limita su evaluacion para agentes.
- Los checkpoints Megatron liberados contienen solo parametros del modelo, sin estado de optimizador ni dataloader; no sirven para reanudar entrenamiento completo.
- El repo pesa 64,8 GB por incluir dos checkpoints y formatos duplicados; hay que planificar el almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ernie-research/HiUni
- Pagina del proyecto: https://ernie-research.github.io/HiUni/
- Repositorio GitHub: https://github.com/ernie-research/HiUni
- Guia de inferencia: https://github.com/ernie-research/HiUni/tree/main/hf_inference
- Paper (arXiv): https://arxiv.org/abs/2611.26107
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
