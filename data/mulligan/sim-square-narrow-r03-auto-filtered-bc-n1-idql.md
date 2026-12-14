# mulligan/sim-square-narrow-r03-auto-filtered-bc-n1-idql

## Resumen

`mulligan/sim-square-narrow-r03-auto-filtered-bc-n1-idql` es un agente de aprendizaje por refuerzo offline (offline RL) para robótica, concretamente un agente IDQL (Implicit Q-Learning con actor de difusión) entrenado sobre la tarea de simulación `sim-square-narrow`. Lo publica el proyecto Mulligan, una iniciativa que organiza campañas de entrenamiento y evaluación de políticas robóticas con múltiples semillas y comparativas en su Policy Arena.

El modelo no es un LLM ni un modelo generativo de texto: es una política de control basada en estado (state-based) que mapea observaciones del entorno a acciones, implementada como un actor de difusión con un crítico escalar IQL. El repositorio contiene cinco checkpoints (uno por semilla, de `seed-1` a `seed-5`) en formato PyTorch (`.pt`) junto con ficheros `stats.json` de normalización.

Su relevancia radica en su papel dentro de una campaña de investigación reproducible: la ronda R3, brazo `auto-filtered-bc-n1`, celda `iterative-IL comparator`, con evaluación sobre una rejilla de estados iniciales reservados de 8000 rollouts por semilla. Los resultados publicados oscilan entre el 71,1 % y el 73,7 % de éxito, lo que lo convierte en una referencia cuantitativa para comparar métodos de imitación iterativa con filtrado automático frente a otras variantes en la misma campaña.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, offline RL) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política state-based, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (checkpoint PyTorch `policy.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json` para normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusión que modela la distribución de acciones condicionada al estado, combinado con un crítico escalar entrenado mediante Implicit Q-Learning (IQL) para estimar valores Q sin requerir consultas al entorno durante el entrenamiento. El crítico actúa como filtro de calidad sobre las acciones generadas por el actor, lo que permite aprovechar datos offline heterogéneos sin necesidad de interacción online.

El entrenamiento se realizó hasta el paso 150001 y utiliza cuatro conjuntos de datos de la campaña: `sim-square-narrow-c00-teleop-baseline` (teleoperación base), `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts`, `sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts` y `sim-square-narrow-c03-auto-filtered-bc-n1-policy-rollouts`. La nomenclatura del brazo (`auto-filtered-bc-n1`) indica un pipeline de imitación conductual iterativa con filtrado automático de rollouts y un único paso de iteración (`n1`). No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Control robótico state-based en la tarea simulada `sim-square-narrow`: genera acciones a partir de observaciones del entorno.
- Política estocástica basada en difusión: el actor muestrea acciones de una distribución condicionada al estado.
- Filtrado de calidad mediante crítico IQL: el crítico escalar permite descartar o ponderar acciones de baja calidad.
- Entrenamiento offline puro: no requiere interacción con el entorno durante el entrenamiento.
- Evaluación reproducible: cinco semillas independientes con checkpoints y configuraciones de ejecución asociadas.
- No dispone de soporte de tool calling, agentes multi-paso, razonamiento textual, visión ni capacidades multilingües; es una política de control especializada.

## Casos de uso

- Evaluación comparativa de métodos de imitación iterativa: el modelo sirve como brazo de referencia (`auto-filtered-bc-n1`) en la campaña Mulligan para medir el efecto del filtrado automático de rollouts frente a otras variantes, gracias a sus cinco semillas y a la rejilla de evaluación de 8000 rollouts por semilla.
- Investigación en offline RL: el checkpoint permite reproducir el entrenamiento desde las configuraciones de ejecución del repositorio de Mulligan y analizar la interacción entre actor de difusión y crítico IQL.
- Punto de partida para fine-tuning en tareas de manipulación estrecha: la política entrenada en `sim-square-narrow` puede servir como inicialización para experimentos de adaptación a variantes del entorno o a nuevas configuraciones de la tarea.
- Generación de datos sintéticos de política: los rollouts del agente pueden emplearse para construir datasets de entrenamiento adicionales en pipelines de imitación iterativa, como los datasets `c01`–`c03` de la propia campaña.
- Validación de infraestructura de simulación: al ser un checkpoint pequeño (repo de 1,4 GB con cinco semillas), es adecuado para probar pipelines de evaluación, normalización de observaciones y carga de pesos en entornos de simulación.
- Benchmark interno de políticas robóticas: la métrica de éxito sobre estados iniciales reservados (5882–5891 de 8000 por semilla) permite comparar de forma cuantitativa nuevas políticas contra este agente en la misma tarea.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales reservados (`sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 5882 | 73,5 % |
| seed-2 | 8000 | 5687 | 71,1 % |
| seed-3 | 8000 | 5743 | 71,8 % |
| seed-4 | 8000 | 5699 | 71,2 % |
| seed-5 | 8000 | 5891 | 73,6 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repositorio completo ocupa 1,4 GB con cinco checkpoints, por lo que cada checkpoint individual es del orden de cientos de MB y cabe holgadamente en GPU consumer.
- GPU recomendadas: no se especifican; por el tamaño del checkpoint, cualquier GPU con suficiente memoria para el entorno de simulación es adecuada (RTX 4090, A100, H100 son válidas, pero la restricción real vendrá del simulador).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, dado el tamaño del checkpoint.
- Opciones de despliegue: carga directa en PyTorch (`.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de control. El despliegue requiere el entorno de simulación `sim-square-narrow` y los normalizadores `stats.json`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-narrow-r03-auto-filtered-bc-n1-idql` (este) | IDQL, actor de difusión + crítico IQL | no disponible | no aplica | 71,1–73,6 % éxito (8000 rollouts/semilla) | MIT | Hugging Face (mulligan) |
| Otras variantes de la campaña Mulligan R3 | Políticas de imitación iterativa / offline RL | no disponible | no aplica | no disponible en la información proporcionada | MIT (según la campaña) | Hugging Face (mulligan) |
| Alternativas externas de offline RL para robótica | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos externos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una política entrenada sobre datos de simulación, hereda los sesgos de la distribución de los datasets `c00`–`c03`.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de generalización pobre fuera de la distribución de estados iniciales cubierta por la rejilla de evaluación.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto; está restringido a la tarea `sim-square-narrow` y a observaciones state-based.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no obstante, el autor advierte que los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.
- Caveats para producción: el modelo está entrenado en simulación y no se documenta transferencia a robots reales; la evaluación se limita a una rejilla de estados iniciales reservados y a cinco semillas; no se publican requisitos de hardware ni latencias; el despliegue exige el simulador y los normalizadores `stats.json`; la procedencia de cada fichero se registra en `release.json` mediante SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-filtered-bc-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset `c00-teleop-baseline`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset `c01-auto-bc-n1-shared-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset `c02-auto-filtered-bc-n1-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset `c03-auto-filtered-bc-n1-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-filtered-bc-n1-policy-rollouts
