# jermalk/Bielik-11B-v3.2-Instruct-int8-ov

## Resumen

Bielik-11B-v3.2-Instruct-int8-ov es una conversión no oficial a OpenVINO IR del modelo speakleash/Bielik-11B-v3.2-Instruct, un LLM de 11.000 millones de parámetros desarrollado por SpeakLeash y ACK Cyfronet AGH, especializado en polaco e inglés. La conversión, realizada por el usuario jermalk, aplica compresión de pesos INT8 (asimétrica, por canal) mediante NNCF, sin datos de calibración y sin reentrenamiento, reduciendo el peso en disco a 10,41 GB para su despliegue en hardware Intel.

El modelo original emplea una arquitectura transformer de 50 capas, dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV, con un vocabulario de 32.128 tokens. La característica principal de la versión v3.2 es el soporte de "decisiones tipadas" (elección, sí-no, puntuación y etiquetas con probabilidades calibradas), implementado mediante un frontend que lee log-probabilidades del siguiente token, no por cambios en los pesos.

La relevancia de esta conversión radica en que permite ejecutar el modelo en CPU y GPU Intel (Arc, Core Ultra) con OpenVINO GenAI, manteniendo una calidad estadísticamente indistinguible del original en bf16 según las pruebas proporcionadas, a cambio de una reducción de tamaño de aproximadamente 2,5 veces respecto a los pesos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (50 capas, hidden 4096, 32 heads / 8 KV heads, vocab 32128) |
| Parametros totales | 11B (aproximadamente, según nombre del modelo; no se detalla cifra exacta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 asimétrica por canal (weight-only, sin calibración); existe variante INT4 AWQ group 64 en repo hermano |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.bin` 11.174.467.596 bytes, 10,41 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 50 capas con dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV (atención agrupada), y un vocabulario de 32.128 tokens. La versión v3.2 mantiene la misma arquitectura, tokenizer y plantilla de chat que v3.1; únicamente se renombraron dos tokens especiales no utilizados. La novedad de v3.2, las decisiones tipadas, no reside en nuevos pesos sino en un frontend que interpreta las log-probabilidades del siguiente token para devolver elecciones, respuestas sí-no, puntuaciones o etiquetas con probabilidades calibradas (disponible en el repo hermano `jermalk/Bielik-11B-v3.2-Instruct-int8-decision-ov`).

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. La conversión a OpenVINO se realizó con nncf 2.18.0, openvino 2026.2.0, optimum 1.27.0 / optimum-intel 1.25.2, torch 2.6.0 y transformers 4.51.3, a partir del commit `78a06592509370710e7b8ce1b429c7d5e7bc0487` del modelo base. La compresión fue de 8 bits asimétrica por canal, sin datos de calibración (NNCF no acepta dataset para INT8), y el proceso de conversión tardó 1,6 minutos.

## Capacidades

- Generación de texto conversacional en polaco e inglés.
- Razonamiento y respuesta a preguntas en contexto de chat multi-turno.
- Capacidad de "decisiones tipadas" (choice, yes-no, score, labels con probabilidades calibradas) mediante el frontend específico, no en este IR de generación de texto plano.
- Soporte de plantilla de chat de la versión upstream (con etiquetas think en el prompt de generación), aunque debe renderizarse externamente con el tokenizer de transformers.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.
- Multilingüismo limitado a polaco e inglés.

## Casos de uso

- Atención al cliente en polaco: el modelo puede gestionar conversaciones multi-turno en polaco con calidad equivalente al bf16 original (según las pruebas de perplejidad y benchmarks en polaco), renderizando la plantilla de chat externamente con el tokenizer de transformers.
- Clasificación y decisiones estructuradas: mediante el repo hermano de decisión, el modelo puede emitir elecciones sí-no, puntuaciones o etiquetas con probabilidades calibradas, útil para enrutamiento de consultas o moderación en polaco.
- Evaluación de modelos en entornos Intel: investigadores que necesiten ejecutar un LLM de 11B en CPU Intel o GPU Arc sin depender de CUDA, con OpenVINO GenAI y cuantización INT8.
- Generación de texto en aplicaciones de bajo presupuesto de memoria: con 10,41 GB en disco, el modelo cabe en GPUs de 16 GB o incluso en memoria de sistema con CPU, manteniendo calidad prácticamente idéntica al bf16.
- Prototipado de asistentes conversacionales en polaco: el modelo incluye un prompt de sistema por defecto en polaco con fecha, adecuado para demos y prototipos en ese idioma.
- Benchmarking de cuantización: el repositorio proporciona evidencia detallada (perplejidad, McNemar, benchmarks de lm-eval-harness) que lo convierte en un caso de estudio para comparar INT8 frente a bf16 e INT4 en modelos polacos.
- Despliegue en edge con OpenVINO: integrable en pipelines de OpenVINO GenAI para inferencia en dispositivos Intel con requisito de OpenVINO >= 2025.4 (versiones anteriores tenían un bug de precisión en la familia Mistral).

## Benchmarks y rendimiento

Los datos proporcionados comparan el INT8 con el bf16 original y con una variante INT4 AWQ group 64:

| Benchmark (n) | bf16 | INT8 (este) | p vs bf16 |
|---|---|---|---|
| global_mmlu_full_pl (14.042) | 64,45 | 64,53 | p = 0,49 |
| belebele_pol_Latn (900) | 86,67 | 86,00 | p = 0,15 |
| multiblimp_pol (3.272) | 98,78 | 98,75 | p = 1,0 |
| include_base_44_polish (548) | 69,53 | 69,16 | p = 0,73 |
| polemo2_in (722) | 80,89 | 81,02 | p = 1,0 |
| polemo2_out (494) | 66,60 | 66,60 | p = 1,0 |
| global_piqa cloze pol (103) | 40,78 | no disponible en la tabla | no disponible |

Perplejidad en 98.208 tokens de Wikipedia en polaco (96 pasajes):

| Métrica | bf16 | INT8 | INT4 (AWQ, g64) |
|---|---|---|---|
| Perplejidad | 2,5616 | 2,5595 (ratio 0,9992) | 2,7010 (+5,4 %) |
| Δ nll/token vs bf16 (IC 95 %) | — | −0,0009 [−0,0019, +0,0001] | +0,0530 [+0,0472, +0,0588] |

Conjunto de sondas en polaco (196 ítems emparejados, puntuación automática de gramática, idiomatismo y registro: 46 de forma libre + 150 con plantilla):

| Categoría | bf16 | INT8 | INT4 (AWQ, g64) |
|---|---|---|---|
| Forma libre (46) | 45 | 45 (0 perdidos / 0 ganados) | 44 (1 perdido / 0 ganados) |
| Con plantilla (150) | 132 | 132 (0 / 0) | 139 (0 perdidos / 7 ganados, McNemar p = 0,016) |

Rendimiento de decodificación (OpenVINO GenAI en una Intel Arc Pro B70 de 32 GB, greedy, 256 tokens nuevos, prompt pre-renderizado de ~1.090 tokens, 5 ejecuciones tras warm-up, sd ≤ 0,14 tok/s):

| Variante | Decode (tokens/s) | Peso en disco |
|---|---|---|
| INT8 | 43,0 | 10,41 GB |
| INT4 (AWQ, g64) | 67,6 (1,57x más rápido) | 5,64 GB |

La velocidad de prefill no se midió de forma válida porque los prompts idénticos activaban la caché de prefijo.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en disco es de 10,41 GB; con overhead de runtime y KV cache, se recomienda al menos 12-16 GB de memoria para el modelo INT8.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) fue la usada en las mediciones; cualquier GPU Intel Arc con suficiente VRAM; también ejecutable en CPU Intel.
- Cabe en GPU consumer: sí, en GPUs Intel Arc de 16 GB o superiores; en GPUs NVIDIA no es el formato nativo (OpenVINO está orientado a hardware Intel).
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline`), con backend "GPU" o "CPU"; requiere OpenVINO >= 2025.4 (versiones anteriores tenían un bug de precisión en la familia Mistral). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 43,0 tokens/s de decodificación en Arc Pro B70 (32 GB) con INT8; la variante INT4 alcanza 67,6 tokens/s. Prefill no medido válidamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-Instruct-int8-ov (este) | 11B | No disponible | MMLU-pl 64,53; perplejidad 2,5595 | Apache-2.0 | OpenVINO IR |
| Bielik-11B-v3.2-Instruct (bf16 original) | 11B | No disponible | MMLU-pl 64,45; perplejidad 2,5616 | Apache-2.0 | safetensors (Hugging Face) |
| Bielik-11B-v3.2-Instruct-int4-ov (repo hermano) | 11B | No disponible | MMLU-pl no disponible; perplejidad 2,7010 (+5,4 %) | Apache-2.0 | OpenVINO IR INT4 AWQ g64 |

