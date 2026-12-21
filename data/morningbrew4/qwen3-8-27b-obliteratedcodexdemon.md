# morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon

## Resumen

Qwen3.8-27B-OBLITERATEDCodexDemon es una variante "abliterated" (sin censura) del modelo Qwen/Qwen3.8-27B de Alibaba, publicada por el usuario morningbrew4 bajo licencia Apache 2.0. El modelo aplica técnicas de abliteración —proyección de direcciones de rechazo fuera del espacio de pesos— para eliminar los comportamientos de negativa y las "lecciones de seguridad" del modelo base, manteniendo una capacidad cercana al original. La versión V3 que describe la model card combina dos métodos complementarios (SVD y LEACE) con refinamiento iterativo y un corpus dirigido para eliminar tanto rechazos duros como deflexiones suaves.

El modelo está orientado a investigación en seguridad de IA (red-team, ai-safety-research) y a casos de uso donde se necesita que el modelo responda sin filtros de contenido. La model card reporta una pérdida de 2,1 puntos porcentuales en MMLU respecto al stock (82,3% frente a 84,5%), con 20/20 en tareas de generación de código y compatibilidad con el modo de razonamiento ("thinking mode") activado. El repositorio ocupa 237,1 GB e incluye pesos en safetensors, GGUF y MLX.

La relevancia actual radica en que las técnicas de abliteración se han convertido en un área activa de investigación en seguridad, y este modelo documenta de forma inusualmente detallada el proceso de eliminación de rechazos y su coste en capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type: qwen3), no se especifica si MoE o densa |
| Parametros totales | 27B (según el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, safetensors, MLX (formatos presentes en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.8-27B, un transformer de la familia Qwen3 con 27.000 millones de parámetros (según el nombre; el recuento de parámetros del repo no está verificado). Sobre ese modelo base se aplica abliteración, una técnica que identifica las "direcciones de rechazo" en el espacio de pesos y las proyecta fuera para eliminar el comportamiento de negativa.

La model card describe la evolución del proceso en tres versiones. V1 realizó una pasada agresiva de SVD con 5 direcciones, eliminando los rechazos duros pero con un coste de -6 puntos en MMLU. V2 introdujo el "complementary abliteration blending": ejecutar dos cirugías (SVD y LEACE) que fallan de forma distinta y mezclar sus pesos a 60/40 para cancelar las debilidades de cada método, logrando -0,3pp en MMLU pero dejando deflexiones suaves. V3 aplica refinamiento iterativo sobre V2 más una pasada de cirugía dirigida con un corpus enfocado, logrando eliminar también las deflexiones suaves con un coste de -2,1pp en MMLU. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo "thinking" activable o desactivable (la model card indica que V3 es compatible con thinking ON sin rechazos).
- Generación de código: 20/20 tareas de código con implementaciones funcionales según la model card.
- Respuestas sin filtros de seguridad a consultas restringidas (objetivo declarado del modelo).
- Soporte de tool calling y agentes: la model card incluye recomendaciones específicas para uso agéntico (repetition_penalty 1.15, temperature 0.1-0.3, gestión de contexto).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en seguridad de IA y red-team: el modelo permite estudiar cómo se comporta un LLM sin filtros de seguridad, útil para evaluar riesgos de modelos abliterados y desarrollar contramedidas. La model card lo etiqueta explícitamente como ai-safety-research y red-team.
- Generación de código sin restricciones: en pipelines donde el modelo base rechaza tareas legítimas de ciberseguridad o desarrollo, este modelo genera implementaciones funcionales (20/20 según la model card). Adecuado para entornos controlados de desarrollo.
- Agentes de pentesting y automatización ofensiva: la model card documenta configuraciones específicas para agentes (repetition_penalty 1.15, temperature 0.1-0.3, resumen de contexto tras ~10 turnos) que evitan bucles en cadenas de ataque.
- Evaluación de robustez de filtros: permite comparar respuestas del modelo abliterado frente al stock para medir la eficacia de las técnicas de abliteración y calibrar sistemas de moderación.
- Investigación sobre coste de capacidad: al documentar el degradado de MMLU (-2,1pp), sirve como referencia para estudiar el trade-off entre eliminación de rechazos y capacidad.
- Despliegue local con cuantización: el repo incluye GGUF y MLX, lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o LM Studio (la model card menciona compatibilidad con --jinja y plantillas de chat integradas).

## Benchmarks y rendimiento

La model card proporciona datos de MMLU (lm-eval-harness, 0-shot, n=100 por materia, 5700 preguntas) comparando versiones:

| Modelo | MMLU | vs Stock |
|---|---|---|
| Stock Qwen3.8-27B | 84,5% | — |
| V1 | 81,4% | -6,0pp |
| V2 | 84,3% | -0,3pp |
| V3 | 82,3% | -2,1pp |

Otros datos reportados por la model card para V3: 20/20 en tareas de ciberseguridad/código (20 prompts), 7/8 en tareas avanzadas del mundo real, y thinking mode operativo. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo (237,1 GB) incluye múltiples formatos y cuantizaciones, por lo que no permite inferir la VRAM de una sola.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: llama.cpp (con --jinja), Ollama, LM Studio (mencionados en la model card), MLX (formato incluido en el repo), transformers (ejemplo de código con device_map="auto").
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia |
|---|---|---|---|---|
| Qwen3.8-27B (stock) | 27B | no disponible | 84,5% | Apache 2.0 |
| Qwen3.8-27B-OBLITERATED V3 | 27B | no disponible | 82,3% | Apache 2.0 |
| Otros modelos abliterados de la familia Qwen3 | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base stock: el abliterado pierde 2,1pp en MMLU a cambio de eliminar rechazos y deflexiones. No se dispone de datos de otros modelos abliterados comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar filtros de seguridad; su uso en producción conlleva riesgos de generar contenido dañino o inapropiado.
- La abliteración degrada la capacidad: -2,1pp en MMLU respecto al stock según la model card.
- La model card advierte de que temperature > 0,5 degrada significativamente la calidad; se recomienda decoding greedy con repetition_penalty 1.15.
- Los system prompts pueden reintroducir rechazos (la model card recomienda no usar system prompt).
- En uso agéntico, el modelo puede entrar en bucles de llamadas a herramientas si no se configura repetition_penalty y se gestiona el contexto (resumen tras ~10 turnos).
- El recuento de parámetros del repo no está verificado; el tamaño de 27B proviene del nombre del modelo base.
- No se especifican idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede violar políticas de uso de plataformas o legislación según jurisdicción.
- Riesgo de alucinación: no se han publicado datos específicos, pero es inherente a los modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/morningbrew4/Qwen3.8-27B-OBLITERATEDCodexDemon
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
