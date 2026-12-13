# mulligan/sim-square-narrow-r00-sobol-divl

## Resumen

`sim-square-narrow-r00-sobol-divl` es un agente de control para robótica basado en estado (state-based), publicado por el autor `mulligan` dentro del proyecto Mulligan, un banco de entornos y evaluaciones de políticas de aprendizaje por refuerzo. No es un modelo de lenguaje: es un checkpoint de política entrenado para resolver la tarea de simulación `sim-square-narrow`, presumiblemente una variante estrecha de una tarea de inserción o manipulación tipo "square". El repositorio contiene cinco checkpoints independientes (uno por semilla) más un fichero de estadísticas de normalización.

Técnicamente, el agente combina un actor de difusión congelado, heredado del modelo `sim-square-narrow-r00-sobol-idql`, con un crítico DIVL (distributional implicit value learning, por sus siglas). El actor no se reentrena en esta ronda: solo se aprende el crítico, lo que convierte a esta ficha en una variante de evaluación de una política preexistente. El entrenamiento alcanza el paso 150001 y el paquete ocupa 1,4 GB en total.

La relevancia es acotada pero clara para quien trabaja en RL robótico: ofrece resultados de éxito medidos sobre una rejilla de estados iniciales retenida, con cinco semillas y 8000 rollouts por semilla, lo que permite analizar varianza entre semillas y estabilidad de la política. La licencia MIT facilita su reutilización, aunque el formato de pesos (pickles de PyTorch) exige precaución en la carga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente de RL con actor de difusión congelado y crítico DIVL (distributional) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos en precisión original, sin variantes GGUF ni similares) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickles), más `stats.json` y `release.json` con hashes SHA-256 |
| Tarea | `sim-square-narrow` |
| Ronda de modelo | R0 |
| Brazo / variante | `sobol` |
| Celda de campaña | `square_narrow_r0_sobol` |
| Semillas incluidas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |
| Dataset de entrenamiento | `mulligan/sim-square-narrow-c00-teleop-sobol` |
| Dataset de evaluación | `mulligan/sim-square-narrow-r00-r03-eval` |

## Arquitectura y entrenamiento

El agente es un sistema de dos componentes. Por un lado, un actor de difusión congelado procedente de `sim-square-narrow-r00-sobol-idql`; por otro, un crítico DIVL de naturaleza distributional que se entrena sobre las transiciones del entorno. La decisión de congelar el actor implica que esta ronda R0 no modifica la política de actuación, sino que evalúa cómo un crítico distributional distinto caracteriza el valor de las acciones del actor existente. El estado de entrada es estado proprioceptivo del simulador, no observaciones visuales ni texto.

El entrenamiento utiliza el dataset de teleoperación `sim-square-narrow-c00-teleop-sobol`, con inicialización de estados basada en secuencias Sobol (de ahí el nombre del brazo `sobol`), lo que sugiere una cobertura cuasi-aleatoria y de baja discrepancia de la rejilla de estados iniciales. Se publican cinco ejecuciones independientes (semillas 1 a 5), cada una con su propio fichero de configuración de ejecución referenciado en la model card. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo que en cualquier caso no aplica a un agente de control.

## Capacidades

- Control de política en el entorno de simulación `sim-square-narrow`, con observaciones basadas en estado.
- Actuación determinista o estocástica derivada del actor de difusión congelado, según la configuración de despliegue.
- Estimación de valor distributional mediante el crítico DIVL, útil para análisis de incertidumbre y para entrenamiento posterior de políticas.
- Reproducibilidad por semilla: cinco checkpoints independientes permiten estudiar la varianza del rendimiento.
- Evaluación sobre rejilla de estados iniciales retenida, con resultados por rollout en el dataset enlazado.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües, de visión o de audio.

## Casos de uso

