# Adel9st/Eldrade-Qwen3.5-9B-v1-pilot

## Resumen

Eldrade-Qwen3.5-9B-v1-pilot es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Adel9st y publicado en Hugging Face con acceso restringido. El modelo se presenta como una variante orientada a ciberseguridad, red-team y seguridad ofensiva, con soporte declarado para razonamiento y modo thinking, además de capacidades de image-text-to-text heredadas de la arquitectura base. Está pensado para investigadores y profesionales que necesitan un asistente especializado en tareas de análisis de seguridad y generación de contenido técnico ofensivo.

La ficha pública es deliberadamente escasa: no se documentan detalles del dataset de ajuste, hiperparámetros, metodología de entrenamiento ni resultados de evaluación. El modelo base Qwen3.5-9B aporta la arquitectura transformer, el contexto y las capacidades multilingües, mientras que el ajuste de Adel9st añade la orientación temática hacia seguridad. Con 9.409.813.744 parámetros reales (según safetensors) y un repositorio de 24,5 GB, se trata de un modelo de tamaño medio que requiere infraestructura de GPU dedicada para su explotación.

Es relevante ahora por la creciente demanda de modelos especializados en seguridad ofensiva y por la existencia de un ecosistema de despliegue compatible con Ollama, GGUF y endpoints compatibles. No obstante, su estado de "pilot", el acceso restringido y la ausencia de benchmarks publicados obligan a tratarlo con cautela en entornos de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), con soporte image-text-to-text |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | safetensors (pesos completos) y GGUF |
| Idiomas soportados | inglés (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-9B, que en su variante base combina atención estándar con capacidades multimodales de image-text-to-text. El ajuste de Adel9st se presenta como un fine-tune orientado a ciberseguridad, red-team y seguridad ofensiva, con soporte para razonamiento y etiquetas think, lo que sugiere la presencia de un modo de razonamiento explícito similar al de otros modelos de la familia Qwen. El pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text, lo que indica que el modelo conserva la torre de visión del base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del fine-tune. El repositorio incluye tanto pesos en safetensors como cuantizaciones GGUF, lo que facilita el despliegue en entornos con llama.cpp u Ollama.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think).
- Capacidades multimodales de image-text-to-text heredadas del modelo base.
- Especialización declarada en ciberseguridad, red-team y seguridad ofensiva.
- Soporte de tool calling y function calling (heredado de Qwen3.5, aunque no se documenta explícitamente en la ficha).
- Soporte de agentes y razonamiento multi-paso (declarado vía tags de reasoning y thinking).
- Capacidades multilingües limitadas a inglés y turco según la ficha.
- Compatibilidad con endpoints y despliegue vía Ollama.
- Generación de código y contenido técnico (implícito en el dominio de seguridad ofensiva).

## Casos de uso

- Análisis de vulnerabilidades asistido: el modelo puede ayudar a revisar configuraciones, identificar patrones de riesgo y redactar informes técnicos de hallazgos, aprovechando su especialización en seguridad ofensiva y su modo de razonamiento.
- Generación de contenido para red-team: útil para crear escenarios de prueba, payloads de ejemplo y documentación de ejercicios de seguridad controlados, siempre en entornos autorizados.
- Formación y concienciación en ciberseguridad: puede generar explicaciones técnicas y material didáctico sobre técnicas ofensivas y defensivas para programas de formación interna.
- Asistente de análisis de código malicioso: con su capacidad de generación de código y razonamiento, puede apoyar la revisión y explicación de muestras de código en laboratorios aislados.
- Automatización de informes técnicos: integrado en pipelines de documentación, puede redactar resúmenes de hallazgos y recomendaciones a partir de datos estructurados de escaneos.
- Soporte multilingüe en inglés y turco: adecuado para equipos de seguridad en entornos turcoparlantes que necesiten asistencia técnica en ambos idiomas.
- Prototipado de agentes de seguridad: gracias a su soporte de tool calling y razonamiento multi-paso, puede integrarse en flujos de agentes que consulten APIs de escaneo o bases de datos de vulnerabilidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19-20 GB en FP16 (9,4 mil millones de parámetros), alrededor de 10-12 GB en cuantización de 8 bits y 6-7 GB en cuantización de 4 bits.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16; RTX 4090 (24 GB) para FP16 ajustado o cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización de 8 o 4 bits; en GPUs de 16 GB solo con cuantización de 4 bits.
- Opciones de despliegue: transformers, llama.cpp, Ollama, vLLM y endpoints compatibles (según tags).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Eldrade-Qwen3.5-9B-v1-pilot | 9,4 B | no disponible | Apache 2.0 | Acceso restringido (gated) |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | Apache 2.0 | Público |
| Alternativas de seguridad ofensiva de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y su reproducibilidad.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento, lo que impide evaluar su calidad frente al modelo base.
- Sesgos conocidos: no documentados; al ser un fine-tune sobre Qwen3.5, puede heredar sesgos del base, agravados por el dominio de seguridad ofensiva.
- Riesgo de alucinación: elevado en tareas técnicas especializadas sin datos de evaluación que lo acoten.
- Limitaciones de idioma: solo inglés y turco declarados; el español no está soportado oficialmente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y el dominio de seguridad ofensiva exigen revisión legal y de cumplimiento antes de producción.
- Caveat para producción: el estado "pilot" y la falta de documentación de entrenamiento desaconsejan su uso en entornos críticos sin validación exhaustiva.
- Uso dual: las capacidades ofensivas deben emplearse únicamente en contextos autorizados y con las salvaguardas adecuadas.

## Enlaces

- Hugging Face: https://huggingface.co/Adel9st/Eldrade-Qwen3.5-9B-v1-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
