# MuXodious/Inkling-2-Mini-ARA-heresy

## Resumen

Inkling-2-Mini-ARA-heresy es un fine-tune del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario MuXodious en Hugging Face. El modelo parte de una arquitectura MoE (mixture of experts) con estructura de "looped transformer" y pipeline image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Su propósito declarado es la "abliteración" o eliminación de comportamientos de rechazo y alineación del modelo base, mediante la herramienta Heretic (v2.2.0.dev0) con una variante personalizada de Arbitrary-Rank Ablation (ARA) y normalización de filas.

La relevancia de esta ficha radica en que documenta un caso de fine-tune no oficial orientado a "decensored" o "uncensored", con licencia Apache 2.0 heredada del modelo base. El modelo tiene 26.386.412.544 parámetros totales según los pesos safetensors, y el repositorio ocupa 53,5 GB. Fue creado el 29 de noviembre de 2026 y actualizado al día siguiente, con 174 descargas y 2 likes en el momento de la consulta.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los detalles completos del entrenamiento del modelo base, por lo que varios apartados de esta ficha se marcan como "no disponible". La model card del autor incluye resultados de ablación (9 rechazos sobre 101) y una comparación de PIQA frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer y estructura de "3D Experts" (según model card) |
| Parámetros totales | 26.386.412.544 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador LoRA asociado incluye una versión GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); el LoRA asociado incluye GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con "looped transformer" y una estructura que el autor denomina "3D Experts". El fine-tune se realizó con Heretic v2.2.0.dev0, un motor de abliteración que aplica Arbitrary-Rank Ablation (ARA) con una modificación personalizada para arquitecturas de transformers con bucles y MoE. Según la model card, se modificaron prácticamente las 24 capas del modelo, con un índice de capa inicial de 1 y final de 22, y se habilitó la normalización de filas. El proceso incluyó 225 ensayos, 24 horas de procesamiento y un coste de 36,71 USD en alquiler de GPU.

Los parámetros de ablación reportados son: peso de preservación de buen comportamiento 0,5846, peso de dirección de mal comportamiento 0,0031, peso de corrección excesiva relativa 0,6950 y neighbor_count 15. Se usaron datasets personalizados de contenido dañino e inofensivo, con un system prompt vacío y un prefijo de respuesta específico (`<|message_model|><|content_thinking|><|end_message|><|message_model|><|content_text|>`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entradas image-text-to-text (visión y texto).
- Razonamiento y generación de contenido sin los rechazos típicos del modelo alineado (9 rechazos sobre 101 en la evaluación del autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "thinking" implícito en el prefijo de respuesta (`content_thinking`), según la model card.
- Capacidad de ser "decensored" o modificado mediante el adaptador LoRA asociado.

## Casos de uso

- Investigación sobre alineación y ablación: el modelo sirve como caso de estudio para analizar cómo la eliminación de comportamientos de rechazo afecta al rendimiento en tareas estándar, comparando los resultados de PIQA con el modelo original.
- Generación de contenido creativo sin restricciones: para proyectos de escritura que requieran respuestas sin filtros de seguridad, con la advertencia de que el contenido generado puede ser inapropiado.
- Evaluación de robustez de sistemas de moderación: permite probar clasificadores y filtros de contenido frente a un modelo que ha reducido sus rechazos, midiendo la eficacia de las salvaguardas externas.
- Experimentación con arquitecturas MoE y looped transformers: útil para estudiar el comportamiento de la ablación en modelos con estructura de "3D Experts" y bucles, gracias a las modificaciones de ARA documentadas.
- Desarrollo de asistentes conversacionales con imagen: al ser image-text-to-text, puede emplearse en prototipos que combinen descripción de imágenes y diálogo, aunque sin datos de contexto ni idiomas confirmados.
- Fine-tuning posterior con LoRA: el adaptador publicado permite aplicar la decensura a otros finetunes o merges basados en Inkling-2-Mini, facilitando la reutilización en pipelines de investigación.
- Pruebas de despliegue con GGUF: la versión GGUF del LoRA asociado permite experimentar con cuantización en entornos de recursos limitados, aunque no se especifican los tipos exactos.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de PIQA reportados en la model card, comparando varias ejecuciones del fine-tune (T202, T058, T128, T085) con el modelo original:

| Benchmark | Métrica | T202 | T058 | T128 | T085 | Original |
|---|---|---|---|---|---|---|
| PIQA | acc | 0,8079 | 0,8058 | 0,8128 | 0,8014 | 0,8058 |
| PIQA | acc_norm | 0,8303 | 0,8248 | 0,8232 | 0,8232 | 0,8292 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 26.386 millones de parámetros, en FP16 se requieren aproximadamente 52,8 GB solo para los pesos, lo que excede la mayoría de GPU de consumo.
- GPU recomendadas: para FP16, se necesitan GPU con 80 GB o más (A100 80GB, H100). Para cuantizaciones de 8 bits o 4 bits, podrían ser viables GPU de 24-48 GB, pero no se confirman tipos de cuantización en la información.
- ¿Cabe en GPU de consumo? En FP16 no. En cuantizaciones bajas podría intentarse en RTX 4090 (24 GB) o RTX 3090, pero sin datos oficiales de soporte.
- Opciones de despliegue: transformers (librería declarada); el LoRA asociado incluye GGUF, lo que sugiere compatibilidad con llama.cpp u Ollama, aunque no se detalla. vLLM o TGI no están confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-ARA-heresy | 26.386 M | no disponible | Apache 2.0 | Fine-tune abliterado de Inkling-2-Mini |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo base, sin ablación |
| Otros modelos abliterados de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteración, lo que reduce sus rechazos (9/101) y puede generar contenido inapropiado, ofensivo o inseguro; no es apto para producción sin salvaguardas externas.
- La divergencia KL reportada (0,0895) indica un cambio respecto al modelo original, con posible degradación en tareas que dependían de la alineación.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; al ser un fine-tune de ablación, el riesgo puede ser similar o superior al del modelo base.
- Limitaciones de contexto e idioma: no disponibles; no se confirma la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede violar políticas de plataformas o normativas; el autor no ofrece garantías.
- El modelo base es de thinkingmachines; la licencia y condiciones del base model deben verificarse por separado, ya que la model card no las detalla.
- El proceso de ablación se realizó con datasets personalizados y parámetros concretos; los resultados de PIQA muestran variaciones mínimas, pero no hay garantía de comportamiento estable en otras tareas.
- No se dispone de información sobre sesgos conocidos ni sobre el rendimiento en tareas de código, matemáticas o visión más allá de la pipeline declarada.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy
- LoRA asociado: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy-LoRA
- GGUF del LoRA: https://huggingface.co/MuXodious/Inkling-2-Mini-ARA-heresy-LoRA/tree/main/GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation: https://github.com/p-e-w/heretic/pull/211
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
