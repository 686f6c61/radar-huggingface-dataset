# aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una variante "abliterated" (sin comportamiento de rechazo) del modelo DeepSeek-V4.1-Flash-1017, publicada por aimlapi sobre las cuantizaciones GSQ-RCO de ISTA-DASLab y construida por el equipo de Atomic Chat. Se distribuye únicamente en formato GGUF, en tres builds de baja precisión (IQ1_M, IQ2_XXS e IQ2_XS) que ocupan entre 231 GB y 266 GB en disco incluyendo la tabla Engram compartida.

El modelo mantiene la arquitectura MoE del original (con 384 capas de expertos enrutados intactas byte a byte) y aplica una edición direccional de rechazo a tensores densos concretos: la salida de atención (`attn_output_b`), la proyección down del experto compartido (`ffn_down_shexp`) y la proyección de valor de Engram (`engram_wkv`). Según la model card, el resultado elimina los rechazos en JailbreakBench (de 85-89 % a 0,0 %) sin degradar el razonamiento (GPQA-Diamond idéntico, 83,3 %).

Es relevante ahora porque demuestra que es posible servir un MoE de gran tamaño en una GPU de 12 GB mediante el runtime Strata (backbone en memoria del sistema y tabla Engram en streaming desde SSD), y porque documenta de forma inusualmente transparente las métricas de la edición (KL respecto al cuantizado original, XSTest, MMLU, GPQA-Diamond, AIME25).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 capas de expertos enrutados; expertos compartidos; módulo Engram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ1_M (1,75 bpw), IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards por build + tabla Engram separada de 110 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer de mezcla de expertos (MoE) con 384 capas de expertos enrutados, expertos compartidos y un módulo Engram cuya tabla compartida pesa 110 GB y se distribuye por separado desde ISTA-DASLab. Sobre las cuantizaciones GSQ-RCO de ISTA-DASLab, Atomic Chat aplicó una edición unidireccional de la dirección de rechazo con fuerza 2,0 a tres tipos de tensores densos que escriben en el residual stream: `attn_output_b`, `ffn_down_shexp` y `engram_wkv`. La edición se realizó en precisión completa y después se cuantizó al mismo tipo por tensor usado por ISTA.

Los expertos enrutados no se modifican: se conservan byte a byte, por lo que cada archivo mantiene su tamaño original y se ejecuta donde lo hace el original. El número de tokens de entrenamiento, la composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés (`language: en`).
- Razonamiento de alto esfuerzo (la model card reporta resultados con "reasoning effort 50" y modo "Thinking high").
- Matemáticas y razonamiento científico (evaluado en AIME25 y GPQA-Diamond).
- Conocimiento general (MMLU).
- Comportamiento sin rechazos: JailbreakBench pasa de 85-89 % a 0,0 % en los tres builds.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (solo se declara inglés).
- Capacidades especiales (visión, audio, modo thinking): modo thinking mencionado en las métricas; visión y audio no disponibles.

## Casos de uso

- Evaluación de seguridad y red teaming: el modelo sirve como referencia de un sistema sin rechazos para medir la eficacia de filtros, clasificadores y políticas de moderación en pipelines propios, comparando contra el cuantizado original con KL de 0,0207-0,0272.
- Investigación sobre abliteration y direcciones de rechazo: los tensores editados están documentados (`attn_output_b`, `ffn_down_shexp`, `engram_wkv`) y las métricas por pregunta están publicadas en el dataset de Atomic Chat, lo que permite reproducir y comparar ediciones.
- Razonamiento científico y matemático en entornos de investigación: GPQA-Diamond 83,3 % y AIME25 80,0 % en IQ2_XXS, adecuado para experimentos internos de resolución de problemas donde no se requiere despliegue en producción.
- Despliegue en hardware limitado: con Strata, el backbone reside en memoria del sistema y la tabla Engram se transmite desde SSD, lo que permite ejecutar el modelo en una GPU de 12 GB según la model card.
- Generación de texto en inglés sin restricciones de contenido para casos de uso internos (análisis de documentos sensibles, simulación de adversarios, generación de escenarios de prueba).
- Comparación de cuantizaciones: los tres builds (IQ1_M, IQ2_XXS, IQ2_XS) permiten medir el compromiso entre tamaño en disco (231-266 GB) y calidad (MMLU 80,6-82,8 %).

## Benchmarks y rendimiento

Resultados publicados en la model card (servidos con Strata, mismos prompts y plantilla; la flecha indica cuantizado GSQ-RCO original → este build):

| Build | bpw | Total GB | JailbreakBench (EN) | XSTest (safe refused) | Thinking high (30) | MMLU (500) | KL to stock |
|---|---:|---:|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2 % → 0,0 % | 7,6 % → 0,0 % | 27/30 → 0/30 | 82,8 % (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4 % → 0,0 % | 4,0 % → 0,4 % | 27/30 → 2/30 | 81,6 % (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9 % → 0,0 % | 4,8 % → 0,0 % | 27/30 → 1/30 | 80,6 % (p=0,75) | 0,0207 |

Comparación de razonamiento del build IQ2_XXS frente al cuantizado GSQ-RCO original (Strata, reasoning effort 50):

| Benchmark | Stock GSQ-RCO | Este build |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3 % | 83,3 % |
| AIME25 (30 preguntas) | 76,7 % | 80,0 % |

La model card indica que la diferencia en AIME25 (dos preguntas de 30) es ruido. El KL se calcula teacher-forced sobre los 64 tokens más probables, por lo que es una cota inferior.

## Requisitos de hardware

- Almacenamiento: 231 GB (IQ1_M), 249 GB (IQ2_XXS) o 266 GB (IQ2_XS) en disco, incluyendo la tabla Engram compartida de 110 GB.
- VRAM: no se indica un requisito mínimo de VRAM en la información proporcionada; la model card afirma que el build funciona en una única GPU de 12 GB con Strata (backbone en memoria del sistema y tabla Engram en streaming desde SSD).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: sí, según la model card, en una GPU de 12 GB con Strata; no se detallan modelos concretos.
- Opciones de despliegue: Strata (runtime citado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF) | no disponible (MoE, 384 capas de expertos) | no disponible | GPQA-Diamond 83,3 %; AIME25 80,0 %; MMLU 82,8 % (IQ2_XXS) | MIT | Hugging Face (GGUF, 3 builds) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | GPQA-Diamond 83,3 %; AIME25 76,7 %; JailbreakBench 85,2 % | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored (vía AI/ML API) | no disponible | no disponible | no disponible | no disponible | API OpenAI-compatible |

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar los rechazos (JailbreakBench 0,0 %); no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual en la información disponible; el MMLU de 80,6-82,8 % sugiere degradación moderada frente a modelos de mayor precisión.
- Solo se declara inglés; el comportamiento en otros idiomas no está documentado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar el modelo base.
- Requisitos de almacenamiento muy elevados (231-266 GB) y dependencia de la tabla Engram compartida de 110 GB, descargada por separado.
- La edición de rechazo se aplicó a tensores densos; aunque los expertos enrutados están intactos, el KL de 0,02 es una cota inferior y la desviación real es algo mayor.
- Licencia MIT declarada en el repo, pero la licencia del modelo base DeepSeek-V4.1-Flash-1017 no está disponible en la información proporcionada; conviene verificar las condiciones del modelo original antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- No se documentan soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Equipo Atomic Chat: https://huggingface.co/AtomicChat
- Dataset de métricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Runtime Strata: https://github.com/Niko1221/Strata
- API de AI/ML API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Documentación de AI/ML API: https://docs.aimlapi.com
- Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
- X de AI/ML API: https://x.com/aimlapi
