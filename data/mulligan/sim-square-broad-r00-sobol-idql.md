# mulligan/sim-square-broad-r00-sobol-idql

## Resumen

`mulligan/sim-square-broad-r00-sobol-idql` es un agente de control robótico basado en IDQL (Implicit Diffusion Q-Learning) publicado por el proyecto Mulligan, una plataforma de evaluación de políticas de aprendizaje por refuerzo para robótica. No se trata de un modelo de lenguaje: es un checkpoint de política entrenado para resolver la tarea de simulación `sim-square-broad`, presumiblemente una variante amplia de una tarea de manipulación tipo "square" en un entorno simulado.

El modelo combina un actor de difusión con un crítico escalar IQL, un esquema de offline RL que ha ganado tracción por su estabilidad al aprender de datos de demostración sin interacción en línea. El repositorio incluye cinco checkpoints independientes (semillas 1 a 5) en formato PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalización, con un tamaño total de 1,4 GB.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una política IDQL entrenada sobre el dataset de teleoperación `sim-square-broad-c00-teleop-sobol`, con evaluaciones públicas en una rejilla de estados iniciales retenidos. Es material de interés para investigadores en offline RL y robótica simulada, no para aplicaciones de lenguaje o visión general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión con crítico escalar IQL (offline RL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores `stats.json`; SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusión que modela la distribución de acciones condicionada al estado, acoplado a un crítico escalar entrenado con Implicit Q-Learning. En la práctica, el actor genera muestras de acción mediante el proceso de difusión y el crítico selecciona entre candidatas, lo que permite aprender de un dataset offline fijo sin necesidad de exploración en línea. El checkpoint corresponde al paso de entrenamiento 250001 y se publica en cinco semillas independientes.

El entrenamiento se realizó sobre el dataset `mulligan/sim-square-broad-c00-teleop-sobol`, compuesto por teleoperación con cobertura tipo Sobol (muestreo cuasi-aleatorio del espacio de condiciones iniciales). No se especifican en la información disponible el número de transiciones, la composición exacta del dataset ni si hubo etapas de ajuste adicionales. Las configuraciones de ejecución de cada semilla están referenciadas en el repositorio de código de Mulligan (`release/run-configs/sim-square-broad-r00-sobol-idql__seed-N.json`), que permite reproducir el entrenamiento.

## Capacidades

- Control robótico basado en estado para la tarea simulada `sim-square-broad`.
- Generación de acciones mediante actor de difusión con selección por crítico IQL.
- Aprendizaje offline a partir de datos de teleoperación, sin necesidad de entorno interactivo durante el entrenamiento.
- Cinco políticas independientes (semillas 1 a 5) que permiten estudiar varianza entre ejecuciones.
- Normalización de observaciones y acciones incluida mediante `stats.json`.
- No soporta tool calling, agentes multi-paso, razonamiento textual, visión, audio ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de offline RL: cargar `policy.pt` junto con `stats.json` y evaluar la política sobre la rejilla de estados iniciales retenidos para verificar los resultados publicados (entre 15.808 y 16.741 éxitos sobre 30.000 rollouts por semilla).
- Línea base en investigación de IDQL: comparar variantes de actor de difusión o de crítico contra estas cinco semillas como referencia estable.
- Estudio de varianza entre semillas: analizar la dispersión de éxito (aproximadamente 52,7 % a 55,8 %) para caracterizar la robustez del algoritmo en esta tarea.
- Evaluación de técnicas de selección de acciones: sustituir o modificar el crítico y medir el impacto sobre la tasa de éxito usando el mismo dataset y protocolo de evaluación.
- Docencia en aprendizaje por refuerzo offline: ejemplo completo y reproducible de pipeline teleoperación → entrenamiento IDQL → evaluación en cuadrícula.
- Integración en simuladores de manipulación: usar la política como controlador de referencia en entornos compatibles con la tarea `sim-square-broad` para pruebas de pipeline de despliegue.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones sobre una rejilla de estados iniciales retenidos, con 30.000 rollouts por semilla:

| Semilla | Éxitos / rollouts | Tasa de éxito |
|---|---|---|
| seed-1 | 16424 / 30000 | 54,75 % |
| seed-2 | 15808 / 30000 | 52,69 % |
| seed-3 | 16397 / 30000 | 54,66 % |
| seed-4 | 15968 / 30000 | 53,23 % |
| seed-5 | 16741 / 30000 | 55,80 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB, por lo que un checkpoint individual es sustancialmente menor y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para PyTorch; no se especifican requisitos mínimos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier tarjeta con varios GB de VRAM, dado el tamaño del artefacto.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste dominante será el muestreo iterativo del actor de difusión por paso de control.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas publicadas | Evaluación | Licencia |
|---|---|---|---|---|
| mulligan/sim-square-broad-r00-sobol-idql | IDQL (difusión + IQL) | 5 | 30.000 rollouts por semilla | MIT |
| Otras políticas de la campaña Mulligan | no disponible en la información | no disponible | no disponible | no disponible |
| Implementaciones IDQL de referencia | IDQL | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-broad`) y de un único dataset de teleoperación; no generaliza a otras tareas sin reentrenamiento.
- Tasa de éxito moderada (en torno al 53-56 %), con una fracción significativa de fallos incluso en la mejor semilla.
- Modelo basado en estado: no procesa imágenes ni texto, por lo que no sirve para escenarios con entrada visual o instrucciones en lenguaje natural.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, como advierte el propio autor.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por no aplicar a este tipo de modelo.
- La licencia MIT permite uso comercial, pero la validez práctica fuera del simulador no está demostrada.
- No se especifican requisitos de versión de PyTorch ni dependencias exactas para la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-sobol-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