No se dispone de datos comparativos con modelos de otros proveedores (Llama, Mistral, Qwen) en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por SpeakLeash / ACK Cyfronet AGH; debe consultarse la model card upstream para uso previsto, datos de entrenamiento y limitaciones.
- La plantilla de chat upstream no se aplica automáticamente: usa características Jinja (macro, `strftime_now`, `namespace`) que el motor de plantillas de OpenVINO GenAI (minja) no puede ejecutar; con `apply_chat_template=True` la generación falla. Es obligatorio renderizar el prompt externamente con el tokenizer de transformers y pasar `apply_chat_template=False`.
- Sin mensaje de sistema, la plantilla inyecta un prompt de sistema largo por defecto en polaco con la fecha; el prompt de generación termina con etiquetas think vacías.
- Multi-turno: hay que volver a renderizar la lista completa de mensajes en cada turno.
- Requiere OpenVINO >= 2025.4 por un bug de precisión en la familia Mistral en versiones anteriores.
- Riesgo de alucinación: no se documenta explícitamente, pero es un LLM de 11B sin datos de mitigación específicos en la información disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: solo polaco e inglés; longitud de contexto no disponible.
- Restricciones de licencia: Apache-2.0, permite uso comercial según la licencia, pero al ser una conversión no oficial conviene verificar la licencia del modelo upstream.
- El conjunto de sondas en polaco es pequeño (196 ítems), por lo que solo descarta efectos grandes; la perplejidad en Wikipedia puede estar optimista si Wikipedia forma parte del pretraining.
- Las mediciones de velocidad son indicativas (una sola máquina, una sola GPU, una carga por variante); la velocidad de prefill no se midió válidamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jermalk/Bielik-11B-v3.2-Instruct-int8-ov
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Repo hermano INT4: `jermalk/Bielik-11B-v3.2-Instruct-int4-ov` (en Hugging Face)
- Repo hermano de decisión: `jermalk/Bielik-11B-v3.2-Instruct-int8-decision-ov` (en Hugging Face)
