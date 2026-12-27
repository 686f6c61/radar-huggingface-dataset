# mulligan/sim-square-broad-r03-auto-plain-il-n1-idql

## Resumen

`sim-square-broad-r03-auto-plain-il-n1-idql` es un agente de aprendizaje por refuerzo offline para robótica desarrollado por el autor `mulligan`, integrado en el proyecto Mulligan (arXiv:2610.05882). Resuelve la tarea `sim-square-broad`, una tarea de manipulación simulada, mediante un agente IDQL (Implicit Diffusion Q-Learning) con actor de difusión y crítico escalar IQL. No es un modelo de lenguaje: su pipeline en Hugging Face es `robotics` y los checkpoints son estados de política entrenados para control robótico.

El modelo se publica en su tercera ronda (R3) y en la rama `auto-plain-il-n1`, una celda experimental de comparación de aprendizaje por imitación iterativo. Incluye cinco checkpoints, uno por semilla (seeds 1 a 5), todos evaluados en el paso de entrenamiento 250001 sobre una rejilla de estados iniciales no vistos. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT.

Su relevancia radica en la reproducibilidad: se publican junto al modelo las recetas de entrenamiento, los configs de cada semilla, los datasets de entrenamiento y evaluación, y un `release.json` con hashes SHA-256, lo que facilita auditar resultados. Los datos de evaluación muestran tasas de éxito entre el 43,4 % y el 49,4 % en 30.000 episodios por semilla, una señal valiosa para comparar métodos de IL iterativo en manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion (diffusion policy) con critico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`, archivo `policy.pt`) y `stats.json` para normalizadores |

## Arquitectura y entrenamiento

El agente emplea IDQL, es decir, un actor de difusión que modela la política y un crítico escalar IQL que guía la selección de acciones. Es un modelo basado en estado (no basado en imagen), orientado a la tarea simulada `sim-square-broad`. El entrenamiento se realizó en la ronda R3 (rama `auto-plain-il-n1`), dentro de una celda experimental de comparación de IL iterativo, hasta el paso 250001, con cinco semillas independientes (seeds 1 a 5), una carpeta de checkpoint por semilla.

Los datos de entrenamiento provienen de cuatro datasets: `sim-square-broad-c00-teleop-baseline` (teleoperación base), `sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de política compartida) y `sim-square-broad-c02` y `c03-auto-plain-il-n1-policy-rollouts` (rollouts de política de IL). La evaluación se realizó sobre `sim-square-broad-r00-r03-eval`, una rejilla de estados iniciales no vistos, con 30.000 episodios por semilla. No se dispone de detalles sobre composición exacta del dataset, número de tokens o número de transiciones en la información proporcionada.

## Capacidades

- Política de control robótico basada en estado para la tarea de manipulación simulada `sim-square-broad`.
- Acciones generadas mediante un actor de difusión, con selección guiada por un crítico escalar IQL.
- Se distribuyen cinco checkpoints (seeds 1 a 5) para análisis de varianza y reproducibilidad.
- No soporta tool calling, function calling ni razonamiento multi-paso en formato de lenguajes naturales.
- No dispone de capacidades multilingües, visión, audio ni modo de razonamiento (thinking).
- No se documentan capacidades de agente en el sentido de LLM; el término "agente" refiere a política de control.

## Casos de uso

- Evaluación comparativa de métodos de IL iterativo: usar los cinco checkpoints para medir dispersión entre semillas en la tarea `sim-square-broad` y comparar contra otras ramas del proyecto Mulligan.
- Investigación en aprendizaje por refuerzo offline (IQL, IDQL): analizar el comportamiento del actor de difusión y el crítico escalar en una tarea de manipulación con rejilla de estados iniciales no vistos.
- Reproducción de experimentos: retrenar los checkpoints con los run configs publicados en `release/run-configs/` y verificar resultados frente a las tasas de éxito documentadas.
- Benchmarking de política simulada: emplear los datos de evaluación por episodio del dataset `sim-square-broad-r00-r03-eval` para auditar el rendimiento (13024–14813 éxitos sobre 30000 episodios por semilla).
- Desarrollo de pipelines de entrenamiento IL en robótica: usar la receta `auto-plain-il-n1` como punto de partida para extender a otras tareas o campañas del proyecto Mulligan.
- Comparación de políticas con abordajes de teleoperación: contrastar la celda `auto-plain-il-n1` con la baseline `c00-teleop-baseline` para discriminar qué parte del progreso proviene de los rollouts automáticos.
- Verificación de integridad y trazabilidad: usar `release.json` (SHA-256) para auditorías de artefactos antes de desplegar una política en simulación.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales no vistos `sim-square-broad-r00-r03-eval` (N = 30.000 episodios por semilla, paso de entrenamiento 250001):

