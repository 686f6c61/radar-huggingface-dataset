# mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql

## Resumen

`sim-square-broad-r01-auto-iql-success-bc-n32-idql` es un agente de control para robotica basado en estados (no en imagenes), publicado por el usuario mulligan como parte del proyecto Mulligan (arXiv:2610.05882). Se trata de un policy entrenado con IDQL (Implicit Q-Learning con actor de difusion) para la tarea de simulacion `sim-square-broad`, una tarea de manipulacion tipo "square" en entorno simulado.

El modelo combina un actor de difusion con un critico escalar IQL y se distribuye como un checkpoint de PyTorch (`policy.pt`) junto con normalizadores (`stats.json`). El repositorio incluye cinco semillas de entrenamiento (seed-1 a seed-5) entrenadas hasta el paso 250001, y forma parte de una campana experimental de evaluacion de politicas en robotica simulada.

Su relevancia radica en que forma parte de un marco reproducible de aprendizaje por refuerzo offline para robotica: los datos de entrenamiento (teleoperacion base y rollouts de politica) y los resultados de evaluacion estan publicados como datasets en Hugging Face, lo que permite reproducir y comparar el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, reinforcement learning offline basado en estados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de politica, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch de precision completa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | mit |
| Formato de pesos | PyTorch (`policy.pt`); normalizadores en `stats.json` |

## Arquitectura y entrenamiento

El modelo es un agente IDQL (Implicit Q-Learning con actor de difusion). La politica actua sobre el estado del entorno (observaciones de estado, no de imagen) y genera acciones mediante un actor de difusion; el critico escalar IQL se emplea durante el entrenamiento offline para estimar valores de accion y filtrar comportamientos suboptimos. Es un enfoque de reinforcement learning offline, no un transformer de lenguaje.

El entrenamiento se realizo sobre dos datasets: `sim-square-broad-c00-teleop-baseline` (datos de teleoperacion base) y `sim-square-broad-c01-auto-iql-n32-policy-rollouts` (rollouts de politica). La variante del brazo experimental es `auto-iql-success-bc-n32`, lo que indica un componente de behavior cloning sobre transiciones exitosas. Cada semilla se entreno hasta el paso 250001. Los configuraciones de ejecucion (`run-configs`) estan en el repositorio de codigo de Mulligan y las recetas permiten reentrenar cada checkpoint. No se proporcionan detalles sobre numero de transiciones, composicion del dataset ni funciones de recompensa.

## Capacidades

- Control de politica en robotica simulada para la tarea `sim-square-broad` a partir de observaciones de estado.
- Generacion de acciones mediante actor de difusion entrenado con reinforcement learning offline (IDQL).
- Soporte de evaluacion reproducible mediante rollouts y grid de estados iniciales held-out.
- Integracion con el ecosistema Mulligan (Policy Arena) para evaluacion comparativa de politicas.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigacion en reinforcement learning offline: usar los checkpoints como linea base reproducible para comparar algoritmos IQL/IDQL en la tarea `sim-square-broad`.
- Evaluacion de politicas en robotica simulada: desplegar el agente en el entorno simulado y medir tasas de exito sobre el grid de estados iniciales held-out.
- Reentrenamiento y ablation: emplear las configuraciones de ejecucion del repositorio Mulligan para reproducir el entrenamiento con las cinco semillas y analizar varianza entre seed.
- Estudio del efecto de behavior cloning sobre exito: analizar la variante `success-bc-n32`, comparandola con los datasets de rollouts exitosos para entender el impacto del filtrado por exito.
- Integracion en benchmarks de robotica: publicar y comparar resultados en Policy Arena como referencia de la tarea `square_broad` ronda R1.
- Docencia e investigacion academica: utilizar el pipeline completo (datasets, checkpoints, evaluaciones) como ejemplo de flujo de trabajo en RL offline con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K); el modelo no es de lenguaje. Los unicos datos de rendimiento son las evaluaciones de exito en el grid de estados iniciales held-out (N=32):

| Dataset de evaluacion | Semilla | Evaluaciones | Exitos | Tasa de exito |
|---|---|---|---|---|
| sim-square-broad-r00-r03-eval | seed-1 | 30000 | 15261 | 50,87 % |
| sim-square-broad-r00-r03-eval | seed-2 | 30000 | 15455 | 51,52 % |
| sim-square-broad-r00-r03-eval | seed-3 | 30000 | 16198 | 53,99 % |
| sim-square-broad-r00-r03-eval | seed-4 | 30000 | 15423 | 51,41 % |
| sim-square-broad-r00-r03-eval | seed-5 | 30000 | 15869 | 52,90 % |

No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo pesa 1,4 GB y contiene cinco checkpoints `policy.pt`, por lo que cada checkpoint individual es de tamano relativamente reducido; la inferencia de un actor de difusion para control suele ser ligera, pero no se ofrecen cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no confirmado).
- Opciones de despliegue: carga directa de `policy.pt` en PyTorch; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | tarea | arquitectura | licencia | disponibilidad |
|---|---|---|---|---|
| sim-square-broad-r01-auto-iql-success-bc-n32-idql | sim-square-broad | IDQL (actor de difusion + critico IQL) | MIT | HF (mulligan) |
| Otros agentes de la campana Mulligan (p. ej. variantes R1/R0 y otros brazos) | sim-square-broad | IDQL / IQL y variantes | MIT | HF (mulligan) |
| Algoritmos IQL/IDQL de referencia en la literatura | tareas de RL offline | IQL / IDQL | dependiente del repositorio | repositorios de investigacion |

No se dispone de datos cuantitativos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto ni codigo, y no aplican metricas como MMLU o HumanEval.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza.
- No se proporcionan detalles de sesgos, riesgos de alucinacion (no aplica en sentido estricto) ni limitaciones de idioma.
- Licencia MIT: permite uso comercial, pero conviene revisar la atribucion exigida por la licencia y las dependencias del codigo de Mulligan.
- El rendimiento se limita a entornos simulados; no hay evidencia de transferencia a robotica real.
- La tasa de exito ronda el 51-54 % en el grid held-out, por lo que no es un agente de alta precision y requiere evaluacion adicional segun el caso de uso.
- El modelo depende del entorno de simulacion y de las observaciones de estado especificas de la tarea `sim-square-broad`.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset teleop baseline: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de rollouts exitosos: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
