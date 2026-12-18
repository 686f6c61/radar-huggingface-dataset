# learner1119/gr00t-n1.7-plate-fn-fun3p-h30

## Resumen

`learner1119/gr00t-n1.7-plate-fn-fun3p-h30` es un fine-tuning del modelo de robotica NVIDIA GR00T N1.7 (backbone `nvidia/GR00T-N1.7-3B`) realizado por el usuario `learner1119` sobre una tarea concreta de manipulacion: mover un plato desde una estanteria a otra (tarea FFW SH5 plate). El modelo recibe observaciones de estado articular y de dos camaras (`cam_head` y `cam_wrist_right`) y genera acciones en forma de posiciones articulares absolutas para brazo derecho (7 grados de libertad), mano derecha (20) y cabeza (2), con un horizonte de accion de 30 pasos.

El entrenamiento se hizo durante 10.000 pasos con batch 32, learning rate 1e-4 con warmup 0.05 y decaimiento coseno, semilla 42, con el VLM y el codificador de vision congelados y una etiqueta de encarnacion `NEW_EMBODIMENT`. Los datos provienen del conjunto `plate_fn_fun3p`, con 80 episodios planificados por movimiento y 8 layouts reservados para evaluacion (1, 3, 5, 20, 23, 38, 47 y 62).

Es relevante porque ilustra el flujo de trabajo tipico de adaptacion de un modelo fundacional de robotica a una tarea industrial concreta: congelar el backbone multimodal y entrenar solo las cabezas de accion sobre datos propios. El repositorio ocupa 50,5 GB e incluye varios checkpoints (5000 a 10000 de dos ejecuciones distintas), sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM `nvidia/Cosmos-Reason2-2B` + cabezas de accion), fine-tuning con VLM y codificador de vision congelados |
| Parametros totales | 3B (según `nvidia/GR00T-N1.7-3B`; no se detalla el desglose tras el fine-tuning) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion (action chunk) | 30 pasos |
| Espacio de estado/accion | brazo derecho (7) + mano derecha (20) + cabeza (2), posiciones articulares absolutas |
| Camaras de entrada | `cam_head`, `cam_wrist_right` |
| Etiqueta de encarnacion | `NEW_EMBODIMENT` |
| Tamano del repositorio | 50,5 GB |
| Checkpoints incluidos | 5000, 6000, 7000 (segunda ejecucion); 9000, 10000 (primera ejecucion); `run2-checkpoint-10000` (segunda ejecucion) |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 de NVIDIA, un modelo fundacional de robotica que combina un VLM como backbone de percepcion y razonamiento con cabezas de prediccion de acciones. En este fine-tuning se mantienen congelados tanto el VLM (`Cosmos-Reason2-2B`) como el codificador de vision, de modo que el entrenamiento se concentra en adaptar las cabezas de accion a una nueva encarnacion (`NEW_EMBODIMENT`) y a una tarea especifica.

Los datos de entrenamiento son el conjunto `plate_fn_fun3p`: 80 episodios generados mediante planificacion de movimiento, uno por layout, con secciones fuera de trayectoria en las que el experto regresa a la trayectoria mientras esta continua (72 de los 80 episodios tienen estas secciones). Los layouts 1, 3, 5, 20, 23, 38, 47 y 62 quedan reservados para evaluacion (held-out). El entrenamiento se ejecuto durante 10.000 pasos, batch 32, learning rate 1e-4 con warmup 0.05 y decaimiento coseno, semilla 42. Se hicieron dos ejecuciones con los mismos datos, ajustes y semilla; `run2-checkpoint-10000` es el paso 10.000 de la segunda ejecucion y presenta el menor MSE de accion en el conjunto held-out de esa ejecucion.

