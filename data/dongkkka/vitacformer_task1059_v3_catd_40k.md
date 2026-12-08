# Dongkkka/vitacformer_task1059_v3_catd_40k

## Resumen

vitacformer_task1059_v3_catd_40k es un checkpoint de política robótica (policy) entrenado por el usuario Dongkkka para el robot ROBOTIS AI Worker SH5 Rev1, en la tarea `Task_001059_BGF_right_hand_tape`. El modelo pertenece a la familia arquitectónica `vitacformer` (versión `vitacformer_sh5_v2_1_right_persistence`) y está especializado en manipulación con realimentación táctil, concretamente en la variante denominada CATD (Current-Anchored Thermal De-Drifting), presentada para IJCAI 2027. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) que mapea observaciones multimodales (imagen, estado propioceptivo e histórico táctil) a trozos de acción de 100 pasos.

El interés técnico del modelo reside en su tratamiento del desfase térmico de los sensores táctiles: la modalidad `catd` aplica un preprocesado de anclaje a cero (`G2_L2_plus_URDF_Jac`) sobre el frontend CATD v2, de forma que la política sea robusta a la deriva térmica de los sensores. Además, el autor documenta garantías de integridad del entrenamiento: partición cronológica estricta sin fuga de datos (entrenamiento solo en los episodios 15 a 82, 30.513 fotogramas; test fuera de distribución en los episodios 0 a 14 con 0,0 % de fuga) y convergencia completa con schedule coseno.

El checkpoint se distribuye con licencia Apache 2.0, pesa 0,8 GB y está verificado como compatible al 100 % con inferencia mediante `cyclo_intelligence`, con los checkpoints intermedios de optimizador y scheduler eliminados. Su relevancia es acotada: es un artefacto de investigación reproducible para un robot y una tarea concretos, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `vitacformer` (`vitacformer_sh5_v2_1_right_persistence`, commit `d94788272b5f5e18a80bf62e3e5d51e7d2581d77`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica; ventana de observación con `state_history` 6 (stride 3) y `tactile_history` 18 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,8 GB; el autor indica checkpoints intermedios eliminados) |
| Dimension de accion | 54 (`action_dim`), con `action_chunk` de 100 pasos |
| Dimension de estado | 54 (`state_dim`) |
| Tactil | `tactile_raw_dim` 90, `tactile_rep_dim` 180, 45 taxeles por mano, orden `left[5,3,3],right[5,3,3]` |
| Entrada visual | 188 x 336 px, clave `observation.images.rgb.cam_left_head` |
| Frecuencia | 30 fps |
| Condicion | `catd` (Current-Anchored Thermal De-Drifting) |
| Compatibilidad de inferencia | `cyclo_intelligence` (100 %) |

## Arquitectura y entrenamiento

La arquitectura es `vitacformer`, una variante de política viso-táctil para control robótico que combina codificación visual (imagen de la cámara de cabeza izquierda a 188 x 336 px) con estado propioceptivo e histórico táctil de ambas manos. El contrato de datos fija un trozo de acción de 100 pasos con dimensión 54, un estado de dimensión 54 con historial de 6 muestras y stride 3, y un historial táctil de 18 muestras con representación de 180 dimensiones derivada de 90 dimensiones crudas y 45 taxeles por mano. La salida es una secuencia de acciones, no texto.

El entrenamiento se realizó exclusivamente sobre la partición cronológica `chron 15..82` (68 episodios, 30.513 fotogramas), reservando `chron 0..14` (15 episodios) como test fuera de distribución de alta temperatura con 0,0 % de fuga. El autor aplica un frontend CATD v2 con anclaje a cero (`G2_L2_plus_URDF_Jac`, repo `Dongkkka/task1059_paperstudy_catd_frontend`) para la modalidad `catd`, y mantiene paridad de regularización (`proprio_dropout=0.25`) entre las variantes `catd`, `raw` y `no_tactile` como control anti-colapso. El schedule de learning rate coseno se completó hasta convergencia. No se documentan el número de parámetros, el volumen total de tokens de entrenamiento ni el uso de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Generación de acciones robóticas de manipulación en el robot ROBOTIS AI Worker SH5 Rev1 para la tarea `Task_001059_BGF_right_hand_tape`.
- Fusión multimodal de imagen (cámara de cabeza izquierda), estado propioceptivo de 54 dimensiones e histórico táctil de 18 muestras.
- Robustez a la deriva térmica de los sensores táctiles mediante el preprocesado CATD con anclaje a cero.
- Predicción de trozos de acción de 100 pasos a 30 fps, adecuada para control continuo.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües ni de modo de razonamiento explícito.
- No se documentan capacidades de visión general, audio ni generación de texto.

