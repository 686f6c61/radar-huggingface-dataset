# lj24/a2-jepa

## Resumen

A²-JEPA es un conjunto de pesos de modelos del mundo (world models) basados en la arquitectura JEPA (Joint Embedding Predictive Architecture), publicados como material suplementario del artículo *A²-JEPA: From Continuation to Consequences, Learning Action Dynamics in JEPA World Models* (arXiv 2612.28528). El repositorio contiene 140 modelos LeWM (LeWorldModel) entrenados para planificación en robótica sobre el benchmark Meta-World: 7 tareas de manipulación, 4 configuraciones de entrenamiento y 5 semillas.

El modelo aprende la dinámica de acciones en el espacio latente de un world model JEPA, de modo que un planificador puede evaluar consecuencias de acciones candidatas sin necesidad de un simulador explícito. La contribución principal del trabajo es mostrar que combinar datos de excitación de acciones con una pérdida de dinámica inversa (inverse dynamics) mejora sustancialmente las tasas de éxito en objetivos desplazados (shifted goals), pasando de un 23,9 % a un 71,9 % en la media de las siete tareas.

Es relevante ahora porque representa una línea de investigación activa en world models para control y planificación (JEPA, LeWorldModel), con pesos abiertos bajo licencia MIT y código reproducible, aunque restringido a simulación y a tareas cortas de manipulación. Cada modelo pesa aproximadamente 72 MB en estado PyTorch, y el repositorio completo ocupa 10,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA / LeWorldModel (world model en espacio latente, segun LeWorldModel de Lucas Maes) |
| Parametros totales | no disponible (peso por modelo: aproximadamente 72 MB en PyTorch state dict) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`weights.pt`) acompanado de `config.json` |

## Arquitectura y entrenamiento

La arquitectura sigue LeWorldModel (repositorio `lucas-maes/le-wm`, licencia MIT): un world model JEPA que codifica observaciones y acciones en un espacio latente y predice la evolución del estado latente bajo acciones candidatas. Sobre esa base, A²-JEPA introduce una pérdida de dinámica inversa (inverse dynamics) que se usa únicamente durante el entrenamiento; la cabeza correspondiente no se incluye en los pesos publicados. El planificador utiliza los pesos para evaluar propuestas de acción y seleccionar la que maximiza la consecución del objetivo.

El repositorio contiene 140 modelos: 7 tareas de Meta-World (`push`, `drawer`, `pick-place`, `plate-slide`, `bin-pick`, `window`, `door-lock`), 4 configuraciones de entrenamiento (`expert`, `expert-idm`, `excitation`, `excitation-idm`) y 5 semillas (3072 a 3076). Cada modelo se entrena durante 20 épocas. Las configuraciones `expert` usan demostraciones expertas y las `excitation` usan datos de excitación de acciones; el sufijo `-idm` indica que se empleó la pérdida de dinámica inversa. Se incluyen además ficheros de escaladores (`scalers/TASK/expert.json`, `scalers/TASK/excitation.json`) con estadísticas de acciones de los dos conjuntos de datos, un `results.csv` con éxitos sobre 300 pares de evaluación por modelo y split de objetivo, y un `SHA256SUMS` con checksums.

## Capacidades

- Planificación en espacio latente para tareas de manipulación robótica en Meta-World (7 tareas: `push`, `drawer`, `pick-place`, `plate-slide`, `bin-pick`, `window`, `door-lock`).
- Evaluación de consecuencias de acciones candidatas mediante el world model JEPA.
- Generalización a objetivos desplazados (splits `effector-only` y `object-reverse`), con tasas de éxito notoriamente superiores en la configuración `excitation-idm`.
- Aprendizaje de dinámica de acciones mediante pérdida de dinámica inversa durante el entrenamiento (cabeza no incluida en los pesos).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión general, tool calling ni agentes multi-paso.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Planificación de manipulación en simulación Meta-World: usar los pesos de una tarea concreta (por ejemplo `drawer/excitation-idm/seed_3072`) junto con el escalador correspondiente para que el planificador proponga y evalúe acciones hasta alcanzar el objetivo.
- Investigación en world models JEPA: reproducir la tabla principal del artículo comparando las cuatro configuraciones de entrenamiento (`expert`, `expert-idm`, `excitation`, `excitation-idm`) sobre las siete tareas y cinco semillas.
- Estudio de generalización a objetivos desplazados: evaluar los splits `effector-only` y `object-reverse` con los ficheros `panels/TASK/*.npz` del repositorio de código para medir la robustez del planificador.
- Ablación de la pérdida de dinámica inversa: comparar pares `expert` frente a `expert-idm` y `excitation` frente a `excitation-idm` manteniendo tarea y semilla, para aislar el efecto de la cabeza IDM.
- Análisis de sensibilidad a semillas: los cinco seeds (3072 a 3076) permiten estimar la varianza de las tasas de éxito por tarea y configuración.
- Integración en pipelines de evaluación reproducibles: el repositorio incluye `results.csv` y `SHA256SUMS`, de modo que un equipo puede verificar la integridad de los pesos y contrastar sus resultados con los publicados.
- Base para experimentos de transferencia o adaptación: al estar los pesos en PyTorch con `config.json` adjunto, se pueden cargar en código propio para probar variantes de planificador o de representación latente en las mismas tareas.

