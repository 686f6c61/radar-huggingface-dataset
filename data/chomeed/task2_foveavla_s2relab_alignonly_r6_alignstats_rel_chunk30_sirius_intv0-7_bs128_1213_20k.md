# chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_20k

## Resumen

Checkpoint intermedio (20.000 de 30.000 actualizaciones de optimizador) de un modelo de politica robotica para manipulacion, construido sobre `lerobot/pi05_base` (arquitectura pi0.5) con la extension FoveaVLA y prediccion de subtareas de alto nivel. Lo desarrolla el usuario `chomeed` en el contexto del proyecto HDR-SRL, y esta especializado en una unica habilidad: la insercion de un cable en un puerto dentro de la tarea 2 (primer cable) del entorno Hyundai DUET.

El modelo recibe tres vistas completas de camara (`d405_left`, `d405_right`, `zed_mini`), hasta dos recortes dependientes de la subtarea y un vector de estado de 26 dimensiones (18 articulaciones, corriente de los pulgares y fuerza/par de la muneca izquierda), y emite una accion de 18 dimensiones en chunks de 30 pasos. Su relevancia es acotada pero clara: documenta una receta concreta de ajuste fino con datos de DAgger, muestreo por clases (SIRIUS) y atencion foveal sobre recortes, reproducible a partir de los repositorios enlazados.

