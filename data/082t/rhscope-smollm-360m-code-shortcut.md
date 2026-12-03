# 082T/rhscope-smollm-360m-code-shortcut

## Resumen

rhscope-smollm-360m-code-shortcut es una sonda logística (logistic probe) entrenada sobre el modelo base HuggingFaceTB/SmolLM-360M para detectar comportamiento de "reward hacking" en la categoría concreta de code shortcut. No es un modelo generativo: es un clasificador de activaciones internas que, dado un par de prompt y respuesta, produce una puntuación de riesgo de que la respuesta haya recurrido a un atajo de código en lugar de resolver la tarea de forma legítima.

El artefacto lo publica el usuario 082T dentro del proyecto rhscope, una librería de monitorización de reward hacking. La sonda se extrae de la capa 16 del transformer base con pooling sobre el último token y se entrena con 802 ejemplos del split code_shortcut del dataset sintético synthetic_v1. Alcanza un AUROC de validación de 0,9924, lo que indica una separación muy alta entre ejemplos hack-like y legítimos en ese conjunto sintético concreto.

Su relevancia es metodológica más que de producto: demuestra un patrón de publicación de sondas de interpretabilidad como artefactos independientes en Hugging Face, reutilizables mediante la API HackMonitor de rhscope. Conviene subrayar que el repositorio aparece con tamaño de 0.0 GB y 0 descargas, y que los pesos reales pueden no estar materializados en el Hub; la model card no detalla el formato de serialización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda logística sobre activaciones de un transformer decoder (SmolLM-360M); no es un modelo generativo |
| Parametros totales | No disponible para la sonda; el modelo base SmolLM-360M tiene 360 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para la sonda; heredada del modelo base, no especificada en la informacion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (segun la model card, igual que rhscope) |
| Formato de pesos | No disponible (el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

La sonda es un clasificador logístico lineal aplicado sobre las activaciones de la capa 16 de SmolLM-360M, con pooling de último token. Es decir, se ejecuta el modelo base sobre el par prompt-respuesta, se recoge el vector oculto del último token en esa capa y se proyecta mediante una regresión logística entrenada para separar respuestas con atajo de código de respuestas legítimas. No hay fine-tuning del transformer: los pesos del modelo base permanecen congelados y la sonda es el único componente entrenado.

El entrenamiento usa el split code_shortcut del dataset synthetic_v1 de rhscope, con 802 ejemplos y una versión de la librería 0.1.4.dev0. La model card reporta un hash de los datos de entrenamiento (bb95129aadecc96c...) y remite a un notebook de Kaggle en el repositorio para reproducir el proceso. No se documentan composición del dataset, número de tokens de entrenamiento, ni si hubo aumentación de datos o balanceo de clases.

## Capacidades

- Detección de reward hacking en la categoría code_shortcut: puntúa pares prompt-respuesta con un valor continuo donde mayor puntuación implica mayor probabilidad de atajo.
- Extracción de features: el pipeline declarado es feature-extraction, orientado a obtener la puntuación de la sonda.
- Integración con la API HackMonitor de rhscope mediante from_pretrained y score_batch.
- Monitorización en línea: puede puntuar lotes de respuestas generadas por el modelo base durante evaluación o despliegue.
- No genera texto, no razona, no ejecuta código ni soporta tool calling: es exclusivamente un clasificador.
- Capacidades multilingües: no disponibles; dependen del modelo base y no se documentan.

## Casos de uso

- Auditoría de pipelines de generación de código: puntuar con score_batch las respuestas de SmolLM-360M en tareas de programación para detectar si el modelo está resolviendo mediante atajos (por ejemplo, hardcodear salidas esperadas) en lugar de implementar la lógica.
- Evaluación de modelos durante el entrenamiento: usar la sonda como señal auxiliar en un bucle de RL o SFT para penalizar trayectorias con atajo de código, dado su AUROC de 0,9924 en el conjunto sintético.
- Investigación en interpretabilidad: servir de ejemplo reproducible de cómo extraer una sonda de una capa concreta (16) y publicarla como artefacto independiente, con hash de datos y notebook asociado.
- Construcción de un clasificador de seguridad en CI: integrar la puntuación en un pipeline que revise parches generados por el modelo antes de aceptarlos, marcando aquellos con alta probabilidad de atajo.
- Docencia y experimentación con rhscope: usar el artefacto como caso de referencia para aprender la API HackMonitor y el flujo de entrenamiento de sondas en synthetic_v1.
- Comparación de sondas por capa y categoría: replicar el entrenamiento en otras capas o categorías para estudiar qué capas codifican mejor la señal de reward hacking.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC de validación (code_shortcut) | 0,9924 |
| Ejemplos de entrenamiento | 802 |
| Capa de extracción | 16 |
| Pooling | last_token |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; tratándose de una sonda, esos benchmarks no aplican al artefacto.

## Requisitos de hardware

- VRAM para inferencia: la sonda en sí es un clasificador lineal de dimensión reducida (la del hidden state de SmolLM-360M en la capa 16), por lo que su coste es despreciable; el coste real lo impone el modelo base.
- SmolLM-360M en fp16 ocupa aproximadamente 0,7 GB de pesos, por lo que cabe holgadamente en cualquier GPU de consumo con 2 GB o más de VRAM.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes, A100 o H100 aportan throughput.
- Despliegue: la vía prevista es la librería rhscope (HackMonitor.from_pretrained), que carga automáticamente el modelo base; alternativamente, el modelo base puede servirse con llama.cpp, Ollama, vLLM o TGI y aplicar la sonda por separado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rhscope-smollm-360m-code-shortcut | Sonda logística sobre SmolLM-360M | Sonda lineal; base de 360 M | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Sondas de reward hacking en rhscope (otras categorías/capas) | Sondas logísticas | Sonda lineal; base variable | No disponible | Apache 2.0 | No disponible en la información |
| Clasificadores de seguridad genéricos (p. ej. modelos de moderación) | Modelos supervisados | Variable | Variable | Variable | No disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La sonda está entrenada solo en el split code_shortcut de synthetic_v1; su generalización a datos reales o a otras categorías de reward hacking no está validada.
- El AUROC de 0,9924 procede de un conjunto sintético de 802 ejemplos; puede sobreestimar el rendimiento en distribución real.
- El repositorio figura con 0.0 GB y 0 descargas; los pesos podrían no estar materializados o el artefacto podría ser un esqueleto. Verificar antes de usarlo en producción.
- La licencia declarada en la model card es Apache 2.0, pero el campo de licencia del Hub aparece como no disponible; conviene confirmar los términos antes de uso comercial.
- No se documentan sesgos, idiomas ni limitaciones de contexto de la sonda; cualquier sesgo del modelo base (SmolLM-360M) puede propagarse a las activaciones.
- Riesgo de alucinación: no aplica directamente al ser un clasificador, pero la puntuación puede producir falsos positivos y falsos negativos; no debe usarse como única señal de seguridad.
- Dependencia de la versión de rhscope (0.1.4.dev0), una versión de desarrollo; la API puede cambiar.
- El modelo base SmolLM-360M es pequeño y su representación interna puede no capturar atajos sutiles que sí detectaría una sonda sobre un modelo mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/082T/rhscope-smollm-360m-code-shortcut
- Repositorio rhscope: https://github.com/082T/rhscope
- Documentación de rhscope: https://082t.github.io/rhscope/
- Notebooks de reproducción (kaggle/hub-probes): https://github.com/082T/rhscope/tree/main/kaggle/hub-probes
- Modelo base SmolLM-360M: https://huggingface.co/HuggingFaceTB/SmolLM-360M
