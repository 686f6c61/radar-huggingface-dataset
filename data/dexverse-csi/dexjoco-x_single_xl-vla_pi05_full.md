# Dexverse-CSI/DexJoCo-X_single_XL-VLA_pi05_full

## Resumen

DexJoCo-X_single_XL-VLA_pi05_full es una política de visión-lenguaje-acción (VLA) para manipulación robótica diestra, publicada por Dexverse-CSI el 18 de diciembre de 2026. El modelo resuelve el problema de generalizar una única política de control a 21 configuraciones distintas de brazo y mano (7 manos x 3 tareas) dentro del benchmark DexJoCo-X, un escenario de manipulación "cross-embodiment" donde la morfología de la mano cambia entre celdas de evaluación.

La política se construye sobre el backbone pi05 con una cabeza de acción estándar y un latente de mano específico (MLP VAE por mano, latente de dimensión 32, reentrenado sobre las 21 celdas). Los pesos suman aproximadamente 3.620 millones de parámetros y el repositorio ocupa 14,5 GB en formato safetensors, pensado para cargarse como `pretrained_model` de LeRobot. El resultado publicado por el autor es una tasa de éxito del 51,5 % (541/1050 episodios, 50 episodios por celda) sobre el conjunto completo de 21 celdas.

Su relevancia actual reside en que es un ejemplo de política VLA entrenada de forma unificada para múltiples manos, lo que reduce la necesidad de reentrenar un controlador por cada morfología y facilita transferir un mismo checkpoint a plataformas con distinta dextreza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) sobre backbone pi05 con cabeza de acción; latente de mano mediante MLP VAE (dimensión 32) |
| Parámetros totales | 3.616.769.814 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo safetensors de precisión original) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema pi05: un backbone de visión-lenguaje que condiciona una cabeza de predicción de acciones. Sobre esa base, el autor añade un codificador de mano consistente en un MLP VAE por mano con latente de 32 dimensiones, reentrenado sobre la totalidad de las 21 celdas del conjunto ("xc21"). Esta representación latente permite que la política opere en un espacio de acción compatible con varias morfologías de mano en lugar de especializarse en una sola. El repositorio incluye un `CONVENTION.md` que documenta el espacio de actuación y la configuración de dos cámaras de muñeca ("simulator wrist x2").

El entrenamiento cubre las 21 celdas de DexJoCo-X de un solo brazo: 7 manos distintas combinadas con 3 tareas. La política actúa en el espacio definido por el repositorio complementario `DexJoCo-X_XL-VLA_space_single_right_full`. El repositorio incluye además `normalization/` (normalización de tareas, escala de muñeca y estadísticas del latente del conjunto de entrenamiento) y `eval/metrics.json` con los resultados por celda. No se detallan en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación diestra: predice acciones de mano y brazo a partir de observaciones visuales (dos cámaras de muñeca).
- Generalización entre morfologías ("cross-embodiment"): una sola política entrenada sobre 7 manos distintas.
- Condicionamiento por lenguaje y visión propio del backbone pi05 (VLA).
- Ejecución de tres tareas de manipulación distintas definidas en DexJoCo-X.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: latente de mano (VAE) compartido entre configuraciones; razonamiento explícito ("thinking mode") no disponible.

## Casos de uso

- Investigación en manipulación cross-embodiment: servir como línea base reproducida en DexJoCo-X para comparar políticas unificadas frente a controladores especializados por mano, gracias a las métricas por celda incluidas en `eval/metrics.json`.
- Benchmarking de políticas VLA en simulación: cargar el checkpoint con LeRobot y ejecutar las 21 celdas con el protocolo de 50 episodios por celda para medir tasas de éxito comparables.
- Transferencia rápida a una nueva mano dentro del mismo espacio de acción: emplear el latente de mano reentrenado como codificador y ajustar solo el decoder si la nueva morfología es similar a las 7 entrenadas.
- Evaluación de estrategias de normalización de acciones: el repositorio expone las estadísticas de normalización, útiles para estudiar el efecto de la normalización en políticas multi-mano.
- Desarrollo de pipelines de dextreza asistida por visión: integrar la política en entornos de simulación con dos cámaras de muñeca para tareas de agarre y manipulación.
- Docencia y prototipado de robótica dexterous: el checkpoint LeRobot y el `CONVENTION.md` facilitan reproducir el setup completo sin partir de cero.
- Análisis de fallos por configuración de mano: los resultados por celda permiten identificar qué morfologías degradan la tasa de éxito y por qué.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| DexJoCo-X single, 21 celdas | 541/1050 exitos (51,5 %), 50 episodios por celda, una ronda |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros); el único dato reportado es la tasa de éxito del benchmark de manipulación.

## Requisitos de hardware

- VRAM para inferencia: no disponible. Con 3.620 millones de parámetros, la estimación conservadora en FP16/BF16 es de ~7,3 GB solo de pesos, más memoria para el backbone visual, las dos cámaras de muñeca y buffers de activación.
- GPU recomendadas: no disponibles. Por tamaño de modelo, GPUs de 16 GB o más (RTX 4090, A10, L4, A100) resultan razonables para inferencia en precisión completa; no hay datos publicados de rendimiento por GPU.
- ¿Cabe en GPU de consumo?: probablemente sí en tarjetas de 16-24 GB en precisión FP16; no confirmado por el autor.
- Opciones de despliegue: checkpoint LeRobot (`pretrained_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_XL-VLA_pi05_full | 3.620 M | no disponible | 51,5 % SR en 21 celdas DexJoCo-X | no disponible | Hugging Face, 11 descargas |
| DexJoCo-X_XL-VLA_space_single_right_full | no disponible | no disponible | no disponible | no disponible | Hugging Face (espacio de acción del autor) |
| Otras políticas pi05 | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada; la única referencia directa es el repositorio hermano de espacio de acción, del mismo autor.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución; hay que contactar con el autor antes de cualquier despliegue productivo.
- Tasa de éxito del 51,5 %: aproximadamente la mitad de los episodios fallan; no es un modelo listo para producción sin verificación adicional y estrategias de recuperación.
- Cobertura restringida: entrenado sobre un solo brazo y las 21 celdas de DexJoCo-X; la generalización fuera de esas 7 manos y 3 tareas no está validada.
- Requiere simulación con dos cámaras de muñeca: la configuración de observación está fijada en `CONVENTION.md`; desviaciones en la disposición de cámaras o en la escala pueden degradar el rendimiento.
- Riesgo de alucinación en el condicionamiento de lenguaje no evaluado; el autor no publica métricas de seguridad ni sesgos.
- Sin información de idioma ni de capacidades textuales generales; debe tratarse como política de control y no como modelo conversacional.
- Un único resultado en una sola ronda (50 episodios por celda): sin intervalos de confianza ni múltiples semillas, la variabilidad no está caracterizada.
- Repositorio de 14,5 GB: requiere espacio en disco y tiempo de carga considerables para experimentación.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_XL-VLA_pi05_full
- Espacio de acción asociado: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_single_right_full
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
