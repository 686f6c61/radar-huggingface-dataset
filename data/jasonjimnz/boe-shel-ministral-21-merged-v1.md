# jasonjimnz/BOE-SHEL-ministral-21-merged-v1

## Resumen

BOE-SHEL-ministral-21-merged-v1 es un modelo de generación de texto para el dominio legal en español, derivado de Ministral-8B-Instruct-2410 mediante fine-tuning con LoRA y posterior fusión de los pesos (`merge_and_unload` con PEFT) en un único checkpoint de pesos completos. Lo desarrolla el usuario de Hugging Face jasonjimnz dentro de la línea BOE-SHEL, un bucle automatizado de entrenamiento que publica iteraciones encadenadas: cada iteración parte del modelo fusionado de la anterior.

El modelo cuenta con 8.019.808.256 parámetros y se distribuye en formato safetensors bajo licencia MIT, con 16,1 GB de tamaño de repositorio. Su relevancia es limitada y de nicho: se trata de una iteración experimental (iteración 2 de la temática 21) sin evaluaciones publicadas, con dataset de entrenamiento privado y cero descargas en el momento de redactar esta ficha, por lo que debe considerarse un artefacto en fase temprana más que un modelo listo para producción.

La propuesta de valor es disponer de un ajuste legal en español sobre una base instruct de 8B parámetros, con pesos completos listos para servir con transformers, TGI o vLLM y compatibles con endpoints, sin necesidad de cargar adaptadores LoRA por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Ministral-8B-Instruct-2410); detalles internos (capas, cabezas, GQA) no disponibles en la informacion proporcionada |
| Parametros totales | 8.019.808.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponibles en el repositorio; al ser safetensors de precisión completa, la cuantizacion a 8/4 bits depende del runtime del usuario (p. ej. GGUF o AWQ por conversion externa) |
| Idiomas soportados | El tag de la model card indica español (`es`); el campo de idiomas del Hub figura como no disponible. El modelo base es multilingue, pero no hay evaluacion especifica publicada |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos, LoRA fusionada con `merge_and_unload`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de la familia Ministral de Mistral AI, un transformer decoder-only de 8B parámetros en su variante instruct (Ministral-8B-Instruct-2410), que el autor toma como modelo base. Sobre esa base se ha aplicado un fine-tuning con LoRA y después se han fusionado los adaptadores en pesos completos mediante `merge_and_unload` de PEFT, ejecutado en CPU. El checkpoint de entrenamiento citado en la model card es `ckpt-ministral-21-it1`, entrenado en "Nan dedicated GPUs" con datos en formato JSONL de tipo `messages`.

El dataset de entrenamiento es privado: la model card indica que se generó un sub-dataset del tema del proyecto, almacenado en RustFS, y que no se publica; remite a un "ledger BOE-SHEL" del bucle de entrenamiento que tampoco está enlazado en el repositorio. No hay información sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas adicionales. Tampoco se documenta variación de hiperparámetros respecto al base. La publicación está automatizada por el script `train/chain.py` del propio bucle, con marca de tiempo 2026-12-25T11:15:40Z.

## Capacidades

- Generación de texto conversacional en español, orientada al dominio legal (boletines oficiales, terminología jurídico-administrativa), según los tags `legal`, `es` y `conversational`.
- Heredadas del modelo base Ministral-8B-Instruct: razonamiento general, generación de código y matemáticas, sin datos específicos de rendimiento publicado para esta iteración.
- Formato de conversación instruct con plantilla `messages` (el mismo esquema usado en el dataset de entrenamiento).
- No hay evidencia publicada de soporte de tool calling, function calling, modo de razonamiento explícito, visión ni audio en esta iteración; el tag `conversational` es el único indicio de comportamiento de diálogo.
- Capacidades multilingües: no evaluadas; el fine-tuning declara español como idioma objetivo.

## Casos de uso

