# mulligan/sim-square-broad-r01-mulligan-divl

## Resumen

`sim-square-broad-r01-mulligan-divl` es un agente robótico basado en estado (state-based) publicado por la organización Mulligan dentro de su campaña de experimentos de aprendizaje por refuerzo en simulación. No es un modelo de lenguaje: es un checkpoint de política (policy) para la tarea de manipulación simulada `sim-square-broad`, compuesto por un actor de difusión congelado heredado de la ronda anterior (`sim-square-broad-r01-mulligan-idql`) y un crítico DIVL (Distributional Implicit Q-Learning con componente distribucional) entrenado sobre datos de teleoperación, DAgger y rollouts de política.

El repositorio contiene cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 250001, junto con ficheros `policy.pt` y `stats.json`. El interés actual reside en que forma parte de una infraestructura reproducible de evaluación de políticas robóticas (Mulligan / Policy Arena) con datasets de evaluación públicos y métricas de éxito por rollout, lo que permite comparar variantes de algoritmo (IDQL, DIVL) y de recogida de datos bajo un protocolo común.

El tamaño del repositorio es de 1,4 GB y la licencia es MIT. No hay información sobre idiomas, contexto ni arquitectura de red más allá de la descripción del actor de difusión y el crítico distribucional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado de `sim-square-broad-r01-mulligan-idql`) más crítico DIVL distribucional; agente basado en estado (no basado en imagen) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` y `release.json` con hashes SHA-256 |
| Tarea | `sim-square-broad` |
| Ronda del modelo | R1 |
| Brazo (arm) | `mulligan` |
| Celda de campaña | `square_broad_r1_mulligan_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente combina dos componentes: un actor de difusión congelado, tomado del checkpoint `sim-square-broad-r01-mulligan-idql`, y un crítico DIVL de naturaleza distribucional. El actor genera acciones mediante un modelo de difusión condicionado por el estado; al permanecer congelado durante esta ronda, el entrenamiento se concentra en el crítico, que estima la distribución de retornos y guía la selección de acciones. Se trata de un esquema de tipo offline/off-policy RL con evaluación implícita de políticas (familia IQL/IDQL), habitual en robótica simulada cuando se dispone de datos de demostración y de rollouts.

Los datos de entrenamiento provienen de tres datasets públicos de la organización Mulligan: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-mulligan` (agregación de datos con DAgger) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). No se especifican en la información disponible el número de transiciones, la composición exacta del dataset ni si hubo fases adicionales de ajuste. Las recetas de entrenamiento y los ficheros de configuración (`release/run-configs/sim-square-broad-r01-mulligan-divl__seed-N.json`) residen en el repositorio de código de Mulligan, que permite reentrenar cada checkpoint.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`, con observaciones basadas en estado (no en píxeles).
- Generación de acciones mediante política de difusión congelada, guiada por un crítico distribucional.
- Evaluación reproducible por semilla: cinco checkpoints independientes (seeds 1 a 5) en el mismo paso de entrenamiento.
- Integración con el ecosistema de evaluación de Mulligan (Policy Arena) y con datasets de evaluación públicos (`sim-square-broad-r00-r03-eval`).
- No dispone de capacidades de lenguaje, visión, tool calling, agentes conversacionales ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: el checkpoint sirve como punto de referencia del brazo `mulligan` (DIVL) frente a otras variantes (por ejemplo, IDQL) sobre la misma tarea y protocolo de evaluación, gracias a los cinco checkpoints por semilla y al dataset de evaluación común.
- Reproducción de experimentos de investigación: los ficheros de configuración por semilla y las recetas del repositorio de código permiten reentrenar exactamente cada checkpoint y verificar los resultados publicados.
- Estudio de la contribución del crítico distribucional: al mantener el actor congelado respecto a la ronda IDQL, se aísla el efecto del crítico DIVL en el rendimiento final, útil para analizar estabilidad entre semillas.
- Desarrollo de pipelines de simulación a realidad (sim-to-real): la política basada en estado puede servir como línea base en un banco de pruebas simulado antes de transferir a un robot físico, aunque no se documenta dicha transferencia.
- Análisis de robustez ante condiciones iniciales: la evaluación sobre una rejilla de estados iniciales reservados (`sim-square-broad-r00-r03-eval`) permite medir la varianza del éxito entre semillas y condiciones.
- Integración en infraestructura de benchmark: el formato `.pt` más `stats.json` y `release.json` con hashes SHA-256 facilita el versionado y la verificación de integridad en pipelines de evaluación automatizados.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la evaluación sobre la rejilla de estados iniciales reservados del dataset `sim-square-broad-r00-r03-eval`, con N=32 por semilla y 30000 rollouts por semilla:

| Semilla | Dataset de evaluación | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 21271/30000 (70,9 %) |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 22553/30000 (75,2 %) |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 21085/30000 (70,3 %) |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 21323/30000 (71,1 %) |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 21384/30000 (71,3 %) |

Los porcentajes entre paréntesis son cálculos derivados de los conteos publicados. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints más metadatos; el tamaño de un único checkpoint no se detalla.
- GPU recomendadas: no disponible. Al ser un agente de control basado en estado con actor de difusión, es plausible su ejecución en GPU de gama media o incluso en CPU para inferencia, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r01-mulligan-divl (este) | Agente RL offline (actor de difusión + crítico DIVL) | no disponible | no aplica | 70,3–75,2 % de éxito según semilla (21271–22553 de 30000) | MIT | Hugging Face (mulligan) |
| sim-square-broad-r01-mulligan-idql | Agente RL offline (IDQL), actor congelado origen de este modelo | no disponible | no aplica | no disponible en la información proporcionada | MIT (según la organización) | Hugging Face (mulligan) |
| Otras variantes de la campaña `sim-square-broad` | Agentes RL offline de la misma tarea | no disponible | no aplica | no disponible | no disponible | Hugging Face (mulligan) |

No se dispone de datos suficientes para comparar con modelos externos a la organización Mulligan.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una política entrenada en simulación, su comportamiento fuera de la distribución de estados de entrenamiento no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de LLM; el riesgo análogo es la generalización pobre a estados iniciales o condiciones no vistas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no obstante, la model card no detalla condiciones adicionales sobre los datasets de entrenamiento.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza, según advierte el propio autor.
- El modelo es específico de la tarea `sim-square-broad`; no es reutilizable directamente en otras tareas sin reentrenamiento.
- El rendimiento varía entre semillas (del 70,3 % al 75,2 % de éxito), por lo que conviene reportar la dispersión y no solo la media.
- No se documentan detalles de arquitectura, número de parámetros ni requisitos de hardware, lo que dificulta la reproducibilidad fuera del repositorio de código de Mulligan.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de un artefacto de investigación con validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-divl
- Actor origen (IDQL): https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
