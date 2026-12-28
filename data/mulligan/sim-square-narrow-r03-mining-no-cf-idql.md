# mulligan/sim-square-narrow-r03-mining-no-cf-idql

## Resumen

`mulligan/sim-square-narrow-r03-mining-no-cf-idql` es un agente de aprendizaje por refuerzo offline para robótica, concretamente un agente IDQL (Implicit Q-Learning para política de difusión) entrenado sobre la tarea de simulación `sim-square-narrow`. Lo desarrolla el proyecto Mulligan (arXiv:2610.05882) y corresponde a la ronda de modelos R3, brazo `mulligan-no-cf` y celda de campaña `square_narrow_r3_mulligan_no_cf_human_only`. El modelo resuelve el problema de derivar una política de control a partir de datos de demostración y de rollouts, sin interacción online durante el entrenamiento.

Técnicamente es un agente basado en estado (state-based): combina un actor de difusión con un crítico escalar IQL, empaquetado como checkpoint de PyTorch (`policy.pt`) junto con normalizadores (`stats.json`). Se publican cinco ejecuciones independientes (semillas 1 a 5), todas entrenadas hasta el paso 150001, lo que permite evaluar varianza entre semillas. Es relevante ahora porque el proyecto publica de forma abierta checkpoints, configuraciones de entrenamiento, datasets asociados y un panel de evaluaciones (Policy Arena), facilitando la reproducibilidad de métodos de RL offline en robótica.

El repositorio ocupa 1,4 GB en total y se distribuye bajo licencia MIT. No es un modelo de lenguaje: no tiene parámetros de lenguaje, contexto textual ni capacidades multilingües; su dominio es exclusivamente el control robótico simulado en la tarea `sim-square-narrow`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL), basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores (`stats.json`) |

Otros metadatos del repositorio:

