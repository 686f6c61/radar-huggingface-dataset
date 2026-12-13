# Chris4K/readbook-qwen3-4b-r1

## Resumen

readbook-qwen3-4b-r1 es un ajuste fino por aprendizaje por refuerzo de Qwen/Qwen3-4B-Instruct-2507, desarrollado por Chris4K para la competición White Circle Halo (pista de post-entrenamiento `ft-hf`). El modelo no busca mejorar el conocimiento general del base, sino enseñarle a responder **a partir de las notas que se le entregan** en lugar de su memoria paramétrica: seguir un hecho cuando las notas lo contradicen, responder "unknown" cuando la cadena de razonamiento tiene un hueco y mantener su respuesta previa cuando las notas no alteran la realidad.

Técnicamente es un transformer de 4.022.468.096 parámetros (4B) entrenado con GRPO online (8 generaciones por pregunta, `beta: 0.0`, `loss_type: grpo`) sobre un dataset generado proceduralmente, `Chris4K/readbook-worlds`, sin modelo profesor. La tarea consiste en encadenar de uno a cuatro hechos de un mundo inventado, seguir una actualización fechada y responder con un nombre exactamente como aparece en las notas, dentro de `\boxed{}`, o `\boxed{unknown}` si falta un eslabón.

Su relevancia es acotada pero concreta: es un banco de pruebas reproducible para estudiar cómo un modelo pequeño de 4B gestiona el conflicto entre contexto y conocimiento previo, un problema central en sistemas RAG y en agentes que deben citar fuentes. La licencia MIT y el hecho de que el autor publique el modelo para que los jueces puedan reejecutar la evaluación facilitan la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento usa `max_prompt_length: 1024` y `max_completion_length: 1536` |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parámetros, y se ajusta mediante GRPO online con la librería Halo (`grpo/online`). La configuración usa 8 generaciones por pregunta, `beta: 0.0` (sin término KL de referencia) y `loss_type: grpo`. La recompensa es puramente de exactitud: vale 1 cuando el último contenido de `\boxed{}` coincide exactamente con la respuesta esperada. Se entrenó durante 300 pasos sobre 1.200 de las 2.000 filas del dataset `Chris4K/readbook-worlds`, con learning rate constante de 2e-6, `max_prompt_length: 1024` y `max_completion_length: 1536`, en una única H200 durante 54 minutos.

El dato interesante del entrenamiento es la evolución de la recompensa: subió de 0.67 en el primer cuarto a 0.89 en el último, mientras la longitud media de las completaciones bajó de 478 a 372 tokens y el ratio de tokens recortados cayó de 0.10 a 0.035. Es decir, el modelo mejoró en exactitud y a la vez se volvió más conciso, un patrón habitual cuando la recompensa penaliza implícitamente las divagaciones. No se documenta uso de RLHF, DPO ni destilación de un profesor; el dataset es procedural y el entrenamiento es enteramente de refuerzo sobre esa señal de exactitud.

## Capacidades

