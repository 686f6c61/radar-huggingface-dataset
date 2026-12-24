# jasonjimnz/BOE-SHEL-minicpm5-06-merged-v1

## Resumen

BOE-SHEL-minicpm5-06-merged-v1 es un modelo de generación de texto de tipo instructivo orientado al ámbito legal en español, publicado por el usuario jasonjimnz bajo licencia MIT. Se trata de un fine-tune mediante LoRA del modelo base jasonjimnz/MiniCPM5-2B, cuyos adaptadores ya han sido fusionados (merge_and_unload de PEFT) para producir un conjunto completo de pesos en safetensors. La iteración corresponde a la segunda vuelta (it2) de la cadena de entrenamiento de la línea minicpm5 temática 06, sobre el checkpoint acumulado de la iteración anterior.

El modelo resuelve el problema de disponer de un LM pequeño (aproximadamente 2.516 millones de parámetros) especializado en dominio legal español, lo que permite inferencia económica en GPUs de consumo o en despliegues en servidores modestos con vLLM o TGI. Es relevante ahora porque la fusión de LoRA sobre un base compacto reduce costes de ajuste y facilita iteraciones rápidas en cadenas de entrenamiento continuas, además de ofrecer compatibilidad con el ecosistema transformers y text-generation-inference (tag endpoints_compatible).

No obstante, la model card es mínima: no se publican datos sobre composición del dataset, benchmarks ni idiomas soportados formalmente, y el propio autor declara que no hay eval registrado. La ficha refleja estos vacíos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia MiniCPM5); etiqueta llama en metadatos Hub |
| Parametros totales | 2.516.756.480 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; compatible presumiblemente con las de la familia base (no confirmado) |
| Idiomas soportados | no disponible (etiqueta es sugiere foco en español) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 5.0 GB |
| Modelo base | jasonjimnz/MiniCPM5-2B |
| Metodo de ajuste | LoRA fusionado (merge_and_unload, PEFT, CPU) |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base MiniCPM5-2B, un transformer causal de aproximadamente 2.5B parámetros (etiquetado como llama en los metadatos del Hub, probablemente por compatibilidad con la librería). El ajuste se realizó con LoRA sobre GPUs dedicadas ("Nan dedicated GPUs") usando ficheros JSONL con campo messages, es decir, formato conversacional instructivo. Posteriormente se aplicó merge_and_unload de PEFT para integrar los adaptadores en los pesos base y publicar safetensors completos.

El dataset de entrenamiento es privado: la model card indica que se generó un sub-dataset específico del tema (BOE-SHEL, temática 06) en RustFS y que no se publica, remitiendo al ledger BOE-SHEL del loop de entrenamiento. La cadena entrena cada iteración sobre el merged de la anterior (chain de fine-tunes), lo que permite acumular ajustes sin reiniciar desde el base. No se documenta el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT adicionales; tampoco se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato instruct (pipeline text-generation, tag conversations).
- Especialización declarada en dominio legal español (tags `legal`, `es`, `boe-shel`).
- Ajuste instructivo mediante JSONL con campos messages, lo que sugiere soporte de diálogo multi-turno.
- Compatible con text-generation-inference y endpoints del Hub (`endpoints_compatible`).
- Licencia MIT que permite uso comercial, modificación y redistribución.
- No se documentan capacidades de visión, audio, tool calling, function calling, agentes ni modo de razonamiento (`thinking`). No disponible.
- Capacidades multilingües: no disponible; la etiqueta `es` apunta a foco principal en español.

## Casos de uso

