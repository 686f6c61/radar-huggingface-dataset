# mulligan/sim-square-broad-r01-auto-iql-n32-idql

## Resumen

`mulligan/sim-square-broad-r01-auto-iql-n32-idql` es un agente de control robótico basado en aprendizaje por refuerzo offline, publicado por el autor `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política (policy) que combina un actor de difusión con un crítico escalar IQL (Implicit Q-Learning) para resolver la tarea de simulación `sim-square-broad`, típica de entornos de manipulación robótica con inserción de piezas o tareas de precisión.

El repositorio contiene cinco checkpoints (uno por semilla, seeds 1 a 5) entrenados hasta el paso 250001, junto con ficheros `stats.json` de normalización. El tamaño total del repo es de 1,4 GB. La relevancia actual reside en que forma parte de una campaña de evaluación reproducible (Policy Arena) que compara variantes de agentes IDQL sobre una misma tarea, con resultados de éxito medidos sobre una rejilla de estados iniciales held-out.

La ficha se redacta con la información disponible en la model card y los metadatos de Hugging Face; no se dispone de detalles sobre arquitectura interna del actor de difusión, hiperparámetros ni composición exacta de los datasets más allá de sus nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, Implicit Q-Learning with Diffusion policy) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) + `stats.json` |
| Tarea | `sim-square-broad` |
| Ronda del modelo | R1 |
| Brazo (arm) | `auto-iql-n32` |
| Celda de campaña | `square_broad_r1_auto_iql_n32` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El agente es una política IDQL: un actor de difusión que modela la distribución de acciones y un crítico escalar IQL que estima el valor de las acciones para filtrar o ponderar las muestras durante el entrenamiento. El checkpoint se guarda como `policy.pt` (pickle de PyTorch) acompañado de `stats.json` con los normalizadores de observaciones y acciones. No se especifican en la model card el número de capas, dimensión de las representaciones, pasos de difusión ni tamaño de los MLP internos.

El entrenamiento se realizó sobre dos datasets: `mulligan/sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperación) y `mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts` (rollouts generados por una política IQL previa). Se entrenaron cinco semillas independientes hasta el paso 250001, con configuraciones de ejecución referenciadas en el repositorio de código (`release/run-configs/...__seed-{1..5}.json`). No se documenta en la model card el número total de transiciones, la composición exacta del dataset ni si hubo etapas adicionales de ajuste.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` (manipulación con inserción/ajuste de pieza cuadrada en un entorno amplio).
- Política de acción continua condicionada por estado (state-based): no usa visión ni entrada de imagen.
- Generación de acciones mediante muestreo de un actor de difusión.
- Evaluación reproducible en una rejilla de estados iniciales held-out (32 estados por semilla, 30000 rollouts por semilla en el dataset de evaluación).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: el modelo sirve como una de las variantes (IDQL) en la campaña Mulligan para comparar contra otras configuraciones sobre la misma tarea `sim-square-broad`, usando la rejilla de evaluación held-out.
- Reproducción de experimentos: los cinco checkpoints por semilla y los ficheros de configuración permiten reproducir los resultados publicados y medir la varianza entre semillas.
- Punto de partida para entrenamiento posterior: el checkpoint en el paso 250001 puede usarse como inicialización para fine-tuning o para generar nuevos rollouts que alimenten datasets posteriores (como `sim-square-broad-c02-auto-iql-n32-policy-rollouts`).
- Estudio de políticas de difusión en control: útil para investigadores que quieran analizar el comportamiento del actor de difusión con crítico IQL en tareas de manipulación con espacio de estados amplio.
- Generación de datos sintéticos de política: los rollouts de la política pueden registrarse y emplearse para entrenar otros agentes o para análisis de cobertura del espacio de estados.
- Benchmarking de infraestructura de simulación: al ser un checkpoint pequeño (repo de 1,4 GB con cinco semillas), es adecuado para validar pipelines de simulación, carga de checkpoints y evaluación masiva en paralelo.
- Referencia docente: ejemplo práctico de implementación IDQL con actor de difusión y crítico escalar para cursos o tutoriales de RL offline.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla held-out (dataset `sim-square-broad-r00-r03-eval`, N = 32 estados iniciales, 30000 rollouts por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 15723/30000 | 52,41 % |
| seed-2 | 32 | 15863/30000 | 52,88 % |
| seed-3 | 32 | 17638/30000 | 58,79 % |
| seed-4 | 32 | 16705/30000 | 55,68 % |
| seed-5 | 32 | 16736/30000 | 55,79 % |

La tasa de éxito media entre semillas es aproximadamente del 55,1 %, con una dispersión de unos 6,4 puntos porcentuales entre la mejor (seed-3) y la peor (seed-1). No se han publicado en la información disponible resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.), ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo completo ocupa 1,4 GB con cinco checkpoints, por lo que cada checkpoint individual es del orden de cientos de MB y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente para cargar un checkpoint; no se especifican requisitos mínimos en la model card.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior) dado el tamaño del checkpoint.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El coste por paso vendrá dominado por el número de pasos de difusión del actor, que no se especifica.
- Advertencia de seguridad: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el autor indica que los SHA-256 de cada fichero están en `release.json`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros agentes de la misma campaña (por ejemplo, otras variantes de `auto-iql-n32` o configuraciones alternativas) que permitan una comparativa cuantitativa. La model card referencia la campaña Mulligan y la Policy Arena como marco de comparación, pero no incluye tablas comparativas con modelos alternativos. Por tanto:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-auto-iql-n32-idql` | no disponible | no aplica | ~55,1 % de éxito medio en la rejilla held-out | MIT | Hugging Face |
| Alternativas de la misma campaña | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y de un único entorno de simulación; no es transferible sin reentrenamiento a otras tareas o a robots reales.
- Política state-based: no procesa imágenes ni entradas sensoriales de alta dimensión; depende de observaciones de estado ya extraídas.
- Varianza entre semillas apreciable (52,4 % a 58,8 % de éxito), lo que implica que el rendimiento depende de la semilla de entrenamiento.
- Riesgo de sobreajuste al dataset de teleoperación y a los rollouts de la política previa; no se documenta evaluación fuera de distribución.
- Riesgo de seguridad al cargar `policy.pt`: son pickles de PyTorch y deben abrirse solo en entornos de confianza; verificar los SHA-256 de `release.json`.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el comportamiento en producción.
- No se documentan sesgos, límites de contexto ni idiomas porque no aplican a este tipo de modelo.
- No se especifican hiperparámetros, arquitectura interna del actor ni número de pasos de difusión, lo que dificulta la reproducibilidad sin consultar el repositorio de código.
- Los resultados de evaluación provienen de una rejilla held-out concreta (32 estados iniciales, 30000 rollouts por semilla); no hay garantía de que se generalicen a otras distribuciones de estados iniciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de entrenamiento (rollouts IQL): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset referenciado: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts
