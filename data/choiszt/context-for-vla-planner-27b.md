# Choiszt/Context-for-VLA-Planner-27B

## Resumen

Context-for-VLA-Planner-27B es un modelo de tipo vision-language-action (VLA) planner desarrollado por Choiszt, obtenido mediante fine-tuning supervisado de Qwen/Qwen3.5-27B. Su funcion es generar una descripcion estructurada en texto de lo que un robot ha visto y de lo que debe hacer a continuacion, de modo que una politica VLA separada (como π₀.₅ o GR00T) pueda leer ese texto y predecir acciones motoras. No controla el robot directamente: actua como modulo de planificacion intermedio entre la percepcion visual y el modelo de accion.

El modelo resuelve el problema de la condicionacion por contexto en robots manipuladores: en lugar de alimentar directamente al policy con imagenes, se le proporciona un bloque de texto con campos como subgoal, progress, memory o displacement, generado a partir de mosaicos de camaras (vista frontal y de muneca). La arquitectura subyacente es la de Qwen3.5-27B, un transformer multimodal de 27B parametros con pipeline image-text-to-text, y el checkpoint pesa 54,7 GB en el repositorio de Hugging Face.

Es relevante ahora porque forma parte del estudio "What Should a Planner Tell an Action Model?" (arXiv:2612.23105), que demuestra que la condicionacion con texto estructurado mejora sustancialmente el exito en tareas de manipulacion simulada: 50,0% con π₀.₅ frente a un 15,7% de baseline solo con instruccion en RoboMME. El modelo esta disenado para despliegue en simulacion (LIBERO, RoboMME, RoboCasa365) y no se ha validado en robots fisicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-27B, pipeline image-text-to-text) |
| Parametros totales | 27B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache License 2.0 (heredada del modelo base Qwen3.5-27B) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B y se ha afinado con fine-tuning supervisado durante una epoca sobre 34.338 puntos de llamada balanceados entre los entornos LIBERO, RoboMME y RoboCasa365. Cada punto se escribio en dos formatos (texto libre y variante de codigo), y los objetivos fueron textos auditados generados por reglas. Durante el entrenamiento se congelo el encoder de vision y se actualizaron el resto de parametros con batch efectivo de 32, learning rate pico de 1e-5, 5% de warmup y decaimiento coseno. Se selecciono el checkpoint con menor perdida de validacion.

La innovacion tecnica principal no reside en la arquitectura del transformer, sino en el formato de salida: el planner produce una frase de tarea seguida de campos estructurados (subgoal, next, motion, displacement, progress, memory, status, layout, robot en RoboMME; ocho campos en RoboCasa365; scene, progress y holding en LIBERO). La inferencia se realiza con decodificacion greedy, generando unos 400 tokens por bloque. El planner se invoca cada dos chunks de accion en LIBERO, cada seis en RoboCasa365 y cada diez pasos de control en RoboMME. Un aspecto critico es que en entrenamiento el contexto previo provenia de la referencia, mientras que en despliegue el planner lee su propia salida anterior, de modo que un error puede propagarse a llamadas posteriores.

## Capacidades

- Generacion de texto estructurado con campos especificos por entorno (subgoal, progress, memory, displacement, status, layout, robot, etc.).
- Razonamiento visual sobre mosaicos de camaras: recibe la vista frontal y la vista de muneca del gripper, con la frontal arriba y la de muneca abajo.
- Planificacion multi-paso con memoria: en llamadas posteriores incorpora el mosaico anterior y su propia salida previa para mantener coherencia temporal.
- Salida en dos formatos: texto libre y variante de codigo (anadiendo la instruccion "Please output code format").
- Soporte de entrada image-text-to-text (imagenes y texto combinados en el prompt).
- Capacidad conversacional basica (tag conversational) y compatibilidad con endpoints.
- No dispone de acceso a estado del simulador, estado numerico del robot ni acciones; toda su informacion proviene de imagenes y texto.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Planificacion de manipulacion robotica en simulacion: el modelo genera el bloque de contexto que un policy VLA (π₀.₅, GR00T) lee para predecir acciones motoras; es adecuado porque el estudio demuestra mejoras de 50,0% frente a 15,7% en RoboMME.
- Investigacion en condicionacion por contexto para VLA: permite reproducir el estudio de arXiv:2612.23105 comparando politicas con y sin planner, gracias a los formatos documentados para LIBERO, RoboMME y RoboCasa365.
- Generacion de subgoals y progreso en tareas de largo horizonte: el campo subgoal coincide con la referencia en el 76% de 1.175 llamadas y progress en el 91%, lo que lo hace util para descomponer tareas en pasos intermedios.
- Seguimiento temporal con memoria: el campo memory (69% de acierto en siete tareas de RoboMME) permite mantener contexto de lo ya realizado entre llamadas separadas por varios pasos de control.
- Integracion en pipelines de evaluacion offline: el modelo puede ejecutarse sobre episodios grabados para generar bloques de contexto y medir acuerdo campo a campo con referencias, sin necesidad de un simulador activo.
- Prototipado de agentes roboticos con salida en codigo: la variante de codigo permite que el bloque generado se consuma directamente en scripts de control o en pipelines de evaluacion automatizada.
- Generacion de descripciones de escena (campo layout y status): util para tareas de percepcion estructurada donde se necesita un resumen textual del estado de los objetos en el espacio de trabajo.