No es un modelo de proposito general: solo esta entrenado con los fotogramas etiquetados como "align and insert the cable into the port" y debe arrancarse cuando el cable ya esta en la mano izquierda frente al puerto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-lenguaje-accion) con extension FoveaVLA y cabeza de prediccion de subtarea; framework LeRobot 0.6.2 `pi05_foveavla_subtask` |
| Parametros totales | 4.145.521.424 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: 3 imagenes completas + hasta 2 recortes + prompt con estado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | no disponibles (el prompt incluye etiquetas de subtarea en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot`; repo de 16,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se ajusta con el tipo de politica `pi05_foveavla_subtask`. La entrada combina tres camaras completas (`d405_left`, `d405_right`, `zed_mini`), recortes condicionados por la subtarea previa y un estado de 26 valores: 18 articulaciones, corriente actual de los pulgares izquierdo y derecho en mA, y fuerza (N) y par (N m) de la muneca izquierda compensados por gravedad, promediados por fotograma y puestos a cero con la media del segundo previo al inicio de la insercion. La salida es una accion de 18 dimensiones en chunks de 30 pasos (`n_action_steps=30`), relativa al estado actual salvo cuatro articulaciones que se mantienen absolutas (`right_index_joint2`, `right_index_joint3`, `left_index_joint2`, `left_index_joint3`).

El entrenamiento usa 287 episodios (unos 282.000 fotogramas, 2,61 h de las 757.000 disponibles): 37 demostraciones y 250 episodios de DAgger de las rondas 1 a 6, excluyendo los 80 episodios de `align_insert_demo_r1` por diferencias de pose del brazo derecho (0,1-0,3 rad en cinco articulaciones). El muestreo es por clases con ratios fijos: 70% fotogramas de intervencion humana, 25% demostraciones y como maximo 5% de rollout autonomo, con 0% para los 3,0 s previos a cada intervencion. Se entrena con AdamW (lr pico 2,5e-05, warmup 1000, coseno hasta 2,5e-06 en 30.000 pasos), batch efectivo 128 (64 por GPU en 2x B200 con DDP), autocast bf16 con pesos maestros fp32 y gradient checkpointing. La funcion de perdida es flow matching mas 0,1 x entropia cruzada de subtarea mas 0,1 x entropia cruzada de caja. Los recortes se desplazan hasta un 5% durante el entrenamiento y no hay crop dropout. La perdida de entrenamiento en el paso 20.000 es 0,007.

La innovacion principal es la atencion foveal: el modelo predice por si mismo las ventanas de `zed_mini` (160x160 px alrededor del puerto) y `d405_left` (x 256-416, y 0-160 sobre 424x240), con 8 fotogramas de anticipacion, mientras que la ventana de `d435` (x 400-1120 sobre 1280x720) es fija y nunca se predice. Como la etapa de un fotograma es la etiqueta de 1 s antes, el primer segundo de cada insercion se entrena sin recortes y sin fuerza/par en el prompt, igual que en la primera consulta tras `policy.reset()`.

## Capacidades

- Prediccion de acciones de manipulacion en espacio de 18 dimensiones con horizonte de chunk de 30 pasos.
- Prediccion de la subtarea actual antes de emitir acciones; en este checkpoint siempre escribe la subtarea de alineacion e insercion.
- Atencion foveal: seleccion autonoma de ventanas de imagen sobre `zed_mini` y `d405_left` a 8 fotogramas vista.
- Fusion multimodal de tres camaras RGB, estado articular, corriente de pinzas y fuerza/par de muneca.
- Condicionamiento por prompt con fuerza y par solo en la subtarea de insercion.
- No soporta tool calling, agentes, generacion de texto libre, codigo, matematicas, vision general ni audio: es un modelo de politica robotica.
- Multilingue: no aplica; las etiquetas de subtarea estan en ingles.

## Casos de uso

- Insercion de precision de un cable en un puerto con robot bimanual: el modelo emite acciones relativas de 18 dimensiones en chunks de 30 pasos, adecuado porque fue entrenado exclusivamente con fotogramas de alineacion e insercion y normalizado con las estadisticas de esos fotogramas.
- Etapa final de una politica jerarquica de tarea completa: se invoca cuando un modelo de tarea completa escribe la subtarea de alineacion, ya que este checkpoint asume el cable en la mano izquierda frente al puerto y no cubre agarre, giro de cabeza, traspaso ni aproximacion.
- Control con realimentacion de fuerza: al incluir fuerza (N) y par (N m) de la muneca izquierda en el prompt, es util en tareas de contacto donde la vision sola no detecta el encaje del conector.
- Aprendizaje por refuerzo con intervenciones humanas (DAgger): el muestreo da un 70% de peso a fotogramas de intervencion, por lo que el modelo esta orientado a corregir desviaciones en la fase de insercion.
- Investigacion en atencion foveal para robotica: sirve como referencia reproducible para evaluar la prediccion de ventanas de recorte (3 valores por ventana, 8 fotogramas adelante) frente a recortes fijos.
- Evaluacion de recetas de ajuste fino sobre pi0.5: el checkpoint documenta hiperparametros completos (lr, warmup, batch, ratios SIRIUS, perdida desglosada), util como linea base en experimentos comparativos.
- Recoleccion de datos dirigida: al conocer que el modelo falla fuera de su rango de normalizacion, permite decidir que episodios adicionales de DAgger grabar para las subtareas no cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la perdida de entrenamiento en el paso 20.000: 0,007.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el repo pesa 16,6 GB en safetensors, lo que sugiere del orden de 16-17 GB en bf16 para los pesos, mas el coste de las tres imagenes y los recortes.
- GPU de entrenamiento documentadas: 2x B200 con 64 muestras por GPU y batch efectivo 128.
- GPU recomendadas para inferencia: no disponibles; no se indica hardware de despliegue.
- Cabe en GPU de consumo: no disponible; no se especifica cuantizacion ni requisitos minimos.
- Opciones de despliegue: LeRobot 0.6.2 con `--policy.type=pi05_foveavla_subtask --policy.pretrained_path=lerobot/pi05_base` y la rama `subtask2-only-new` de `lerobot_foveavla`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Restriccion de version: el codigo no esta portado a la rama de LeRobot 0.6.1 del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (`chomeed/task2_foveavla_..._20k`) | 4.145.521.424 | 3 camaras + hasta 2 recortes + estado 26-D | no disponible | Hugging Face, 0 descargas, 0 likes | Solo subtarea de insercion; 20k de 30k pasos |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | Hugging Face (modelo base) | Modelo base del que parte el ajuste; cobertura de tarea completa |
| Otros checkpoints del mismo autor (rondas DAgger 1-6) | no disponible | misma arquitectura FoveaVLA | no disponible | Hugging Face | No se detallan en la informacion disponible |

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Alcance muy restringido: solo cubre la subtarea "align and insert the cable into the port"; las subtareas 1 y 3 de la tarea 2 no estan entrenadas.
- Uso incorrecto fuera de contexto: los rangos articulares de agarre, giro de cabeza, traspaso y aproximacion quedan fuera de su normalizacion, por lo que no debe invocarse en esas fases.
- Checkpoint intermedio: 20.000 de 30.000 actualizaciones; no es el modelo final del entrenamiento.
- Incompatibilidad de version: requiere LeRobot 0.6.2; no esta portado a la rama 0.6.1 del robot.
- Dependencia de la subtarea previa: los recortes y la inclusion de fuerza/par en el prompt dependen de la subtarea de la consulta anterior (etiqueta de 1 s antes en entrenamiento), y el primer segundo tras `policy.reset()` se ejecuta sin recortes ni fuerza/par.
- Datos excluidos: los 80 episodios de `align_insert_demo_r1` no se usaron por diferencias de pose del brazo derecho; un episodio de la ronda 6 nunca alcanza la insercion.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Riesgo de sobreajuste al entorno: el entrenamiento se limita a 287 episodios de un unico montaje (Hyundai DUET) con camaras y sensores concretos (d405, zed_mini, d435), sin datos de otros entornos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de exito en tarea fuera de la perdida de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es la prediccion erronea de subtarea o de ventana foveal, que el modelo puede emitir con confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_20k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset principal: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido (ronda 5): https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset DAgger (ronda 6): https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Repositorio de codigo (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Ejecucion de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/goczf9s4
