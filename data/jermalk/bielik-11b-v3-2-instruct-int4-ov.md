# jermalk/Bielik-11B-v3.2-Instruct-int4-ov

## Resumen

Bielik-11B-v3.2-Instruct-int4-ov es una conversión comunitaria no oficial del modelo speakleash/Bielik-11B-v3.2-Instruct a formato OpenVINO IR con compresión de pesos INT4 (cuantización simétrica de 4 bits, group size 64, método AWQ con estimación de escala). El modelo original lo desarrolla SpeakLeash en colaboración con ACK Cyfronet AGH, está orientado al idioma polaco (con soporte de inglés) y se distribuye bajo licencia Apache-2.0.

La conversión la firma el usuario jermalk y no cuenta con el respaldo ni la afiliación de SpeakLeash. Su propósito es reducir el peso en disco de 10,41 GB (INT8) a 5,64 GB y aumentar la velocidad de decodificación en un factor de 1,57x (de 43,0 a 67,6 tokens/s en una Intel Arc Pro B70), a cambio de una pérdida medible de calidad: +5,4 % de perplejidad, −2,1 puntos en MMLU polaco y −2,9 puntos en Belebele.

La arquitectura del modelo base es un transformer de 50 capas, dimensión oculta 4096, 32 cabezas de atención con 8 cabezas KV y vocabulario de 32.128 tokens. La versión v3.2 mantiene la misma arquitectura, tokenizador y plantilla de chat que v3.1; su característica principal, las decisiones tipadas (elección, sí/no, puntuación, etiquetas con probabilidades calibradas), se implementa mediante un frontend que lee log-probabilidades del siguiente token, no mediante pesos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (50 capas, hidden 4096, 32 cabezas / 8 cabezas KV, vocab 32128) |
| Parametros totales | 11B (según nombre del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 simétrica, group size 64, AWQ + scale_estimation; embeddings y lm_head en INT8 asimétrico |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.bin`, 6.058.423.116 bytes; 5,64 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 50 capas con dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV (GQA), con un vocabulario de 32.128 tokens. La versión v3.2 conserva exactamente la misma arquitectura, tokenizador y plantilla de chat que v3.1 (solo se renombraron dos tokens especiales sin uso). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a OpenVINO se realizó con nncf 2.18.0, openvino 2026.2.0, optimum 1.27.0 / optimum-intel 1.25.2, torch 2.6.0 y transformers 4.51.3, partiendo del commit `78a06592509370710e7b8ce1b429c7d5e7bc0487` del modelo base. La compresión empleó AWQ con estimación de escala, group size 64 y ratio 1.0, calibrada con 128 muestras polacas de allenai/c4. La receta se seleccionó sobre v3.1 (donde superó a group-128, ratio mixto y AWQ sin estimación en perplejidad y benchmarks polacos) y se reutilizó sin reajustar para v3.2. No hubo fine-tuning. La conversión requirió 131,4 minutos y un pico de RSS de ~59,8 GB.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Razonamiento y respuesta a instrucciones (modelo Instruct).
- Decisiones tipadas (elección, sí/no, puntuación, etiquetas con probabilidades calibradas) mediante el frontend de lectura de log-probabilidades del siguiente token, disponible en el repo hermano `jermalk/Bielik-11B-v3.2-Instruct-int8-decision-ov`.
- Etiquetas think en el prompt de generación (la plantilla termina con un bloque vacío de etiquetas think).
- Conversaciones multi-turno (re-renderizando la lista completa de mensajes en cada turno).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Atención al cliente en polaco: el modelo puede gestionar conversaciones multi-turno con plantilla de chat propia, re-renderizando el historial en cada turno; su cuantización INT4 permite desplegarlo en hardware Intel con memoria limitada.
- Generación de texto en producción sobre CPU o GPU Intel: la versión INT4 ofrece 67,6 tokens/s de decodificación en una Intel Arc Pro B70, adecuada para servicios de generación de texto con requisitos de latencia moderados.
- Clasificación y decisiones tipadas: mediante el repo hermano de decisión (INT8 recomendado para decisiones), el modelo puede producir elecciones sí/no, puntuaciones y etiquetas con probabilidades calibradas para sistemas de enrutamiento o triaje.
- Evaluación de calidad lingüística en polaco: útil como modelo de referencia para tareas de gramática, idioma y registro en polaco, donde la versión INT4 mantiene 44/46 en ítems de forma libre y 139/150 en ítems con plantilla.
- Despliegue en entornos con memoria restringida: con 5,64 GB en disco, cabe en equipos con GPU Intel integrada o dedicada de gama media, así como en CPU con OpenVINO GenAI.
- Prototipado y pruebas de pipelines OpenVINO: sirve para validar integraciones con `openvino_genai.LLMPipeline` en GPU o CPU antes de pasar a la versión INT8 o bf16.
- Investigación sobre cuantización: el repositorio documenta métricas de perplejidad y probes polacos que permiten estudiar el impacto de INT4 frente a INT8 y bf16.

## Benchmarks y rendimiento

Perplejidad en 98.208 tokens de Wikipedia polaca (96 pasajes):

| Modelo | Perplejidad | Δ nll/token vs bf16 (IC 95 %) |
|---|---|---|
| bf16 | 2,5616 | — |
| INT8 | 2,5595 (ratio 0,9992) | −0,0009 [−0,0019, +0,0001] |
| INT4 (AWQ, g64) | 2,7010 (+5,4 %) | +0,0530 [+0,0472, +0,0588] |

Probe set polaco (196 ítems emparejados, puntuados automáticamente):

| Modelo | Forma libre (46) | Con plantilla (150) |
|---|---|---|
| bf16 | 45 | 132 |
| INT8 | 45 (0 perdidos / 0 ganados) | 132 (0 / 0) |
| INT4 (AWQ, g64) | 44 (1 perdido / 0 ganados) | 139 (0 perdidos / 7 ganados, McNemar p = 0,016) |

Rendimiento de decodificación (OpenVINO GenAI, una Intel Arc Pro B70 de 32 GB, greedy, 256 tokens nuevos, prompt pre-renderizado de ~1.090 tokens, 5 ejecuciones tras warm-up, sd ≤ 0,14 tok/s):

| Métrica | INT8 | INT4 (AWQ, group 64) |
|---|---|---|
| Decodificación (tokens/s) | 43,0 | 67,6 (1,57x) |
| Pesos en disco | 10,41 GB | 5,64 GB |

El autor indica que la velocidad de prefill no se midió de forma válida (los prompts idénticos impactaban en la caché de prefijo). Los datos de MMLU polaco (−2,1 pt) y Belebele (−2,9 pt) se citan en la model card sin tabla detallada.

## Requisitos de hardware

- VRAM estimada: 5,64 GB de pesos en disco; la memoria en ejecución será algo superior por la caché KV y los buffers de inferencia (no se publica cifra exacta).
- GPU recomendadas: Intel Arc Pro B70 (32 GB) fue la GPU usada en las mediciones; cualquier GPU Intel compatible con OpenVINO GenAI debería funcionar.
- Cabe en GPU de consumo: sí, en GPU Intel Arc de gama media con al menos ~8 GB de VRAM; no se dispone de datos para GPU NVIDIA/AMD con este formato.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`) en GPU o CPU; requiere OpenVINO >= 2025.4 (versiones anteriores tenían un bug de precisión en la familia Mistral).
- Latencia y throughput: 67,6 tokens/s de decodificación en Intel Arc Pro B70 con INT4; prefill no medido.
- Nota de despliegue: el motor de plantillas de OpenVINO GenAI (minja) no puede ejecutar la plantilla Jinja del modelo; es necesario renderizar el prompt con el tokenizador de Hugging Face y usar `apply_chat_template=False`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct-int4-ov (este) | 11B | No disponible | Apache-2.0 | OpenVINO IR INT4 | 5,64 GB; 67,6 tok/s en Arc Pro B70; +5,4 % perplejidad vs bf16 |
| Bielik-11B-v3.2-Instruct-int8-ov | 11B | No disponible | Apache-2.0 | OpenVINO IR INT8 | 10,41 GB; 43,0 tok/s; estadísticamente indistinguible de bf16 |
| Bielik-11B-v3.2-Instruct (bf16) | 11B | No disponible | Apache-2.0 | safetensors | Referencia de calidad; sin datos de velocidad |
| Bielik-11B-v3.2-Instruct-int8-decision-ov | 11B | No disponible | Apache-2.0 | OpenVINO IR INT8 | Recomendado para decisiones tipadas |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por SpeakLeash ni ACK Cyfronet AGH.
- Pérdida de calidad medible frente a bf16: +5,4 % de perplejidad, −2,1 puntos en MMLU polaco y −2,9 puntos en Belebele. Para decisiones tipadas se recomienda la versión INT8.
- La plantilla de chat del modelo no se puede aplicar automáticamente en OpenVINO GenAI; hay que renderizarla con el tokenizador de Hugging Face y pasar `apply_chat_template=False`.
- Sin mensaje de sistema, la plantilla inyecta un prompt de sistema polaco largo con la fecha; conviene fijar `current_date`, `current_day_of_week` y `current_time_of_day`.
- Requiere OpenVINO >= 2025.4 por un bug de precisión en la familia Mistral.
- El modelo está orientado principalmente al polaco; el soporte de inglés es secundario y no se detallan métricas en inglés.
- No se dispone de información sobre sesgos, riesgo de alucinación, longitud de contexto máxima ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.
- Los datos de perplejidad son optimistas porque Wikipedia probablemente forma parte del pretraining.
- Las mediciones de velocidad corresponden a una única máquina y una única GPU; son indicativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jermalk/Bielik-11B-v3.2-Instruct-int4-ov
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Repo hermano INT8: https://huggingface.co/jermalk/Bielik-11B-v3.2-Instruct-int8-ov
- Repo hermano de decisión INT8: https://huggingface.co/jermalk/Bielik-11B-v3.2-Instruct-int8-decision-ov
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
