# mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-idql

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo offline para robótica, concretamente una política IDQL (Implicit Diffusion Q-Learning) entrenada sobre la tarea de simulación `sim-square-narrow` del ecosistema Mulligan. No es un modelo de lenguaje: es un checkpoint de control motor que mapea estados del entorno a acciones, con un actor de difusión y un crítico escalar IQL. El autor es `mulligan`, un proyecto de investigación que publica evaluaciones en Policy Arena y datasets de robótica en su organización de Hugging Face.

El modelo pertenece a la ronda R3 de una campaña de experimentos con brazos diferenciados (`mulligan-no-c03-rollouts`), en la que se comparan variantes de recogida de datos y reparación de políticas. Se publican cinco semillas (1 a 5) con un paso de entrenamiento de 150001, lo que permite medir varianza entre ejecuciones. El checkpoint se entrega como `policy.pt` (PyTorch) junto con `stats.json` para la normalización de observaciones y acciones, y ocupa 1,4 GB en total.

Su relevancia es acotada pero clara para quien trabaja en manipulación robótica simulada: ofrece un artefacto reproducible de IDQL con licencia MIT, trazabilidad de datasets (teleoperación, DAgger y rollouts de política) y hashes SHA-256 en `release.json`. No hay información sobre idiomas, contexto o benchmarks de lenguaje porque no aplica a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) + `stats.json`; `release.json` con SHA-256 |

## Arquitectura y entrenamiento

La política sigue el esquema IDQL: un actor generativo de difusión que produce acciones y un crítico Q entrenado con IQL (Implicit Q-Learning) para estimar valores fuera de distribución sin consultar acciones no observadas. El crítico escalar guía la selección de muestras del actor durante la inferencia. El checkpoint corresponde al paso 150001 y se replica en cinco semillas independientes, cada una con su carpeta y su fichero de configuración de ejecución referenciado en el repositorio de código de Mulligan.

El entrenamiento combina datos de varias fuentes: teleoperación inicial (`c00-teleop-sobol`), agregación de datasets con DAgger (`c01`, `c02`, `c03`) y rollouts de políticas previas (`c01-sobol-policy-rollouts`, `c02-mulligan-policy-rollouts`). El brazo `no-c03-rollouts` indica que esta variante excluye los rollouts de la ronda c03 del conjunto de entrenamiento, lo que permite aislar el efecto de esa fuente de datos en la comparativa de la campaña. No se detalla el número de transiciones ni la composición exacta por fuente.

## Capacidades

- Control robótico basado en estado para la tarea `sim-square-narrow` (inserción o manipulación en un espacio estrecho, según la nomenclatura de la tarea).
- Generación de acciones mediante muestreo de difusión condicionado al estado observado.
- Evaluación de valor con crítico IQL para filtrar o ponderar acciones candidatas.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuración de ejecución asociada.
- Integración con el ecosistema Mulligan (Policy Arena para evaluaciones y organización de datasets).
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Investigación en RL offline: usar el checkpoint como línea base IDQL en la tarea `sim-square-narrow` y comparar contra otras rondas o brazos de la campaña con las mismas semillas.
- Reproducción de experimentos: cargar `policy.pt` y `stats.json` con las configuraciones de `release/run-configs` para replicar el entrenamiento y verificar los resultados publicados.
- Estudio de DAgger y agregación de datos: analizar cómo afecta excluir los rollouts de c03 comparando este brazo con las variantes que sí los incluyen.
- Evaluación de robustez entre semillas: medir la dispersión de rendimiento entre `seed-1` a `seed-5` para estimar la varianza del algoritmo en esta tarea.
- Punto de partida para fine-tuning: inicializar una política con este checkpoint y continuar el entrenamiento con datos propios de la misma tarea.
- Docencia y divulgación: ejemplo práctico y ligero (1,4 GB) de un pipeline completo de RL offline con actor de difusión y crítico IQL.
- Benchmarking interno de infraestructura de simulación: ejecutar la política en el entorno `sim-square-narrow` para validar latencia y estabilidad del simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Policy Arena para consultar evaluaciones, pero no incluye métricas numéricas en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo completo ocupa 1,4 GB y el checkpoint individual es probablemente de decenas o cientos de MB, por lo que cabe en cualquier GPU consumer reciente.
- GPU recomendadas: no disponible; para inferencia de un actor de difusión de este tamaño basta una GPU con unos pocos GB de VRAM (por ejemplo, RTX 3060 o superior).
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del artefacto.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste por paso vendrá dominado por las iteraciones de muestreo del actor de difusión, no documentadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IDQL, brazo no-c03-rollouts) | IDQL (difusión + IQL) | sim-square-narrow | 5 | MIT | Hugging Face |
| Otras rondas/brazos de la campaña Mulligan | IDQL u otras variantes | sim-square-narrow | no disponible | MIT (presumible) | Organización `mulligan` en Hugging Face |
| Políticas de difusión estándar (Diffusion Policy) | Actor de difusión sin crítico IQL | Manipulación simulada | variable | variable | Repositorios públicos |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-narrow`); no generaliza a otros entornos sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, imágenes ni audio, y no admite instrucciones en lenguaje natural.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, como advierte la propia model card.
- El brazo excluye deliberadamente los rollouts de c03, por lo que su rendimiento puede ser inferior al de variantes con más datos; conviene compararlo antes de usarlo en producción.
- No se publican métricas de éxito, tasas de fallo ni curvas de aprendizaje en el repositorio.
- No hay información sobre sesgos, alucinación o limitaciones de idioma porque no aplican a este dominio.
- La licencia MIT permite uso comercial, pero la validez fuera del simulador no está verificada.

## Enlaces

- Repositorio del modelo: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-idql
- Proyecto Mulligan: https://mulligan.page
- Evaluaciones en Policy Arena: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Rollouts de política c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
- Rollouts de política c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
- Dataset de evaluación r00-r03: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