| Semilla | Episodios | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30000 | 13024 | 43,4 % |
| seed-2 | 30000 | 13445 | 44,8 % |
| seed-3 | 30000 | 14742 | 49,1 % |
| seed-4 | 30000 | 14813 | 49,4 % |
| seed-5 | 30000 | 14334 | 47,8 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros); este modelo no es un LM y no aplica esa clase de benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 1,4 GB, pero incluye cinco checkpoints y artefactos auxiliares, no el consumo en inferencia.
- GPU recomendadas: no disponibles. Al estar orientado a simulación robótica, cualquier GPU con suficiente memoria para la política y el entorno puede ser suficiente, pero no se documenta.
- GPU de consumo: la información no permite confirmar compatibilidad con GPUs de consumo (RTX 4090 u otras).
- Despliegue: el checkpoint es un archivo `policy.pt` de PyTorch junto con `stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r03-auto-plain-il-n1-idql | IDQL (actor de difusion + critico IQL) | sim-square-broad | no aplica | MIT | 5 checkpoints; 0 descargas; 0 likes |
| sim-square-broad-c00-teleop-baseline | no disponible | sim-square-broad (referencia teleoperada) | no aplica | no disponible en la informacion | dataset de entrenamiento citado |
| sim-square-broad-r00-r03-eval | dataset de evaluacion | sim-square-broad | no aplica | no disponible en la informacion | dataset citado |

No se conocen en la información proporcionada otros modelos comparables de IDQL para esta tarea. Otras ramas del mismo proyecto Mulligan (por ejemplo, `auto-bc-n1-shared-policy-rollouts`) existen como datasets de referencia, pero no se dispone de otros checkpoints comparables detallados.

## Limitaciones y advertencias

- Alcance limitado: es una política específica para la tarea `sim-square-broad` en simulación; no debe extrapolarse a tareas reales sin validación adicional.
- No es un modelo de lenguaje: no tiene capacidades de texto, diálogo, tool calling ni vision, y no debe utilizarse para esas funciones.
- Tasa de éxito moderada: entre el 43,4 % y el 49,4 % sobre 30.000 episodios por semilla; aproximadamente la mitad de los episodios no finalizan con éxito.
- Variabilidad entre semillas: rango de 43,4 % a 49,4 %, unas 6 puntos porcentuales de diferencia, lo que indica sensibilidad a la semilla.
- Riesgo de seguridad en la carga de checkpoints: los archivos `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal y como advierte la model card.
- Sesgos y alucinación: no aplican en el mismo sentido que en un LM, pero no se documentan análisis de sesgos ni de distribución de estados fuera de la rejilla de evaluación.
- Licencia MIT: permite uso comercial, modificación y redistribución; debe mantenerse la atribución y el aviso de copyright del proyecto.
- Idiomas y datos de entrenamiento: no se especifican composición ni tamaño en número de transiciones de los datasets; la reproducibilidad depende de los datasets externos publicados en la organización `mulligan`.
- Trazabilidad incompleta: no se documenta cuántas transiciones por dataset, hiperparámetros del actor de difusión, ni el proceso exacto de generación de rollouts.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-plain-il-n1-idql
- Paper: https://arxiv.org/abs/2610.05882
- Sitio del proyecto Mulligan: https://mulligan.page
- Repositorio de código: https://github.com/ankile/mulligan
- Arena de políticas (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset baseline de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset rollouts BC compartidos: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset rollouts IL (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-plain-il-n1-policy-rollouts
- Dataset rollouts IL (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-plain-il-n1-policy-rollouts
