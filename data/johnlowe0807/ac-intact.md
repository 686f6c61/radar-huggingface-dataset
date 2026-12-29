# johnlowe0807/AC-INTACT

## Resumen

AC-INTACT (Action-Causal INTACT) es un modelo de mundo (world model) basado en la arquitectura JEPA, orientado a tareas de robótica y planificación en entornos simulados. Su rasgo diferencial es que el codificador se entrena exclusivamente con pérdidas de acción, sin gradiente procedente de la predicción hacia delante ni de SIGReg, lo que separa el aprendizaje de la representación causal de la dinámica de la recompensa de predicción.

El modelo se construye sobre INTACT, del trabajo SADL (Junhan Sun et al., zju3dv), y se publica como proyecto independiente no afiliado a los autores originales. Incluye un checkpoint final por tarea (pusht, cube, reacher y tworoom), cada uno con sus pesos, su configuración y las estadísticas de normalización de acciones necesarias para el planificador.

Es relevante para la comunidad investigadora porque propone una ablación controlada de la señal de entrenamiento del codificador en JEPA: evalúa si entrenar el encoder con pérdidas de acción mejora la robustez ante cambios de cámara e imagen en tareas de manipulación y navegación. El repositorio ocupa 0,1 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model tipo JEPA sobre INTACT (codificador entrenado con pérdidas de acción) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Pesos propios por carpeta de tarea (`models/pusht`, `models/cube`, `models/reacher`, `models/tworoom`), con config y estadísticas de acción |

## Arquitectura y entrenamiento

AC-INTACT se apoya en la arquitectura JEPA implementada por INTACT, cuyo objetivo es aprender representaciones latentes de escenas y dinámicas en lugar de reconstruir píxeles. La modificación clave de este proyecto es que el codificador se entrena únicamente con pérdidas de acción: no recibe gradiente de la pérdida de predicción hacia delante ni del término SIGReg. Todos los modelos se entrenaron desde cero con una sola semilla por tarea.

En cuanto al entrenamiento, el número de pasos reportado varía por tarea: 11.599 pasos en pusht, 5.696 en cube, 5.696 en reacher y 5.600 en tworoom. El autor señala que el modelo de TwoRoom realizó tres pasadas sobre sus datos frente a una sola pasada del modelo INTACT original. Los pesos incluyen una pequeña cabeza inversa empleada durante el entrenamiento, que el planificador no utiliza.

## Capacidades

- Planificación de acciones en tareas robóticas simuladas mediante el planificador `direct` (sin búsqueda).
- Evaluación de éxito sobre episodios limpios (500 episodios por tarea) en cuatro dominios: pusht, cube, reacher y tworoom.
- Representación latente entrenada para codificar lo causalmente relevante a la acción del agente.
- Robustez ante perturbaciones de cámara e imagen, reportada como superior a INTACT en la mayoría de variaciones sobre PushT y Reacher, mixta en Cube y peor en TwoRoom.
- No se documentan capacidades de generación de texto, tool calling, agentes multi-paso ni multilingüismo: el modelo no es un modelo de lenguaje.

## Casos de uso

- Investigación en world models para robótica: comparar la contribución de las pérdidas de acción frente a la predicción hacia delante y SIGReg dentro de la familia JEPA.
- Evaluación reproducible de planificadores: los scripts del repositorio permiten ejecutar `evaluate.py` con semillas concretas (`--seeds 0 1 42 2 3`) y resets de semilla para medir éxito de forma controlada.
- Manipulación simulada en PushT: utilizar el checkpoint `models/pusht` para probar robustez del planificador ante variaciones de cámara, útil para estudiar sesgos de percepción en entornos de benchmarking.
- Navegación en dos habitaciones (TwoRoom): el checkpoint `models/tworoom` permite analizar la planificación espacial de largo horizonte, aunque con el matiz de las tres pasadas sobre los datos.
- Reaching de precisión: el checkpoint `models/reacher` obtiene 95,4% de éxito, el mejor resultado entre las tareas comparadas, y sirve como caso base de control.
- Reproducción de literatura: al estar basado en el repositorio SADL y conservar su línea de copyright original, permite replicar el experimento de ablación con ficheros NOTICE.md que documentan los cambios.

## Benchmarks y rendimiento

El autor reporta la tasa de éxito sobre 500 episodios limpios con el planificador `direct` sin búsqueda, comparando con INTACT:

| Tarea | Pasos de entrenamiento | INTACT | AC-INTACT |
|---|---|---|---|
| pusht | 11.599 | 86,0% | 84,6% |
| cube | 5.696 | 100,0% | 100,0% |
| reacher | 5.696 | 94,4% | 95,4% |
| tworoom | 5.600 | 100,0% | 94,0% |

Todos los resultados corresponden a simulación. No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,1 GB, por lo que cada checkpoint es muy pequeño y cabe en cualquier GPU de consumo.
- GPU recomendadas: no se especifican en la documentación; por tamaño de los pesos es plausible ejecutar en GPU consumer y CPU, aunque el rendimiento depende del simulador MuJoCo más que del propio modelo.
- Opciones de despliegue: no se ofrece soporte para vLLM, llama.cpp, Ollama ni TGI. La ejecución se realiza mediante el repositorio GitHub con `evaluate.py` y requiere instalar las dependencias del proyecto y descargar el conjunto de evaluación. En macOS es necesario definir `MUJOCO_GL=glfw` antes de ejecutar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Éxito reportado | Licencia | Disponibilidad |
|---|---|---|---|---|
| AC-INTACT | JEPA con encoder entrenado con pérdidas de acción | 84,6% / 100% / 95,4% / 94% (pusht, cube, reacher, tworoom) | MIT | Hugging Face y GitHub |
| INTACT (SADL) | JEPA de referencia | 86,0% / 100% / 94,4% / 100% (mismas tareas) | No disponible en esta ficha | Hugging Face `DavidSunok/SADL` |
| Otros world models JEPA para robótica | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

La comparación directa es AC-INTACT frente a INTACT: prácticamente idénticos en cube, ligeramente peores en pusht y tworoom, y ligeramente mejores en reacher, con ventaja de robustez en PushT y Reacher bajo cambios de cámara.

## Limitaciones y advertencias

- Los modelos se entrenaron con una versión anterior del código y se convirtieron al formato actual; no se han reentrenado con el script de entrenamiento publicado.
- Una sola semilla por tarea: no se mide la variabilidad entre ejecuciones.
- Los episodios de evaluación provienen de los conjuntos de entrenamiento, por lo que la tasa de éxito no mide generalización a escenas nuevas.
- El modelo de TwoRoom hizo tres pasadas sobre sus datos frente a una de INTACT, lo que introduce una asimetría en la comparación.
- No está probado en un robot real: todas las métricas son de simulación.
- La fortaleza en robustez ante cambios de cámara e imagen es mixta en Cube y peor que INTACT en TwoRoom.
- No procesa texto ni idiomas; las etiquetas de idioma no están definidas.
- Licencia MIT con la línea de copyright original de INTACT/SADL conservada; NOTICE.md detalla los cambios. No se identifican restricciones adicionales para uso comercial.
- Existe riesgo de interpretar las tasas de éxito como generalización, cuando la evaluación usa escenas de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/johnlowe0807/AC-INTACT
- Repositorio del proyecto: https://github.com/johnlowe0807/AC-INTACT
- Código original INTACT/SADL: https://github.com/zju3dv/SADL
- Checkpoints y datasets INTACT: https://huggingface.co/DavidSunok/SADL