## Benchmarks y rendimiento

| Metrica | Resultado | Baseline / referencia |
|---|---|---|
| RoboMME closed-loop con π₀.₅ (7 tareas, 350 episodios emparejados) | 50,0% | 15,7% (solo instruccion) |
| RoboMME closed-loop con GR00T | 29,4% | 8,6% (solo instruccion) |
| Offline replay: subgoal exacto (1.175 llamadas) | 76% | referencia |
| Offline replay: progress exacto | 91% | referencia |
| Offline replay: memory exacto | 43% (69% en 7 tareas sin video de reset) | referencia |
| Offline replay: displacement exacto (898 llamadas puntuadas) | 29% | referencia |
| Offline replay: object status exacto (980 llamadas) | 17% | referencia |

Los resultados de replay offline miden coincidencia exacta a nivel de campo con la redaccion y valores de referencia, y no miden directamente el exito de la tarea. La comparacion full-context de 9B utilizo un batch de evaluacion separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio pesa 54,7 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos en precision de entrenamiento; no se han publicado cifras de VRAM por cuantizacion.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (27B), el despliegue en precision completa requiere GPUs de clase A100/H100 de 80 GB o superiores; no hay datos oficiales que lo confirmen.
- Cabe en consumer GPU: no disponible. No se documentan cuantizaciones (GGUF, AWQ, GPTQ) para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card indica decodificacion greedy y unos 400 tokens generados por bloque, con invocaciones cada 2 chunks de accion en LIBERO, cada 6 en RoboCasa365 y cada 10 pasos de control en RoboMME.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Context-for-VLA-Planner-27B | 27B | no disponible | Planner VLA via texto estructurado | Apache 2.0 (heredada) | Hugging Face, 40 descargas |
| Qwen/Qwen3.5-27B | 27B | no disponible | Modelo base multimodal image-text-to-text | Apache 2.0 | Hugging Face |
| π₀.₅ (policy VLA) | no disponible | no disponible | Policy de accion motora que consume el planner | no disponible | no disponible |
| GR00T (policy VLA) | no disponible | no disponible | Policy de accion motora que consume el planner | no disponible | no disponible |

La comparacion relevante es con su modelo base Qwen3.5-27B: el planner anade el fine-tuning para generar bloques de contexto estructurados especificos de robotica. Frente a los policies VLA (π₀.₅, GR00T), no son alternativas directas sino consumidores de la salida del planner; el estudio reporta 50,0% y 29,4% de exito al emparejarlos con este planner.

## Limitaciones y advertencias

- El modelo no tiene acceso a estado del simulador, estado numerico del robot ni acciones; toda su informacion proviene de imagenes y texto.
- En despliegue el planner lee su propia salida anterior, por lo que un error puede propagarse a llamadas posteriores (en entrenamiento el contexto previo era de referencia).
- Los experimentos se limitan a manipulacion simulada; no se ha establecido fiabilidad en un robot fisico.
- El campo memory tiene un acierto bajo (43% global) porque en nueve tareas de RoboMME la referencia describe un video de reset que el planner nunca ve; en las siete tareas restantes sube al 69%.
- Los campos displacement (29%) y object status (17%) presentan exactitud baja frente a la referencia.
- Los resultados de replay offline miden coincidencia de redaccion y valores con la referencia, no exito de tarea.
- Idioma limitado al ingles.
- Licencia: la model card indica Apache 2.0 heredada de Qwen3.5-27B, pero el campo de licencia del repositorio aparece como no disponible; conviene verificar el archivo LICENSE antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo esta disenado para un formato de prompt y salida muy especifico por entorno; usar un formato distinto al visto en entrenamiento por el policy puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Choiszt/Context-for-VLA-Planner-27B
- Proyecto (Space): https://huggingface.co/spaces/Choiszt/Context-for-VLA
- Paper: https://arxiv.org/abs/2612.23105
- Resultados y curvas de entrenamiento: https://huggingface.co/datasets/Choiszt/Context-for-VLA-Results
- Ejecuciones de entrenamiento VLA (WandB): https://wandb.ai/choiszt/context-for-vla-paper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