## Casos de uso

- Manipulación con cinta en la mano derecha: la política ejecuta la tarea `Task_001059_BGF_right_hand_tape` sobre el SH5 Rev1 usando imagen, propiocepción y tacto, siendo el caso de uso directo para el que fue entrenada.
- Investigación en robustez térmica de sensores táctiles: sirve como referencia `catd` para comparar contra las variantes `raw` y `no_tactile` con el mismo `proprio_dropout`, aislando el efecto del preprocesado CATD.
- Reproducción de experimentos con partición cronológica: el split `chron 15..82` y el test OOD `chron 0..14` permiten replicar la evaluación sin fuga de datos.
- Despliegue en inferencia con `cyclo_intelligence`: el checkpoint está verificado como compatible al 100 %, lo que facilita integrarlo en el pipeline de ejecución del robot sin recortes adicionales.
- Evaluación de generalización fuera de distribución: el conjunto de test de alta temperatura (episodios 0 a 14) permite medir la degradación de la política bajo condiciones térmicas distintas a las de entrenamiento.
- Base para fine-tuning en tareas de manipulación táctil del mismo robot: el contrato de datos (acción 54, estado 54, tacto 180) sirve de plantilla para adaptar la política a tareas vecinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una partición de test fuera de distribución (episodios `chron 0..14`, alta temperatura) con 0,0 % de fuga, pero no se proporcionan métricas numéricas de éxito, error de acción ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0,8 GB, lo que sugiere que el checkpoint en precisión original podría caber en GPUs de consumo, pero no se confirma el número de parámetros ni la precisión de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo (0,8 GB) es compatible con GPUs de gama media-alta, pero no se especifica.
- Opciones de despliegue: `cyclo_intelligence` (compatibilidad verificada al 100 %). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el contrato fija 30 fps y trozos de acción de 100 pasos, pero no se publican medidas de tiempo de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vitacformer_task1059_v3_catd_40k | vitacformer (viso-táctil) | Imagen 188x336, estado 54, tacto 180 | Acción 54 x 100 pasos | Apache 2.0 | Hugging Face (0 descargas) |
| Variante `raw` del mismo autor | vitacformer | Igual, sin preprocesado CATD | Igual | Apache 2.0 | No referenciada en la información disponible |
| Variante `no_tactile` del mismo autor | vitacformer | Imagen y estado, sin tacto | Igual | Apache 2.0 | No referenciada en la información disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`Task_001059_BGF_right_hand_tape`) y un único robot (ROBOTIS AI Worker SH5 Rev1); no es transferible sin fine-tuning.
- Sin métricas publicadas de éxito ni de error; no es posible evaluar su rendimiento real a partir de la model card.
- El checkpoint está entrenado solo con los episodios `chron 15..82`; el rendimiento en condiciones fuera de esa distribución (episodios 0 a 14, alta temperatura) no se cuantifica.
- No se documentan sesgos, pero al ser una política de imitación hereda los sesgos y la distribución de las demostraciones humanas del dataset.
- Riesgo de alucinación no aplicable en el sentido de los modelos de lenguaje; el riesgo equivalente es la predicción de acciones fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de seguridad para operación real del robot.
- Requiere el frontend CATD v2 (`Dongkkka/task1059_paperstudy_catd_frontend`) para reproducir la modalidad `catd`; sin él, el preprocesado táctil no coincide con el de entrenamiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/vitacformer_task1059_v3_catd_40k
- Frontend CATD v2 referenciado: https://huggingface.co/Dongkkka/task1059_paperstudy_catd_frontend
- Repositorio de código fuente (commit citado): `d94788272b5f5e18a80bf62e3e5d51e7d2581d77` (no se proporciona URL)
- Paper IJCAI 2027 sobre CATD: no disponible
- Demo o blog del autor: no disponible
