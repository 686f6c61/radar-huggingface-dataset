# mulligan/sim-square-broad-r00-baseline-first100-idql

## Resumen

`sim-square-broad-r00-baseline-first100-idql` es un agente de control robótico basado en estado (sin perceptores visuales propios) desarrollado por el usuario mulligan como parte del proyecto Mulligan, asociado al artículo arXiv:2610.05882 y al repositorio de código github.com/ankile/mulligan. Implementa IDQL (Implicit Diffusion Q-Learning), es decir, un actor de difusión combinado con un crítico escalar de IQL, entrenado para la tarea de simulación `sim-square-broad` en la ronda R0 con la variante `baseline-first100`.

El checkpoint se distribuye como un archivo PyTorch (`policy.pt`) acompañado de normalizadores (`stats.json`), con cinco carpetas de semilla (seed-1 a seed-5) correspondientes a cinco ejecuciones independientes en el paso de entrenamiento 250001. El modelo está pensado para evaluación comparativa de políticas de aprendizaje por refuerzo offline en entornos simulados, y se referencia desde el conjunto de evaluación `sim-square-broad-r00-r03-eval`.

Su relevancia radica en que forma parte de una campaña reproducible de agentes robóticos con semillas múltiples, configuraciones de ejecución públicas y verificación de integridad mediante SHA-256 en `release.json`. No es un modelo de lenguaje: no genera texto ni soporta instrucciones en lenguaje natural, sino que produce acciones de control a partir de observaciones de estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico escalar IQL (IDQL); no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente de control por estado, no modelo de secuencia de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en punto flotante; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y normalizadores en `stats.json` |

Otros datos del repositorio: tamaño del repo 1,4 GB, cinco semillas (1 a 5), paso de entrenamiento 250001, pipeline declarado `robotics`, creado el 2026-09-28 y actualizado el 2026-12-25.

## Arquitectura y entrenamiento

El modelo sigue el esquema IDQL: un actor generativo de tipo difusión que modela la distribución de acciones y un crítico escalar entrenado con Implicit Q-Learning que sirve para seleccionar entre las muestras del actor. Es un método de aprendizaje por refuerzo offline, por lo que la política se ajusta a partir de un conjunto de trayectorias de teleoperación previamente recogidas, sin interacción adicional con el entorno durante el entrenamiento.

Los datos de entrenamiento provienen del dataset `sim-square-broad-c00-teleop-baseline-first100`, compuesto por demostraciones de teleoperación de la tarea `sim-square-broad` en la celda de campaña `square_broad_r0_first100_baseline_uniform`. Se publican cinco ejecuciones (seed-1 a seed-5) con configuraciones de ejecución específicas en el repositorio de código (`release/run-configs/...`), lo que permite reproducir cada checkpoint. El número de tokens o de transiciones, la composición exacta del dataset y los detalles de optimización no están disponibles en la información proporcionada.

## Capacidades

- Control robótico en simulación: genera acciones de estado para la tarea `sim-square-broad` a partir de observaciones de estado del entorno.
- Política offline: entrenado con RL offline (IQL), apto para escenarios donde no se puede interactuar con el entorno real durante el aprendizaje.
- Actor estocástico de difusión: produce múltiples muestras de acción, lo que permite selección guiada por el crítico.
- Reproducibilidad: cinco semillas independientes con configuraciones de ejecución publicadas y hashes SHA-256 en `release.json`.
- Evaluación comparativa: integrado en la campaña Mulligan con conjunto de evaluación `sim-square-broad-r00-r03-eval` y visor de resultados en Policy Arena.
- No soporta: generación de texto, razonamiento lingüístico, código, visión, tool calling, agentes conversacionales ni capacidades multilingües. No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de referencia (baseline) en RL offline: el checkpoint `baseline-first100` sirve como línea base contra la que comparar políticas posteriores (rondas r01, r02, r03) en la misma tarea, usando el conjunto de evaluación referenciado.
- Investigación en métodos de difusión para políticas: permite reproducir y analizar el comportamiento de un actor de difusión con crítico IQL en una tarea simulada concreta, con cinco semillas para medir varianza entre ejecuciones.
- Validación de reproducibilidad de experimentos: las configuraciones de ejecución y los hashes permiten recrear exactamente el entrenamiento y comprobar la integridad de los artefactos en un entorno confiable.
- Desarrollo de pipelines de simulación a real (sim-to-real): el agente entrenado en simulación puede servir como punto de partida para estudiar transferencia a un robot físico en tareas de agarre y colocación tipo "square".
- Análisis comparativo entre métodos de aprendizaje por refuerzo offline: al compartir dataset, tarea y número de semillas con otras variantes de la campaña Mulligan, facilita comparaciones controladas de IDQL frente a otras políticas.
- Generación de datos sintéticos de control: las trayectorias producidas por la política en el simulador pueden usarse para estudiar distribución de acciones y comportamiento de la política en regiones fuera del dataset de teleoperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito ni métricas numéricas para este checkpoint; las evaluaciones se remiten al conjunto `sim-square-broad-r00-r03-eval` y al visor Policy Arena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del checkpoint es de 1,4 GB en el repositorio completo (cinco semillas), por lo que un único `policy.pt` es sustancialmente menor, pero no se documenta su tamaño exacto.
- GPU recomendadas: no disponibles; al ser un modelo de política de tamaño moderado, es previsible que quepa en GPU de consumo, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente sí, sin cifras oficiales; el repo de 1,4 GB incluye los cinco checkpoints y normalizadores.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` + `stats.json`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de agente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r00-baseline-first100-idql | IDQL (actor de difusión + crítico IQL) | no disponible | no aplica | no disponible | MIT | Hugging Face (mulligan) |
| Otras variantes de la campana Mulligan (p. ej. rondas r01-r03 de sim-square-broad) | Políticas de RL offline sobre la misma tarea | no disponible | no aplica | Evaluadas en el conjunto r00-r03-eval | MIT (presumible, no confirmado) | Hugging Face (organización mulligan) |
| Políticas de difusión estándar (diffusion policy) | Actor de difusión sin crítico IQL | no disponible | no aplica | no disponible | variable | variable |
| Alternativas de RL offline con IQL puro | Crítico IQL con actor implícito | no disponible | no aplica | no disponible | variable | variable |

No se dispone de cifras comparativas publicadas en la información proporcionada; la comparación se limita a categorías metodológicas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para la tarea simulada `sim-square-broad`; no generaliza a otras tareas, entornos ni a lenguaje natural.
- Dependencia del dataset de teleoperación: al ser RL offline, el rendimiento está acotado por la cobertura y calidad de `sim-square-broad-c00-teleop-baseline-first100`; no hay datos sobre tamaño ni diversidad del dataset.
- Sin métricas publicadas: no hay tasas de éxito ni benchmarks en la model card, por lo que no se puede afirmar su rendimiento sin ejecutar la evaluación en `sim-square-broad-r00-r03-eval`.
- Riesgo de extrapolación fuera de distribución: como toda política offline, puede comportarse de forma impredecible en estados no representados en los datos.
- Seguridad de carga: los archivos `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos solo en entornos confiables.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el uso en producción robótica real requiere validación adicional no cubierta por el repositorio.
- Sin soporte multilingüe ni de instrucciones: no es un modelo de lenguaje y no debe evaluarse con métricas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-first100-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline-first100
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
