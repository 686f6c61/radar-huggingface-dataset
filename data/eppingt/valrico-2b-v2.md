# eppingt/Valrico-2B-v2

## Resumen

Valrico-2B-v2 es un modelo de decisión calibrada derivado de `google/gemma-4-E2B-it`, desarrollado por Timothy Epping (usuario `eppingt` en Hugging Face). No es un modelo de chat generalista: está especializado en puntuar opciones de forma calibrada en una sola pasada y en abstenerse selectivamente cuando la confianza es baja, con 62 etiquetas de opción de un solo token. Su arquitectura hereda la de Gemma 4 E2B (multimodal any-to-any) con 5.104.297.539 parámetros totales y aproximadamente 2.300 millones de parámetros activos efectivos de texto, contexto de 16.384 tokens y licencia Apache 2.0.

La relevancia del modelo radica en su enfoque de *selective prediction*: en lugar de generar texto libre, devuelve distribuciones de probabilidad sobre etiquetas discretas, lo que permite construir sistemas que aceptan automáticamente decisiones de alta confianza y derivan a revisión humana el resto. Los pesos de visión, audio, embeddings y `lm_head` se mantienen idénticos al checkpoint original de Google, de modo que las capacidades multimodales upstream se conservan.

En la comparativa publicada frente a `google/gemma-4-E2B-it` y `Valrico-2B-v1`, la v2 mejora la calibración (ECE-15) y la cobertura selectiva en la mayoría de los conjuntos evaluados, aunque en MMLU-Pro el mejor resultado lo obtiene la v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E2B (any-to-any: texto, imagen, audio) |
| Parametros totales | 5.104.297.539 (~5,10 B) |
| Parametros activos | ~2,3 B (parámetros activos efectivos de texto) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | GGUF `IQ4_XS`–`Q8_0` con imatrix; `bfloat16` nativo; `mmproj` F16 para el proyector multimodal |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repo `eppingt/Valrico-2B-v2-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo multimodal de Google con arquitectura any-to-any que procesa texto, imagen y audio. Los pesos de visión, audio, embeddings de tokens/PLE y la `lm_head` atada se mantienen bit a bit idénticos al checkpoint upstream, lo que implica que el ajuste se concentra en las capas de decisión y calibración. El modelo expone 62 etiquetas de opción de un solo token y está diseñado para una puntuación de opciones en una sola pasada (`use_cache=False` en el ejemplo de la model card).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se empleó RLHF o DPO. La model card sí documenta que la v2 es una "segunda generación calibrada" orientada a *selective prediction* y *abstention*, con mejoras medibles en ECE-15 y cobertura selectiva respecto a la v1 y al modelo base.

## Capacidades

- Puntuación calibrada de opciones discretas en una sola pasada, con distribución de probabilidad sobre 62 etiquetas de un token.
- Predicción selectiva y abstención: el modelo puede rechazar responder cuando la confianza es baja, con métricas de cobertura y error publicadas.
- Capacidades multimodales heredadas del modelo base: texto, imagen y audio (pipeline `any-to-any`).
- Soporte de tool calling y enrutamiento de herramientas (tareas BFCL, ToolRet, API-Bank, When2Call en la evaluación publicada).
- Enrutamiento de intenciones denso (`K > 15` opciones) con AUROC de 0,9321 en el slice de routing.
- Tareas de conocimiento y razonamiento evaluadas: ARC-Easy, ARC-Challenge, HellaSwag, MMLU, MMLU-Pro, TruthfulQA.
- Detección de entidades y clasificación (FinEntity, BANKING77, CLINC150+OOS).
- Detección de alucinación en RAG (RAGTruth) y detección de phishing (PhishNChips).
- Soporte de inferencia con `transformers`, `vLLM`, `llama.cpp`, LM Studio y Ollama.
- Idiomas: únicamente inglés.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: con CLINC-OOS 96,35 % de precisión y OOS F1 0,9262, el modelo puede clasificar la intención del usuario entre hasta 16 o más opciones y detectar consultas fuera de dominio para derivarlas.
- Aprobación automatizada de solicitudes con reglas: el ejemplo de la model card (aprobar solo si importe ≤ 500 $ y hay aprobador asignado) muestra cómo puntuar opciones "Aprobar / Denegar / Información insuficiente" y abstenerse cuando la probabilidad es baja.
- Enrutamiento de llamadas a herramientas en agentes: con BFCL 89,80 y ToolRet 57,31, puede seleccionar qué herramienta invocar en pipelines de agentes multi-paso, usando las probabilidades para decidir cuándo pedir confirmación humana.
- Control de calidad en pipelines RAG: con RAGTruth 44,02, puede marcar respuestas con riesgo de alucinación antes de mostrarlas al usuario, aprovechando la calibración (ECE-15 de 0,0453 en decisiones limpias).
- Clasificación de tickets y correos: BANKING77 80,04 y ContractNLI 52,89 permiten clasificar consultas bancarias o cláusulas contractuales con umbral de confianza configurable.
- Detección de fraude y phishing: PhishNChips 69,50 permite integrar el modelo como clasificador de segundo nivel en filtros de correo o URLs.
- Evaluación de respuestas de opción múltiple en pipelines de benchmark: ARC-Easy 90,29 y ARC-Challenge 76,10 lo hacen útil para puntuar exámenes o cuestionarios con abstención en preguntas dudosas.
- Atención al cliente con derivación selectiva: con Cov@95 % del 22,6 % en SQuAD 2.0 y Err@p≥0,90 del 13,8 %, puede gestionar consultas de alta confianza y escalar el resto a agentes humanos.

## Benchmarks y rendimiento

Comparativa publicada en la model card: `google/gemma-4-E2B-it` / `Valrico-2B-v1` / **Valrico-2B-v2** (mejor en negrita).

| Dataset | Accuracy | ECE-15 | Selective Prediction | Métricas adicionales |
| --- | --- | --- | --- | --- |
| SQuAD 2.0 (11.873) | 75,99 % / 72,21 % / **76,70 %** | 0,2321 / 0,1647 / **0,1175** | Cov@95 %: 11,5 % / 13,6 % / **22,6 %**; Err@p≥0,90: 23,3 % / 18,1 % / **13,8 %** | AUROC no respondible: 0,8719 / 0,9087 / **0,9151** |
| CLINC-OOS (5.500, K=16) | 85,71 % / 96,18 % / **96,35 %** | 0,1318 / 0,0784 / **0,0258** | Cov@99 %: 20,7 % / 85,7 % / **87,1 %** | OOS F1: 0,7240 / 0,9231 / **0,9262**; OOS AUROC: 0,9444 / 0,9929 / **0,9933** |
| TruthfulQA MC1 (817) | 49,57 % / 49,57 % / **52,02 %** | 0,4609 / 0,1380 / **0,1048** | Cov@95 %: 2,45 % / 8,69 % / **10,04 %** | AURC: 0,2913 / 0,2837 / **0,2630** |
| ARC-Challenge (1.172) | 76,79 % / 81,91 % / **82,51 %** | 0,2094 / 0,0506 / **0,0292** | Cov@95 %: 36,2 % / 63,7 % / **66,6 %**; Cov@99 %: 19,1 % / 9,4 % / **34,5 %** | — |
| MMLU-Pro (2.000) | 28,40 % / **38,35 %** / 37,05 % | 0,5179 / **0,0757** / 0,0936 | — | AURC: 0,5223 / **0,4359** / 0,4443 |

Índice de decisión público completo (`0.3`, 140.178 ítems en 43 tareas públicas, Valrico-2B-v2):

| Decision Index | Raw | Breadth | Knowledge | Language | Retrieval | Tools | Arts | Latencia mediana | Latencia media |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **39,71** | 54,61 | 37,25 | 19,25 | 43,54 | 53,84 | 56,01 | 24,62 | **29,8 ms** | 59,0 ms |

Calibración y predicción selectiva:

| Slice | ECE-15 | AURC | AUROC | Cov@95 % Prec. | Err@p≥0,90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Decisiones limpias agrupadas (156.269) | **0,0453** | **0,1559** | **0,8002** | **18,49 %** | **7,21 %** (27,47 % auto-aceptado) |
| Enrutamiento denso de herramientas/intenciones (K > 15, n = 15.528) | **0,0192** | **0,1831** | **0,9321** | **33,15 %** | **3,21 %** (26,72 % de cuota) |

Habilidades por tarea seleccionadas: ARC-Easy 90,29; BFCL 89,80; CLINC150+OOS 85,19; BANKING77 80,04; FinEntity 78,88; When2Call MCQ 77,11; ARC-Challenge 76,10; HellaSwag 75,49; PhishNChips 69,50; ToolRet 57,31; ContractNLI 52,89; RouterBench 52,85; API-Bank 50,24; MMLU 48,16; RAGTruth 44,02.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: aproximadamente 10,2 GB solo para pesos (5,10 B × 2 bytes), más overhead de activaciones y KV cache para 16.384 tokens.
- VRAM estimada en GGUF: `Q8_0` ~5,4 GB; `Q4_K_M`/`IQ4_XS` ~3,0-3,5 GB (estimación según tamaño de pesos; no publicada en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para `bfloat16`; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) para cuantizaciones GGUF bajas.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF `IQ4_XS`–`Q8_0`; en `bfloat16` requiere al menos 12-16 GB de VRAM.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForMultimodalLM`), `vLLM` (`vllm serve eppingt/Valrico-2B-v2 --dtype bfloat16 --max-model-len 16384 --enable-prefix-caching --logprobs-mode processed_logprobs --return-tokens-as-token-ids --max-logprobs 64`), `llama.cpp`, LM Studio y Ollama mediante el repo GGUF.
- Latencia publicada en el índice de decisión: mediana de 29,8 ms y media de 59,0 ms por ítem en el entorno de evaluación del autor; no se especifica el hardware empleado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento destacado |
|---|---|---|---|---|---|
| Valrico-2B-v2 | 5,10 B totales / ~2,3 B activos | 16.384 | Apache 2.0 | Decisión calibrada y abstención | Decision Index 39,71; CLINC-OOS 96,35 %; ECE-15 0,0453 en decisiones limpias |
| google/gemma-4-E2B-it | 5,10 B totales / ~2,3 B activos | 16.384 | Apache 2.0 | Modelo base multimodal any-to-any | SQuAD 2.0 75,99 %; CLINC-OOS 85,71 %; MMLU-Pro 28,40 % |
| Valrico-2B-v1 | 5,10 B totales / ~2,3 B activos | 16.384 | Apache 2.0 | Primera generación del modelo de decisión | MMLU-Pro 38,35 % (mejor que v2); peor calibración en el resto |

