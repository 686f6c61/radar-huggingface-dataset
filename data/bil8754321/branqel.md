# Bil8754321/BRANQEL

## Resumen

BRANQEL (Counterfactual Branch Residuals and Certified Shortlist Calibration for Latent World Models) es un framework de control predictivo por modelo (MPC) visual que adapta un modelo del mundo latente congelado (JEPA / DINO-WM) para tareas de control continuo en robótica. Lo desarrolla el usuario Bil8754321 y se publica bajo licencia MIT en Hugging Face, con implementación en PyTorch, backbones congelados, adaptadores entrenados, cachés de ramas y resultados de evaluación.

El método combina tres componentes: un residual aprendido que estima cómo las acciones candidatas modifican la trayectoria predicha, un modelo de utilidad por pares que ordena una lista corta de planes y una regla calibrada (conformal prediction) que decide cuándo sustituir el plan vigente. El objetivo es mejorar la planificación de Base CEM sin reentrenar el backbone del modelo del mundo.

La relevancia actual radica en que propone una vía de adaptación ligera y con garantías de calibración para modelos del mundo latentes en robótica, evaluada en tres entornos (Push-T, OGBench-Cube y Reacher) con dos backbones (uno compacto y DINO-WM). No es un modelo de lenguaje: no tiene parámetros de lenguaje, contexto textual ni capacidades multilingües.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo latente (JEPA / DINO-WM congelado) con adaptador residual y calibrador conformal para MPC |
| Parametros totales | no disponible (el repo ocupa 1.5 GB e incluye 15 adaptadores y 15 backbones congelados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje; el horizonte de planificación es el del planner MPC) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (adaptadores y backbones en `checkpoints/adapters/` y `checkpoints/base_backbones/`) |

## Arquitectura y entrenamiento

BRANQEL no entrena un backbone nuevo: parte de un modelo del mundo latente congelado (configuraciones compactas JEPA y DINO-WM) y aprende un residual que modela el efecto contrafactual de las acciones candidatas sobre la trayectoria latente predicha. Sobre ese residual se entrena un modelo de utilidad por pares que puntúa y ordena una lista corta de planes, y se aplica una regla de calibración conformal que certifica cuándo el plan candidato debe reemplazar al plan vigente. El planner base es CEM (Cross-Entropy Method) con un presupuesto de planificación de 50.