| Parametro | Valor |
|---|---|
| Tarea | `sim-square-narrow` |
| Ronda de modelo | R3 |
| Brazo | `mulligan-no-cf` |
| Celda de campana | `square_narrow_r3_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4 y 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline | robotics |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-09-29 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El agente es un IDQL (Implicit Q-Learning con política de difusión), un método de RL offline. Según la model card, consta de un actor de difusión y un crítico escalar IQL. El actor genera acciones mediante un proceso de difusión condicionado al estado; el crítico estima valores escalares para guiar el entrenamiento sin requerir consultas online al entorno. La inferencia se realiza a partir de `policy.pt`, y los normalizadores de estados y acciones se almacenan en `stats.json`.

El entrenamiento se realizó sobre siete datasets publicados en la organización `mulligan` de Hugging Face: demostraciones de teleoperación `sim-square-narrow-c00-teleop-sobol`, datos DAgger `sim-square-narrow-c01-dagger-mulligan-no-cf`, rollouts de política `sim-square-narrow-c01-sobol-policy-rollouts` y datasets equivalentes de las campañas c02 y c03 (`dagger-mulligan-no-cf` y `mulligan-policy-rollouts`). La celda `square_narrow_r3_mulligan_no_cf_human_only` indica que el entrenamiento se apoya en datos de origen humano en esta configuración. El número exacto de pasos de entorno, transiciones o episodios no está disponible en la información proporcionada. Las configuraciones de ejecución están en el repositorio de código del proyecto (`release/run-configs/`), y la receta permite reentrenar cada checkpoint.

## Capacidades

- Control robótico basado en estado en la tarea de simulación `sim-square-narrow`.
- Generación de acciones mediante actor de difusión condicionado al estado.
- Estimación de valor mediante crítico escalar IQL durante el entrenamiento.
- Aprendizaje por refuerzo offline a partir de datos de teleoperación, DAgger y rollouts de política.
- Multiplicidad de semillas (1 a 5) para análisis de varianza e intervalos de confianza.
- Integración con la infraestructura de evaluación del proyecto (Policy Arena).
- No dispone de capacidades de lenguaje natural, visión, tool calling, agentes conversacionales ni razonamiento multi-paso textual.

## Casos de uso

- Evaluación reproducible de RL offline en robótica: el checkpoint se carga junto con `stats.json` y se ejecuta en el entorno de simulación `sim-square-narrow` para reproducir los resultados de la ronda R3, comparando semillas 1 a 5 y midiendo varianza entre ejecuciones.
- Reproducción de experimentos académicos: el repositorio de código contiene las configuraciones de `release/run-configs/` que permiten reentrenar cada checkpoint, útil para validar la metodología del artículo arXiv:2610.05882 en un entorno controlado.
- Estudio de la variante `no-cf` del brazo Mulligan: el checkpoint permite investigar empíricamente el efecto de esta configuración frente a otras variantes del proyecto, con datos de DAgger y rollouts publicados de forma abierta.
- Investigación sobre políticas de difusión con crítico IQL: al separar actor de difusión y crítico escalar, el modelo sirve como referencia práctica para implementar o diagnosticar IDQL en tareas robóticas simuladas.
- Punto de partida para ajuste offline: los datasets publicados (teleoperación, DAgger y rollouts) permiten reevaluar o reentrenar políticas sobre el mismo dominio sin recolectar datos nuevos.
- Comparación cruzada en Policy Arena: los resultados del checkpoint se suben o contrastan con otras políticas del panel de evaluación del proyecto para contextualizar el rendimiento dentro de la campaña `square-narrow`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al panel de evaluaciones Policy Arena (`https://arena.mulligan.page`) y al dataset de evaluación `mulligan/sim-square-narrow-r00-r03-eval`, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- Tamaño del repositorio: 1,4 GB, con cinco carpetas de semilla que contienen `policy.pt` y `stats.json`; el tamaño individual de cada checkpoint no está disponible.
- Al tratarse de un agente basado en estado con actor de difusión (sin parámetros de lenguaje), la carga en GPU es ligera en comparación con modelos de lenguaje; la VRAM exacta no está disponible.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la información proporcionada.
- Es probable que quepa en GPU de consumo, dado que los checkpoints son pequeños (del orden de cientos de MB), pero no hay datos confirmados en la model card.
- Opciones de despliegue: carga directa de `policy.pt` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de agente).
- Latencia y throughput no disponibles.
- Requisito de seguridad: los archivos `.pt` son pickles de PyTorch; la model card advierte que deben cargarse solo en entornos de confianza. Las sumas SHA-256 de cada archivo están en `release.json`.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos o agentes de la misma categoría en el material proporcionado. Dentro del propio proyecto Mulligan existen otras ejecuciones y brazos (por ejemplo, celdas con `cf` y otras rondas), pero sus datos no están incluidos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-narrow-r03-mining-no-cf-idql` | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Alternativas de la misma tarea | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no procesa texto, imágenes ni audio, y no dispone de capacidades multilingües.
- Dominio restringido a la tarea de simulación `sim-square-narrow`; no se documenta transferencia a robots reales ni a otras tareas.
- Sesgos conocidos: no se reportan sesgos específicos en la información disponible, aunque al entrenarse con datos de origen humano y simulados hereda las limitaciones de la distribución de esos datos.
- Riesgo de generalización limitada fuera de la distribución de estados observada en los datasets de entrenamiento.
- Los checkpoints son pickles de PyTorch (`.pt`): existe riesgo de ejecución de código al cargarlos, por lo que deben usarse solo en entornos de confianza y verificarse con las sumas SHA-256 de `release.json`.
- Licencia MIT: permite uso comercial con atribución, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Cinco semillas únicamente: puede haber alta varianza entre ejecuciones; conviene evaluar las cinco.
- No hay cifras de benchmarks ni métricas de éxito publicadas en la model card; el rendimiento debe consultarse en Policy Arena o reproducirse con las configuraciones del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mining-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Artículo (arXiv): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Panel de evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
- Dataset rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan-no-cf
- Dataset rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
