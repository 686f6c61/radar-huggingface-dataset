# jinzijie-bupt/whose-gain-qwen7b-sft-vf-s2

## Resumen

`whose-gain-qwen7b-sft-vf-s2` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct, publicado por el usuario `jinzijie-bupt`, para el experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo resuelve una tarea concreta: el anclaje temporal de eventos en video (video temporal grounding), es decir, localizar el intervalo de tiempo en segundos en el que ocurre una accion descrita en lenguaje natural.

No es un modelo generalista nuevo, sino un checkpoint de investigacion que acompana a un estudio metodologico: mide hasta que punto la precisión de anclaje depende de si el video se presenta antes o despues que la consulta de texto. Con el orden video primero obtiene un R@0.5 del 64,7 % sobre las 1.000 primeras consultas del conjunto de test de Charades-STA; con el orden consulta primero cae al 51,0 %, una diferencia de 13,7 puntos porcentuales.

Es relevante ahora porque cuantifica un sesgo de protocolo poco reportado en la literatura de grounding: los resultados pueden variar de forma sustancial segun el orden de los elementos de entrada, sin cambiar los pesos del modelo. Su uso principal es reproducir experimentos y evaluar protocolos de grounding, no el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen2.5-VL (vision-lenguaje), con codificador visual y LLM decoder |
| Parametros totales | 8.292.166.656 (aproximadamente 8,29 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor recomienda BF16 para replicar la evaluacion |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un modelo vision-lenguaje que procesa video como secuencia de fotogramas muestreados a un fps configurable (2 fps en la evaluacion) y los combina con texto en un unico contexto. El checkpoint se obtiene mediante ajuste fino completo de todos los parametros, no mediante LoRA ni adaptadores.

El entrenamiento usa 2.500 consultas de entrenamiento de Charades-STA, muestreadas con semilla 20261125. La funcion de perdida es supervisado con perdida solo sobre la respuesta (answer-only loss), tasa de aprendizaje 1e-5, decaimiento coseno y 5 % de warmup. Se entrena una epoca con orden video primero y semilla de datos/orden 2, en cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de ocho). Se emplea BF16, FlashAttention 2 y gradient checkpointing.

La innovacion del trabajo no es arquitectonica sino experimental: el mismo modelo se evalua con dos ordenes de entrada distintos (video primero frente a consulta primero) para separar el efecto del protocolo del efecto del metodo. El autor indica que, para probar el orden consulta primero, basta invertir los dos elementos de contenido en el mensaje.

## Capacidades

- Anclaje temporal de eventos en video: devuelve inicio y fin en segundos con dos decimales dentro de etiquetas de respuesta, a partir de una descripcion textual de la accion.
- Entrada video-texto: procesa clips de video muestreados a un fps dado junto con una consulta en lenguaje natural.
- Razonamiento multimodal limitado a la tarea de localizacion temporal; no esta verificado como asistente generalista tras el ajuste.
- Generacion de texto en formato estructurado (plantilla de prompt con formato de salida fijado por el autor).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion y el prompt de referencia estan en ingles.
- Capacidades especiales: sensibilidad documentada al orden de entrada (video primero frente a consulta primero).

## Casos de uso

- Reproduccion de experimentos de grounding: cargar el checkpoint con Transformers 5.13.0, PyTorch 2.12.1, qwen-vl-utils, decord y accelerate, y evaluar sobre las 1.000 primeras consultas de test de Charades-STA con vLLM 0.11.0 y 2 fps para replicar el R@0.5 de 64,7 % (video primero) o 51,0 % (consulta primero).
- Estudio de sesgo de protocolo: comparar el mismo modelo con los dos ordenes de entrada para medir cuanto del rendimiento reportado en articulos de grounding proviene del protocolo y no del metodo.
- Linea base en investigacion de video temporal grounding: usar el checkpoint como referencia ajustada sobre Charades-STA frente a la que medir nuevos metodos o arquitecturas.
- Validacion de pipelines de video multimodal: comprobar que el preprocesado (fps, `total_pixels`, `min_pixels`, `max_frames`, metadatos de fotogramas) se pasa correctamente al procesador, ya que el ejemplo del autor exige metadatos explicitos de fps, numero de fotogramas y duracion.
- Analisis de robustez al orden de entrada en sistemas de recuperacion de video: detectar si un sistema de busqueda por lenguaje natural degrada su precisión cuando la consulta precede al video en el prompt.
- Docencia y formacion: ejemplo reproducible de ajuste fino completo de un modelo de 7B con BF16, FlashAttention 2 y gradient checkpointing en cuatro GPU, con hiperparametros y semillas documentados.

