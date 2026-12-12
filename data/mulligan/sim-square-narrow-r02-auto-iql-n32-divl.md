# mulligan/sim-square-narrow-r02-auto-iql-n32-divl

## Resumen

`sim-square-narrow-r02-auto-iql-n32-divl` es un agente de control robótico basado en estado (state-based) publicado por el usuario mulligan dentro del proyecto Mulligan, un banco de pruebas y arena de evaluación de políticas para tareas de manipulación simulada. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo entrenada para la tarea `sim-square-narrow`, presumiblemente una variante estrecha de una tarea de inserción o encaje de una pieza cuadrada en un entorno simulado. El artefacto contiene cinco checkpoints (uno por semilla) y un crítico distribucional DIVL, junto con las estadísticas de normalización de observaciones.

El modelo pertenece a la ronda R2 del brazo `auto-iql-n32` y reutiliza el actor de difusión congelado del modelo padre `sim-square-narrow-r02-auto-iql-n32-idql`. La innovación respecto al padre es el cambio de crítico: en lugar de un crítico IQL convencional se emplea un crítico DIVL (aprendizaje de valor distribuicional), lo que permite modelar la distribución completa del retorno en lugar de solo su media. El entrenamiento se realizó hasta el paso 150001 y el repositorio ocupa 1,4 GB.

La relevancia es acotada pero clara para quien trabaja en RL robótico: ofrece una comparación controlada entre dos variantes de crítico sobre un mismo actor congelado, con evaluaciones en una rejilla de estados iniciales retenidos y resultados por rollout publicados en un dataset aparte. La licencia MIT facilita la reutilización, aunque el modelo está pensado para simulación y no para despliegue físico directo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de RL state-based: actor de difusión congelado (heredado del padre idql) y crítico DIVL distribucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones de estado, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) más `stats.json` con estadísticas de normalización |
| Tarea | `sim-square-narrow` |
| Ronda / brazo | R2 / `auto-iql-n32` |
| Celda de campaña | `square_narrow_r2_auto_iql_n32` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |
| Modelo padre | `mulligan/sim-square-narrow-r02-auto-iql-n32-idql` |

## Arquitectura y entrenamiento

La política combina dos componentes. El actor es un modelo de difusión congelado, tomado sin modificaciones del checkpoint `sim-square-narrow-r02-auto-iql-n32-idql`; al estar congelado, todo el aprendizaje de esta ronda recae sobre el crítico. El crítico es de tipo DIVL, un aprendizaje de valor distribucional que estima la distribución del retorno en lugar de un valor escalar esperado, lo que en la práctica suele mejorar la estabilidad del entrenamiento offline y la calibración de las estimaciones de valor en regímenes con datos limitados. Los pesos se guardan como `policy.pt` junto con `stats.json`, que contiene las estadísticas necesarias para normalizar las observaciones en inferencia.

El entrenamiento se realizó hasta el paso 150001 y emplea tres conjuntos de datos: una línea base de teleoperación (`sim-square-narrow-c00-teleop-baseline`) y dos colecciones de rollouts generados por la propia política automática IQL (`c01` y `c02`). Se ejecutaron cinco semillas independientes, cada una con su propio fichero de configuración de ejecución en el repositorio de código de Mulligan, lo que permite reproducir el entrenamiento. No se documentan en la información disponible el número de transiciones, la composición exacta del dataset ni detalles del algoritmo de optimización más allá de la designación del crítico.

## Capacidades

