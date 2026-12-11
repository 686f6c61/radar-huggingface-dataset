# HelpMumHQ/nanoMaternalPFN

## Resumen

nanoMaternalPFN es un clasificador tabular de tipo prior-fitted network (PFN) desarrollado por HelpMumHQ, una organizacion vinculada a un chatbot de salud materna. El modelo resuelve el problema de clasificacion tabular con muy pocas etiquetas: en lugar de entrenar un clasificador especifico por tarea, se condiciona en tiempo de inferencia sobre un conjunto reducido de ejemplos etiquetados (entre 16 y 64 registros en la evaluacion publicada). Es relevante ahora porque demuestra que un modelo de apenas 356.547 parametros puede aproximarse al rendimiento de TabPFN v2 en tareas retrospectivas de salud materna, con una huella de memoria y latencia muy inferiores.

La familia incluye tres tamanos: Tiny (356.547 parametros), Small (829.827) y Base (2.750.403). La comparacion emparejada publicada se centra en los dos checkpoints Tiny v2 (Generic y Mix70); Small fue un piloto entrenado por separado. El modelo se entrena con tablas sinteticas y esta pensado exclusivamente para investigacion en clasificacion tabular con pocas etiquetas, no para soporte a decision clinica ni estimacion de riesgo individual.

La relevancia practica esta en su eficiencia: 6,01 ms de latencia en caliente frente a 66,38 ms de TabPFN v2 en un solo hilo de CPU x86-64, con 283 MiB de memoria pico frente a 527 MiB. No obstante, la evidencia publicada no detecta diferencias significativas en AUROC y TabPFN v2 obtiene mejor exactitud observada, Brier score y ECE15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prior-fitted network (PFN) para clasificacion tabular; condicionada en inferencia sobre ejemplos etiquetados de soporte |
| Parametros totales | Tiny: 356.547; Small: 829.827; Base: 2.750.403 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el limite practico es el numero de registros de soporte etiquetados; evaluado con 16-64 registros) |
| Tipos de cuantizacion | No disponible; se distribuyen checkpoints PyTorch y un fichero ONNX |
| Idiomas soportados | No disponible (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (checkpoint de 1.449.354 bytes por checkpoint) y ONNX (Tiny Generic, 1.523.543 bytes) |

## Arquitectura y entrenamiento

nanoMaternalPFN sigue el paradigma de prior-fitted network: el modelo se entrena una sola vez sobre tareas tabulares sinteticas y, en inferencia, recibe un conjunto de soporte etiquetado sobre el que condiciona la prediccion. Esto elimina el reentrenamiento por tarea y permite clasificar con muy pocas etiquetas (16-64 registros en la evaluacion). Los tres tamanos comparten el mismo diseno, escalando en capacidad desde Tiny hasta Base.

El entrenamiento utiliza tablas sinteticas, de modo que los priors sinteticos codifican supuestos de simulacion que pueden no reflejar la distribucion real de los datos clinicos. La evaluacion emparejada cubre ocho tareas retrospectivas procedentes de siete cohortes fuente, con 471 extracciones emparejadas y TabPFN v2 (estimador unico) como comparador. Se probo tambien un barrido de priors especificos de salud materna, que no produjo mejoras que sobrevivieran al ajuste por comparaciones multiples.

## Capacidades

- Clasificacion tabular con pocas etiquetas (few-label): condiciona la prediccion sobre un conjunto de soporte etiquetado en tiempo de inferencia.
- Aprendizaje en contexto (in-context learning) sobre tablas, sin reentrenamiento por tarea.
- Ejecucion en CPU: inferencia en un solo hilo x86-64 con PyTorch, y exportacion a ONNX Runtime.
- Tres tamanos disponibles (Tiny, Small, Base) para ajustar el compromiso entre coste y capacidad.
- No soporta generacion de texto, codigo, vision, audio ni tool calling: es un clasificador tabular puro.
- No dispone de modo de razonamiento explicito ni de capacidades multilingues.

## Casos de uso

- Investigacion en clasificacion tabular con muy pocas etiquetas: usar el modelo como baseline ligero en experimentos donde el etiquetado es costoso, condicionando sobre 16-64 registros de soporte.
- Prototipado rapido en entornos sin GPU: desplegar el checkpoint Tiny en CPU (283 MiB de memoria pico) para iterar sobre pipelines de datos tabulares antes de invertir en modelos mayores.
- Evaluacion comparativa de PFN: emplear nanoMaternalPFN como referencia de bajo coste frente a TabPFN v2 en estudios de reproducibilidad y analisis de sesgo de comparadores.
- Despliegue en dispositivos con recursos limitados: el fichero ONNX de 1,5 MB permite integrar el clasificador en servicios edge o contenedores minimos con ONNX Runtime.
- Docencia y divulgacion sobre prior-fitted networks: el tamano Tiny y la licencia Apache-2.0 facilitan su uso en materiales didacticos y ejercicios practicos.
- Filtrado preliminar en pipelines de datos de salud materna (solo investigacion): aplicar el modelo a cohortes retrospectivas para estudiar la viabilidad de clasificadores ligeros, siempre con validacion externa antes de cualquier uso real.

## Benchmarks y rendimiento

Resultados de la evaluacion emparejada publicada (ocho tareas retrospectivas, siete cohortes, 16-64 registros etiquetados, 471 extracciones emparejadas, comparador TabPFN v2):

| Metrica | nanoMaternalPFN Tiny Generic | nanoMaternalPFN Tiny Mix70 | TabPFN v2 |
|---|---|---|---|
| Diferencia de AUROC (pp) | +0,41 (IC 95% a nivel de cohorte: -3,42 a +4,23) | -0,05 (IC 95%: -2,54 a +2,43) | Referencia |
| Exactitud observada | Inferior a TabPFN v2 | Inferior a TabPFN v2 | Superior |
| Brier score | Superior (peor) a TabPFN v2 | Superior (peor) a TabPFN v2 | Inferior (mejor) |
| ECE15 | Superior (peor) a TabPFN v2 | Superior (peor) a TabPFN v2 | Inferior (mejor) |

Rendimiento de inferencia (CPU x86-64, PyTorch, un hilo):

| Metrica | nanoMaternalPFN | TabPFN v2 |
|---|---|---|
| Latencia en caliente | 6,01 ms | 66,38 ms |
| Primera prediccion | 1,20 s | 3,22 s |
| Memoria pico | 283 MiB | 527 MiB |
| ONNX Runtime | 0,34 s, 121 MiB, etiquetas predichas sin cambios | No reportado |

No se detecto diferencia significativa en AUROC; TabPFN v2 mostro mayor exactitud observada y mejores Brier score y ECE15. El barrido de priors de salud materna no produjo mejoras que sobrevivieran al ajuste por comparaciones multiples.

## Requisitos de hardware

- VRAM: no aplica en CPU; en GPU la huella es minima (checkpoint Tiny de 1,45 MB, memoria pico de 283 MiB en CPU con PyTorch).
- GPU recomendadas: no disponible; el modelo esta disenado y evaluado para CPU x86-64.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; la evaluacion se realizo en un unico host x86-64.
- Opciones de despliegue: PyTorch (libreria `nanomaternalpfn`), ONNX Runtime (fichero Tiny Generic de 1,5 MB). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 6,01 ms en caliente y 1,20 s en primera prediccion con PyTorch en un hilo; 0,34 s con ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanoMaternalPFN Tiny | 356.547 | No disponible (soporte de 16-64 registros evaluado) | Sin diferencia detectable frente a TabPFN v2 | Apache-2.0 | Hugging Face |
| nanoMaternalPFN Small | 829.827 | No disponible | No evaluado en la comparacion emparejada (piloto) | Apache-2.0 | Hugging Face |
| nanoMaternalPFN Base | 2.750.403 | No disponible | No evaluado en la comparacion emparejada | Apache-2.0 | Hugging Face |
| TabPFN v2 | No disponible en la informacion proporcionada | No disponible | Referencia; mejor exactitud, Brier y ECE15 | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion: soporte a decision clinica, estimacion de riesgo individual y despliegue sin validacion quedan fuera de la evaluacion.
- Los priors sinteticos codifican supuestos de simulacion que pueden no transferirse a datos reales.
- La evidencia cubre un unico host x86-64 y siete cohortes retrospectivas; la generalizacion a otras poblaciones y entornos no esta demostrada.
- No se detecto mejora en AUROC frente a TabPFN v2, y TabPFN v2 fue mejor en exactitud, Brier score y ECE15 (calibracion).
- El barrido de priors especificos de salud materna no produjo mejoras significativas tras el ajuste por comparaciones multiples.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones mal calibradas en distribuciones alejadas del soporte.
- Licencia Apache-2.0 permite uso comercial, pero el autor restringe explicitamente el uso clinico sin validacion.
- Idiomas soportados no disponibles; al ser un modelo tabular, no procesa texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HelpMumHQ/nanoMaternalPFN
- Paper: https://arxiv.org/abs/2612.13471
- Codigo y evidencia de evaluacion: https://github.com/HELPMUMCHATBOT/nanoMaternalPFN
