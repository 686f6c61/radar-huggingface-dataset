# Choiszt/Context-for-VLA-Planner-9B

## Resumen

Context-for-VLA-Planner-9B es un modelo planificador de 9.400 millones de parametros (9,41 mil millones segun los metadatos del Hub) desarrollado por Choiszt, resultado de un ajuste fino supervisado sobre Qwen/Qwen3.5-9B. Su funcion es generar una descripcion textual estructurada de lo que un robot ha visto y lo que debe hacer a continuacion, que una politica vision-language-action (VLA) separada consume para predecir acciones motoras. Forma parte del estudio "What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models" (arXiv:2612.23105).

El modelo resuelve el problema de la condicion de contexto en politicas VLA: en lugar de pasar imagenes directamente a la politica, un planificador textual intermedio produce bloques con campos como subgoal, next, motion, displacement, progress, memory, status, layout y robot. Recibe una instruccion de tarea y un mosaico de vistas de camara (frontal y de muneca), y en llamadas posteriores tambien el mosaico anterior y su propia salida previa. Es relevante porque el estudio demuestra que politicas entrenadas con estos bloques de contexto generados por el planificador alcanzan 52,0% con pi_0.5 y 25,1% con GR00T en siete tareas RoboMME, frente a 17,1% y 9,7% de las lineas base solo con instruccion.