## Benchmarks y rendimiento

Tasas de éxito (porcentaje de éxitos sobre 300 pares de evaluación), medias sobre las siete tareas y cinco semillas. Los objetivos desplazados promedian los splits `effector-only` y `object-reverse`.

| Arm | Datos de entrenamiento | Pérdida IDM | Objetivos desplazados (%) | Objetivos base (%) |
|---|---|---:|---:|---:|
| `expert` | Demostraciones expertas | No | 23,9 | 42,4 |
| `expert-idm` | Demostraciones expertas | Sí | 23,6 | 43,5 |
| `excitation` | Excitación de acciones | No | 45,4 | 60,6 |
| `excitation-idm` | Excitación de acciones | Sí | **71,9** | **84,2** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada modelo pesa aproximadamente 72 MB en `weights.pt`, por lo que la huella en memoria es pequeña comparada con modelos de lenguaje, pero depende del simulador y del planificador.
- GPU recomendadas: no disponible. El autor indica ejecutar con `CUDA_VISIBLE_DEVICES=0` y `MUJOCO_GL=egl`, lo que sugiere una GPU CUDA única; no se especifica modelo concreto (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: previsiblemente sí por el tamaño de los pesos (72 MB), aunque no se confirma en la información disponible.
- Opciones de despliegue: código propio del repositorio `lijin686686/a2-jepa` con el comando `action-dynamics evaluate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El autor advierte que el renderizado y la aritmética en GPU varían entre máquinas, por lo que los rollouts individuales y los recuentos de éxito pueden cambiar ligeramente.
- Descarga selectiva: el repositorio completo ocupa 10,1 GB, pero se puede descargar solo una tarea con `hf download` usando `--include`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| A²-JEPA (lj24/a2-jepa) | World model JEPA para planificación robótica | no disponible (72 MB por checkpoint) | no disponible | 71,9 % en objetivos desplazados (media 7 tareas, 5 seeds) | MIT | Hugging Face, pesos abiertos |
| LeWorldModel (lucas-maes/le-wm) | World model JEPA base | no disponible | no disponible | no disponible | MIT | GitHub |
| Otros world models para Meta-World | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La arquitectura de A²-JEPA sigue LeWorldModel (MIT), por lo que este es el comparable más directo; no se dispone de cifras de rendimiento de LeWorldModel en la información proporcionada. No se han identificado otros modelos comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- Entrenados y evaluados únicamente en simulación sobre tareas cortas de manipulación, con un modelo por tarea; no están pensados para controlar robots reales, según el propio autor.
- Son artefactos de investigación; su uso en producción no está respaldado por el autor.
- La cabeza de dinámica inversa se usa solo en entrenamiento y no se incluye en los pesos publicados.
- El renderizado y la aritmética en GPU varían entre máquinas, por lo que los rollouts individuales y los recuentos de éxito pueden diferir ligeramente de los publicados.
- No es un modelo de lenguaje: no tiene capacidades multilingües, de generación de texto, código ni tool calling; los campos de idiomas y contexto no aplican o no están disponibles.
- Licencia MIT: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- No se han documentado sesgos específicos ni tasas de alucinación en la información disponible; al tratarse de un world model en espacio latente, los errores se manifiestan como predicciones de dinámica inexactas que degradan la planificación.

## Enlaces

- Hugging Face: https://huggingface.co/lj24/a2-jepa
- Artículo (arXiv): https://arxiv.org/abs/2612.28528
- Código: https://github.com/lijin686686/a2-jepa
- Página del proyecto: https://jinnnn.dev/a2-jepa/
- LeWorldModel (arquitectura base): https://github.com/lucas-maes/le-wm
