# cyankiwi/Nemotron-Labs-Cascade-3-30B-A3B-QAT

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-QAT es una versión cuantizada con entrenamiento consciente de cuantización (QAT) del modelo Nemotron-Labs-Cascade-3-30B-A3B, un Mixture-of-Experts (MoE) de 30.000 millones de parámetros totales con 3.000 millones activos por token, desarrollado por NVIDIA Labs. El modelo está orientado a razonamiento, programación agéntica y uso de herramientas, y se post-entrena a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilación on-policy multidominio (MOPD).

La versión publicada por cyankiwi aplica QAT sobre el modelo base de NVIDIA, calibrado con el dataset cyankiwi/calibration-medium, y se distribuye en formato safetensors con compressed-tensors, lo que facilita su despliegue en entornos de inferencia compatibles con transformers y endpoints. El repositorio ocupa 21,7 GB, un tamaño coherente con pesos cuantizados de un MoE de 30B.

Su relevancia actual radica en que combina un coste de inferencia reducido (solo 3B parámetros activos) con un rendimiento competitivo en benchmarks de programación agéntica, situándose cerca de modelos como Qwen3.6 35B-A3B o Muse Glimmer-30B en tareas como SWE Verified y SWE Multilingual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo `nemotron_h` |
| Parametros totales | 30B (según nombre del modelo; no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT (quantization-aware training), formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | cyankiwi-community-model-license-1.0 (modelo base bajo OpenMDW 1.1) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de tipo `nemotron_h`, con 30B parámetros totales y 3B activos. El modelo base de NVIDIA se post-entrena desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (el mismo base que Nemotron-Cascade 2) mediante Cascade RL y destilación on-policy multidominio (MOPD). Para el entrenamiento agéntico se escalaron entornos y datos hasta cerca de 1 millón de entornos y tareas repartidos entre ingeniería de software (SWE), uso de terminal, programación front-end, ciberseguridad y creación 3D.

La variante QAT de cyankiwi aplica entrenamiento consciente de cuantización sobre el modelo base, usando el dataset cyankiwi/calibration-medium para la calibración, y se empaqueta en formato compressed-tensors con safetensors. La versión declarada es cyankiwi 26.12.15. No se detallan en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO específicas.

## Capacidades

- Generación de texto y razonamiento, con soporte de etiquetas think (modo de razonamiento).
- Programación agéntica: resolución de tareas de ingeniería de software, uso de terminal y programación front-end.
- Uso de herramientas (tool calling / function calling).
- Razonamiento multi-paso y flujos agénticos.
- Capacidades multilingües en programación (benchmark SWE Multilingual reportado).
- Aplicaciones de ciberseguridad y creación 3D mencionadas en el entrenamiento.
- Conversación multi-turno (tag `conversational`).

## Casos de uso

- Resolución automática de incidencias de software: el modelo puede recibir un repositorio y una descripción de bug y ejecutar ediciones de código mediante tool calling, con un rendimiento de 75,7 en SWE Verified, adecuado para pipelines de triaje y parcheo asistido.
- Agentes de terminal: integrado en un bucle agéntico con acceso a shell, puede ejecutar comandos, interpretar salidas y corregir errores en tareas de administración y despliegue.
- Generación de código front-end: con entrenamiento específico en programación front-end, puede producir componentes y maquetación a partir de especificaciones, útil en asistentes de IDE.
- Asistente de programación multilingüe: su puntuación de 73,1 en SWE Multilingual lo hace apto para equipos con repositorios en varios lenguajes.
- Automatización de tareas de ciberseguridad: dado su entrenamiento en dominios de ciberseguridad, puede apoyar análisis de vulnerabilidades y generación de scripts de auditoría.
- Creación 3D asistida: el entrenamiento incluye tareas de creación 3D, por lo que puede emplearse en generación de scripts y escenas en pipelines de contenido.
- Despliegue en producción con coste reducido: al activar solo 3B parámetros por token, es viable en GPUs de gama media para servicios de generación de texto y agentes con latencia controlada.

## Benchmarks y rendimiento

Datos extraídos de la model card (guion indica puntuación no disponible):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73.4 | — | 76.0 | 79.2 | — | 75.7 |
| SWE Multilingual | 67.2 | — | 66.9 | 73.7 | — | 73.1 |

El resto de benchmarks mencionados en la model card (ocho benchmarks de programación agéntica y GPQA-Diamond) no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,7 GB en pesos cuantizados; se requiere al menos esa cantidad más overhead de contexto y KV cache (cifra exacta no disponible).
- GPU recomendadas: no disponible en la información; por tamaño, cabría en GPUs con 24 GB o más, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos (21,7 GB) sugiere que podría caber en GPUs de 24 GB, pero no hay dato oficial.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE Verified | SWE Multilingual | Licencia |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (QAT) | 30B (3B activos) | no disponible | 75.7 | 73.1 | cyankiwi Community 1.0 |
| Qwen3.6 35B-A3B | 35B (A3B) | no disponible | 73.4 | 67.2 | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76.0 | 66.9 | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B (5B activos) | no disponible | 79.2 | 73.7 | no disponible |
| Qwen4 35B-A3B | 35B (A3B) | no disponible | — | — | no disponible |

## Limitaciones y advertencias

- La licencia es cyankiwi-community-model-license-1.0, distinta de la licencia del modelo base (OpenMDW 1.1); es necesario revisar sus términos para uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluación de riesgos.
- Riesgo de alucinación no cuantificado en la información disponible.
- Al ser una cuantización QAT, puede existir una degradación menor respecto al modelo base en BF16, aunque no se reportan métricas comparativas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- La model card está parcialmente truncada en la información proporcionada, por lo que faltan datos de benchmarks y detalles de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/cyankiwi/Nemotron-Labs-Cascade-3-30B-A3B-QAT
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Base de post-entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Licencia del modelo base (OpenMDW 1.1): https://openmdw.ai/license/1-1/
- Licencia de la cuantización: https://huggingface.co/cyankiwi/Nemotron-Labs-Cascade-3-30B-A3B-QAT/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Web de cyankiwi: https://cyan.kiwi/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
