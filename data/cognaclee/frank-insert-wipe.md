# cognaclee/Frank-Insert-Wipe

## Resumen

Frank-Insert-Wipe es un repositorio de checkpoints de AdaSpeVLA, una variante de pi0.5 (OpenPI, JAX) desarrollada por el usuario cognaclee orientada a control robotico de manipulacion con un brazo Franka. El modelo predice trozos de acciones representados como splines B cubicos con nudos adaptativos, junto con una cabeza de temporizacion que decide cuando volver a consultar la politica. Se distribuye en dos variantes que solo difieren en el generador de los 11 puntos de control: una cabeza de flujo entrenada desde cero (20,4 M de parametros) y el experto de accion Gemma-300M preentrenado de pi0.5 (427,9 M con adaRMS).

El repositorio cubre dos tareas concretas, insert_tube y wipe_whiteboard, con datasets de 102 y 112 episodios respectivamente, y anade un modelo co-entrenado de cinco tareas (bread, test_tube, tennis_balls y las dos anteriores) con horizonte H=16. Los checkpoints son solo parametros en formato Orbax bajo el layout de OpenPI, sin estado del optimizador, y el repositorio ocupa 499,8 GB.

Su relevancia es doble: por un lado demuestra una receta de decodificacion de acciones con splines adaptativos y temporizacion aprendida sobre pi0.5; por otro, publica las perdidas de entrenamiento comparando ambas variantes, lo que permite evaluar el efecto de reutilizar el experto preentrenado frente a entrenar una cabeza desde cero. No incluye evaluacion en robot real ni en conjuntos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (OpenPI, JAX) modificado: AdaSpeVLA con prediccion de splines B cubicos (11 puntos de control) y cabeza de temporizacion |
| Parametros totales | no disponible (variantes: flow_head 20,4 M en la cabeza de flujo; pi05_expert 427,9 M en el experto de accion con adaRMS) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de accion H=16 (1,5 s) e intervalo de consulta 0,2-1,5 s |
| Tipos de cuantizacion | no disponible (checkpoints Orbax en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Orbax (layout OpenPI: `params/` + `assets/`), sin `train_state` del optimizador |

## Arquitectura y entrenamiento

AdaSpeVLA parte de pi0.5 y sustituye la prediccion directa de acciones por 11 puntos de control de una spline B cubica con nudos adaptativos; una cabeza de nudos calcula la densidad como tanh(motion_variation / e_crit), con e_crit calibrado por tarea a H=16 (11,98 para insert_tube y 8,96 para wipe_whiteboard). Una segunda cabeza de temporizacion decide cuando volver a consultar la politica, con intervalos entre 0,2 y 1,5 s. Los eventos de pinza para las etiquetas de temporizacion y nudos se derivan del comando de pinza, ya que la anchura medida presenta un retardo de unos 1,9 s.

El entrenamiento se inicializa desde pi05_base, con lote de 32, 40.000 pasos en la etapa de accion (decaimiento de LR durante 30.000) y 10.000 pasos adicionales para la cabeza de temporizacion con el resto congelado. La variante flow_head usa muestreo t ~ U(0,1) en flow matching, mientras que pi05_expert usa la convencion Beta(1,5,1) de pi0.5, por lo que las perdidas no son estrictamente comparables. Los datos provienen de dos camaras de 128x128, estado de 19 dimensiones y accion de 7 dimensiones a 10 Hz. En 2026-11-14 se reentrenaron cabezas de temporizacion con LR pico 3e-4 y 1e-3 para explorar la sensibilidad al ritmo de aprendizaje.

## Capacidades

- Prediccion de acciones roboticas de manipulacion en un brazo Franka para tareas de insercion y limpieza.
- Generacion de trozos de accion como splines B cubicas con nudos adaptativos, no como secuencias de acciones por paso.
- Temporizacion adaptativa: la cabeza de temporizacion decide cuando reconsultar la politica (0,2-1,5 s).
- Dos variantes de generador: cabeza de flujo de 20,4 M desde cero y experto Gemma-300M preentrenado de pi0.5 (427,9 M con adaRMS).
- Modelo co-entrenado de cinco tareas (insert_tube, wipe_whiteboard, bread, test_tube, tennis_balls) con H=16.
- Entrada multimodal: dos camaras de 128x128, estado de 19 dimensiones y accion de 7 dimensiones a 10 Hz.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento: es un modelo de politica robotica, no un LLM conversacional.

## Casos de uso

- Insercion de tubos en entornos de laboratorio: el checkpoint `insert_tube/timing-from40k-step-9999` con config `insert_tube_adaspe_timing_from40k` ejecuta la politica completa con cabeza de temporizacion entrenada sobre 16.403 fotogramas de 102 episodios.
- Limpieza de pizarra con brazo Franka: el checkpoint `wipe_whiteboard/timing-from40k-step-9999` con config `wipe_whiteboard_adaspe_timing_from40k` cubre 29.795 fotogramas de 112 episodios y planifica trayectorias de barrido continuo.
- Investigacion en decodificacion de acciones: comparar flow_head frente a pi05_expert sobre los mismos datos y estadisticas de normalizacion permite aislar el efecto de reutilizar el experto preentrenado (perdida de accion 0,030 frente a 0,086 en insert_tube).
- Politica multitarea en celula robotica: el modelo co-entrenado de cinco tareas con H=16 sirve como base para un unico controlador que alterna entre insercion, limpieza y manipulacion de objetos.
- Estudio de temporizacion adaptativa: las cabezas reentrenadas con LR 3e-4 y 1e-3 permiten analizar la sensibilidad del intervalo de consulta al ritmo de aprendizaje en despliegues con restricciones de computo.
- Reproduccion de experimentos OpenPI: el plugin `code/adaspe_train` y el commit fijado en `code/OPENPI_COMMIT` permiten reproducir el pipeline completo sobre JAX y comparar con las lineas base `Franka-Insert-Tube-pi05-step-20000` y `Franka-Wipe-Whiteboard-pi05-step-20000`.
- Prototipado de control con splines: el generador de acciones con 11 puntos de control y nudos adaptativos puede integrarse en bucles de control a 10 Hz donde la suavidad de la trayectoria es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye perdidas de entrenamiento, sin evaluacion en robot real ni en conjuntos reservados.

| Tarea | Variante | Perdida de accion, pasos 38k-40k | Perdida de temporizacion (MSE de log-intervalo), pasos 9k-10k |
|---|---|---|---|
| insert_tube | flow_head | 0,086 | 0,206 |
| insert_tube | pi05_expert | 0,030 | 0,255 |
| wipe_whiteboard | flow_head | 0,118 | 0,196 |
| wipe_whiteboard | pi05_expert | 0,040 | 0,271 |

| Pasos | insert_tube flow_head | insert_tube expert | wipe flow_head | wipe expert |
|---|---|---|---|---|
| 0-2k | 0,624 | 0,334 | 0,597 | 0,295 |
| 8-10k | 0,238 | 0,121 | 0,238 | 0,121 |
| 18-20k | 0,156 | 0,067 | 0,169 | 0,083 |
| 28-30k | 0,105 | 0,038 | 0,130 | 0,049 |
| 38-40k | 0,086 | 0,030 | 0,118 | 0,040 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El experto de accion es de 427,9 M de parametros y la cabeza de flujo de 20,4 M, pero el modelo completo incluye el backbone pi0.5 base; el repositorio ocupa 499,8 GB por acumular multiples checkpoints y variantes.
- GPU recomendadas: no disponible. El stack es JAX sobre OpenPI, por lo que se espera compatibilidad con GPUs NVIDIA de centro de datos (A100, H100) y posiblemente consumer de gama alta; el autor no publica requisitos.
- Cabe en GPU consumer: no confirmado; el tamano del experto (427,9 M) sugiere que la cabeza por si sola cabria, pero el modelo completo depende del backbone pi0.5.
- Opciones de despliegue: OpenPI con el plugin `code/adaspe_train` y el commit fijado en `code/OPENPI_COMMIT`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El intervalo de consulta de la politica es de 0,2-1,5 s y el control opera a 10 Hz, pero no se publican medidas de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frank-Insert-Wipe (AdaSpeVLA) | 20,4 M (flow_head) o 427,9 M (pi05_expert) en la cabeza; backbone pi0.5 | H=16 (1,5 s), consulta 0,2-1,5 s | Perdida de accion 0,030-0,118 en entrenamiento; sin evaluacion publicada | no disponible | Hugging Face (cognaclee/Frank-Insert-Wipe) |
| Franka-Insert-Tube-pi05-step-20000 | pi0.5 base | H estandar de pi0.5 | Linea base del autor, sin metricas publicadas en esta ficha | no disponible | Hugging Face (dddddsds31341) |
| Franka-Wipe-Whiteboard-pi05-step-20000 | pi0.5 base | H estandar de pi0.5 | Linea base del autor, sin metricas publicadas en esta ficha | no disponible | Hugging Face (dddddsds31341) |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoria (por ejemplo, otras variantes de pi0.5 o politicas de difusion para Franka) mas alla de las lineas base del propio autor.

## Limitaciones y advertencias

- No se han publicado resultados de evaluacion en robot real ni en conjuntos reservados: las cifras son perdidas de entrenamiento y no garantizan rendimiento en despliegue.
- Las perdidas de accion de flow_head y pi05_expert no son estrictamente comparables porque usan convenciones distintas de flow matching (U(0,1) frente a Beta(1,5,1)).
- La cabeza de temporizacion del experto tiene mayor perdida (0,255-0,271 frente a 0,196-0,206) porque lee una caracteristica de observacion agrupada que en esa variante solo se entrena con la perdida de nudos.
- Solo cubre dos tareas especificas mas un modelo co-entrenado de cinco tareas; no es un modelo generalista.
- El repositorio contiene unicamente parametros, sin `train_state` del optimizador, por lo que no permite reanudar el entrenamiento tal cual.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas porque el modelo no procesa lenguaje natural.
- El tamano del repositorio (499,8 GB) y la dependencia de un commit concreto de OpenPI y de un plugin propio complican la reproducibilidad y el despliegue.
- El retardo de 1,9 s entre el comando de pinza y la anchura medida condiciona las etiquetas de temporizacion y nudos, lo que puede introducir desalineaciones en el control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cognaclee/Frank-Insert-Wipe
- Dataset insert_tube: https://huggingface.co/datasets/ddddsds31341/insert-tube-lerobot
- Dataset wipe_whiteboard: https://huggingface.co/datasets/ddddsds31341/wipe-whiteboard-lerobot
- Linea base insert_tube: https://huggingface.co/ddddsds31341/Franka-Insert-Tube-pi05-step-20000
- Linea base wipe_whiteboard: https://huggingface.co/ddddsds31341/Franka-Wipe-Whiteboard-pi05-step-20000
- OpenPI: https://github.com/Physical-Intelligence/openpi
- Documentacion del plugin: `code/README.md` y `code/adaspe_train/EXPERT_VARIANT.md` dentro del repositorio
- Commit de OpenPI fijado: `code/OPENPI_COMMIT` dentro del repositorio
