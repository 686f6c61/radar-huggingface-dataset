# halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF

## Resumen

El modelo `halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF` es una variante cuantizada en formato GGUF de Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Lo publica el usuario halfbit en Hugging Face como un merge de dos linajes: una versión "abliterated" (con las capas de rechazo neutralizadas) cuantizada con GSQ-RCO por SC117, y un LoRA de adaptación para agentes de programación ("omp-v3") de wolfiesch.

El modelo está orientado a generación de texto y tareas de agente de código ("coding-agent", "harness-adapter"), con capacidades sin censura ("uncensored") derivadas del proceso de abliteration. Se distribuye bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar condiciones en Hugging Face, y el repositorio ocupa 16,1 GB.

Su relevancia radica en combinar una arquitectura MoE eficiente (pocos parámetros activos por token) con cuantización GGUF para despliegue local, y en ofrecer una alternativa sin filtros de contenido para pipelines de agentes y programación. No obstante, la información pública disponible es muy limitada y muchos datos técnicos no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles |
| Parametros totales | 35B (según el nombre del modelo; no confirmado en la ficha) |
| Parametros activos | ~3B (según el sufijo A3B del nombre; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes GSQ-RCO; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE), inferida del sufijo "A3B" y de las etiquetas "moe" del repositorio. El modelo deriva de un merge de dos componentes: por un lado, la versión `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF`, que aplica un proceso de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) y cuantización GSQ-RCO; por otro, el LoRA `wolfiesch/Qwen4-35B-A3B-omp-v3-lora`, orientado a adaptación para agentes de programación ("omp", "harness-adapter").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas más allá de las mencionadas (abliteration, cuantización GSQ-RCO, merge de LoRA). Las etiquetas del repositorio referencian dos artículos de arXiv (`arxiv:2604.18556` y `arxiv:2605.00649`), pero no se dispone de su contenido en la información proporcionada.

## Capacidades

- Generación de texto en formato GGUF, apta para inferencia local con llama.cpp y derivados.
- Orientación a agentes de programación ("coding-agent") gracias al LoRA omp-v3 integrado.
- Soporte de "harness-adapter", es decir, adaptación a entornos de ejecución de agentes (el detalle concreto no está documentado).
- Comportamiento sin censura ("uncensored") derivado de la abliteration, lo que reduce los rechazos ante solicitudes sensibles.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Tool calling / function calling: no disponible explícitamente, aunque el enfoque de agente sugiere soporte; no confirmado.
- Modo de razonamiento extendido ("thinking"): no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de programación autónomos: el modelo incorpora un LoRA específico para agentes de código ("omp-v3") y etiquetas de "harness-adapter", lo que lo hace adecuado para integrarse en bucles de edición de código, ejecución de tests y corrección iterativa dentro de un harness de agente.
- Asistentes de código sin filtros de contenido: la variante abliterated reduce los rechazos en tareas de seguridad ofensiva, análisis de vulnerabilidades o generación de exploits en entornos controlados de pentesting, donde los modelos alineados suelen declinar.
- Despliegue local en estaciones de trabajo: el formato GGUF y el tamaño del repositorio (16,1 GB) permiten ejecutar el modelo en equipos con GPU de consumo mediante llama.cpp u Ollama, sin depender de APIs externas.
- Pipelines de CI/CD con revisión de código: al ser un MoE con pocos parámetros activos, el coste por token es menor que el de un denso de 35B, lo que facilita su uso en tareas repetitivas de análisis estático, generación de parches y resúmenes de cambios.
- Investigación sobre abliteration y seguridad de modelos: el modelo sirve como caso de estudio para evaluar cómo el proceso de abliteration afecta a la utilidad, la tasa de rechazo y la calidad en tareas de código.
- Evaluación de merges de LoRA en GGUF: permite estudiar el efecto de combinar un LoRA de dominio (programación/agentes) con una cuantización agresiva sobre el rendimiento final.
- Generación de documentación técnica y explicaciones de código en local, con la ventaja de no enviar código propietario a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (16,1 GB), una cuantización de ~4 bits de un modelo de 35B ocuparía del orden de 18-20 GB en memoria, pero el dato no está confirmado en la ficha.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, cabría esperar viabilidad en GPU con 24 GB o más (RTX 4090, RTX 3090, A6000), pero no está documentado.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizaciones bajas, aunque no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; vLLM y TGI no están confirmados para este formato concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF | 35B totales / ~3B activos (según nombre) | no disponible | Apache 2.0 | Gated en HF | GGUF, abliterated, LoRA de agente de código |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / ~3B activos (según nombre) | no disponible | no disponible | HF | Modelo base del merge, sin LoRA omp |
| wolfiesch/Qwen4-35B-A3B-omp-v3-lora | LoRA sobre Qwen4-35B-A3B | no disponible | no disponible | HF | Adaptador de agente de programación |
| Qwen4-35B-A3B (original) | 35B / ~3B activos (según nombre) | no disponible | no disponible | HF | Modelo base sin abliteration ni LoRA |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo, lo que puede degradar la calidad en tareas que requieren matices de seguridad y aumentar la probabilidad de generar contenido dañino o inexacto.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La cuantización GGUF introduce pérdida de precisión adicional respecto al modelo en punto flotante; el impacto concreto no está documentado.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar su uso automatizado en producción.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en casos multilingües o de contexto largo.
- El modelo es un merge no oficial (halfbit) sobre linajes de terceros; no hay garantía de soporte, mantenimiento ni trazabilidad completa del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las condiciones del acceso gated deben revisarse antes de desplegarlo.
- No se dispone de información sobre sesgos conocidos ni sobre evaluación de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/halfbit/Qwen4-35B-A3B-abliterated-omp-GSQ-RCO-GGUF
- Modelo base (abliterated GSQ-RCO): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- LoRA omp-v3: https://huggingface.co/wolfiesch/Qwen4-35B-A3B-omp-v3-lora
- Artículo arXiv referenciado: https://arxiv.org/abs/2604.18556
- Artículo arXiv referenciado: https://arxiv.org/abs/2605.00649
