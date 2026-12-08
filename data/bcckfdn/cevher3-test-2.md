# bcckfdn/cevher3-test-2

## Resumen

cevher3-test-2 es un modelo de lenguaje de 1.256 millones de parametros (~1,26 B) desarrollado por el usuario bcckfdn y publicado en Hugging Face. Se trata de un modelo de generacion de texto basado en la arquitectura Gemma 3 con sliding window attention (SWA), entrenado especificamente para turco e ingles. El modelo se presenta como un experimento de entrenamiento ("test") con un vocabulario de 65.536 tokens y una ventana de contexto de 8.192 tokens.

El modelo resuelve el problema de disponer de un modelo compacto y ligero (2,5 GB en precision original) para generacion de texto conversacional en turco, un idioma con menos representacion en el ecosistema open source que el ingles. Su tamano lo hace apto para despliegues en hardware modesto, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

La relevancia actual del modelo es limitada: se trata de un checkpoint de prueba con solo 19 descargas y sin datos publicados de benchmarks. Su interes principal reside en la arquitectura (Gemma 3 con SWA) y en el hecho de estar entrenado con 2.687 millones de tokens, lo que lo convierte en un caso de estudio de modelos pequenos multilingues mas que en una herramienta de produccion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Gemma 3 con sliding window attention (SWA) |
| Parametros totales | 1.256.312.832 (~1,26 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 34 |
| Dimension oculta (hidden) | 1.792 |
| Cabezas de atencion (Q/KV) | 28 / 4 (GQA) |
| Vocabulario | 65.536 tokens |
| Tokens de entrenamiento | 2.687 millones (2,687 B) |
| Mejor val loss | 2,8274 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 3 text con sliding window attention, un diseno de transformer decoder-only que limita la ventana de atencion a un rango local en determinadas capas para reducir el coste computacional en contextos largos. Cuenta con 34 capas, una dimension oculta de 1.792 y atencion con 28 cabezas de consulta frente a 4 cabezas de clave/valor (grouped-query attention, GQA), lo que reduce el uso de memoria en inferencia. El vocabulario es de 65.536 tokens y la ventana de contexto declarada es de 8.192 tokens.

El entrenamiento utilizo 2.687 millones de tokens con un mejor valor de perdida de validacion de 2,8274. No se documenta la composicion del dataset, la proporcion de turco frente a ingles, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica la infraestructura de entrenamiento ni el numero de pasos. La model card no menciona innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del propio esquema SWA heredado de Gemma 3.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles.
- Conversacion multi-turno (el modelo esta etiquetado como "conversational").
- Razonamiento basico y generacion de texto general, limitado por su tamano de 1,26 B parametros.
- Capacidades multilingues restringidas a turco e ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo de pensamiento (thinking), vision ni audio.
- No se documenta capacidad de generacion de codigo o matematicas de forma especifica.

## Casos de uso

- Generacion de texto conversacional en turco: el modelo puede mantener dialogos multi-turno en turco gracias a su ventana de 8.192 tokens, adecuado para asistentes de chat ligeros en aplicaciones donde el coste de inferencia es critico.
- Prototipado rapido de aplicaciones NLP en turco: su tamano de 1,26 B permite iterar en local con una sola GPU consumer, util para equipos que desarrollan productos en turco y necesitan un modelo base para experimentar.
- Clasificacion y etiquetado de texto en turco: mediante prompting, puede usarse para tareas de clasificacion de sentimiento o categorizacion de documentos en turco, aunque sin garantias de precision por falta de benchmarks.
- Generacion de contenido asistida en turco e ingles: redaccion de borradores, resumenes y parafraseo en ambos idiomas, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Educacion y experimentacion academica: modelo de referencia para estudiar el comportamiento de arquitecturas Gemma 3 con SWA en regimenes de pocos parametros y datasets multilingues.
- Despliegue en entornos con recursos limitados: al ocupar 2,5 GB en safetensors, puede servirse en GPUs de gama media o incluso en CPU con cuantizacion, aunque esta no este documentada oficialmente.
- Fine-tuning especifico de dominio en turco: su licencia permisiva y tamano reducido lo hacen adecuado como base para ajuste fino en nichos como atencion al cliente o documentacion tecnica en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es el mejor valor de perdida de validacion (2,8274) durante el entrenamiento, que no es comparable directamente con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en precision original (fp32/bf16 segun pesos); en cuantizacion de 8 bits se estima ~1,3 GB y en 4 bits ~0,7 GB, aunque no se ofrecen pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para precision original; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoria de casos sobredimensionadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante), asi como en CPU con suficiente RAM.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (etiqueta endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles. Por su tamano, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| cevher3-test-2 | 1,26 B | 8.192 | tr, en | Apache 2.0 | No |
| Gemma 2 2B | 2,6 B | 8.192 | multilingue | Gemma license | Si |
| Qwen2.5 1.5B | 1,54 B | 32.768 | multilingue | Apache 2.0 | Si |
| SmolLM2 1.7B | 1,7 B | 8.192 | en (principalmente) | Apache 2.0 | Si |

La comparativa es orientativa: cevher3-test-2 no publica benchmarks, por lo que no es posible establecer una comparacion de rendimiento real con los modelos citados. En terminos de contexto, queda por detras de Qwen2.5 1.5B (32.768 tokens) e iguala a Gemma 2 2B y SmolLM2 1.7B. Su ventaja relativa es el enfoque especifico en turco, idioma menos cubierto por los modelos generalistas.

## Limitaciones y advertencias

- Modelo de prueba ("test") con solo 19 descargas y sin validacion externa; no se recomienda para produccion sin evaluacion propia.
- Ausencia total de benchmarks publicados: no hay evidencia de calidad en tareas estandar.
- Riesgo elevado de alucinacion por su tamano reducido (1,26 B) y su limitado volumen de entrenamiento (2,687 B tokens).
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de mitigacion de sesgos.
- Cobertura limitada a turco e ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Ventana de contexto de 8.192 tokens, inferior a la de alternativas contemporaneas como Qwen2.5.
- No se documentan pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversion manual.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Fecha de creacion futura (2026-11-08) en los metadatos, lo que sugiere posibles inconsistencias en la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