- **Asistencia en consultas sobre legislación y boletines oficiales**: el modelo se ajustó con datos del dominio BOE, por lo que puede usarse como primer filtro en sistemas de preguntas y respuestas sobre normativa, siempre con verificación contra la fuente oficial.
- **Redacción de borradores administrativos**: generación de esquemas, instancias y comunicaciones con registro jurídico en español, partiendo de plantillas conversacionales.
- **Normalización y resumen de documentos legales**: resúmenes de exposiciones de motivos, disposiciones y anexos en español, útil como paso previo a un pipeline de indexación.
- **Chatbot conversacional para despachos o portales jurídicos**: gestión de conversaciones multi-turno en español con el modelo servido vía TGI o vLLM en un endpoint compatible.
- **Etiquetado y clasificación asistida de documentos**: clasificación de textos legales en categorías temáticas mediante prompts de instrucción, usando la base instruct 8B.
- **Generación de borradores en pipelines internos de documentación**: producción de fichas explicativas o resúmenes de expedientes integrada en procesos de CI de contenido, sin requisitos de latencia estrictos.
- **Investigación sobre ajuste de dominio con bucles LoRA encadenados**: el repo documenta el método (LoRA en GPU dedicadas + fusión en CPU), por lo que puede servir como referencia de metodología para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección "Evals" vacía ("sin eval registrado todavía"), y no hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones legales en español comparables.

## Requisitos de hardware

- **VRAM para inferencia en fp16/bf16**: aproximadamente 16 GB solo para los pesos (8,02B × 2 bytes), más overhead de activaciones y KV cache; unos 18–22 GB para secuencias moderadas. En cuantización de 8 bits rondaría 9–10 GB, y en 4 bits 5,5–6 GB, siempre mediante conversión a GGUF/AWQ con herramientas externas, ya que el repo solo ofrece safetensors.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S o A10G en servidor; en consumer, las RTX 4090 (24 GB) y RTX 3090 (24 GB) permiten fp16 con margen razonable.
- **¿Cabe en consumer GPU?** Sí en GPUs de 24 GB en fp16; en tarjetas de 12–16 GB únicamente con cuantización de 8 o 4 bits, cuantización que el autor no proporciona.
- **Opciones de despliegue**: transformers (uso documentado en la model card), text-generation-inference y endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`); vLLM y llama.cpp/Ollama serían aplicables pero no se mencionan en la documentación del repo.
- **Latencia y throughput**: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Evaluations publicadas | Estado |
|---|---|---|---|---|---|
| BOE-SHEL-ministral-21-merged-v1 | 8,02B | No disponible | MIT | No | Iteración experimental, 0 descargas, sin evals |
| Ministral-8B-Instruct-2410 (base) | ~8B | No disponible en la info proporcionada | No disponible en la info proporcionada | Sí, publicadas por Mistral AI en su model card (no reproducidas aquí) | Modelo instruct multilingüe de Mistral AI |
| Otros ajustes legales en español sobre bases 7–8B | No disponible | No disponible | No disponible | No disponible | No hay modelos comparables identificados en la informacion proporcionada |

La comparativa cuantitativa con alternativas no es posible por falta de datos de evaluación. Los disponibles son, para esta iteración, prácticamente nulos; el comparador natural es la base Ministral-8B-Instruct-2410, cuya model card oficial debería consultarse para benchmarks y contexto.

## Limitaciones y advertencias

- **Sin evaluaciones**: no existe ningún benchmark ni evaluación de calidad publicada; no hay evidencia objetiva de que el fine-tuning mejore el rendimiento en el dominio legal ni de que no lo degrade.
- **Dataset privado y no reproducible**: el autor indica que los datos de entrenamiento no se publican, lo que impide auditar la procedencia, la licencia de las fuentes y posibles sesgos.
- **Riesgo de alucinación jurídica**: al ser un modelo generativo de 8B sin retrieval integrado, puede citar artículos, fechas o disposiciones inventadas; en cualquier uso legal en producción debe combinarse con recuperación documental y verificación humana.
- **Licencia MIT**: permite uso comercial y modificaciones sin condiciones de atribución más allá del aviso de copyright, pero conviene verificar la licencia de la base Ministral-8B-Instruct-2410, cuyos términos deben respetarse al redistribuir el derivado.
- **Sesgos**: heredados del modelo base y de los datos privados de ajuste; no evaluados.
- **Idioma**: el ajuste se orienta al español; el comportamiento en otros idiomas no está medido.
- **Madurez**: repositorio recién publicado (creado y actualizado el 2026-12-25), sin descargas ni likes, generado por un bucle automático con cadena de iteraciones; tratarlo como prototipo de investigación, no como modelo de producción.
- **Compatibilidad de plantillas**: no se documenta la plantilla exacta de chat del tokenizer tras el merge; conviene verificar el `chat_template` antes de servirlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-21-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/Ministral-8B-Instruct-2410
- No se encuentran más enlaces (paper, blog ni demo) en la informacion proporcionada.
