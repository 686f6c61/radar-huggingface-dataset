# jasonjimnz/BOE-SHEL-ministral-18-merged-v1

## Resumen

BOE-SHEL-ministral-18-merged-v1 es un ajuste fino (fine-tune) del modelo Ministral-8B-Instruct-2410, publicado por el usuario de Hugging Face `jasonjimnz`. Se trata de un modelo de generación de texto de 8.019.808.256 parámetros (aproximadamente 8.000 millones) orientado al dominio legal en español, derivado de la línea de modelos Ministral de Mistral AI. La variante se ha entrenado mediante LoRA sobre el modelo base y posteriormente se han fusionado los adaptadores con `merge_and_unload` para producir pesos completos en formato safetensors.

El modelo forma parte de una cadena de iteraciones denominada BOE-SHEL (temática 18, iteración 2), en la que cada iteración se entrena sobre el resultado fusionado de la anterior. El checkpoint LoRA se entrenó en GPUs dedicadas (Nan) usando ficheros JSONL con formato `messages`, y los datos de entrenamiento son privados y no se publican. La licencia declarada es MIT y el pipeline es `text-generation`.

Su relevancia actual es limitada pero identificable: se trata de un experimento de ajuste de dominio legal en español sobre una base instructiva de 8B, con soporte para transformers y text-generation-inference. No obstante, el repositorio no incluye evaluaciones, no especifica idiomas soportados ni longitud de contexto, y presenta 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigación reciente y sin validación pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-8B-Instruct-2410; detalles de capas y atención no disponibles) |
| Parámetros totales | 8.019.808.256 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar; el modelo base puede cuantizarse con herramientas estándar) |
| Idiomas soportados | no disponible (etiqueta `es` en los tags; el modelo card no detalla la lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ministral-8B-Instruct-2410, un transformer decoder-only de aproximadamente 8.000 millones de parámetros desarrollado por Mistral AI. Los detalles concretos de capas, dimensiones de atención, uso de atención deslizante o decodificación especulativa no se detallan en la model card proporcionada y deben consultarse en la documentación de Ministral. El modelo resultante hereda la arquitectura del base, ya que no se ha modificado la estructura: solo se han actualizado los pesos mediante ajuste fino.

El entrenamiento se realizó mediante LoRA en GPUs dedicadas (Nan), con ficheros JSONL en formato `messages`, y posteriormente los adaptadores se fusionaron con `merge_and_unload` de PEFT en CPU para no consumir VRAM en la GPU GB10 empleada para servir el modelo con vLLM. El dataset de entrenamiento es privado (generado como sub-dataset del tema BOE-SHEL, almacenado en RustFS) y no se publica; tampoco se indica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. El proceso de entrenamiento pertenece a una cadena iterativa: cada iteración se entrena sobre el merged de la anterior (checkpoint `ckpt-ministral-18-it1`). El modelo fue publicado automáticamente por el loop `train/chain.py` el 2026-12-24.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada del modelo base Ministral-8B-Instruct-2410.
- Especialización orientada a dominio legal en español (BOE-SHEL), según los tags y la temática del proyecto; no se especifica el alcance exacto ni qué tipo de contenido legal cubre.
- Soporte de conversación multi-turno en formato `messages` (JSONL), coherente con un ajuste instructivo.
- Capacidad multilingüe: el base Ministral soporta múltiples idiomas, pero la model card solo etiqueta `es`; no se detalla lista de idiomas.
- Tool calling y function calling: no se confirma en la información disponible; debe verificarse contra las capacidades del modelo base.
- Modo de razonamiento extendido (thinking), visión o audio: no disponible en la model card.
- Uso con `transformers` y compatibilidad con endpoints TGI (`endpoints_compatible`), según los tags del Hub.

## Casos de uso

- Asistencia en consultas sobre normativa española: el modelo puede usarse para responder preguntas sobre textos legales del BOE y legislación española en español, aprovechando su ajuste específico en la temática BOE-SHEL. Es adecuado para prototipos de asistentes jurídicos en español, siempre que se valide la exactitud de las citas.
- Generación de borradores de documentos administrativos: puede redactar plantillas, resúmenes y explicaciones de procedimientos en español para uso interno de despachos o administraciones, reduciendo tiempo de redacción inicial.
- Resumen y explicación de textos legales: el modelo puede sintetizar artículos, leyes o resoluciones en lenguaje llano para no juristas, aprovechando su especialización y su formato conversacional.
- Integración en pipelines de análisis documental: al ser un modelo de 8B con pesos safetensors, puede desplegarse con vLLM o TGI y conectarse a un sistema de recuperación (RAG) que aporte contexto legal actualizado, evitando que el modelo invente normativa.
- Chatbots de orientación legal en portales públicos o privados: conversaciones multi-turno en español sobre trámites, plazos o requisitos, con la advertencia de que las respuestas deben revisarse por un profesional.
- Experimentación e investigación en NLP jurídico en español: sirve como baseline ajustado en dominio frente al modelo base Ministral-8B-Instruct-2410, para comparar efectos del fine-tuning legal en tareas downstream.
- Evaluación de métodos de fusión de LoRA: al documentarse el proceso de `merge_and_unload` y la cadena iterativa, puede usarse como caso de estudio para reproducir flujos de entrenamiento continuo sobre modelos instructivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "(sin eval registrado todavía)" y no incluye datos de MMLU, HumanEval, GSM8K ni de evaluaciones específicas en dominio legal.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos oficiales en safetensors (8.019.808.256 parámetros) y precisión BF16/FP16, se requieren aproximadamente 16 GB de VRAM solo para pesos; en cuantización de 8 bits, en torno a 8-9 GB; en cuantización de 4 bits, aproximadamente 4-5 GB. Estas cifras son estimaciones basadas en el tamaño de parámetros, no datos publicados en la model card.
- GPU recomendadas: por tamaño, cabría en una A10G (24 GB), L4 (24 GB), RTX 4090 (24 GB) o A100/H100 para despliegues de mayor concurrencia o contexto. También cabe en GPUs consumer de 24 GB en cuantización 4 u 8 bits; en 12 GB solo con cuantización agresiva (4 bits) y contexto reducido.
- Cabe en consumer GPU: sí, en RTX 3090/4090 (24 GB) con BF16 completo y holgadamente cuantizado; en GPUs de 12-16 GB requiere cuantización.
- Opciones de despliegue: `transformers`, vLLM (mencionado en la model card como servidor usado durante el desarrollo), TGI (`text-generation-inference` aparece en los tags), llama.cpp/Ollama mediante conversión a GGUF (no documentada en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-18-merged-v1 | 8,02B | no disponible | Legal español (BOE-SHEL) | MIT | Hugging Face, 0 descargas |
| Ministral-8B-Instruct-2410 | 8B | no disponible en esta ficha | Instructivo general | no disponible en esta ficha | Modelo base en el Hub |
| Otros modelos jurídicos en español de ~7-8B | 7-8B | no disponible | Legal español | variable | No disponible en la información proporcionada |

La comparativa con alternativas externas no puede concretarse con datos fiables porque la información proporcionada no incluye modelos equivalentes con sus especificaciones.

## Limitaciones y advertencias

- No hay evaluaciones publicadas: no se puede afirmar que la especialización legal mejore el rendimiento del modelo base; debe validarse internamente antes de uso en producción.
- Riesgo de alucinación alto en dominio legal: se desconoce el dataset de entrenamiento (es privado) y no hay garantía de que el modelo cite normativa real o vigente; se recomienda combinar con RAG y verificación humana.
- Datos de entrenamiento privados: no es posible auditar la composición, el tamaño ni la calidad del dataset, lo que dificulta evaluar sesgos y cobertura.
- Idiomas no especificados: aunque el modelo está orientado al español, no se detalla la lista de idiomas soportados ni el comportamiento en otros idiomas.
- Contexto desconocido: no se indica la longitud máxima de contexto; es un dato crítico para despliegues con documentos legales largos.
- Licencia MIT: permite uso comercial y modificación, pero el modelo deriva de Ministral-8B-Instruct-2410; conviene revisar los términos de la licencia del modelo base original y de Ministral antes de un uso comercial, ya que la ficha no los detalla.
- Modelo recién publicado (2026-12-24) con 0 descargas y 0 likes: sin evidencia comunitaria de estabilidad, calidad ni soporte.
- No se confirma soporte de tool calling ni modo de razonamiento extendido; su ausencia puede limitar aplicaciones agénticas.
- El proceso de merge se realizó en CPU y el entrenamiento en una GPU GB10; no se documentan semillas, hiperparámetros ni reproducibilidad exacta del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-18-merged-v1
- Modelo base declarado: https://huggingface.co/jasonjimnz/Ministral-8B-Instruct-2410
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
