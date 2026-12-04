# chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_10k

## Resumen

El modelo `chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_10k` es un checkpoint de politica robotica (vision-language-action, VLA) obtenido mediante fine-tuning de `lerobot/pi05_base` sobre el dataset `HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled`. Lo desarrolla el usuario chomeed dentro del ecosistema LeRobot 0.6.2 y de la extension `lerobot_foveavla` (rama `subtask2-only-new`), y esta especializado en una unica tarea de manipulacion bimanual: la insercion de un cable en un modulo de control (tarea 2, subtarea 2 del entorno Hyundai Duet).

Tecnicamente es una politica pi0.5 (arquitectura VLA basada en transformer, heredada de `lerobot/pi05_base`) con ~4.145 millones de parametros almacenados en safetensors y un repositorio de 16,6 GB. La innovacion principal es la incorporacion de FoveaVLA: el modelo predice ventanas de recorte (crops) sobre las vistas de camara y, ademas, genera como primer token la subtarea actual de alto nivel, que condiciona tanto las vistas de entrada como el prompt. La salida es un chunk de 30 acciones de 18 dimensiones expresadas de forma relativa al estado actual.

Es relevante para investigadores en robotica de imitacion y VLA porque documenta un pipeline completo de entrenamiento con DAgger, muestreo por clases (SIRIUS), etiquetado de subtareas y prediccion de regiones de atencion, todo reproducible con LeRobot y registrado en W&B. No obstante, es un checkpoint intermedio (10.000 de 20.000 updates) y de alcance muy restringido: una sola subtarea de una sola tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 + FoveaVLA (transformer, politica `pi05_foveavla_subtask`) |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16 con pesos maestros fp32; no se documentan cuantizaciones de inferencia) |
| Idiomas soportados | no disponibles (prompt de tarea en ingles, pero no se declara soporte multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

Se parte de `lerobot/pi05_base`, una politica VLA de tipo pi0.5, y se le anade la extension FoveaVLA con prediccion de subtarea de alto nivel. En cada consulta el modelo recibe tres vistas completas (d405_left y d405_right a 240x424 y zed_mini a 720x1280), un vector de estado de 26 dimensiones, y opcionalmente hasta dos recortes dependientes de la subtarea: un recorte fijo de la camara de pecho d435 (ventana x 400-1120 sobre 1280x720) para la subtarea de hand-over, y recortes de zed_mini (160x160 alrededor del puerto) y d405_left (x 256-416, y 0-160 sobre 424x240) para la insercion. El modelo predice el centro y el tamano de las ventanas de zed_mini y d405_left (3 valores cada una, 8 frames hacia delante); la ventana de d435 nunca se predice.

El estado de 26 valores combina 18 articulaciones, corriente de los pulgares izquierdo y derecho (mA) y fuerza y par de la muneca izquierda (N y N m, compensados por gravedad y puestos a cero con la media del segundo previo al inicio de la insercion). La funcion de perdida es flujo mas 0,1 x entropia cruzada de subtarea mas 0,1 x entropia cruzada de caja. El entrenamiento usa 188 episodios y 492.765 frames (37 demostraciones humanas y 151 episodios DAgger de las rondas 1-4), batch efectivo de 128 (64 por GPU en 2 B200 con DDP), AdamW con pico de learning rate 2,5e-05, warmup de 1.000 pasos y decaimiento coseno hasta 2,5e-06 en 20.000 pasos, autocast bf16 con pesos maestros fp32 y gradient checkpointing. El muestreo SIRIUS fija proporciones por clase independientemente de su tamano: 50% demostraciones, 40% frames de intervencion, 0% los 3 s previos a una intervencion y 10% rollouts autonomos. La perdida de entrenamiento en este paso es 0,010.

## Capacidades

- Generacion de acciones de manipulacion bimanual: produce chunks de 30 acciones de 18 dimensiones (objetivos articulares) relativas al estado actual, manteniendo absolutas las articulaciones right_index_joint2/3 y left_index_joint2/3.
- Prediccion de subtarea de alto nivel: escribe primero la subtarea actual (grasp, turn head, hand-over, approach, insertion) y condiciona con ella las vistas y el prompt.
- Atencion foveal aprendida: predice ventanas de recorte sobre zed_mini y d405_left con 8 frames de antelacion.
- Fusion multimodal de tres camaras mas estado propioceptivo y de fuerza/par.
- Condicionamiento por prompt de tarea en lenguaje natural (por ejemplo, "insert the cable into the control module").
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbolico: es una politica de control, no un LLM de proposito general.
- Capacidades multilingues: no disponibles; el prompt de tarea esta en ingles y no se declara soporte de otros idiomas.
- No dispone de vision general, audio ni modo thinking.

## Casos de uso

- Insercion de cable en modulo de control en linea de montaje: es el caso para el que fue entrenado; se consulta cada 30 pasos de control y se ejecuta el chunk completo de 30 acciones sobre el robot Hyundai Duet.
- Hand-over bimanual cableado: la subtarea de pasar el cable de la mano derecha a la izquierda usa el recorte fijo de la camara d435 y el estado de fuerza/par de la muneca izquierda para sincronizar la entrega.
- Alineacion fina con realimentacion de fuerza: durante la insercion el modelo usa fuerza y par compensados por gravedad y puestos a cero justo antes del contacto, lo que permite detectar el encaje sin depender solo de la vision.
- Investigacion en atencion foveal para VLA: el modelo expone `last_box` y `last_subtask`, lo que permite analizar y depurar que regiones mira en cada paso y como evoluciona la prediccion de subtarea.
- Reentrenamiento con DAgger: el pipeline SIRIUS con proporciones fijas por clase (50/40/0/10) sirve como referencia para reproducir el bucle de intervencion humana en otras tareas de ensamblaje.
- Base para extension a subtareas 1 y 3 de la tarea 2: el checkpoint puede servir de inicializacion para fine-tuning adicional, aunque la model card advierte que esas subtareas no estan entrenadas.
- Prototipado de politicas VLA en LeRobot 0.6.2: util para equipos que ya usan LeRobot y quieren evaluar el acoplamiento de `pi05_foveavla_subtask` con preprocesadores y postprocesadores personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento en el paso 10.000 (0,010), que no es comparable con MMLU, HumanEval, GSM8K ni con metricas de exito en robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.145 millones de parametros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A ello hay que sumar activaciones de tres imagenes de alta resolucion (720x1280 y 240x424) y el chunk de 30 acciones.
- GPU recomendadas: el entrenamiento se hizo en 2 x B200; para inferencia se recomienda al menos una GPU de 24 GB (RTX 4090, L40S) o superior (A100, H100) si se quiere margen para bf16 y vision de alta resolucion.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) o RTX 3090 (24 GB) con bf16, aunque no se documenta una configuracion probada.
- Opciones de despliegue: LeRobot 0.6.2 con `lerobot_policy_pi05_foveavla` (rama `subtask2-only-new`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para una politica de control.
- Latencia y throughput: no disponibles. La model card solo indica que se consulte cada 30 pasos de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (pi05_foveavla_subtask) | 4.145 M | no disponible | no disponible | Hugging Face, LeRobot 0.6.2 | Especializado en subtarea 2 de tarea 2; 10k/20k updates |
| lerobot/pi05_base | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que parte el fine-tuning; proposito general VLA |
| Otros checkpoints del mismo autor (task2_*) | no disponible | no disponible | no disponible | Hugging Face | Variantes de la misma tarea con distintas configuraciones de crop, chunk o muestreo |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Alcance muy restringido: solo entrena la subtarea 2 de la tarea 2 (insercion de cable); las subtareas 1 y 3 no estan entrenadas y el modelo no las ejecutara correctamente.
- Checkpoint intermedio: 10.000 de 20.000 updates; el autor no garantiza que sea el mejor punto de la curva.
- Dependencia de version: requiere LeRobot 0.6.2 y la rama `subtask2-only-new`; no esta portado a la rama 0.6.1 del robot, lo que puede romper integraciones existentes.
- Dependencia de hardware y calibracion: el estado incluye corrientes de pulgares y fuerza/par de la muneca izquierda con compensacion de gravedad y puesta a cero previa a la insercion; un montaje distinto invalida las estadisticas de normalizacion almacenadas en `policy_preprocessor_*` y `policy_postprocessor_*`.
- Riesgo de alucinacion en la prediccion de subtarea y de cajas: si el modelo predice mal la subtarea o la ventana foveal, las acciones derivadas pueden ser incorrectas; no hay mecanismo de verificacion explicito.
- Sesgos de datos: 151 de 188 episodios son DAgger (intervenciones humanas), y el muestreo SIRIUS sobrepondera demostraciones e intervenciones; el comportamiento puede degradarse en distribuciones no cubiertas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegar en produccion.
- Idiomas: no se declara soporte multilingue; el prompt de tarea esta en ingles.
- No apto para tareas de texto, codigo o razonamiento general: es una politica de control, no un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_10k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Repositorio `lerobot_foveavla` (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en W&B: https://wandb.ai/meeroro56/hyundai_duet/runs/ewmcgko3