El repositorio incluye 15 bundles de adaptador y calibrador, 15 checkpoints de backbone congelado, splits de episodios, comprobaciones de fuga de datos y cachés de ramas para los modelos compactos. Los datos de entrenamiento concretos (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; se trata de aprendizaje por refuerzo/planificación en entornos simulados, no de preentrenamiento de lenguaje. La evaluación publicada se realizó el 10 de diciembre de 2026 con semilla 42, 100 tareas de test y 100 auditorías de lista corta por entorno.

## Capacidades

- Planificación visual por MPC en entornos de control continuo (Push-T, OGBench-Cube, Reacher).
- Estimación contrafactual del efecto de acciones candidatas sobre trayectorias latentes.
- Ranking de planes mediante modelo de utilidad por pares.
- Calibración conformal para decidir la sustitución del plan vigente con garantías estadísticas.
- Adaptación ligera sobre backbones congelados (JEPA compacto y DINO-WM) sin reentrenamiento del backbone.
- Evaluación reproducible con logs, hashes SHA-256 y scripts de reevaluación.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Control robótico simulado de precisión (Push-T): el modelo planifica trayectorias de empuje con un presupuesto de 50 evaluaciones por paso, útil para validar algoritmos de MPC antes de transferir a hardware.
- Manipulación de objetos en OGBench-Cube: el adaptador residual mejora la tasa de éxito del 82% al 83% (compacto) y del 69% al 75% (DINO-WM) frente a Base CEM, adecuado para benchmarks de manipulación.
- Control de alcance en Reacher: mejora del 22% al 29% (compacto) y del 62% al 65% (DINO-WM), útil para tareas de seguimiento de objetivos con cinemática continua.
- Investigación en calibración conformal aplicada a planificación: el calibrador permite estudiar garantías de cobertura en la selección de planes, con auditorías de lista corta incluidas en el repo.
- Adaptación eficiente de modelos del mundo: al mantener el backbone congelado, permite reutilizar un DINO-WM preentrenado y entrenar solo adaptadores ligeros para nuevas tareas.
- Reproducción de experimentos de MPC visual: el repositorio incluye scripts de entrenamiento (`scripts/train.py`), evaluación (`scripts/evaluate.py`), generación de ramas y 12 logs de reevaluación más 86 logs archivados.
- Estudio de ablaciones y presupuestos de planificación: hay ejecuciones con presupuesto 25 y semillas adicionales para analizar sensibilidad del método.

## Benchmarks y rendimiento

Evaluación del 10 de diciembre de 2026, semilla 42, presupuesto de planificación 50, 100 tareas de test y 100 auditorías de lista corta por entorno, sobre RTX A6000:

| Backbone | Método | Push-T SR | OGBench-Cube SR | Reacher SR | Mean SR | Mean final cost |
|---|---|---:|---:|---:|---:|---:|
| Compact | Base CEM | 90% | 82% | 22% | 64.7% | 0.1395 |
| Compact | BRANQEL | 89% | 83% | 29% | 67.0% | 0.1194 |
| DINO-WM | Base CEM | 60% | 69% | 62% | 63.7% | 0.0970 |
| DINO-WM | BRANQEL | 63% | 75% | 65% | 67.7% | 0.0875 |

BRANQEL gana 2.3 puntos porcentuales de media en los modelos compactos y 4.0 puntos en DINO-WM. En Push-T compacto la tasa de éxito baja del 90% al 89%, y en Push-T con DINO-WM el coste final medio sube de 0.0761 a 0.0806. Los seis intervalos bootstrap pareados al 95% para las diferencias de tasa de éxito incluyen el cero, por lo que las mejoras no son estadísticamente concluyentes con esta muestra. Los otros 86 logs (ablaciones, semillas adicionales y presupuesto 25) conservan valores previos y mezclan sesiones de evaluación y hardware.

## Requisitos de hardware

- La reevaluación publicada se ejecutó en una NVIDIA RTX A6000 (48 GB de VRAM).
- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 1.5 GB e incluye 15 adaptadores y 15 backbones, por lo que un único bundle de adaptador más backbone congelado debería caber en GPU de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: RTX A6000 según la evaluación publicada; no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: inferencia en PyTorch con los scripts del repositorio (`scripts/evaluate.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Entornos de simulación: Pygame para Push-T y OSMesa para las tareas de MuJoCo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRANQEL | Adaptador MPC sobre modelo del mundo latente | no disponible | no aplica | MIT | Hugging Face (Bil8754321/BRANQEL) |
| DINO-WM | Modelo del mundo latente (backbone congelado usado por BRANQEL) | no disponible | no aplica | no disponible | Hugging Face (referenciado como upstream) |
| JEPA compacto | Modelo del mundo latente (backbone congelado usado por BRANQEL) | no disponible | no aplica | no disponible | Incluido en el repo |
| Base CEM | Planner MPC sin adaptación | no aplica | no aplica | no aplica | Implementado en el repo como línea base |

No se dispone de datos de parámetros, contexto ni licencia de los backbones comparados en la información proporcionada. La comparación relevante es frente a Base CEM, donde BRANQEL mejora la tasa de éxito media en 2.3 puntos (compacto) y 4.0 puntos (DINO-WM), con intervalos de confianza que incluyen cero.

## Limitaciones y advertencias

- Las mejoras de tasa de éxito no son estadísticamente significativas: los seis intervalos bootstrap pareados al 95% incluyen el cero.
- En Push-T compacto la tasa de éxito empeora (90% a 89%) y en Push-T con DINO-WM el coste final medio empeora (0.0761 a 0.0806).
- La evaluación se limita a tres entornos simulados (Push-T, OGBench-Cube, Reacher) y dos backbones; no hay validación en hardware real.
- En Push-T, la restauración de estado puede producir estados iniciales distintos para los mismos identificadores de tarea, lo que afecta la comparación pareada.
- Los 86 logs archivados mezclan sesiones de evaluación y hardware, por lo que no son directamente comparables con la reevaluación del 10 de diciembre de 2026.
- No es un modelo de lenguaje: no tiene capacidades de texto, multilingües, tool calling ni agentes; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Licencia MIT: permite uso comercial, pero se deben respetar los avisos de terceros (`THIRD_PARTY_NOTICES.md`) y las licencias de los backbones subyacentes (DINO-WM, JEPA), que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni mantenimiento continuado.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de predicciones erróneas del modelo del mundo en estados fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/Bil8754321/BRANQEL
- Código original: https://github.com/tinnel123666888/BRANQEL
- Release upstream: https://huggingface.co/tinnel123/BRANQEL/tree/6cf0a21f204006ca44f175b814d40a48f2b26b35
- Guía de instalación y evaluación: CODE.md (en el repositorio)
- Métricas verificadas: results/ALL_METRICS_VERIFIED.json
- Resumen de reevaluación: reeval_20261210_01/released_summary.json
- Manifiesto de assets: download_manifest.json
- Licencia: LICENSE (MIT)
- Avisos de terceros: THIRD_PARTY_NOTICES.md
- Logs archivados: https://huggingface.co/Bil8754321/BRANQEL/tree/ae5526b78149cbaf484748d79670b0e5263b8daa/results
