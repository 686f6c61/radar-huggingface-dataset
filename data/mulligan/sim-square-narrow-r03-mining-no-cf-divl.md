# mulligan/sim-square-narrow-r03-mining-no-cf-divl

## Resumen

`sim-square-narrow-r03-mining-no-cf-divl` es un agente de control robotico basado en estado (state-based) publicado por el autor `mulligan` dentro del proyecto Mulligan, un banco de pruebas de aprendizaje por refuerzo para tareas de manipulacion en simulacion. El modelo resuelve la tarea `sim-square-narrow` y corresponde a la ronda R3 del brazo `mulligan-no-cf`, con cinco semillas de entrenamiento independientes (seeds 1 a 5) y un paso de entrenamiento de 150001.

Tecnicamente no es un modelo de lenguaje: es un agente compuesto por un actor de difusion congelado, heredado del checkpoint `sim-square-narrow-r03-mulligan-no-cf-idql`, y un critico distribucional DIVL (Distributional Implicit Q-Learning con valor de critico distribuido). El artefacto publicado incluye los pesos en formato PyTorch (`policy.pt`) y las estadisticas de normalizacion (`stats.json`), con un tamano de repositorio de 1.4 GB repartido entre las cinco carpetas de semilla.

Su relevancia es la de un punto de referencia reproducible: los autores publican configuraciones de ejecucion, hashes SHA-256 de cada fichero y los datasets de evaluacion asociados, de modo que cualquier investigador puede reproducir el entrenamiento y comparar el rendimiento del agente contra otros brazos de la misma campana. La licencia MIT facilita su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (politica) con critico DIVL distribuido; agente de control state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y `stats.json`; metadatos en `release.json` |
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R3 |
| Brazo | `mulligan-no-cf` |
| Celda de campana | `square_narrow_r3_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1.4 GB |

## Arquitectura y entrenamiento

El agente sigue un esquema actor-critico. El actor es una politica de difusion congelada, tomada del modelo padre `sim-square-narrow-r03-mulligan-no-cf-idql`; el critico es un critico DIVL, es decir, un critico de Q-learning implicito con representacion distribuida del valor, que se entrena sobre las transiciones recogidas. El prefijo `no-cf` indica que el brazo no emplea contrafactuales (counterfactuals) en el proceso de entrenamiento, y el sufijo `divl` identifica la variante del critico.

Los datos de entrenamiento provienen de siete datasets encadenados de la organizacion `mulligan`, que combinan teleoperacion con SOBOL, rollouts de politica y rondas de DAgger: `sim-square-narrow-c00-teleop-sobol`, `sim-square-narrow-c01-dagger-mulligan-no-cf`, `sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-dagger-mulligan-no-cf`, `sim-square-narrow-c02-mulligan-policy-rollouts`, `sim-square-narrow-c03-dagger-mulligan-no-cf` y `sim-square-narrow-c03-mulligan-policy-rollouts`. El numero total de tokens o transiciones no se especifica en la informacion disponible. La campana se denomina `human_only`, lo que sugiere que las demostraciones iniciales proceden exclusivamente de teleoperacion humana. Las recetas de reentrenamiento de cada checkpoint estan en el repositorio de codigo de Mulligan, y las configuraciones de ejecucion por semilla se referencian en la model card.

## Capacidades

- Control de un agente robotico en la tarea de simulacion `sim-square-narrow` a partir de observaciones de estado (no de imagen).
- Politica de difusion para generacion de acciones continuas, adecuada para espacios de accion de control motor.
- Critico DIVL para estimacion distribuida del valor, util en entrenamiento offline o semi-offline.
- Cinco checkpoints independientes por semilla, lo que permite analizar varianza entre ejecuciones.
- Reproducibilidad: configuraciones de ejecucion publicadas y hashes SHA-256 de todos los ficheros.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingues.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: el agente sirve como linea base DIVL sobre una politica de difusion congelada, permitiendo comparar variantes de critico con el mismo actor.
- Reproduccion de experimentos: las configuraciones por semilla y los hashes permiten reconstruir exactamente cada ejecucion y verificar resultados en un entorno controlado.
- Estudio de varianza entre semillas: las cinco carpetas permiten medir la dispersion del rendimiento (tasas de exito entre 93,3 % y 96,1 % en la evaluacion publicada) y extraer conclusiones sobre estabilidad del entrenamiento.
- Evaluacion comparativa de brazos: util para contrastar el brazo `no-cf` frente a variantes con contrafactuales u otros criticos dentro de la misma campana de Mulligan.
- Generacion de datos sinteticos de rollout: el agente puede desplegarse en el simulador para producir trayectorias etiquetadas que alimenten rondas posteriores de DAgger.
- Docencia y divulgacion: ejemplo compacto y de licencia permisiva (MIT) para ilustrar un pipeline completo de actor-critico con actor de difusion y critico distribuido.
- Integracion en pipelines de evaluacion automatizada: el formato `policy.pt` y `stats.json` permite cargar el agente en scripts de evaluacion sobre rejillas de estados iniciales held-out.

## Benchmarks y rendimiento

Evaluacion sobre rejilla de estados iniciales held-out, 8000 rollouts por semilla (32 estados iniciales por rollout segun la model card):

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 8000 | 7466 | 93,33 % |
| seed-2 | 8000 | 7560 | 94,50 % |
| seed-3 | 8000 | 7569 | 94,61 % |
| seed-4 | 8000 | 7620 | 95,25 % |
| seed-5 | 8000 | 7684 | 96,05 % |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a este modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1.4 GB para cinco checkpoints, lo que sugiere que cada checkpoint individual es de baja huella y cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante).
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del artefacto, una GPU consumer es suficiente; para entrenamiento o evaluacion masiva conviene una A100 o H100.
- Cabe en GPU consumer: si, dado el tamano del repositorio y la naturaleza state-based del agente.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-mining-no-cf-divl` (este) | no disponible | no aplica | 93,3-96,1 % exito en eval held-out | MIT | Hugging Face |
| `sim-square-narrow-r03-mulligan-no-cf-idql` (modelo padre del actor) | no disponible | no aplica | no disponible en la informacion proporcionada | MIT (presumible, mismo proyecto) | Hugging Face |
| Otros brazos de la campana R3 de Mulligan | no disponible | no aplica | no disponible | MIT (presumible) | Hugging Face / Policy Arena |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion de parentesco y procedencia dentro del proyecto Mulligan.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea `sim-square-narrow`; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Es un agente state-based: no procesa imagenes ni lenguaje natural, por lo que no puede emplearse como modelo multimodal ni como LLM.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse unicamente en entornos de confianza, tal como advierte la propia model card.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque no aplican en el sentido habitual de un modelo de lenguaje; no obstante, el agente puede fallar en estados iniciales fuera de la distribucion de entrenamiento.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el comportamiento del agente en un robot real recae en el integrador; el modelo ha sido entrenado y evaluado en simulacion.
- El rendimiento reportado (93-96 %) procede de una rejilla de evaluacion concreta; no hay garantia de que se mantenga en otras condiciones iniciales o con perturbaciones no modeladas.
- No se especifican los hiperparametros, el numero de transiciones de entrenamiento ni el coste computacional, lo que limita la reproducibilidad completa sin acceso al repositorio de codigo de Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mining-no-cf-divl
- Modelo padre del actor (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-cf-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger ronda 1: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset rollouts SOBOL ronda 1: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger ronda 2: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset rollouts de politica ronda 2: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset DAgger ronda 3: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan-no-cf
- Dataset rollouts de politica ronda 3: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