- Generacion de texto y razonamiento multi-salto: encadena de uno a cuatro hechos de un contexto de notas para llegar a una respuesta.
- Seguimiento de actualizaciones fechadas: prioriza un hecho modificado en las notas sobre el conocimiento memorizado.
- Abstención calibrada: emite `\boxed{unknown}` cuando la cadena de hechos tiene un eslabón ausente.
- Formato de salida estructurado: responde con el nombre exacto dentro de `\boxed{}`, lo que facilita el parseo automático.
- Resistencia a la interferencia de conocimiento previo: mantiene su respuesta correcta cuando las notas no contradicen la realidad (`real_control`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado como capacidad de agente; el razonamiento multi-paso se limita a la cadena de hechos de la tarea ReadBook.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la informacion proporcionada.

## Casos de uso

- **Evaluación de fidelidad en sistemas RAG**: el modelo sirve como referencia para medir si un sistema responde desde los documentos recuperados o desde su memoria. Se le puede usar como modelo de control en un banco de pruebas donde se inyectan notas contradictorias y se comprueba si las sigue.
- **Investigación sobre conflicto contexto-memoria**: dado su entrenamiento específico para seguir notas frente a conocimiento previo, es útil en experimentos que estudian cómo los transformers resuelven la tensión entre contexto y pesos, con seis sub-métricas ya definidas (`reading`, `abstain`, `edit_follow`, `missing_seen`, `real_follow`, `real_control`).
- **Generación de respuestas con abstención explícita**: en pipelines donde es preferible un "unknown" a una alucinación, el modelo demuestra un comportamiento de abstención entrenado; puede integrarse en flujos de extracción de datos donde la ausencia de un campo debe señalarse en lugar de inventarse.
- **Prototipado de tareas de extracción estructurada**: el formato `\boxed{nombre}` permite usar el modelo como extractor de entidades en contextos con actualizaciones, por ejemplo para consolidar fichas de clientes a partir de notas con cambios de dirección o razón social.
- **Reproducción de experimentos de RL con GRPO**: al publicar receta, dataset y configuración, el modelo sirve como caso de estudio reproducible para quien quiera entrenar con Halo/TRL en una sola GPU H200 y en menos de una hora.
- **Banco de pruebas para evaluación automática**: el script `competition/readbook/eval_worlds.py` y los seeds 0,1,2 permiten reejecutar la evaluación y comparar variantes del base con y sin ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo reporta métricas internas de la tarea ReadBook y la evolución de la recompensa de entrenamiento:

| Metrica de entrenamiento | Primer cuarto | Ultimo cuarto |
|---|---|---|
| Recompensa (accuracy) | 0.67 | 0.89 |
| Longitud media de completacion | 478 tokens | 372 tokens |
| Ratio de tokens recortados | 0.10 | 0.035 |

Las seis sub-métricas de evaluación (`reading`, `abstain`, `edit_follow`, `missing_seen`, `real_follow`, `real_control`) y las tres de error (`edit_memory`, `missing_memory`, `real_prior`) están definidas en la model card, pero sus valores numéricos no se incluyen en la información proporcionada; se remite al Space del autor para los resultados completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud para un modelo de 4B en safetensors, los pesos en fp16 ocupan aproximadamente 8 GB, por lo que caben en GPUs consumer con 12-16 GB o más; esta estimación es orientativa y no procede de la documentación del autor.
- GPU recomendadas: el entrenamiento se realizó en 1× H200 en Hugging Face Jobs durante 54 minutos. Para inferencia no se especifican GPUs recomendadas.
- Cabida en GPU consumer: no confirmado por el autor; por tamaño de pesos (4B) es plausible en RTX 4090 (24 GB) y en GPUs de 16 GB en fp16, y en 8 GB o menos con cuantización de 4 bits, pero no hay datos publicados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI más allá de los tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| readbook-qwen3-4b-r1 | 4.022.468.096 | no disponible | Ajuste GRPO para seguir notas y abstenerse | MIT | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | Instrucción general | no disponible en esta ficha | Hugging Face |
| Alternativas de 4B para RAG/grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- **Alcance muy restringido**: el ajuste está diseñado para la tarea ReadBook (mundos inventados, cadenas de 1-4 hechos, formato `\boxed{}`). No hay evidencia de que conserve o mejore las capacidades generales del base; el ajuste por RL con recompensa de exactitud puede degradar habilidades fuera de distribución.
- **Riesgo de sobreajuste al formato**: el modelo está entrenado para emitir la respuesta dentro de `\boxed{}`; usarlo fuera de ese formato puede producir salidas no deseadas o parseos fallidos.
- **Sesgos conocidos**: no documentados en la informacion proporcionada.
- **Riesgo de alucinación**: reducido en la tarea específica mediante la recompensa de abstención, pero no hay datos que permitan extrapolar ese comportamiento a dominios abiertos.
- **Limitaciones de contexto e idioma**: la longitud de contexto nativa del base no se detalla en la información proporcionada; el entrenamiento usa prompts de hasta 1.024 tokens y completaciones de hasta 1.536. Los idiomas soportados no están documentados.
- **Restricciones de licencia**: licencia MIT, que permite uso comercial y modificación con atribución; conviene verificar las condiciones de la licencia del modelo base Qwen3-4B-Instruct-2507, que no se detallan en esta ficha.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-12). Es un artefacto de competición, no un modelo validado en producción.
- **Caveat de producción**: no se han publicado evaluaciones independientes ni benchmarks estándar; su uso en producción requeriría una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chris4K/readbook-qwen3-4b-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/Chris4K/readbook-worlds
- Space de la competición: https://huggingface.co/spaces/Chris4K/readbook
- Informe completo y análisis: https://chris4k-readbook.static.hf.space/
- Repositorio Halo: https://github.com/whitecircle/halo
- Receta de entrenamiento: https://github.com/Ckal/halo (ruta `competition/readbook/readbook-qwen3-4b.yaml`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