La configuracion de modalidades se distribuye en `gr00t_ffw_sh5_plate_h30_config.py` y `modality.json` (este ultimo debe colocarse en `meta/` del dataset). Los ficheros `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor, por lo que hay que sustituirla por `nvidia/Cosmos-Reason2-2B` o por una copia local.

## Capacidades

- Generacion de acciones de manipulacion robotica en posiciones articulares absolutas para brazo derecho, mano derecha y cabeza.
- Prediccion de chunks de accion de 30 pasos consecutivos a partir de observaciones multimodales.
- Percepcion visual con dos camaras simultaneas (`cam_head` y `cam_wrist_right`).
- Adaptacion a una nueva encarnacion mediante la etiqueta `NEW_EMBODIMENT`.
- Integracion con el pipeline de GR00T N1.7 (configuracion de modalidades y procesador asociados).
- No se documentan capacidades de generacion de texto, tool calling, agentes, matematicas ni soporte multilingue en la informacion disponible.

## Casos de uso

- Manipulacion de platos en entorno industrial FFW SH5: el modelo ejecuta la tarea especifica de mover un plato de la estanteria a la balda para la que fue entrenado, con horizonte de 30 pasos por inferencia.
- Investigacion en adaptacion de modelos fundacionales de robotica: sirve como referencia de un fine-tuning con backbone VLM congelado y solo cabezas de accion entrenadas, util para comparar estrategias de congelacion.
- Evaluacion de generalizacion a layouts no vistos: los 8 layouts reservados (1, 3, 5, 20, 23, 38, 47, 62) permiten medir el MSE de accion en configuraciones no presentes en entrenamiento.
- Estudio de robustez ante desviaciones de trayectoria: el 90% de los episodios incluyen secciones fuera de trayectoria con retorno, lo que hace al modelo candidato para probar recuperacion ante perturbaciones.
- Base para entrenamiento posterior en nuevas tareas de la misma encarnacion: al fijar `NEW_EMBODIMENT` y la configuracion de modalidades, se puede reutilizar como punto de partida para otras tareas del mismo brazo y mano.
- Analisis comparativo de checkpoints: el repositorio incluye checkpoints de dos ejecuciones (5000-7000 y 9000-10000), lo que permite comparar estabilidad de entrenamiento y seleccion de checkpoint por MSE held-out.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que `run2-checkpoint-10000` presenta el menor MSE de accion en el conjunto held-out de la segunda ejecucion, sin cifras concretas.

## Requisitos de hardware

- El backbone es de 3B parametros; el repositorio completo ocupa 50,5 GB por incluir varios checkpoints. Un checkpoint individual en safetensors en precision completa rondaria los 6-12 GB, aunque no se especifica el dtype exacto.
- No se dispone de estimaciones de VRAM para inferencia en la informacion proporcionada.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.).
- No se indica si cabe en GPU de consumo.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) especificas para este fine-tuning; al ser un modelo de robotica con backbone VLM, el despliegue seguira el pipeline de GR00T N1.7.
- No se conocen latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-plate-fn-fun3p-h30` | 3B (backbone) | no disponible | Manipulacion robotica (tarea plato FFW SH5) | no disponible | Hugging Face |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | Modelo fundacional de robotica general | no disponible | Hugging Face (referenciado en la model card) |
| `nvidia/Cosmos-Reason2-2B` | 2B | no disponible | Backbone VLM usado por GR00T N1.7 | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de rendimiento ni de licencias para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado solo para la tarea FFW SH5 plate con la encarnacion `NEW_EMBODIMENT`; no se espera que generalice a otras tareas o robots sin reentrenamiento.
- Los ficheros `config.json` y `processor_config.json` apuntan a una ruta de servidor para el backbone; es obligatorio sustituirla por `nvidia/Cosmos-Reason2-2B` o una copia local antes de usar el modelo.
- `modality.json` debe copiarse a `meta/` del dataset para que la configuracion de modalidades funcione.
- Los checkpoints no incluyen estado del optimizador, por lo que no sirven para reanudar el entrenamiento tal cual.
- No se especifica licencia; no se puede asumir uso comercial sin consultar la licencia del modelo base `nvidia/GR00T-N1.7-3B`.
- El conjunto de datos es pequeno (80 episodios, 8 layouts held-out), lo que limita la evaluacion de generalizacion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma, ya que el modelo no es de lenguaje general.
- No se han publicado cifras de rendimiento en benchmarks; el unico criterio reportado es el MSE de accion held-out.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-plate-fn-fun3p-h30
- Backbone referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- VLM referenciado: https://huggingface.co/nvidia/Cosmos-Reason2-2B
