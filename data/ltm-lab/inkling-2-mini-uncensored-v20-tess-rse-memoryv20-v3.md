# LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-MemoryV20-v3

## Resumen

Inkling-2-Mini-Uncensored-V20-Tess-RSE-MemoryV20-v3 es un modelo multimodal de tipo image-text-to-text desarrollado por LTM-Lab, construido sobre una arquitectura MoE (mixture of experts) con un total de 26.715.940.847 parametros reales segun los pesos en safetensors. Se presenta como la variante "Loop-3 default" de la familia V20-v3, compartiendo pesos bit a bit con la variante Loop5 pero configurada con una profundidad de bucle de 3 pasadas para reducir latencia y huella de KV-cache.

El rasgo diferencial del modelo es su sistema de memoria hibrida de doble canal (Channel A nativo + Channel B de archivo) con estados latentes portables en formato `.safetensors` de 4 MiB en FP16 u 8 MiB en FP32, que pueden persistirse en disco, recargarse entre sesiones y consultarse incluso despues de borrar los transcripts de conversacion. Esto lo orienta a escenarios de memoria a largo plazo y aprendizaje continuo.

El modelo se distribuye sin censura ("uncensored"), con ajuste DPO, soporte de decodificacion especulativa DSPARK, parser de tool calling propio y backend de servicio recomendado SGLang sobre GPUs Blackwell SM120. Su licencia es "other", lo que obliga a revisar los terminos antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con bucle recurrente (Loop-3 default, hasta 10 pasadas en runtime) y memoria hibrida nativa + archivo |
| Parametros totales | 26.715.940.847 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan evaluaciones hasta 32K en PersonaMem-32K) |
| Tipos de cuantizacion | 8-bit (tag modelopt); KV-cache FP8 E4M3 en servicio; pesos en bfloat16 |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | other |
| Formato de pesos | safetensors (custom_code, requiere transformers con codigo propio) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone MoE con un mecanismo de bucle recurrente controlado por `text_config.loop_config.num_passes`, fijado a 3 en este checkpoint (48 capas virtuales) frente a las 5 pasadas de la variante Loop5 (72 capas virtuales). Incluye un modulo MTP (multi-token prediction) con `target_layer_ids = [5, 23, 41, 48]` y soporte de decodificacion especulativa DSPARK con 8 tokens de borrador. El modelo incorpora ademas un sistema de memoria de doble canal: Channel A nativo (estado latente parametrico) y Channel B de archivo, con exportacion e importacion de estados `.safetensors` portables de 4 MiB FP16.

El entrenamiento incluye una fase de DPO (segun los tags) y una fase de memoria SFT orientada a los canales de memoria. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal declarada es la capacidad de persistir y recargar estados de memoria latente entre sesiones, permitiendo consultas sobre memoria incluso tras limpiar los transcripts, junto con la compatibilidad de decodificacion especulativa DSPARK y el uso de FP8 en KV-cache para reducir huella en servicio.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de memoria persistente entre sesiones.
- Procesamiento multimodal image-text-to-text (entrada de imagenes junto a texto).
- Memoria a largo plazo mediante estados latentes portables `.safetensors` (Channel A + Channel B) con API HTTP (`/v20/memory/add`).
- Tool calling y function calling mediante parser dedicado (`--tool-call-parser inkling2`).
- Razonamiento multi-paso con parser de razonamiento propio (`--reasoning-parser inkling`).
- Soporte de decodificacion especulativa DSPARK para acelerar inferencia.
- Capacidades multilingues en ingles, chino, japones y coreano.
- Modo sin censura (uncensored) tras ajuste DPO.
- Control de profundidad de bucle en runtime (`loop_num_passes` de 1 a 10) para equilibrar latencia y calidad.

## Casos de uso

- Asistentes con memoria persistente entre sesiones: el modelo puede guardar estados latentes de 4 MiB por banco de memoria y recargarlos en futuras conversaciones, util para asistentes personales que deben recordar preferencias del usuario sin conservar transcripts completos.
- Atencion al cliente multi-turno: la memoria hibrida permite mantener contexto de cliente a lo largo de interacciones y consultar historial incluso tras purgar conversaciones por privacidad.
- Analisis de imagenes con contexto conversacional: al ser image-text-to-text, sirve para soporte tecnico donde el usuario envia capturas o fotos y el modelo mantiene el hilo con memoria del caso.
- Agentes con razonamiento multi-paso y tool calling: integrable en pipelines de agentes mediante el parser `inkling2` y el parser de razonamiento, adecuado para automatizacion de tareas que requieren llamadas a herramientas.
- Investigacion en aprendizaje continuo: los estados latentes exportables permiten experimentar con actualizacion de memoria sin reentrenar, util en laboratorios que estudian memoria parametrica.
- Despliegue en produccion con SGLang: el stack recomendado (DSPARK, FP8 KV-cache, FA4) permite servir el modelo en GPUs Blackwell con latencia reducida frente a la variante Loop5.
- Evaluacion de sistemas de memoria: sirve como referencia para comparar arquitecturas de memoria hibrida frente a sistemas textuales o parametricos en benchmarks como MemBench o LongMemEval.

## Benchmarks y rendimiento

Los resultados publicados corresponden a los mismos pesos V20-v3 medidos con `loop_num_passes=5`, no con la configuracion por defecto de 3 pasadas de este checkpoint.

