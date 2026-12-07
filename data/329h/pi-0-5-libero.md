# 329H/pi-0.5-libero

## Resumen

π₀.₅-LIBERO es un checkpoint de política vision-language-action (VLA) derivado de π₀.₅, el modelo robótico de Physical Intelligence, ajustado específicamente para el conjunto de tareas LIBERO. Este repositorio de Hugging Face (329H/pi-0.5-libero) es un espejo del baseline publicado en el curso Stanford CS 329H, con pesos convertidos a PyTorch en FP32 a partir del checkpoint original de OpenPI. Su relevancia es doble: por un lado sirve como referencia reproducible para investigación en manipulación robótica; por otro, al ser un VLA de 3.616.757.520 parámetros con licencia Apache 2.0 (sujeta a los términos de Gemma), permite a desarrolladores experimentar con políticas de control de robots sin partir de cero.

El modelo no es un LLM conversacional: es una política que recibe observaciones visuales e instrucciones en lenguaje natural y emite acciones motoras. El repositorio incluye configuración, estadísticas de normalización de LIBERO y un `model.safetensors` verificado por checksum, lo que facilita la reproducibilidad de la evaluación. Con 260 rollouts reportados y una tasa de éxito del 100 % en una misión concreta de pudin de chocolate, el checkpoint está pensado para evaluación controlada, no para despliegue general.

La ficha siguiente se basa exclusivamente en la información disponible en la model card y en los metadatos del repositorio; los campos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) derivada de π₀.₅; detalles internos no disponibles |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (las instrucciones de evaluación se dieron en inglés) |
| Licencia | Apache 2.0, sujeta a los términos de Gemma y a la Gemma Prohibited Use Policy |
| Formato de pesos | safetensors (FP32, conversión PyTorch) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una política vision-language-action basada en π₀.₅, el modelo de Physical Intelligence, y ajustada sobre el benchmark LIBERO. El checkpoint original fue entrenado por Physical Intelligence (`gs://openpi-assets/checkpoints/pi05_libero`); la conversión a PyTorch en FP32, la configuración y las estadísticas de normalización de LIBERO provienen del repositorio Fisher-Wang/pi05-libero-pytorch en la revisión evaluada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

La innovación destacable es de ingeniería y reproducibilidad: los tres ficheros de inferencia son byte-idénticos a las entradas de evaluación del proyecto, y se publican checksums SHA-256 para `model.safetensors`, `config.json` y `norm_stats.json`. La evaluación se realizó en el entorno OpenPI fijado (revisión 215abfb) con el perfil `pi05-libero-english`. No se documentan en la información proporcionada detalles sobre atención, decodificación especulativa u otras técnicas internas.

## Capacidades

- Control robótico guiado por lenguaje: recibe instrucciones en lenguaje natural y observaciones visuales para generar acciones.
- Ejecución de tareas de manipulación del benchmark LIBERO (el autor reporta una misión concreta de pudin de chocolate).
- Integración con el ecosistema OpenPI mediante `create_trained_policy` y `get_config("pi05_libero")`.
- Reproducibilidad verificable: checksums publicados para pesos, configuración y estadísticas de normalización.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, matemáticas, código ni multilingüismo general.

## Casos de uso

- Reproducción de experimentos académicos: cargar el checkpoint con el entorno OpenPI fijado permite replicar la evaluación del curso CS 329H con los mismos ficheros y checksums, garantizando comparabilidad entre estudiantes e investigadores.
- Baseline para comparativas de políticas VLA: al ser un checkpoint LIBERO de referencia, sirve para medir la mejora de nuevos métodos (por ejemplo, los modelos πFPL y πLAD mencionados, que usan una base π₀.₅ separada) sobre el mismo conjunto de tareas.
- Desarrollo de pipelines de evaluación robótica: el `norm_stats.json` incluido permite normalizar observaciones y acciones de forma consistente en simuladores LIBERO.
- Investigación en conversión de checkpoints: el repositorio documenta el paso de JAX/OpenPI a PyTorch FP32, útil para quienes necesitan portar pesos entre frameworks.
- Docencia en robótica e IA: el modelo y su configuración sirven como material práctico para cursos sobre políticas visomotoras y evaluación de agentes.
- Pruebas de integración con OpenPI: validar que un entorno de inferencia propio produce resultados equivalentes al baseline publicado antes de escalar a otros checkpoints.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Tasa de éxito | 100 % | 260 rollouts, perfil `pi05-libero-english`, una misión (pudin de chocolate) |
| Satisfacción de preferencia (discrete success-gated) | 28,73/100 de media | Misma evaluación |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo es una política robótica y no un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.616.757.520 parámetros en FP32, los pesos ocupan aproximadamente 14,5 GB; se necesita margen adicional para activaciones y observaciones, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100, H100 o RTX 4090 para FP32; no se documentan requisitos oficiales en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo, RTX 4090) si se mantiene FP32; no se documentan versiones cuantizadas.
- Opciones de despliegue: entorno OpenPI (repositorio Physical-Intelligence/openpi) con `create_trained_policy`; no se documentan soportes de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO (este) | 3.616.757.520 | no disponible | 100 % éxito en 260 rollouts (una misión) | Apache 2.0 + términos Gemma | Hugging Face (329H) |
| πFPL | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| πLAD | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| π₀.₅ original (OpenPI) | no disponible | no disponible | no disponible | no disponible | OpenPI / Physical Intelligence |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; los modelos πFPL y πLAD se citan solo como inicializados sobre una base π₀.₅ separada.

## Limitaciones y advertencias

- Evaluación limitada: los resultados reportados corresponden a una única misión y al perfil `pi05-libero-english`; no deben generalizarse a otras tareas o entornos.
- Idiomas: las instrucciones de evaluación fueron en inglés; no se documenta soporte multilingüe.
- Licencia: aunque el repositorio declara Apache 2.0, el uso está sujeto a los términos de Gemma y a la Gemma Prohibited Use Policy, lo que puede restringir usos comerciales concretos.
- Sin datos de sesgo ni alucinación: al ser una política robótica, los riesgos relevantes son de seguridad física en el robot, no de generación de texto; no se documentan análisis de sesgo.
- Reproducibilidad dependiente del entorno: requiere la revisión fijada de OpenPI y los ficheros con checksums indicados; cambios de versión pueden alterar resultados.
- Sin cuantizaciones publicadas: el despliegue en hardware limitado exige conversión propia.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes), por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/329H/pi-0.5-libero
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- OpenPI, revisión fijada: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Conversión PyTorch: https://huggingface.co/Fisher-Wang/pi05-libero-pytorch/tree/ab107fbe6661e8abfec0f13dc27bfd3fafe24c69
- Evaluación del proyecto CS 329H: https://github.com/jt701/329H/tree/5cc88b26d75b91753495562f0ae28b4b74d167bf/artifacts/evaluation/pi05-libero-english
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
