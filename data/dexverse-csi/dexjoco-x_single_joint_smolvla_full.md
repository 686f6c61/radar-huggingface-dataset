# Dexverse-CSI/DexJoCo-X_single_Joint_smolvla_full

## Resumen

DexJoCo-X_single_Joint_smolvla_full es una política robótica de manipulación diestra entrenada por Dexverse-CSI sobre la arquitectura SmolVLA. El modelo resuelve el problema de control de manipuladores de un solo brazo con distintas manos articuladas (cross-embodiment) actuando directamente en espacio de articulaciones (joint space), sin necesidad de definir un espacio de acciones compartido entre morfologías. Se entrenó sobre las 21 celdas del benchmark DexJoCo-X single (7 manos x 3 tareas) y alcanza una tasa de éxito agregada del 47,2% (496/1050 episodios), lo que lo convierte en una referencia útil para investigar generalización entre morfologías de mano.

El checkpoint tiene 450.046.176 parámetros en formato safetensors y un tamaño de repositorio de 0,9 GB. Es relevante ahora porque los modelos de visión-lenguaje-acción (VLA) pequeños como SmolVLA están desplazando a políticas específicas por tarea en robótica de investigación, y este modelo demuestra un enfoque "joint" nativo para el problema de transferencia entre manos, un cuello de botella habitual en manipulación diestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política VLA basada en transformer, con action head básico de SmolVLA) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje conversacional) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, una política de visión-lenguaje-acción que combina un backbone de visión-lenguaje con un head de acción que predice comandos motores. En esta variante "Joint", la política actúa directamente en espacio de articulaciones (joint angles) sin proyectar las acciones a un espacio compartido entre morfologías, y utiliza el action head básico de SmolVLA. Las observaciones incluyen dos cámaras de muñeca ("simulator wrist x2"), y el repositorio incluye estadísticas de normalización por tarea, escala de muñeca y estadísticas latentes del conjunto de entrenamiento.

El entrenamiento cubre las 21 celdas del benchmark DexJoCo-X single, que combinan 7 manos articuladas con 3 tareas de manipulación en simulación. No se dispone de información sobre el número de tokens o pasos de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO (poco habituales en políticas robóticas). El resultado reportado es una tasa de éxito agregada del 47,2% sobre 50 episodios por celda, en una única ronda de evaluación.

## Capacidades

- Control de manipulación diestra de un solo brazo en simulación, actuando directamente en espacio de articulaciones.
- Generalización cross-embodiment sobre 7 morfologías de mano distintas dentro del benchmark DexJoCo-X.
- Ejecución de 3 tareas de manipulación del benchmark DexJoCo-X single.
- Política de visión-lenguaje-acción: procesa observaciones visuales (dos cámaras de muñeca) y genera acciones motoras.
- Compatible con el ecosistema LeRobot (`pretrained_model`), lo que facilita su carga e integración en pipelines de evaluación estándar.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento explícito ni procesamiento de audio.

## Casos de uso

- Evaluación de generalización cross-embodiment: usar el checkpoint como línea base "joint" para comparar con enfoques de espacio de acciones compartido en las 21 celdas de DexJoCo-X, midiendo la tasa de éxito por mano y tarea.
- Investigación en manipulación diestra en simulación: integrar la política en entornos de simulación con manos articuladas para estudiar el rendimiento en espacio de articulaciones nativo frente a representaciones retargeteadas.
- Desarrollo de políticas VLA pequeñas: servir como referencia reproducible (450M parámetros) para experimentos de destilación o ajuste fino con SmolVLA sobre nuevos conjuntos de tareas.
- Benchmarking de pipelines LeRobot: el repositorio incluye `settings.json`, `CONVENTION.md`, estadísticas de normalización y `eval/metrics.json` por celda, lo que permite reproducir la evaluación y auditar resultados por celda.
- Estudio de escalado de acción: analizar cómo el action head básico de SmolVLA se comporta con acciones en espacio de articulaciones de alta dimensión (manos con múltiples grados de libertad).
- Prototipado de control robótico en investigación académica: punto de partida para transferir políticas simuladas a configuraciones reales mediante ajuste fino con datos propios.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| DexJoCo-X single, 21 celdas (7 manos x 3 tareas) | Tasa de éxito (50 episodios por celda, una ronda) | 496/1050 (47,2%) |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo es una política robótica y no un modelo de lenguaje generalista. El repositorio incluye `eval/metrics.json` con resultados por celda, pero no se han detallado en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en safetensors (0,9 GB de repo), la inferencia en fp32 requiere aproximadamente 1,8 GB de pesos, y en fp16/bf16 alrededor de 0,9 GB, más el overhead de las dos cámaras de muñeca y el entorno de simulación.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060/4060/4090, si bien el cuello de botella real suele ser el simulador, no la política.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con >= 4 GB de VRAM para la política aislada.
- Opciones de despliegue: ecosistema LeRobot (`pretrained_model`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_Joint_smolvla_full | 450M | no disponible | 47,2% SR en DexJoCo-X single (21 celdas) | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Otras variantes DexJoCo-X (p. ej. espacio compartido) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas; la comparación más directa sería con otras variantes del propio benchmark DexJoCo-X y con el SmolVLA base, pero sus cifras no están disponibles aquí.

## Limitaciones y advertencias

- Tasa de éxito moderada: 47,2% agregado sobre 21 celdas implica que más de la mitad de los episodios fallan; no es apto para despliegue en producción sin ajuste fino o mejora.
- Evaluación limitada: una sola ronda de 50 episodios por celda; no se reportan intervalos de confianza ni varianza entre semillas.
- Entrenado y evaluado en simulación (DexJoCo-X); la transferencia a robots reales no está demostrada.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse con el autor antes de cualquier uso productivo.
- Idiomas no disponibles: al ser una política robótica, no aplica soporte multilingüe; las instrucciones de tarea dependen del formato del benchmark.
- Sin información sobre sesgos, alucinación o robustez ante distribuciones fuera del conjunto de entrenamiento.
- Dependencia del ecosistema LeRobot y de las convenciones del repositorio (`CONVENTION.md`, normalización) para una carga correcta.
- Repositorio con pocas descargas (26) y 0 likes: modelo de investigación reciente, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_Joint_smolvla_full
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
