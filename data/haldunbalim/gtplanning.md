# haldunbalim/GTPlanning

## Resumen

GTPlanning (Generative Trajectory Planning, GTP) es un conjunto de modelos entrenados para planificación de trayectorias mediante difusión, desarrollado por Haldun Balim, Yilun Du y Na Li en el contexto del artículo "Model-Based Online Decision Making via Generative Trajectory Planning", aceptado en NeurIPS 2026. No es un modelo de lenguaje: es un conjunto de políticas de reinforcement learning online, una por entorno, implementadas en JAX/Flax y orientadas a la toma de decisiones basada en modelos.

El repositorio publica checkpoints cada 100.000 pasos de entorno (de 100k a 1M) para ocho entornos de control: cuatro de locomoción continua de MuJoCo (Hopper-v4, HalfCheetah-v4, Walker2d-v4, Ant-v4) y cuatro de manipulación (FetchPushDense-v4, FetchPickAndPlaceDense-v4, FetchSlideDense-v4 y PushT-v0 desde imágenes de 96×96). Su relevancia radica en que aplica modelos generativos de difusión a la planificación de trayectorias en línea, un enfoque alternativo a los métodos clásicos de model-based RL.

El paquete tiene un tamaño de repositorio de 1,9 GB, se distribuye en formato msgpack de Flax (no safetensors ni GGUF) y requiere el código del repositorio de GitHub para su evaluación; no está pensado para inferencia de texto ni para despliegue con servidores de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Planificador generativo basado en difusión sobre trayectorias (red en JAX/Flax); no es un transformer de lenguaje |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el horizonte de planificación crece durante el entrenamiento (hasta 300k pasos en locomoción y 350k en manipulación) y se registra por checkpoint en `config.yaml` |
| Tipos de cuantizacion | No disponible (pesos en msgpack de precisión completa de Flax) |
| Idiomas soportados | No aplica (modelo de control, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | msgpack de Flax (`checkpoints/step_XXXXXXX.msgpack`) con estadísticas de normalización de observaciones |

## Arquitectura y entrenamiento

GTP es un método de model-based online RL que emplea un modelo generativo de difusión para planificar trayectorias de acción. En lugar de una política reactiva, el agente genera trayectorias completas mediante muestreo por difusión y las evalúa con un modelo del entorno, lo que permite tomar decisiones con horizonte creciente. La implementación está en JAX/Flax y el pipeline declarado en Hugging Face es `reinforcement-learning`.

El entrenamiento es online por entorno: cada modelo se entrena de forma independiente en su entorno durante 1 millón de pasos, con checkpoints cada 100.000 pasos. El horizonte del planificador crece durante los primeros 300.000 pasos en tareas de locomoción y 350.000 en manipulación, por lo que los checkpoints tempranos planifican con un horizonte más corto. No se dispone de datos sobre número de tokens (no aplica), composición de datasets ni uso de RLHF/DPO. La innovación destacable es el uso de difusión generativa como mecanismo de planificación en línea dentro de un bucle de decisión basado en modelos.

## Capacidades

- Planificación de trayectorias de acción mediante muestreo por difusión en entornos de control continuo.
- Toma de decisiones online basada en modelos (model-based online decision making).
- Control de locomoción continua en Hopper-v4, HalfCheetah-v4, Walker2d-v4 y Ant-v4.
- Manipulación robótica en FetchPushDense-v4, FetchPickAndPlaceDense-v4 y FetchSlideDense-v4.
- Control desde observaciones visuales en PushT-v0 (imágenes de 96×96).
- Evaluación reproducible mediante el script `scripts/eval.py` con selección de checkpoint y número de episodios.
- No soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en model-based reinforcement learning: reproducción de los resultados del artículo NeurIPS 2026 usando los checkpoints publicados y el script de evaluación, comparando el rendimiento de GTP frente a métodos clásicos de planificación.
- Benchmarking de planificadores generativos: uso de los ocho entornos como suite para medir el efecto del horizonte de planificación (checkpoints de 100k a 1M) en el retorno y la tasa de éxito.
- Manipulación robótica simulada: los modelos `fetchpush`, `fetchpickandplace` y `fetchslide` alcanzan 100 %, 100 % y 72 % de éxito a 1M pasos, por lo que sirven como políticas de referencia en tareas de empuje, agarre y deslizamiento.
- Control visual de bajo coste: `pusht` opera desde imágenes de 96×96 con 100 % de éxito a 1M, útil como caso de estudio de planificación con observaciones visuales de baja resolución.
- Desarrollo de métodos de difusión para control: el código JAX/Flax y los `config.yaml` por checkpoint permiten modificar el planificador, el horizonte o la red y reentrenar en los mismos entornos.
- Docencia y divulgación: los checkpoints intermedios cada 100k pasos permiten ilustrar la evolución del rendimiento y del horizonte de planificación durante el entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (checkpoint de 1M pasos):

| Modelo | Entorno | Retorno a 1M | Éxito a 1M |
|---|---|---|---|
| `hopper` | Hopper-v4 | 3556 ± 3 | — |
| `halfcheetah` | HalfCheetah-v4 | 14885 ± 192 | — |
| `walker2d` | Walker2d-v4 | 5403 ± 633 | — |
| `ant` | Ant-v4 | 7138 ± 60 | — |
| `fetchpush` | FetchPushDense-v4 | -1.98 ± 0.90 | 100 % |
| `fetchpickandplace` | FetchPickAndPlaceDense-v4 | -2.45 ± 1.59 | 100 % |
| `fetchslide` | FetchSlideDense-v4 | -8.16 ± 3.87 | 72 % |
| `pusht` | PushT-v0 (96×96 imágenes) | -6.53 ± 5.35 | 100 % |

No se han publicado en la información disponible resultados comparativos frente a otros métodos (por ejemplo, baselines de model-based RL) ni métricas de benchmarks de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio completo ocupa 1,9 GB, pero el script de evaluación descarga solo la configuración y los checkpoints solicitados.
- GPU recomendadas: no disponible. El código está en JAX/Flax, por lo que requiere GPU compatible con JAX (CUDA o ROCm) para una evaluación rápida; no se especifican modelos concretos.
- GPU de consumo: no disponible. No hay datos sobre si cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: no se contemplan vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El despliegue es mediante el repositorio `github.com/haldunbalim/GTPlanning` con `pip install -r requirements.txt && pip install -e .` y el script `scripts/eval.py`.
- Latencia y throughput: no disponibles. La evaluación por defecto ejecuta 20 episodios por checkpoint; el coste depende del entorno y del horizonte de planificación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (planificación generativa con difusión en RL) ni datos de otros métodos frente a los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica permiso de uso comercial, modificación ni redistribución; debe consultarse el repositorio antes de cualquier uso fuera de investigación.
- Un modelo por entorno: no existe un modelo generalista; cada checkpoint está entrenado y especializado en un único entorno de MuJoCo o Fetch, y no transfiere a otros.
- Orientado a investigación: requiere clonar el repositorio y ejecutar scripts de evaluación; no hay API de inferencia estándar ni integración con servidores de modelos.
- Checkpoints tempranos con horizonte reducido: los modelos de 100k a 300k/350k pasos planifican con un horizonte más corto, por lo que su rendimiento no es comparable al de 1M sin tener en cuenta `config.yaml`.
- Sin datos de sesgos, alucinación o robustez fuera de distribución: la model card no documenta comportamiento ante perturbaciones, cambios de dinámica o entornos distintos de los entrenados.
- Sin soporte multilingüe ni de texto: no debe evaluarse como modelo de lenguaje ni usarse en tareas de generación textual.
- Resultados con varianza: algunas métricas presentan desviaciones notables (por ejemplo, `walker2d` 5403 ± 633 y `pusht` -6.53 ± 5.35), lo que indica variabilidad entre episodios.

## Enlaces

- Hugging Face: https://huggingface.co/haldunbalim/GTPlanning
- Paper (arXiv): https://arxiv.org/abs/2610.18677
- Código: https://github.com/haldunbalim/GTPlanning
- Project page: https://haldunbalim.github.io/GTPlanning/
- OpenReview: https://openreview.net/forum?id=mYWFATP3F9