- Resumen de documentos legales del BOE: el modelo, entrenado sobre temática legal española, puede recibir fragmentos de disposiciones y devolver resúmenes estructurados en español con la nomenclatura administrativa correcta.
- Asistencia en consultas sobre normativa: integrado como chatbot conversacional en una web de despacho o gestoría, aprovechando el ajuste instruct y el foco en español para respuestas de dominio acotado.
- Clasificación y etiquetado de expedientes: usar prompts instructivos para asignar categorías temáticas (BOE-SHEL, temática 06) a piezas documentales en pipelines internos de back-office legal.
- Redacción de borradores de escritos administrativos: generación asistida de plantillas y párrafos estándar a partir de hechos aportados por el usuario, con validación humana posterior.
- Extracción de información de resoluciones: preguntas y respuestas sobre cláusulas concretas (fechas, órganos, cuantías) dentro de documentos legales, útil para bases de conocimiento internas.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~2.5B parámetros y pesos safetensors, puede servirse con vLLM o TGI en una GPU única para prototipos internos de asistentes legales en español.
- Ajuste iterativo: servir como base consolidada para nuevas rondas de LoRA en la cadena BOE-SHEL, ya que el repo está preparado para trainer sobre el merged actual.
- Evaluación interna de dominio: emplearse como generador de respuestas de referencia en tareas de benchmarking privadas de derecho español, aunque el propio autor no ha publicado evals.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "(sin eval registrado todavía)" para esta iteración, y no se ofrecen métricas de MMLU, HumanEval, GSM8K ni comparaciones con la familia base.

## Requisitos de hardware

- VRAM estimada para inferencia: por el tamaño de parámetros (2.5B), en FP16/BF16 el peso ocupa ~5 GB; en cuantización 8-bit ~2.5 GB y en 4-bit ~1.3 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: una NVIDIA RTX 4090 (24 GB) o RTX 3090 (24 GB) ejecuta el modelo holgadamente en BF16 con margen para KV cache; A100 40GB/80GB y H100 son sobredimensionadas salvo para alto throughput o despliegues multiusuario.
- Cabe en GPUs de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 3060 12GB con cuantización 4-bit.
- Opciones de despliegue: vLLM (mencionado en la model card en el contexto del entrenamiento), text-generation-inference (tag endpoints_compatible), transformers con AutoModelForCausalLM, y presumiblemente llama.cpp/Ollama si se generan GGUF del base MiniCPM5 (no confirmado en esta ficha).
- Latencia y throughput: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-06-merged-v1 | 2.52B | no disponible | Legal español (BOE-SHEL) | MIT | LoRA mergeado sobre MiniCPM5-2B, sin evals |
| jasonjimnz/MiniCPM5-2B (base) | ~2B (según nombre) | no disponible | Generalista instructivo | no disponible | Modelo base del que deriva; la ficha del base no se ha consultado |
| Modelos instructivos generalistas de ~3B en español | ~3B | variable por modelo | Generalista | variable | Comparativa de referencia; datos concretos no disponibles |

No se dispone de información suficiente para comparar benchmarks ni rendimiento efectivo frente a alternativas; la lista destaca únicamente las relaciones estructurales conocidas.

## Limitaciones y advertencias

- Riesgo de alucinación propio de un modelo de ~2.5B ajustado con datos privados y sin evals: no se han publicado evaluaciones que cuantifiquen su fiabilidad en generación legal.
- Sesgos y cobertura del dataset desconocidos: el dataset es privado y no se describe su composición, sesgo geográfico ni antigüedad de las fuentes normativas, lo que puede producir respuestas desactualizadas o sesgadas.
- Sin información confirmada sobre longitud de contexto: aunque la familia MiniCPM suele soportar contextos medios, esta ficha no lo verifica.
- Idiomas: la ficha no enumera idiomas oficialmente; la etiqueta `es` sugiere foco en español, pero el rendimiento en otros idiomas es no disponible.
- Capacidades ausentes: no se documenta tool calling, function calling, razonamiento multi-paso, visión ni audio.
- Licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base MiniCPM5-2B para confirmar compatibilidad de licencias (no disponible en la ficha).
- El modelo se ha publicado automáticamente por un loop de entrenamiento (train/chain.py) con iteraciones encadenadas; la reproducibilidad de las cadenas de ajuste no está garantizada.
- Descargas y likes en cero en el momento de redactar la ficha; el modelo no ha sido validado por la comunidad.
- Tamaño del repo (5.0 GB) coherente con pesos FP16/GI de ~2.5B, pero indica un despliegue en producción con suficiente ancho de banda de descarga.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-06-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
