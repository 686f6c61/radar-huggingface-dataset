# Dongkkka/act_task1059_v3_no_tactile_40k

## Resumen

`Dongkkka/act_task1059_v3_no_tactile_40k` es un checkpoint de política robótica basado en la arquitectura ACT (Action Chunking with Transformers), entrenado específicamente para el robot humanoide ROBOTIS AI Worker SH5 Rev1 en la tarea `Task_001059_BGF_right_hand_tape`. El modelo forma parte de un estudio asociado a IJCAI 2027 sobre Current-Anchored Thermal De-Drifting (CATD), una técnica de preprocesamiento orientada a mitigar la deriva térmica en sensores táctiles. En esta variante concreta, la condición es `no_tactile`: el modelo no consume entradas táctiles, sino únicamente imágenes de la cámara de la cabeza izquierda y el estado propioceptivo del robot.

El checkpoint contiene 51.680.950 parámetros en formato safetensors (aproximadamente 0,2 GB), lo que lo sitúa en el rango de políticas de imitación compactas aptas para inferencia en tiempo real sobre hardware de borde. Se distribuye con licencia Apache 2.0 y está pensado para integrarse en el stack `cyclo_intelligence`, que requiere checkpoints limpios sin optimizador, scheduler ni estados intermedios.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una política ACT entrenada con un split cronológico estricto y sin fuga de datos, útil para investigadores que trabajen en manipulación con robots SH5 o que quieran comparar variantes con y sin modalidad táctil bajo el mismo esquema de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.680.950 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin salida de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Condición de entrada | `no_tactile` |
| Claves de entrada | `observation.images.cam_left_head`, `observation.state` |
| Dimensión táctil experta | null (no aplica en esta variante) |
| Compatibilidad de inferencia | `cyclo_intelligence` (optimizer/scheduler/intermediate checkpoints eliminados) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas. En esta variante `no_tactile`, el modelo recibe únicamente la imagen de `cam_left_head` y el vector de estado `observation.state`; el campo `tactile_expert_hidden_dim` es `null`, lo que confirma la ausencia de un experto táctil dedicado. El contrato verificado de entrada es `{"arch": "act", "type": "act", "tactile_expert_hidden_dim": null, "input_keys": ["observation.images.cam_left_head", "observation.state"]}`.

El entrenamiento se realizó sobre un split cronológico estricto: episodios `chron 15..82` (68 episodios, 30.513 frames), reservando `chron 0..14` (15 episodios) como conjunto de test OOD de alta temperatura, con un 0,0 % de fuga de datos declarada. Se aplicó convergencia completa con scheduler de learning rate coseno y paridad anti-colapso mediante `proprio_dropout=0.25`, idéntico en las variantes `catd`, `raw` y `no_tactile`. La variante `catd` se entrenó con el frontend `Dongkkka/task1059_paperstudy_catd_frontend` (anclaje cero, `G2_L2_plus_URDF_Jac`), aunque esta variante `no_tactile` no consume dicha señal. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de los episodios citados, ni si se aplicó RLHF o DPO (poco habitual en políticas de imitación).

## Capacidades

- Generación de secuencias de acciones de manipulación (action chunking) para el robot ROBOTIS AI Worker SH5 Rev1.
- Percepción visual monocular a través de `observation.images.cam_left_head`.
- Condicionamiento por estado propioceptivo (`observation.state`).
- Ejecución de la tarea `Task_001059_BGF_right_hand_tape` (manipulación con mano derecha sobre cinta).
- Inferencia compatible con el stack `cyclo_intelligence`.
- No dispone de capacidades de lenguaje natural, tool calling, agentes multi-paso ni razonamiento simbólico.
- No dispone de modalidad táctil en esta variante (existe una variante `catd` y `raw` en el mismo estudio).
- Capacidades multilingües: no aplica.

## Casos de uso

- **Reproducción de experimentos CATD**: sirve como baseline `no_tactile` para comparar contra las variantes `catd` y `raw` bajo el mismo split cronológico y el mismo `proprio_dropout=0.25`, aislando el efecto de la señal táctil.
- **Evaluación de generalización OOD térmica**: el conjunto de test `chron 0..14` de alta temperatura permite medir la degradación de la política sin fuga de datos, útil para estudiar robustez frente a deriva térmica.
- **Despliegue en el robot SH5 Rev1**: la política puede cargarse directamente en el stack `cyclo_intelligence` para ejecutar la tarea de manipulación con cinta sobre la mano derecha.
- **Investigación en imitación visual pura**: al depender solo de una cámara y del estado, es un caso de estudio de hasta dónde llega una política ACT sin información táctil en tareas de contacto.
- **Ablación de modalidades**: combinado con los checkpoints `catd` y `raw` del mismo autor, permite cuantificar la contribución de la preprocesamiento táctil al rendimiento final.
- **Validación de pipelines de entrenamiento**: el split cronológico estricto y la paridad anti-colapso lo convierten en un ejemplo reproducible para verificar que un pipeline de entrenamiento no introduce fuga temporal.
- **Prototipado en laboratorio con hardware de borde**: sus ~51,7 M de parámetros y 0,2 GB permiten iterar rápido en estaciones de trabajo sin clústeres dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; con 51.680.950 parámetros en fp32 el peso ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM una vez añadidas activaciones y buffers de imagen.
- **GPU recomendadas**: no especificadas por el autor. Por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; para despliegue en el robot se recomienda hardware de borde con soporte CUDA.
- **Cabe en GPU consumer**: sí, con margen amplio, dado el reducido número de parámetros.
- **Opciones de despliegue**: el autor declara compatibilidad con `cyclo_intelligence`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política ACT.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Dongkkka/act_task1059_v3_no_tactile_40k` | ACT | 51.680.950 | no disponible | visión + propiocepción | Apache 2.0 | Hugging Face |
| Variante `catd` del mismo estudio | ACT | no disponible | no disponible | visión + propiocepción + táctil (CATD v2) | no disponible | referenciada en la model card |
| Variante `raw` del mismo estudio | ACT | no disponible | no disponible | visión + propiocepción + táctil (raw) | no disponible | referenciada en la model card |

No se dispone de datos de benchmarks ni de especificaciones completas de las variantes `catd` y `raw` en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- **Alcance muy restringido**: la política está entrenada para una única tarea (`Task_001059_BGF_right_hand_tape`) y un único robot (ROBOTIS AI Worker SH5 Rev1); no es un modelo generalista.
- **Sin modalidad táctil**: esta variante prescinde de la señal táctil, lo que puede degradar el rendimiento en tareas de contacto fino frente a las variantes `catd` y `raw`.
- **Riesgo de alucinación**: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones erróneas fuera de distribución, especialmente en el conjunto OOD de alta temperatura.
- **Dependencia de la cámara `cam_left_head`**: cualquier cambio de calibración, iluminación o montaje respecto al setup de entrenamiento puede invalidar la política.
- **Sesgos conocidos**: no documentados en la información disponible; el dataset se limita a 68 episodios de una tarea concreta, por lo que el sesgo de distribución es alto.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- **Caveat de integración**: el checkpoint está limpiado para `cyclo_intelligence`; otros stacks de inferencia ACT pueden requerir conversión o reempaquetado.
- **Sin datos de benchmarks**: no hay métricas publicadas de éxito en la tarea, lo que impide estimar su rendimiento real antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Dongkkka/act_task1059_v3_no_tactile_40k
- Frontend CATD v2 referenciado: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
