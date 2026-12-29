# asoba/nehanda-v4.2-27b-GGUF

## Resumen

Nehanda-v4.2-27b-GGUF es la exportación cuantizada en formato GGUF del modelo base asoba/nehanda-v4.3-27B, un modelo de lenguaje causal de 27.320.697.856 parámetros (no MoE) especializado en síntesis anclada en evidencia (*evidence-grounded synthesis*). Lo desarrolla el usuario asoba y está pensado para ejecutarse en local mediante llama.cpp y aplicaciones compatibles, así como para servirse a través de una API compatible con OpenAI. El modelo base deriva de huihui-ai/Huihui-Qwen3.8-27B-abliterated mediante un currículo QLoRA de cinco etapas (SFT + DPO), con adaptadores fusionados.

La propuesta central del modelo es la disciplina epistémica: corrige premisas falsas o no respaldadas antes de responder, separa lo conocido, lo inferido y lo desconocido, y evita inventar hechos, citas, fechas o estadísticas. Adicionalmente, sintetiza registros de fuentes con ponderación de credibilidad, conserva los conflictos sin resolver entre fuentes y cita los títulos en línea entre corchetes. Esto lo orienta a tareas de síntesis documental y RAG, no a generación creativa generalista.

Es relevante ahora porque el repositorio GGUF (65,8 GB) permite el despliegue en una sola GPU de estación de trabajo o máquina con memoria unificada, con etiquetas de cuantización Q4_K_M y Q3_K_L, y bajo licencia Apache 2.0 con alineación alineada a "soberanía" local (base abliterada para eliminar comportamientos de rechazo heredados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model, Transformer (base Qwen3.8-27B abliterated, adaptadores QLoRA fusionados); exportación GGUF texto solo |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento: 2.048 tokens (etapas 1, 2, 5) y 4.096 tokens (etapas 3, 4); contexto de servicio recomendado: 8.192 tokens con `-c` (equivale a entradas de fuentes más 1.024 tokens de respuesta) |
| Tipos de cuantizacion | Q4_K_M (K-quant 4 bits) y Q3_K_L (según etiquetas); archivos exactos en la pestaña Files del repo |
| Idiomas soportados | No disponible (metadatos de idiomas no disponibles en la información proporcionada) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (generado con `save_pretrained_gguf(..., "q4_k_m")` de Unsloth); pesos completos 16-bit en el repo base |

## Arquitectura y entrenamiento

Se trata de un modelo transformer causal de 27B parámetros, no MoE, derivado de huihui-ai/Huihui-Qwen3.8-27B-abliterated. Sobre esa base se aplicó un currículo QLoRA de cinco etapas con SFT y DPO, fusionando los adaptadores en un checkpoint fusionado de 16 bits. El entrenamiento utilizó secuencias de hasta 2.048 tokens en las etapas 1, 2 y 5, y hasta 4.096 tokens en las etapas 3 y 4. La conversión a GGUF se hizo desde el checkpoint fusionado 16-bit con Unsloth.

La innovación destacada no es arquitectónica sino de comportamiento: disciplina epistémica y síntesis RAG ponderada por credibilidad, con instrucciones de corrección de premisas falsas y preservación de conflictos entre fuentes. El formato de entrenamiento es texto plano `### Task / ### Response`, sin plantilla de chat ni token BOS, y la exportación es solo texto (sin proyector de visión). La base abliterada se eligió explícitamente para que el comportamiento de rechazo heredado del desarrollador original no restrinja la investigación.

## Capacidades

- Generación de texto en formato `### Task / ### Response` y mediante API de completions (Chat Completions disponible con `--jinja` y `--chat-template-kwargs '{"enable_thinking": false}'`).
- Disciplina epistémica: corrección de premisas falsas o no respaldadas antes de responder y distinción explícita entre conocimiento, inferencia y desconocimiento.
- Síntesis RAG ponderada por credibilidad: prioriza evidencia de mayor credibilidad sobre priors débiles y conserva conflictos entre fuentes.
- Citación de títulos de fuentes en línea entre corchetes.
- Prototipo de razonamiento multi-paso sobre registros de fuentes ordenados (sin modo thinking activado por defecto; se desactiva explícitamente en el quickstart).
- Soporte de tool calling y agentes: no disponible en la información proporcionada (el repositorio está etiquetado como `endpoints_compatible` y `conversational`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Exportación únicamente de texto; sin visión ni audio.

## Casos de uso

- Síntesis de investigación profunda: introducir fuentes ordenadas (noticias, resúmenes económicos) y obtener una tesis factual que pondere credibilidad y cite títulos, usando el formato `### Task / ### Response` entrenado.
- Corrección de premisas en asistencia técnica o científica: el modelo debe identificar y corregir afirmaciones erróneas del usuario antes de responder, útil en revisión de borradores o documentación interna.
- Pipelines RAG con conflictos explícitos: para dominios donde fuentes discrepantes deben reportarse simultáneamente con sus pesos de credibilidad (regulatorio, financiero), en lugar de un único resumen.
- Despliegue local soberano vía llama-server: servidor OpenAI-compatible en 127.0.0.1 con offload total `-ngl 99`, apto para operadores que requieren que los datos no salgan de su máquina.
- Asistencia de redacción epistémica en entornos de investigación: plantillas que piden separar lo conocido de lo inferido y lo desconocido, por ejemplo en informes de evaluación de evidencia.
- Integración con LM Studio, Jan u Ollama (`ollama run hf.co/asoba/nehanda-v4.3-GGUF:Q4_K_M`) para prototipado local y demos de escritorio.

## Benchmarks y rendimiento

Solo se reporta evaluación del checkpoint base fusionado 16-bit (asoba/nehanda-v4.3-27B), no de las cuantizaciones GGUF Q4_K_M ni Q3_K_L, conforme a la nota del autor:

| Benchmark | Resultado | Notas |
|---|---|---|
| google/FACTS-grounding-public | 87,21 % (750 / 860), mayoría de 3 jueces | Mejora de +5,00 pp sobre Nehanda v3.1 (82,21 %) |
| Desglose jueces (FACTS) | gemini-3.5-flash-lite 95,93 %, gpt-4o-mini 73,60 %, claude-sonnet-5 63,72 % | 48,49 % unánime |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los resultados anteriores corresponden al modelo 16-bit base y no se han evaluado en las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada: el repo pesa 65,8 GB en total con varias cuantizaciones; Q4_K_M (4-bit K-quant) debe caber en una GPU de estación de trabajo o máquina con memoria unificada; Q3_K_L ocupa menos.
- GPU recomendadas: no se indican modelos concretos en la información proporcionada; el quickstart usa `-ngl 99` para descargar todas las capas a la GPU y recomienda bajarlo si es falta VRAM.
- Consumer GPU: no confirmado; 27B en Q4_K_M puede exceder la VRAM de GPUs de consumo convencionales, por lo que conviene memoria unificada o GPU de estación de trabajo.
- Despliegue: llama.cpp (llama-server, llama-cli), LM Studio, Jan, Ollama (`huggingface.co/asoba/nehanda-v4.3-GGUF:Q4_K_M`), y API OpenAI-compatible con servidor local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento FACTS Grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nehanda-v4.2-27b-GGUF | 27,32 B | Entrenamiento 2k/4k; servicio recomendado 8k | No evaluado en GGUF (base 16-bit: 87,21 %) | Apache 2.0 | Hugging Face, llama.cpp |
| Nehanda-v4.3-27B (base 16-bit) | 27 B | Entrenamiento 2k/4k | 87,21 % | Apache 2.0 | Hugging Face, Transformers/vLLM |
| Nehanda v3.1 | No disponible | No disponible | 82,21 % | No disponible | No disponible |

Alternativas externas de la misma categoría (27B, síntesis con grounding): no disponibles en la información proporcionada. La comparativa se limita al linaje Nehanda y su versión anterior.

## Limitaciones y advertencias

- Las evaluaciones de FACTS Grounding corresponden al checkpoint 16-bit base y no a las cuantizaciones Q4_K_M/Q3_K_L; el rendimiento real en GGUF no está verificado.
- El modelo fue entrenado con secuencias de hasta 4.096 tokens; ampliar el contexto en servicio más allá de ese rango no está validado.
- El formato de entrenamiento es `### Task / ### Response` sin plantilla de chat ni BOS; usar Chat Completions sin la configuración adecuada puede degradar el comportamiento.
- Base "abliterada": la eliminación de comportamientos de rechazo puede incrementar la generación de contenido sensible; no hay evaluación de seguridad publicada en la información disponible.
- Riesgo de alucinación inherente a modelos causales; aunque el modelo está diseñado para evitar invención de hechos, citas, fechas o estadísticas, no hay métricas de calibración en GGUF.
- Idiomas soportados no disponibles; el prompt de sistema y el formato son en inglés, y no hay evaluación multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero las responsabilidades sobre la base abliterada y sus datos de origen deben revisarse en el repo original.
- Diseñado para evidencia textual en inglés ordenada; no soporta visión, audio ni proyector multimodal.
- Dependencia de llama.cpp relativamente reciente; usar builds antiguas puede romper el chat template o los argumentos de kwargs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asoba/nehanda-v4.2-27b-GGUF
- Modelo base: https://huggingface.co/asoba/nehanda-v4.3-27B
- Base abliterada de origen: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Homepage: https://asoba.co
- Substack: https://asobapowerbrief.substack.com/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmark base: google/FACTS-grounding-public