- Investigación en RL robótico con críticos distributionales: usar el crítico DIVL para comparar la estimación de valor frente a críticos escalares sobre la misma política congelada, aislando el efecto del crítico en el rendimiento final.
- Análisis de varianza entre semillas: los cinco checkpoints permiten medir la dispersión del éxito (del 76,5 % al 81,5 % según semilla) y decidir cuántas semillas son necesarias en campañas futuras.
- Baseline para comparativas de algoritmos: al ser una política congelada con métricas de éxito publicadas sobre una rejilla fija, sirve como referencia contra la que medir nuevas variantes de actor o de crítico en `sim-square-narrow`.
- Reproducción de experimentos: los ficheros de configuración de ejecución y los hashes SHA-256 en `release.json` permiten reconstruir exactamente cada entrenamiento desde el repositorio de código de Mulligan.
- Evaluación de robustez ante estados iniciales: la rejilla de estados retenida y el desglose por rollout del dataset de evaluación permiten estudiar en qué regiones del espacio de estados falla la política.
- Docencia y divulgación en RL: un paquete pequeño (1,4 GB) con resultados de éxito medidos y licencia MIT es adecuado para prácticas de evaluación de políticas sin necesidad de infraestructura de simulación a gran escala.
- Punto de partida para fine-tuning del crítico: al mantener el actor congelado, se puede reentrenar el crítico con nuevos datos de teleoperación o recompensas alternativas sin tocar la política de actuación.

## Benchmarks y rendimiento

Resultados de éxito sobre la rejilla de estados iniciales retenida del dataset `sim-square-narrow-r00-r03-eval` (N = 32 estados iniciales por semilla, 8000 rollouts por semilla):

| Semilla | N (estados iniciales) | Éxitos / rollouts | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 6122 / 8000 | 76,53 % |
| seed-2 | 32 | 6516 / 8000 | 81,45 % |
| seed-3 | 32 | 6348 / 8000 | 79,35 % |
| seed-4 | 32 | 6400 / 8000 | 80,00 % |
| seed-5 | 32 | 6225 / 8000 | 77,81 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (1,4 GB) incluye cinco checkpoints, por lo que un solo checkpoint ocuparía previsiblemente una fracción de ese total.
- GPU recomendadas: no disponible. Al tratarse de un actor de difusión para control, se espera que quepa en GPUs de consumo, pero no se confirma en la model card.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño reducido del paquete sugiere que sí, pero es una inferencia, no un dato publicado.
- Opciones de despliegue: carga mediante PyTorch (`.pt`) en un entorno de confianza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Crítico | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-narrow-r00-sobol-divl` (este) | `sim-square-narrow` | Difusión congelado (heredado de idql) | DIVL distributional | 5 | MIT | Hugging Face |
| `sim-square-narrow-r00-sobol-idql` | `sim-square-narrow` | Difusión | IDQL (implicit Q-learning) | no disponible en la información | MIT (presumible, mismo proyecto) | Hugging Face |
| Otros modelos del proyecto Mulligan | Distintas tareas de simulación | no disponible | no disponible | no disponible | MIT (presumible) | Hugging Face |

La comparativa relevante es interna al proyecto Mulligan: la variante `idql` es el origen del actor congelado y, por tanto, el punto de referencia natural para medir el efecto de sustituir el crítico por uno distributional. No se dispone de datos de rendimiento de esa variante en la información proporcionada, por lo que no se puede cuantificar la diferencia.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-narrow`) y de un único simulador; no es transferible a otros entornos sin reentrenamiento.
- El actor está congelado: la variante DIVL no mejora la política de actuación, solo el crítico, por lo que el techo de rendimiento está fijado por el modelo `idql` original.
- Varianza entre semillas apreciable: la tasa de éxito oscila entre el 76,53 % y el 81,45 %, una horquilla de casi cinco puntos porcentuales que conviene tener en cuenta al reportar resultados.
- Los resultados de evaluación se miden sobre una rejilla de 32 estados iniciales por semilla; es una muestra limitada y puede no representar la distribución completa de estados.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte la propia model card; existe riesgo de ejecución de código arbitrario si se obtienen de fuentes no verificadas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje ni datos personales; los riesgos son los propios de un agente de control en simulación.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las licencias de los datasets enlazados y del simulador subyacente, no detalladas en la información disponible.
- No hay información sobre el número de parámetros, la composición del dataset de entrenamiento ni las recetas exactas de entrenamiento en la model card; para reproducir hay que acudir al repositorio de código de Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-sobol-divl
- Modelo origen del actor (idql): https://huggingface.co/mulligan/sim-square-narrow-r00-sobol-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