La arquitectura es la de Qwen3.5-9B (transformer multimodal image-text-to-text) con el codificador de vision congelado durante el ajuste. El modelo esta orientado exclusivamente al ingles y se distribuye en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 (9,41 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo; 18,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible en metadatos; la model card indica Apache License 2.0 heredada de Qwen3.5-9B, incluida en LICENSE |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B (finetune) |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de 9,41 mil millones de parametros que procesa entradas de imagen y texto y genera texto. El ajuste fino supervisado se realizo durante una epoca sobre 34.338 puntos de llamada equilibrados entre tres entornos de simulacion: LIBERO, RoboMME y RoboCasa365. Cada punto se escribio en dos formatos (texto y codigo), y los objetivos eran textos auditados generados por reglas. Se congelo el codificador de vision y se actualizaron el resto de parametros con tamano de lote efectivo de 32, tasa de aprendizaje maxima de 1e-5, 5% de warmup y decaimiento coseno, seleccionando el checkpoint con menor perdida de validacion.

La innovacion clave es el esquema de contexto condicionado: el planificador recibe un mosaico con la vista frontal arriba y la vista de muneca abajo, y en llamadas sucesivas tambien el mosaico de N pasos de control atras y el bloque de texto que el propio planificador genero. Los campos de salida varian por entorno: RoboMME tiene nueve campos posibles, RoboCasa365 ocho, y LIBERO usa scene, progress y holding. El planificador se ejecuta cada dos chunks de accion en LIBERO, cada seis en RoboCasa365 y cada diez pasos de control en RoboMME. En inferencia se usa decodificacion greedy y se generan unos 400 tokens por bloque. Durante el entrenamiento el texto previo provenia de la referencia; en despliegue el planificador lee su propia salida anterior, por lo que un error puede propagarse a llamadas posteriores.

## Capacidades

- Generacion de texto estructurado con campos especificos por entorno (subgoal, next, motion, displacement, progress, memory, status, layout, robot).
- Comprension de imagenes: procesa mosaicos de camaras de robot (vista frontal y vista de muneca).
- Razonamiento de planificacion a corto plazo para manipulacion robotica simulada.
- Condicionamiento por contexto temporal: incorpora el mosaico y el texto de llamadas anteriores.
- Salida en dos formatos: texto plano y formato codigo (anadiendo "Please output code format.").
- Capacidad conversacional segun los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes genericos ni modos de razonamiento extendido.

## Casos de uso

- Planificacion de manipulacion robotica simulada: el modelo genera el bloque de contexto que consume una politica VLA (pi_0.5 o GR00T) para predecir acciones motoras en entornos como RoboMME, RoboCasa365 o LIBERO.
- Investigacion en condicionamiento de contexto para VLA: permite comparar politicas entrenadas con contexto generado por el planificador frente a lineas base solo con instruccion, con resultados medidos en el paper (52,0% frente a 17,1% con pi_0.5).
- Generacion de subobjetivos y progreso en tareas de largo horizonte: los campos subgoal y progress permiten a la politica conocer el estado de avance de la tarea, con coincidencia del 76% en subgoal y 92% en progress en replay offline.
- Produccion de memoria textual entre llamadas: el campo memory transmite informacion de pasos anteriores al planificador y a la politica, util en tareas que requieren recordar objetos manipulados.
- Evaluacion offline de planificadores: el modelo puede usarse para replay de episodios y medir coincidencia campo a campo con textos de referencia.
- Integracion en pipelines de investigacion con transformers: al estar en formato safetensors y libreria transformers, se integra en flujos de evaluacion existentes sin conversion adicional.
- Generacion de descripciones de escena y layout: los campos layout y status describen la disposicion del espacio de trabajo y el estado de objetos, utiles para diagnostico de politicas.

## Benchmarks y rendimiento

Resultados publicados en la model card del estudio:

| Metrica | Valor | Contexto |
|---|---|---|
| RoboMME closed loop con pi_0.5 (politica entrenada con salidas del planificador 9B) | 52,0% | 7 tareas, 350 episodios emparejados por fila |
| RoboMME closed loop con GR00T (politica entrenada con salidas del planificador 9B) | 25,1% | Mismo protocolo |
| RoboMME closed loop con pi_0.5 (linea base solo instruccion, batch 9B) | 17,1% | Mismo protocolo |
| RoboMME closed loop con GR00T (linea base solo instruccion, batch 9B) | 9,7% | Mismo protocolo |
| RoboMME closed loop con pi_0.5 (politica entrenada con contexto ground-truth, planificador 9B en test) | 15,4% | Cambio de planificador en test |
| RoboMME closed loop con GR00T (politica entrenada con contexto ground-truth, planificador 9B en test) | 1,4% | Cambio de planificador en test |
| Replay offline: coincidencia exacta de subgoal | 76% | 1.175 llamadas, 32 episodios RoboMME retenidos |
| Replay offline: coincidencia exacta de progress | 92% | Mismo conjunto |
| Replay offline: coincidencia exacta de memory | 43% | Mismo conjunto |
| Replay offline: coincidencia exacta de displacement | 28% | 898 llamadas puntuadas |
| Replay offline: coincidencia exacta de object status | 5% | 980 llamadas puntuadas |
| Precisión de memory en 7 tareas RoboMME (excluyendo las 2 con video de reset no visto) | 69% | 9 tareas totales, 2 excluidas |

Las metricas de replay offline miden coincidencia exacta campo a campo con la redaccion y valores de referencia, y no miden directamente el exito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 18,8 GB en safetensors, lo que sugiere pesos en precision completa (bf16/fp16) de unos 18,8 GB. Con cuantizacion a 8 bits se situaria en torno a 9-10 GB y a 4 bits en torno a 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no disponible en la documentacion. Por tamano, una GPU con 24 GB (RTX 4090, A10G, L4 de 24 GB) podria ejecutar los pesos en bf16 con margen limitado para el contexto; A100 40/80 GB y H100 son opciones seguras para bf16.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en bf16 con contexto corto, y en GPUs de 12-16 GB solo con cuantizacion, que no se distribuye oficialmente.
- Opciones de despliegue: transformers (libreria declarada). vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint; al ser un modelo multimodal con safetensors, transformers es la via soportada.
- Latencia y throughput: no disponible. El paper usa decodificacion greedy con unos 400 tokens por bloque, y el planificador se invoca cada 2 chunks de accion en LIBERO, cada 6 en RoboCasa365 y cada 10 pasos de control en RoboMME.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card compara el planificador 9B con lineas base de instruccion y con politicas entrenadas con contexto ground-truth, pero no con otros planificadores de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento RoboMME (pi_0.5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Context-for-VLA-Planner-9B | 9,41 mil millones | No disponible | 52,0% (politica entrenada con sus salidas) | Apache 2.0 heredada (segun model card) | Hugging Face (Choiszt) |
| Linea base solo instruccion (batch 9B) | No disponible | No disponible | 17,1% | No disponible | Referencia del paper |
| Politica con contexto ground-truth + planificador 9B en test | No disponible | No disponible | 15,4% | No disponible | Referencia del paper |

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documentan capacidades multilingues.
- No tiene acceso a estado del simulador, estado numerico del robot ni acciones; solo ve mosaicos de camara y texto.
- En despliegue el planificador lee su propia salida anterior, por lo que un error puede propagarse a llamadas posteriores; el entrenamiento uso texto de referencia.
- La coincidencia en replay offline es baja en displacement (28%) y object status (5%), lo que indica fragilidad en esos campos.
- En dos de las nueve tareas RoboMME la memoria de referencia describe un video de reset que el planificador nunca ve; la precision de memory en las siete restantes es del 69%.
- Las evaluaciones se realizaron en manipulacion simulada; no se establece fiabilidad en un robot fisico.
- La licencia no figura en los metadatos del Hub; la model card indica Apache License 2.0 heredada de Qwen3.5-9B, pero conviene verificar el archivo LICENSE antes de uso comercial.
- No se distribuyen cuantizaciones oficiales; el repo pesa 18,8 GB en safetensors.
- El formato de salida debe coincidir con el que vio la politica downstream durante el entrenamiento (nueve campos en RoboMME, ocho en RoboCasa365, tres en LIBERO); un formato incorrecto degrada el rendimiento.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin senales de validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Choiszt/Context-for-VLA-Planner-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2612.23105
- Tablas de evaluacion y curvas de entrenamiento: https://huggingface.co/datasets/Choiszt/Context-for-VLA-Results
- Ejecuciones de entrenamiento VLA (WandB): https://wandb.ai/choiszt/context-for-vla-paper
