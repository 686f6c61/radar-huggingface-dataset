# AbstractPhil/qwen-symbolic-thinking-image-training

## Resumen

Qwen symbolic thinking: image training es un adaptador LoRA de tipo vision-language desarrollado por AbstractPhil sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es ensenar al modelo a razonar por escrito sobre una imagen siguiendo una cadena de pensamiento corta y estructurada: una linea por paso (`see`, `count`, `light`, `mood`, etc.) que culmina en un caption final. El repositorio incluye los datos de entrenamiento, los conjuntos de evaluacion (screens), los adaptadores LoRA publicados durante y despues del entrenamiento, y los registros de las ejecuciones.

El proyecto se enmarca en una linea de trabajo mas amplia del autor (AbstractEyes) centrada en el razonamiento simbolico aplicado a la vision, con repositorios hermanos como North-Micro-Vision y GLM-4.6V-Flash, y un dataset asociado (thought-symbolic-image-captions) construido a partir de imagenes de COCO 2017. La relevancia actual reside en que propone un formato de chain-of-thought explicito y verificable para tareas de image captioning, con evaluacion cuantitativa de si el modelo respeta la forma, el numero de pasos y la especificacion pedida.

El repositorio tiene un tamano de 257,6 GB, lo que refleja que contiene fundamentalmente datos (imagenes, anotaciones, resultados de evaluacion) ademas de los pesos del adaptador. La licencia es Apache-2.0 y el modelo base es Qwen3.5-9B, del que no se dispone de ficha detallada en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA sobre un transformer vision-language (base Qwen3.5-9B) |
| Parametros totales | no disponible (el adaptador LoRA no publica su recuento; el base tiene 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA en `lora/<model>/r<rank>/<stamp>_<arm>/`, con `step_N/` y `final/`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (bajo rango) entrenado sobre Qwen3.5-9B, un modelo vision-language. El entrenamiento se organiza en conjuntos SFT: `sft/sft_v1.json` contiene 978 filas de imagen fuera del screen y 978 filas de especificacion (1.956 items en total). Existen tambien conjuntos de filas completas (`sft/pictures_v2.json`, `sft/drawn_deep_v2.json`) y filas sinteticas (`synth/`). Ademas, el repositorio incluye `sft/v12_rows_a_by.json` con 91.138 items, usado en las lineas v1.2 de North-Micro-Vision y GLM-4.6V-Flash, derivado de la parte Apache-2.0 del dataset thought-symbolic-image-recaptioned.

La innovacion tecnica central es el formato de razonamiento: el modelo debe producir una cadena de pensamientos en lenguaje llano, un paso por linea, con etiquetas semanticas (`see`, `count`, `light`, `mood`, etc.), y terminar con un `caption`. El dataset prohibe dos habitos: definir una palabra en lugar de observar, y comentar sobre la tarea en si. La evaluacion (screens) mide si el formato se mantiene, si el numero de pensamientos cae en el rango pedido, y que proporcion de la especificacion de la fila se ha dicho. No se detalla en la informacion disponible si hubo RLHF o DPO, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto descriptivo estructurado: produce cadenas de pensamiento cortas y un caption final sobre una imagen.
- Razonamiento visual guiado por especificacion: sigue instrucciones sobre que aspectos observar (conteo, iluminacion, ambiente, etc.).
- Image captioning con formato controlado: respeta la forma `step: text` y el numero de pasos solicitado.
- Capacidad de seguir ejemplos (few-shot): el screen evalua el comportamiento con instrucciones solas frente a instrucciones mas dos ejemplos.
- Lectura de texto en imagen (lettering): el repositorio incluye conjuntos de evaluacion de lectura de rotulos en fotografias COCO (`text/anchor_pool_v1.json`, `text/text_held_v1.jsonl`), lo que sugiere capacidad de OCR o lectura de texto en escena.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible como capacidad de agente; el multi-step se limita al razonamiento por pasos dentro del captioning.

## Casos de uso

- Generacion de descripciones de imagenes con trazabilidad: el modelo produce un caption acompanado de los pasos de observacion que lo justifican, lo que permite auditar por que se describio un objeto, una luz o un ambiente concreto.
- Anotacion de datasets de vision: el formato estructurado (pasos mas caption) facilita la creacion de datos de entrenamiento para otros modelos de captioning con razonamiento explicito.
- Accesibilidad: generar descripciones alternativas de imagenes para lectores de pantalla, con la posibilidad de ajustar el nivel de detalle mediante la especificacion de profundidad.
- Analisis de fotografias artisticas o de producto: el modelo puede razonar sobre iluminacion, composicion y ambiente (`light`, `mood`) ademas de enumerar objetos, util en catalogacion o curaduria.
- Lectura de rotulos en escena: los conjuntos de evaluacion de lettering sugieren uso en tareas de extraccion de texto en fotografias (senalizacion, carteles, etiquetas).
- Investigacion en razonamiento visual: el repositorio publica screens, resultados por modelo y barridos de throughput, lo que permite reproducir y comparar el comportamiento de distintos modelos sobre la misma tarea.
- Filtrado y control de calidad de descripciones generadas: las metricas de forma, rango de pensamientos y cobertura de especificacion sirven para construir evaluadores automaticos de captioning.

## Benchmarks y rendimiento

La model card incluye un screen de comportamiento sobre Qwen3.5-9B y Qwen3.5-4B (RTX PRO 6000, decodificacion greedy, thinking off), con estas lecturas por respuesta: forma mantenida, numero de pensamientos frente a la profundidad pedida, proporcion de la especificacion dicha y dos habitos prohibidos por el dataset.

| Modelo | Configuracion | Forma | Formato mantenido | Pensamientos en rango | Palabras de especificacion | s por fila (batch 4) |
|---|---|---|---|---|---|---|
| Qwen3.5-9B | instrucciones + dos ejemplos | 1.00 | 1.00 | 0.98 | 0.43 | 0.56 |
| Qwen3.5-9B | solo instrucciones | 1.00 | 1.00 | 0.43 | 0.47 | 1.42 |
| Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores corresponden al screen del autor sobre los modelos base, no a una evaluacion del adaptador LoRA frente a referencias externas.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador. El modelo base tiene 9B parametros; en precision de 16 bits requeriria del orden de 18 GB solo para pesos, mas memoria para el encoder visual y el contexto, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: la model card menciona una RTX PRO 6000 para la evaluacion. No se detallan otras GPU.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El adaptador se distribuye en formato safetensors dentro de `lora/`.
- Latencia y throughput: el screen reporta 0,56 s por fila en batch 4 para Qwen3.5-9B con instrucciones y dos ejemplos, y 1,42 s por fila con solo instrucciones. El repositorio incluye barridos de throughput (`screens/<stamp>_throughput*/`) con filas por hora, segundos por fila, tokens por segundo y memoria pico por tamano de batch, pero los valores concretos no se detallan en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen symbolic thinking: image training (este) | LoRA sobre 9B | no disponible | captioning con cadena de pensamiento estructurada | Apache-2.0 | Hugging Face (adaptador y datos) |
| Qwen3.5-9B (base) | 9B | no disponible | vision-language general | no disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | vision-language general | no disponible | Hugging Face |
| North-Micro-Vision v1.2 | no disponible | no disponible | captioning simbolico (linea hermana del autor) | no disponible | no disponible |
| GLM-4.6V-Flash v1.2 | no disponible | no disponible | captioning simbolico (linea hermana del autor) | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, salvo el screen parcial de Qwen3.5-9B y Qwen3.5-4B recogido en la seccion anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre imagenes de COCO 2017, hereda los sesgos de ese corpus.
- Riesgo de alucinacion: el formato de pensamiento explicito no garantiza veracidad; el modelo puede describir objetos o ambientes no presentes, especialmente en pasos como `mood` o `place`.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: el adaptador y los datos publicados son Apache-2.0, pero las fotografias de COCO conservan su propia licencia (listada en `licenses/coco_photo_licenses.json`) y las anotaciones de COCO son CC BY 4.0; las palabras de lettering son de COCO-Text (Veit et al., 2016). Las lineas no comerciales (-nc) no publican sus entradas.
- Caveat de produccion: el repositorio pesa 257,6 GB y esta pensado como paquete de datos, screens y adaptadores, no como un checkpoint listo para servir; el despliegue requiere cargar el adaptador sobre Qwen3.5-9B.
- El screen del autor muestra que con solo instrucciones (sin ejemplos) el modelo base acierta el rango de pensamientos solo el 43% de las veces, frente al 98% con dos ejemplos; esto condiciona el prompt de produccion.
- No se han publicado resultados de benchmarks estandar ni evaluaciones independientes del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/qwen-symbolic-thinking-image-training
- Dataset de captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Dataset recapturado: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Codigo: https://github.com/AbstractEyes/qwen-symbolic-thinking
- Guia de setup de lanes: https://github.com/AbstractEyes/qwen-symbolic-thinking/blob/main/docs/registry_and_lanes.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
