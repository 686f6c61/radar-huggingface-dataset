# jasonjimnz/BOE-SHEL-minicpm5-24-merged-v1

## Resumen

BOE-SHEL-minicpm5-24-merged-v1 es un ajuste fino (fine-tune) de tipo LoRA fusionado sobre el modelo base jasonjimnz/MiniCPM5-2B, desarrollado por el usuario jasonjimnz dentro de un bucle automatizado de entrenamiento denominado BOE-SHEL. El modelo está orientado a generación de texto en el ámbito legal en español, según las etiquetas de la model card (instruct, legal, es, lora-merged). Se trata de la iteración 2 de la temática 24 de la línea minicpm5, donde cada iteración entrena sobre el resultado fusionado de la anterior.

El modelo cuenta con 2.516.756.480 parámetros (aproximadamente 2,5 mil millones) y se distribuye en formato safetensors completos, con un tamaño de repositorio de 5,0 GB. La licencia es MIT. No se han publicado evaluaciones (evals) ni detalles sobre la longitud de contexto, la composición del dataset o los idiomas soportados más allá de la etiqueta "es".

Su relevancia actual es limitada pero ilustrativa: representa un ejemplo de pipeline de ajuste fino automatizado y encadenado sobre un modelo pequeño, con foco en dominio legal español, aunque carece de documentación técnica y de benchmarks que permitan evaluar su calidad de forma objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de MiniCPM5-2B; detalles de arquitectura del base no disponibles) |
| Parametros totales | 2.516.756.480 (~2,5 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | Español (etiqueta "es"); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune con LoRA fusionado (`merge_and_unload` mediante PEFT, ejecutado en CPU) sobre el checkpoint base jasonjimnz/MiniCPM5-2B. La arquitectura subyacente es la del modelo MiniCPM5-2B, un transformer de aproximadamente 2,5 mil millones de parámetros; no se proporcionan detalles adicionales sobre número de capas, dimensiones de atención o mecanismos específicos (atención lineal, decodificación especulativa, etc.) en la información disponible.

El entrenamiento se realizó con LoRA sobre GPUs dedicadas ("Nan dedicated GPUs") usando un dataset en formato JSONL con estructura `messages`. Los datos de entrenamiento son privados y no se publican; provienen de un sub-dataset generado del tema 24 dentro del bucle BOE-SHEL, almacenado en RustFS. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El checkpoint de esta iteración es `ckpt-minicpm5-24-it1`, y el modelo se publicó automáticamente mediante el script `train/chain.py` el 2026-12-27.

## Capacidades

- Generación de texto conversacional en modo instruct, según las etiquetas de la model card.
- Especialización declarada en dominio legal en español (etiquetas "legal" y "es").
- Formato conversacional compatible con plantillas de mensajes (`messages`), orientado a diálogo multi-turno.
- Compatibilidad con la librería transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo se declara español; no hay información sobre otros idiomas.

## Casos de uso

- Consulta de normativa legal española: el modelo puede emplearse para responder preguntas sobre legislación y boletines oficiales en español, aprovechando su ajuste en dominio legal, aunque sin garantía de exactitud factual.
- Asistencia en redacción de textos jurídicos: generación de borradores de escritos, cláusulas o resúmenes de documentos legales en español, como punto de partida para revisión humana.
- Clasificación y resumen de documentos legales: procesamiento de textos del BOE o expedientes para obtener resúmenes o extraer información estructurada, dado su entrenamiento en el dominio.
- Prototipado de asistentes conversacionales legales: integración en demos o pruebas de concepto de chatbots especializados en derecho español, con la ventaja de su tamaño reducido (2,5 B) para despliegue en hardware modesto.
- Fine-tuning adicional en cadena: al ser un modelo fusionado y de licencia MIT, puede servir como base para nuevas iteraciones LoRA dentro de pipelines de entrenamiento automatizados como BOE-SHEL.
- Investigación sobre pipelines de ajuste fino encadenado: útil como caso de estudio de entrenamiento iterativo con LoRA y fusión automática de pesos, con trazabilidad de linaje (base original, checkpoint, método).
- Evaluación de modelos pequeños en dominio específico: punto de partida para comparar el efecto de fine-tunes LoRA en modelos de ~2,5 B frente a modelos base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "_(sin eval registrado todavía)_".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5-6 GB para los pesos (2,5 B parámetros) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3-4 GB; en 4 bits: aproximadamente 2-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer con 8 GB o más en fp16, y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (soportado oficialmente), text-generation-inference (tag `text-generation-inference`), vLLM (mencionado en la model card como entorno de inferencia usado durante el desarrollo), llama.cpp/Ollama no confirmados al no publicarse pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-24-merged-v1 | ~2,5 B | No disponible | MIT | Hugging Face (0 descargas, 0 likes) | Fine-tune LoRA legal en español; sin evals |
| MiniCPM5-2B (base) | ~2,5 B | No disponible | No disponible en la información | Hugging Face (jasonjimnz/MiniCPM5-2B) | Modelo base del fine-tune; sin datos de rendimiento en la información |
| Alternativas de ~2-3 B (p. ej. Qwen2.5-3B, Llama-3.2-3B) | ~3 B | 32K-128K (según modelo) | Apache 2.0 / Llama Community License | Ampliamente disponibles | Modelos generalistas con benchmarks publicados; no especializados en legal español |

No se dispone de datos de benchmarks del modelo que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de evaluaciones publicadas: no hay benchmarks que respalden la calidad del ajuste en dominio legal.
- Dataset de entrenamiento privado y no documentado: no se conoce su composición, tamaño ni posible presencia de sesgos.
- Riesgo de alucinación elevado en dominio legal: un modelo de 2,5 B ajustado sin verificación factual puede generar citas normativas o referencias inexactas; no debe usarse como fuente de verdad jurídica.
- Longitud de contexto desconocida: no se puede garantizar el manejo de documentos legales largos.
- Soporte multilingüe no confirmado más allá del español.
- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Aunque la licencia es MIT (permite uso comercial), la procedencia y licencia del modelo base MiniCPM5-2B no se detallan en la información disponible, lo que conviene verificar antes de uso comercial.
- Publicado automáticamente por un bucle de entrenamiento, sin revisión humana documentada.
- No se han publicado pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-24-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
