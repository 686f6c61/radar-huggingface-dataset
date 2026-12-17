# mangaba-ai/Mangaba-Trabalhista-v6-LoRA

## Resumen

Mangaba-Trabalhista-v6-LoRA es un adaptador LoRA de PEFT desarrollado por mangaba-ai que especializa el modelo base mangaba-titan (Qwen3.6-35B-A3B, Apache 2.0) en derecho laboral brasileño, cubriendo la CLT y la legislación trabajista vigente. El adaptador se sirve sobre el propio modelo base sin necesidad de cargar un segundo modelo en GPU, y se selecciona por petición mediante el mecanismo de módulos LoRA de vLLM.

El adaptador se entrenó con 4.842 pares pregunta-respuesta del subconjunto `trabalhista` del dataset Mangaba-Leis-QA (4,8 millones de tokens, 1 época, 74 pasos), con rango LoRA 16, alpha 32 y dropout 0,05, aplicado a las capas de atención, atención lineal y al experto compartido del MoE del modelo base. El autor reporta una mejora en la evaluación interna de 60 preguntas: 95% de respuestas con contenido ≥ 4 frente al 82% del sistema de producción con búsqueda jurídica afinada, y una nota media de 4,83 frente a 4,47.

Su relevancia radica en que demuestra un patrón de especialización legal de bajo coste (adaptador de ~0,1 GB sobre un MoE de 35B con 3B activos) desplegable en producción con vLLM, manteniendo una caída de rendimiento moderada (87 tokens/s frente a 103 tokens/s sin adaptador en DGX Spark con un usuario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE Qwen3.6-35B-A3B |
| Parametros totales | No disponible (adaptador LoRA; modelo base 35B) |
| Parametros activos | No disponible (modelo base: 3B activos, según nomenclatura A3B) |
| Longitud de contexto | No disponible (entrenamiento con secuencias de hasta 3.072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | 16 (alpha 32, dropout 0,05) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0,05 aplicado sobre las capas de atención, atención lineal y el experto compartido del MoE del modelo base mangaba-titan (Qwen3.6-35B-A3B). Este diseño permite servir el especialista como un módulo LoRA adicional en vLLM (`--enable-lora --max-lora-rank 16`) sin duplicar el modelo base en memoria de GPU, seleccionándolo por petición con `"model": "trabalhista"`.

El entrenamiento utilizó 4.842 pares pregunta-respuesta del subconjunto `trabalhista` del dataset Mangaba-Leis-QA, equivalentes a 4,8 millones de tokens, durante 1 época y 74 pasos, con optimizador AdamW y tasa de aprendizaje 1e-4, sobre secuencias de hasta 3.072 tokens. El entrenamiento se realizó en una DGX Spark durante las madrugadas del 16 y 17 de diciembre de 2026. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto especializada en derecho laboral brasileño (CLT y legislación trabajista vigente).
- Respuesta a preguntas sobre artículos de la legislación laboral, con capacidad de citar el artículo correcto (95% de acierto en la evaluación interna).
- Integración con pipelines de recuperación aumentada (RAG) mediante los modelos Mangaba-Embed-Juridico y Mangaba-Rerank-Juridico, con los que el autor reporta mejores resultados cuando los fragmentos de ley se incluyen en el prompt.
- Servido como módulo LoRA seleccionable por petición en vLLM, lo que permite alternar entre el modelo base generalista y el especialista laboral sin recargar pesos.
- Capacidades heredadas del modelo base (razonamiento, código, tool calling, agentes, multilingüismo) no están documentadas específicamente para el adaptador en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención de consultas laborales en portugués: el adaptador responde preguntas sobre derechos del trabajador (vacaciones, horas extra, rescisión, FGTS) citando el artículo de la CLT correspondiente, con una tasa de acierto de cita del 95% en la evaluación interna.
- Asistencia a departamentos de recursos humanos: integrado en un chatbot interno con RAG sobre la legislación vigente, permite resolver dudas sobre convenios, jornadas y licencias sin depender de un modelo generalista.
- Generación de borradores de documentos laborales: contratos, notificaciones y comunicados internos redactados con terminología jurídica brasileña correcta, revisables posteriormente por un abogado.
- Sistemas de RAG jurídico: combinado con Mangaba-Embed-Juridico y Mangaba-Rerank-Juridico, el adaptador sintetiza los fragmentos de ley recuperados en respuestas citadas, un patrón habitual en asistentes legales de producción.
- Clasificación y triaje de consultas legales: al servirse como módulo LoRA seleccionable por petición en vLLM, permite enrutar solo las consultas laborales al especialista y el resto al modelo base generalista, optimizando coste y latencia.
- Soporte a despachos y asesorías: primera línea de respuesta a clientes con citas normativas, dejando la revisión final a un profesional, tal como advierte el propio autor ("no sustituye orientación de abogado").
- Evaluación y benchmarking interno de especialización legal: el adaptador sirve como referencia reproducible de un pipeline LoRA sobre MoE con dataset propio (Mangaba-Leis-QA) para equipos que quieran replicar el método en otras ramas del derecho.

## Benchmarks y rendimiento

Evaluación interna del autor sobre 60 preguntas de test sobre artículos de la legislación laboral, con respuesta de referencia y juicio por mangaba-titan (nota de 1 a 5 para el contenido):

| Sistema | Contenido ≥ 4 | Nota media | Cita el artículo correcto |
|---|---|---|---|
| Producción (titan + búsqueda jurídica afinada) | 82% | 4,47 | 97% |
| Trabajista v6 (este adaptador) | 95% | 4,83 | 95% |

Rendimiento de inferencia (DGX Spark, 1 usuario): 87 tokens/s con el adaptador y 103 tokens/s sin él.

Advertencia del autor: en esta ronda el v6 recibió los 6 fragmentos de ley ya recuperados para cada pregunta, mientras que el sistema de producción usó su propia búsqueda; la prueba del v6 con la búsqueda real estaba programada para la madrugada del 18/12/2026 y su resultado se añadiría a la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,1 GB en disco; el requisito real de VRAM viene determinado por el modelo base Qwen3.6-35B-A3B (35B parámetros totales, 3B activos).
- VRAM estimada para el modelo base: no disponible en la información proporcionada; por el tamaño del modelo (35B), no cabe en GPUs de consumo con cuantización estándar de 16 bits.
- GPU recomendadas: el autor reporta entrenamiento y servicio en DGX Spark. No se especifican otras GPU recomendadas en la información disponible.
- Despliegue: vLLM con soporte LoRA, mediante `vllm serve <modelo-base> --enable-lora --max-lora-rank 16 --lora-modules trabalhista=mangaba-ai/Mangaba-Trabalhista-v6-LoRA`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 87 tokens/s con el adaptador frente a 103 tokens/s sin él, medidos en DGX Spark con un usuario (caída aproximada del 15% en throughput por el coste del LoRA).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables (adaptadores LoRA legales en portugués u otros especialistas jurídicos) en la información proporcionada. Como referencia del modelo base, el adaptador se apoya en Qwen3.6-35B-A3B (Apache 2.0), un MoE de 35B parámetros totales y 3B activos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mangaba-Trabalhista-v6-LoRA | Adaptador LoRA sobre 35B-A3B | No disponible | Apache 2.0 | Hugging Face (PEFT) |
| Modelo base Qwen3.6-35B-A3B | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face |
| Otros especialistas legales en portugués | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente que el modelo no sustituye la orientación de un abogado; los borradores y respuestas deben revisarse por un profesional antes de usarse en contextos reales.
- La evaluación reportada (95% contenido ≥ 4, nota media 4,83) se realizó con los 6 fragmentos de ley ya recuperados por pregunta, no con la búsqueda real del sistema de producción; el resultado con la búsqueda real estaba pendiente en el momento de publicar la model card.
- La tasa de citación correcta del artículo es del 95%, inferior al 97% del sistema de producción con búsqueda afinada, por lo que persiste un 5% de citas incorrectas en la evaluación interna.
- Solo se declara soporte de portugués (pt); no hay información sobre otros idiomas.
- Riesgo de alucinación no cuantificado fuera del conjunto de 60 preguntas de evaluación; no se documentan sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen3.6-35B-A3B) también es Apache 2.0 según la model card; no se detallan restricciones adicionales.
- El adaptador requiere vLLM con soporte LoRA y el modelo base cargado; no se documentan alternativas de despliegue (llama.cpp, Ollama, TGI).
- No se documentan requisitos de VRAM ni GPU de consumo compatibles; el despliegue reportado usa DGX Spark.
- La ficha se basa en la información de la model card del autor; no hay resultados de benchmarks estándar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Trabalhista-v6-LoRA
- Dataset Mangaba-Leis-QA: https://huggingface.co/datasets/mangaba-ai/Mangaba-Leis-QA
- Mangaba-Embed-Juridico: https://huggingface.co/mangaba-ai/Mangaba-Embed-Juridico
- Mangaba-Rerank-Juridico: https://huggingface.co/mangaba-ai/Mangaba-Rerank-Juridico
