# AnosVoldigoad1/Qwen3.5-2B-INT8-ConvRot

## Resumen

Qwen3.5-2B-INT8-ConvRot es una cuantizacion INT8 del modelo base Qwen/Qwen3.5-2B, publicada por el usuario AnosVoldigoad1. Se distribuye como un unico fichero en formato `comfy_quant` con pesos INT8 y rotacion de Hadamard de tipo Householder-4 aplicada por grupos de 256 elementos, una tecnica que reduce el error de cuantizacion preservando la similitud coseno con los pesos originales (el autor declara un `min_cos_sim` de 0,99996). El paquete incluye el codificador visual en BF16 embebido, de modo que no requiere un fichero `mmproj` separado.

El modelo hereda del base Qwen3.5-2B su naturaleza vision-language: procesa entradas de imagen y texto, lo que lo hace util para tareas multimodales ligeras en entornos con recursos limitados. Con 2.000 millones de parametros, esta pensado para inferencia en GPU de consumo y para su uso dentro del ecosistema ComfyUI y PAI AI Image Studio, segun las etiquetas de la model card.

La relevancia de esta publicacion es practica: ofrece una alternativa cuantizada de un modelo multimodal pequeno con licencia Apache 2.0, orientada a despliegues de bajo coste. No obstante, se trata de un artefacto de cuantizacion de terceros, no de un modelo original, y la informacion tecnica publicada es escasa (no hay benchmarks, idiomas declarados ni detalles de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B); codificador visual BF16 embebido |
| Parametros totales | 2.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con `group_size=256`, rotacion Householder-4 Hadamard; GGUF Q8_0 y Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `comfy_quant` single-file (PyTorch/ComfyUI); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros con capacidad vision-language. La model card no detalla la arquitectura interna del base (numero de capas, dimensiones, atencion, etc.) ni los datos de entrenamiento: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico documentado es el proceso de cuantizacion.

La innovacion tecnica de esta publicacion es el esquema INT8-ConvRot: pesos cuantizados a 8 bits en grupos de 256, con una rotacion ortogonal de Hadamard (Householder-4) aplicada antes de la cuantizacion para redistribuir la energia de los pesos y reducir el error. El autor reporta una similitud coseno minima de 0,99996 respecto a los pesos originales, lo que sugiere una perdida de calidad muy baja. El codificador visual se mantiene en BF16 para preservar la fidelidad de las representaciones de imagen.

## Capacidades

- Generacion de texto y razonamiento a partir del base Qwen3.5-2B.
- Procesamiento de imagenes (vision-language) mediante el codificador visual BF16 embebido.
- Inferencia en un unico fichero dentro de ComfyUI, sin necesidad de `mmproj` separado.
- Compatibilidad con PAI AI Image Studio (segun etiquetas del autor).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede recibir una imagen y generar texto descriptivo, aprovechando el codificador visual embebido y su tamano reducido para ejecutarse en GPU de consumo.
- Flujos de trabajo en ComfyUI: al ser un fichero `comfy_quant` unico, se integra directamente en pipelines de generacion y analisis de imagen sin gestionar ficheros auxiliares.
- Prototipado de asistentes multimodales: con 2.000 millones de parametros y licencia Apache 2.0, sirve para validar ideas de VQA o captioning antes de escalar a modelos mayores.
- Clasificacion y etiquetado de imagenes asistido por texto: el modelo puede responder preguntas cerradas sobre el contenido visual, util para anotacion semiautomatica de datasets.
- Despliegue en entornos con VRAM limitada: la cuantizacion INT8 reduce el peso del modelo y permite ejecutarlo en tarjetas de gama media, segun el ecosistema ComfyUI.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar la calidad de INT8-ConvRot frente a Q8_0 y Q4_K_M (repositorio GGUF) en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la metrica de fidelidad de cuantizacion (`min_cos_sim=0.99996`) y los parametros del esquema (`group_size=256`, Householder-4).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 7,2 GB; con pesos INT8 y codificador visual BF16, se estima un uso de VRAM en torno a 4-7 GB para inferencia, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, es apto para GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (estimacion, no confirmada por el autor).
- Opciones de despliegue: ComfyUI (formato nativo `comfy_quant`), PAI AI Image Studio; para llama.cpp se ofrece el repositorio GGUF separado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-INT8-ConvRot | 2.000 M | no disponible | Si (BF16 embebido) | Apache 2.0 | comfy_quant INT8, GGUF |
| Qwen/Qwen3.5-2B (base) | 2.000 M | no disponible | Si | Apache 2.0 | safetensors BF16 |
| AnosVoldigoad1/Qwen3.5-2B-GGUF | 2.000 M | no disponible | Si (mmproj-F16) | Apache 2.0 | GGUF Q8_0, Q4_K_M |

La comparativa se limita al propio modelo base y a la variante GGUF del mismo autor, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion de terceros, no una publicacion oficial de Qwen; la calidad final depende del proceso INT8-ConvRot y puede diferir del base en tareas sensibles.
- No hay benchmarks publicados: no se puede verificar el impacto real de la cuantizacion en tareas de vision o razonamiento.
- Riesgo de alucinacion inherente a los modelos de 2.000 millones de parametros; mayor en tareas de razonamiento complejo.
- Idiomas soportados no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto no documentada; los flujos multi-turno largos pueden degradarse.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado.
- El fichero unico de 7,2 GB esta pensado para ComfyUI; fuera de ese ecosistema requiere conversion o el repositorio GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/Qwen3.5-2B-INT8-ConvRot
- Repositorio GGUF del mismo autor: https://huggingface.co/AnosVoldigoad1/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