## Benchmarks y rendimiento

Evaluacion sobre las 1.000 primeras consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6 y muestreo a 2 fps. R@0.5 expresado en porcentaje.

| Orden de entrada | R@0.5 indulgente | R@0.5 estricto | R@0.5 indulgente con parser original |
|---|---:|---:|---:|
| Video primero | 64,7 | 64,7 | 64,7 |
| Consulta primero | 51,0 | 51,0 | 51,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,6 GB en safetensors, de modo que en BF16 se necesita del orden de 17-18 GB de VRAM para los pesos, mas memoria para la cache KV y los fotogramas de video procesados. No se proporciona una cifra oficial de VRAM.
- GPU recomendadas: el autor entrena en cuatro GPU sin especificar modelo; por tamano, el checkpoint entra en una A100 40 GB o H100 80 GB con holgura. No se indica soporte verificado en RTX 4090.
- Cabe en GPU de consumo: en BF16 no cabe en GPU de 16 GB; en GPU de 24 GB (por ejemplo RTX 4090) es ajustado y no esta verificado en la informacion disponible. No se publican versiones cuantizadas (GGUF, AWQ, GPTQ).
- Opciones de despliegue: vLLM 0.11.0 (usado en la evaluacion), Transformers 5.13.0 con qwen-vl-utils, decord y accelerate; el tag `text-generation-inference` y `endpoints_compatible` aparece en el Hub, pero no hay instrucciones de despliegue de TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-vf-s2 | 8,29 B | No disponible | R@0.5 64,7 % (video primero) / 51,0 % (consulta primero) en Charades-STA | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (modelo base) | 7 B (aproximado, no confirmado en la informacion) | No disponible | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos de video temporal grounding | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada datos comparativos de otros modelos de grounding para esta tabla.

## Limitaciones y advertencias

- El rendimiento depende criticamente del orden de entrada: la diferencia entre video primero (64,7 %) y consulta primero (51,0 %) es de 13,7 puntos de R@0.5, por lo que cualquier comparacion debe fijar el mismo protocolo.
- Es un checkpoint de investigacion ajustado sobre 2.500 consultas de un unico conjunto (Charades-STA); no hay evidencia de generalizacion a otros dominios de video o a otros conjuntos de grounding.
- No se declaran idiomas soportados; el prompt de referencia y la evaluacion estan en ingles.
- Riesgo de alucinacion en los intervalos temporales: el modelo genera marcas de tiempo en el formato pedido y puede producir intervalos plausibles pero incorrectos, especialmente con el orden consulta primero.
- La replicacion de resultados exige una pila concreta (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0 para evaluacion, decord, qwen-vl-utils) y pasar metadatos explicitos de fps, numero de fotogramas y duracion al procesador; el ejemplo del autor usa `do_sample_frames=False`.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del modelo base Qwen2.5-VL-7B-Instruct y no se ofrecen garantias de idoneidad para produccion.
- No hay versiones cuantizadas publicadas ni datos de latencia o throughput.
- El articulo asociado (arXiv:2612.34834) y el repositorio de codigo se citan en la model card; conviene consultarlos para conocer el protocolo completo antes de reutilizar el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-vf-s2
- Articulo: https://arxiv.org/abs/2612.34834
- Repositorio de codigo: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Conjunto de datos: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