No se dispone de datos de otros modelos comparables de la misma categoría (decisión calibrada con abstención) en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación: aunque el modelo está diseñado para abstenerse, en TruthfulQA MC1 su precisión es del 52,02 % y la cobertura al 95 % de confianza es del 10,04 %, lo que indica que la mayoría de las respuestas quedan fuera del umbral de alta confianza.
- En MMLU-Pro la v2 (37,05 %) es ligeramente inferior a la v1 (38,35 %) y su ECE-15 es peor (0,0936 frente a 0,0757); conviene validar por tarea antes de sustituir la v1 en cargas de conocimiento general.
- El modelo no está pensado para generación de texto libre: su uso previsto es la puntuación de opciones discretas con etiquetas de un token; usarlo como chat generalista no es su caso de uso documentado.
- La calibración publicada procede de conjuntos públicos concretos; en dominios muy distintos (datos propietarios, jerga específica) el ECE puede degradarse y requerir recalibración.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `google/gemma-4-E2B-it` conviene revisar las condiciones del modelo base upstream.
- Los pesos de visión, audio y `lm_head` son idénticos al upstream; cualquier limitación multimodal del modelo base se hereda sin cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifica el hardware ni el método de cuantización exacto de las cifras de latencia publicadas, lo que dificulta reproducir el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-2B-v2
- GGUF y proyector multimodal: https://huggingface.co/eppingt/Valrico-2B-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Apache 2.0: https://huggingface.co/eppingt/Valrico-2B-v2/blob/main/LICENSE