- Control robótico state-based para la tarea `sim-square-narrow`: genera acciones a partir de observaciones de estado del entorno simulado.
- Política de difusión para la generación de acciones, heredada del modelo padre congelado.
- Estimación de valor distribucional mediante el crítico DIVL, útil para evaluación y selección de acciones en el marco IQL.
- Evaluación multi-semilla: cinco checkpoints independientes permiten medir varianza entre semillas y agregar resultados.
- Integración con el ecosistema Mulligan: los datasets de evaluación y los configs de ejecución están enlazados y referenciados por metadatos.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: comparar el efecto de sustituir un crítico IQL por un crítico DIVL manteniendo el actor congelado, usando las cinco semillas para estimar la varianza del estimador de valor.
- Reproducción de experimentos: los ficheros de configuración de ejecución y las recetas del repositorio de código de Mulligan permiten reentrenar cada checkpoint de forma determinista y verificar los resultados publicados.
- Evaluación de políticas en simulación: la rejilla de estados iniciales retenidos y los resultados por rollout en el dataset `sim-square-narrow-r00-r03-eval` sirven como referencia para comparar políticas nuevas sobre la misma tarea.
- Línea base para tareas de inserción estrecha: el agente puede usarse como punto de partida o como comparador al desarrollar políticas para variantes de la tarea `sim-square-narrow` con mayor dificultad.
- Análisis de robustez entre semillas: con tasas de éxito de entre 6156/8000 y 6415/8000 según la semilla, el conjunto permite estudiar la sensibilidad del entrenamiento a la inicialización.
- Docencia y formación en RL robótico: el tamaño manejable del repositorio (1,4 GB) y la licencia MIT lo hacen adecuado para prácticas de laboratorio sobre políticas de difusión y críticos distribucionales en entornos simulados.
- Selección de acciones con incertidumbre: el crítico distribucional puede emplearse para descartar acciones de alto riesgo en el despliegue simulado, aprovechando la información de la cola de la distribución del retorno.

## Benchmarks y rendimiento

Los únicos resultados publicados son las evaluaciones sobre la rejilla de estados iniciales retenidos del dataset `sim-square-narrow-r00-r03-eval`, con 32 episodios por semilla y 8000 intentos agregados por semilla.

| Semilla | Episodios | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 6243/8000 | 78,04 % |
| seed-2 | 32 | 6310/8000 | 78,88 % |
| seed-3 | 32 | 6415/8000 | 80,19 % |
| seed-4 | 32 | 6214/8000 | 77,68 % |
| seed-5 | 32 | 6156/8000 | 76,95 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB incluyendo cinco checkpoints, por lo que un solo checkpoint y su crítico deberían caber holgadamente en GPUs de consumo con 8 GB o incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM es suficiente para cargar un checkpoint individual; para evaluación paralela de las cinco semillas se recomienda una GPU de 24 GB o superior (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, dado el tamaño reducido de los pesos.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`) aplicando la normalización de `stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r02-auto-iql-n32-divl` (este) | no disponible | no aplica | 76,95–80,19 % de éxito según semilla | MIT | Hugging Face |
| `sim-square-narrow-r02-auto-iql-n32-idql` (padre) | no disponible | no aplica | no disponible en la información proporcionada | MIT (presumible, no confirmado) | Hugging Face |
| Otras políticas de la campaña Mulligan para `sim-square-narrow` | no disponible | no aplica | no disponible en la información proporcionada | MIT (presumible, no confirmado) | Hugging Face |

La comparación más directa es con el modelo padre, del que este hereda el actor congelado y del que solo difiere en el crítico. No se dispone de los resultados del padre en la información proporcionada, por lo que no es posible cuantificar la mejora atribuible al crítico DIVL.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-narrow`) y de un único entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- No procesa lenguaje natural, imágenes ni audio; no debe evaluarse con benchmarks de modelos de lenguaje.
- Los pesos son pickles de PyTorch (`.pt`); deben cargarse únicamente en entornos de confianza, tal como advierte el propio autor.
- El actor está congelado y procede de otro checkpoint; cualquier sesgo o limitación del padre se hereda sin corrección.
- La tasa de éxito varía entre semillas (del 76,95 % al 80,19 %), lo que indica una dependencia no trivial de la inicialización; no debe citarse una única cifra como rendimiento definitivo.
- El rendimiento se midió sobre estados iniciales retenidos de una rejilla concreta; no hay garantías sobre estados fuera de esa distribución.
- No se documentan análisis de sesgos, robustez ante perturbaciones ni comportamiento en hardware real.
- La licencia MIT permite uso comercial, pero el modelo está entrenado en simulación y no se ha validado en un robot físico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-n32-divl
- Modelo padre (idql): https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-n32-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto Mulligan: https://mulligan.page
- Arena de evaluación de políticas: https://arena.mulligan.page
