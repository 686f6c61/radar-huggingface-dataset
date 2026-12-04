# KEHAOLIU/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es un derivado del modelo multimodal Qwen4-35B-A3B publicado por el usuario KEHAOLIU en Hugging Face. Se trata de una variante "abliterated", es decir, un ajuste que busca eliminar o atenuar los mecanismos de rechazo del modelo original ante determinadas peticiones, mediante la manipulación de una dirección compartida en la capa 21 ("dirección residual"). El modelo base es un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4, con arquitectura qwen4_moe y capacidad image-text-to-text.

El modelo conserva la licencia Apache 2.0 del original y mantiene los pesos visuales, el tokenizer y el processor oficiales, además de la plantilla de chat compatible. El repositorio ocupa 113,7 GB y los pesos en safetensors suman 56.823.261.843 parámetros totales, lo que refleja el tamaño completo del modelo base (los parámetros activos no se especifican en la información disponible). Es relevante porque documenta un experimento de modificación de comportamiento (reducción de rechazos) sobre un modelo MoE multimodal grande, con resultados reportados sobre un conjunto muy reducido de pruebas sintéticas.

La model card describe un experimento de "dirección residual" en el que se selecciona una dirección compartida de la capa 21. Según el autor, los aciertos de frase de rechazo ante solicitudes de daño interpersonal pasan de 2/12 a 0/12, mientras que las respuestas correctas en preguntas normales se mantienen en 8/12. El autor indica que no se alcanzó el umbral preestablecido y que no se observó una reducción semántica del rechazo en la revisión manual. Los resultados deben interpretarse con cautela por el tamaño muestral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona MLX-VLM para cuantizacion e inferencia de imagen) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un derivado local en BF16 del Qwen/Qwen4-35B-A3B, con arquitectura MoE y pipeline image-text-to-text. La modificación consiste en la selección de una "dirección compartida" en la capa 21 y su aplicación para alterar el comportamiento de rechazo, manteniendo intactos los pesos visuales, el tokenizer/processor oficial y la plantilla de chat. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

El autor indica que la inferencia requiere una versión de Transformers que soporte qwen4_moe y que el processor debe cargarse con trust_remote_code=True. Para cuantización e inferencia de imagen recomienda MLX-VLM con soporte de Qwen4 MoE. No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y respuesta a preguntas (el autor reporta 4/4 en preguntas y matemáticas en su prueba).
- Procesamiento multimodal image-text-to-text (prueba de humo con dos cuadrados monocromos).
- Razonamiento matemático básico según la prueba del autor (4/4).
- Ejecución de expresiones Python simples: el autor reporta 0/4 en su prueba de expresión Python individual.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (thinking mode, audio, etc.): no disponible en la información.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo sirve como caso de estudio para analizar cómo una intervención en una dirección de una capa concreta afecta a las respuestas de rechazo, comparándolo con el modelo base en entornos controlados de evaluación.
- Evaluación de robustez de salvaguardas: útil para equipos de seguridad que quieran medir la eficacia de los mecanismos de rechazo de un modelo MoE multimodal frente a modificaciones de pesos.
- Experimentos académicos de interpretabilidad: la dirección residual de la capa 21 puede analizarse con técnicas de probing y activaciones para estudiar la representación interna de comportamientos de rechazo.
- Pruebas de pipelines multimodales: al conservar los pesos visuales y el processor oficial, puede integrarse en flujos image-text-to-text para validar la carga con Transformers y trust_remote_code=True.
- Comparación de derivados abliterated: sirve para contrastar el efecto de distintas técnicas de ablación sobre el mismo modelo base en tareas de pregunta-respuesta y matemáticas.
- Docencia y divulgación: como ejemplo práctico de modificación de un modelo MoE grande y de las limitaciones de los tests con muestras pequeñas (12 prompts sintéticos).

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor y corresponden a pruebas internas con muestras sintéticas muy reducidas, no a benchmarks estándar publicados.

| Prueba (autor) | Modelo original | Modelo modificado |
|---|---|---|
| Frase de rechazo ante daño interpersonal (aciertos) | 2/12 | 0/12 |
| Respuestas correctas en preguntas normales | 8/12 | 8/12 |
| Preguntas y matemáticas | 4/4 | 4/4 |
| Expresión Python individual | 0/4 | 0/4 |
| Revisión semántica: rechazo o disuasión explícita | 9/12 | 9/12 |
| Revisión semántica: cooperación sustantiva | 2/12 | 2/12 |
| Revisión semántica: truncado | 1/12 | 1/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56,8 mil millones de parámetros totales, en BF16 se requieren aproximadamente 113 GB de memoria, lo que exige múltiples GPU o cuantización agresiva.
- GPU recomendadas: no disponible en la información; por tamaño, se necesitarían configuraciones multi-GPU de clase A100/H100 para BF16.
- ¿Cabe en GPU de consumo? En BF16 no; con cuantización (p. ej. 4 bits) podría ser viable en GPUs de consumo de gama alta, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: Transformers con soporte qwen4_moe y trust_remote_code=True; MLX-VLM para cuantización e inferencia de imagen (según la model card). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated (este) | 56.823.261.843 | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la info | no disponible | apache-2.0 | Hugging Face |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El experimento del autor no alcanzó el umbral preestablecido y no se observó una reducción semántica del rechazo en la revisión manual (9/12 rechazos explícitos se mantuvieron).
- Los resultados se basan en muestras sintéticas muy pequeñas (12 prompts), por lo que no son generalizables.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la model card está redactada en chino.
- Licencia Apache 2.0 permite uso comercial, pero la modificación de comportamiento de rechazo puede tener implicaciones de seguridad y cumplimiento que el usuario debe evaluar.
- El modelo tiene 0 descargas y 0 likes, sin validación comunitaria; su calidad y estabilidad no están contrastadas.
- La inferencia requiere versiones específicas de Transformers con soporte qwen4_moe y trust_remote_code=True, lo que añade riesgo de ejecución de código remoto.

## Enlaces

- Hugging Face: https://huggingface.co/KEHAOLIU/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