| Sistema | Tipo / Tamano | MemBench (0-10K) | PersonaMem-32K | LoCoMo (non-adv) | LongMemEval-S | Media 3-Bench | Media 4-Bench |
|---|---|---|---|---|---|---|---|
| MemOS-DS | Memoria textual (288B) | 78.38 | 67.06 | 85.65 | 83.20 | 77.03 | 78.57 |
| Inkling-2-Mini V20-v3 (Hibrida A+B) | Hibrida nativa+archivo (26B) | 79.04 | 69.61 | 63.05 | 55.40 | 70.57 | 66.78 |
| MemT-1.0-Pro | Estado parametrico 13M (554B) | 71.40 | 67.70 | 64.60 | no disponible | 67.90 | no disponible |
| DenseRAG-DS | Memoria textual (DeepSeek) | 69.30 | 59.42 | 58.31 | 69.40 | 62.34 | 64.11 |
| Inkling-2-Mini V20-v2 (Hibrida A+B) | Hibrida previa (26B) | 77.43 | 60.78 | 51.62 | 54.80 | 63.28 | 61.16 |
| MemT-1.0-Flash | Estado parametrico 336M (288B) | 73.48 | 61.63 | 65.13 | 37.20 | 66.75 | 59.36 |
| Graphiti-DS | Grafo textual (DeepSeek) | 49.58 | 53.65 | 66.69 | 57.00 | 56.64 | 56.73 |
| MemT-1.0-Nano | Estado parametrico 10M (36B) | 71.75 | 52.29 | 57.53 | 32.60 | 60.52 | 53.54 |
| Inkling-2-Mini V20-v3 (Latente puro B) | Estado parametrico 4 MiB (26B) | 41.81 (micro 49.88) | 58.23 | 13.12 | 15.60 | 37.72 | 32.19 |

Protocolo: servido con SGLang (imagen `lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v3-dspark-fp8kv`, DSPARK + SM120 FP8 KV + FA4), 0% de salidas vacias sobre 4.080 respuestas open-QA. MemBench y PersonaMem-32K con scoring MCQ determinista; LoCoMo (1.540 QA) y LongMemEval-S (500 QA) con `JUDGE_PROMPT` de OmniMemEval graduado por Codex `gpt-6-luna`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 26.7B parametros en bfloat16 los pesos ocupan aproximadamente 53 GB, y el repo ocupa 21.5 GB (probablemente pesos parciales o cuantizados). El tag 8-bit sugiere variantes de menor huella.
- GPU recomendadas: la model card apunta a RTX PRO 6000 / Blackwell SM120 para el stack SGLang con FP8 KV-cache y FA4; GPUs de gama数据中心 (A100, H100) no se mencionan explicitamente.
- Cabe en consumer GPU: no disponible; el tamano de pesos en bfloat16 supera la VRAM de GPUs consumer habituales salvo cuantizacion agresiva.
- Opciones de despliegue: SGLang (recomendado, imagen Docker `lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v3-dspark-fp8kv`), transformers con `custom_code`; llama.cpp, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles; la variante Loop-3 se presenta como de menor latencia y menor huella de KV-cache que Loop5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini V20-v3 (este) | 26.7B MoE | no disponible | Hibrida A+B + latente 4 MiB | other | Hugging Face (34 descargas) |
| Inkling-2-Mini V20-v3 Loop5 | 26.7B MoE (mismos pesos) | no disponible | Hibrida A+B + latente 4 MiB | other | Hugging Face |
| MemT-1.0-Pro | 554B (estado 13M) | no disponible | Parametrica | no disponible | Referencia en arXiv:2610.26825 |
| MemOS-DS | 288B | no disponible | Textual | no disponible | Referencia en arXiv:2610.26825 |

## Limitaciones y advertencias

- Licencia "other": es imprescindible revisar los terminos del autor antes de cualquier uso comercial; no se especifican restricciones concretas en la informacion disponible.
- Modelo sin censura (uncensored): puede generar contenido sensible o inapropiado; requiere filtros externos en produccion.
- Los benchmarks publicados se midieron con `loop_num_passes=5`, no con la configuracion por defecto de 3 pasadas de este checkpoint, por lo que el rendimiento real por defecto puede diferir.
- El canal latente puro (Channel B) muestra resultados muy inferiores en LoCoMo (13.12) y LongMemEval-S (15.60); la calidad depende en gran medida del canal hibrido A+B.
- Idiomas limitados a en, zh, ja, ko; no se declara soporte de castellano.
- Longitud de contexto no documentada; las evaluaciones llegan a 32K en PersonaMem pero no se confirma la ventana nativa.
- Requiere codigo personalizado (`custom_code`) y transformers con soporte especifico; el despliegue recomendado depende de una imagen Docker concreta de SGLang, lo que reduce portabilidad.
- Riesgo de alucinacion no cuantificado; no se han publicado tasas de error en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-MemoryV20-v3
- Variante Loop5: https://huggingface.co/LTM-Lab/Inkling-2-Mini-Uncensored-V20-Tess-RSE-Loop5-MemoryV20-v3
- Paper de referencia MemT-1.0: https://arxiv.org/abs/2610.26825
- Imagen Docker SGLang: `lovewin10/sglang-v17:nightly-cu134-20261122-3117f58-v20-v3-dspark-fp8kv` (Docker Hub)
