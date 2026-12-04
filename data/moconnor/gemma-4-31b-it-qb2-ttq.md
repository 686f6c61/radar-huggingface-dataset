# moconnor/Gemma-4-31B-IT-QB2-ttq

## Resumen

Gemma 4 31B IT QB2 ttq es una distribución de pesos pre-cuantizados del modelo multimodal Gemma 4 31B IT de Google, empaquetados específicamente para su ejecución en hardware Tenstorrent Blackhole QuietBox 2 (dos tarjetas p300c, cuatro ASIC en total). El autor, moconnor, publica los pesos en formato `.ttq` (Tenstorrent Quantized) junto con un drafter MTP de 4 capas y un codificador de visión SigLIP, todo ello derivado directamente de los safetensors BF16 oficiales mediante cuantización round-to-nearest en una sola pasada, sin calibración ni técnicas como AWQ o GPTQ.

El modelo base es Gemma 4 31B IT, un transformer multimodal de 31.000 millones de parámetros con capacidad de entrada imagen-texto y una ventana de contexto que el autor documenta hasta 262.144 tokens (262K). La distribución está pensada para servir el modelo en un entorno de inferencia Tenstorrent mediante el bundle `tt-model-manager` v6, con decodificación especulativa MTP y caché KV paginada en BFP8. Su relevancia radica en que demuestra un pipeline completo de cuantización y despliegue en aceleradores no-GPU, con verificación de calidad frente a la referencia BF16.

La licencia declarada es Apache 2.0, aunque conviene señalar que el modelo base de Google se distribuye habitualmente bajo su propia licencia de uso; el autor no documenta restricciones adicionales más allá de la etiqueta. El repositorio ocupa 55,2 GB e incluye tokenizer, configuración de generación y pesos en tres ficheros principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con capas de atención sliding y global, más ViT SigLIP para visión y drafter MTP de 4 capas |
| Parametros totales | 31B (modelo base); desglose documentado: 20,81B en MLP, 9,89B en pesos lineales de atención y LM head |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | hasta 262.144 tokens (262K) según la model card; ventana sliding de 1.024 en 50 de las 60 capas |
| Tipos de cuantizacion | BFP4_b (4,50 bits/peso) en MLP; BFP8_b (8,50 bits/peso) en atención y LM head; BF16 en embeddings y normas; precisión lineal efectiva de 5,79 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ttq` (Tenstorrent Quantized), safetensors para el drafter MTP, tokenizer.json y generation_config.json |

## Arquitectura y entrenamiento

El modelo base es un transformer de 31B con 60 capas, de las cuales 50 usan atención sliding con ventana de 1.024 tokens y 10 usan atención global. Las capas globales emplean K=V atado y RoPE parcial al 25%, empaquetado en un layout de 640 columnas que reduce un 37,5% el footprint y el ancho de banda de la caché KV global. El vocabulario es de 262.144 tokens con dimensión oculta de 5.376, y el LM head lleva `output_norm / 30.0` plegado. La componente de visión es un ViT SigLIP de 27 bloques con pooler espacial 3×3 y proyección `embed_vision`, ejecutado sobre 480 núcleos Tensix.

La cuantización se realiza en una sola pasada RTN desde los safetensors BF16 oficiales de `google/gemma-4-31B-it` y `google/gemma-4-31B-it-assistant`, sin dataset de calibración ni ajuste AWQ/GPTQ/imatrix. Las teselas Tensix de 32×32 comparten un exponente IEEE de 8 bits por cada 16 elementos, lo que da 4,50 bits/peso en BFP4_b y 8,50 bits/peso en BFP8_b. El drafter MTP de 4 capas (d=1024, ffn=8192) se pliega y empaqueta en el dispositivo, comparte la caché KV del modelo objetivo (0 B adicionales) y aplica muestreo de rechazo de Leviathan sin pérdida. La caché KV en tiempo de ejecución usa BFP8_b en bloques paginados de 128 tokens con prefix caching copy-on-write sin copia.

No se documentan en la información disponible detalles sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada imagen-texto) mediante el pipeline `image-text-to-text`.
- Razonamiento matemático y de nivel avanzado, con resultados documentados en AIME 2025, GPQA Diamond y GSM8K.
- Comprensión de imágenes a través del codificador SigLIP de 27 bloques con pooler espacial.
- Decodificación especulativa con drafter MTP de 4 capas y muestreo de rechazo sin pérdida.
- Manejo de contexto largo: la model card reporta recall de 4 agujas al 100% entre 2K y 128K tokens.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el paquete está diseñado para servirse con `tt-model serve moconnor/gemma4-31b-qb2-regen` en una QuietBox 2 con cuatro ASIC Blackhole, lo que permite ejecutar un modelo de 31B en hardware no-GPU con pesos ya cuantizados y verificados.
- Análisis de documentos con imágenes: la combinación de contexto largo (hasta 262K) y codificador de visión permite procesar informes, capturas o diagramas junto con texto extenso en una sola pasada.
- Razonamiento matemático y científico: los resultados en AIME 2025 (90,0%) y GPQA Diamond (90,0%) lo hacen adecuado para asistentes de resolución de problemas técnicos donde se requiere precisión.
- Evaluación de calidad de cuantización: el paquete incluye verificación frente a BF16 con PCC de 0,9983 en visión y comparativas de benchmarks, útil para equipos que investigan el impacto de BFP4/BFP8 en la calidad final.
- Investigación en decodificación especulativa: el drafter MTP plegado y el muestreo de rechazo de Leviathan sirven como referencia reproducible para estudiar aceleración de inferencia sin pérdida.
- Servicio de chat multimodal con caché KV eficiente: la caché paginada en BFP8 con prefix caching copy-on-write y anillo fijo para capas sliding reduce el coste por usuario en despliegues multi-turno.
- Prototipado de pipelines de visión-lenguaje en entornos de borde: el codificador de visión de 634 MB y el drafter de 1,46 GB permiten separar componentes y ajustar el reparto entre chips.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado | Referencia HF BF16 |
|---|---|---|
| AIME 2025 | 90,0% | 89,2% |
| GPQA Diamond | 90,0% | no disponible |
| GSM8K | 98,0% | no disponible |
| MMLU | 88,0% | no disponible |
| Recall 4 agujas (2K–128K) | 100,0% (24/24) | no disponible |
| PCC visión vs FP32 | 0,9983 | referencia FP32 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas con otros modelos en la model card.

## Requisitos de hardware

- Hardware objetivo: 4 chips Tenstorrent Blackhole en una QuietBox 2 (2× p300c), con paralelismo de tensor TP=4.
- Footprint de pesos en decodificación: 5.552,5 MB por chip (22,21 GB en total), con precisión lineal efectiva de 5,79 bpw.
- Fichero principal: 25,04 GB (23,32 GiB); drafter MTP: 1,46 GB (1,36 GiB, 219,6 MB por chip empaquetado); visión: 634 MB (605 MiB).
- Caché KV: 26,56 KiB/token en capas globales repartida entre 4 chips; capas sliding con anillo fijo de 1.280 tokens (132,8 MiB por chip y usuario, constante hasta 262K).
- No se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) ni con llama.cpp, vLLM, Ollama o TGI; el formato `.ttq` es específico de Tenstorrent.
- Despliegue: bundle `tt-model-manager` v6 con código C++20 y firmware inspeccionable, comando `tt-model serve moconnor/gemma4-31b-qb2-regen`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 31B IT QB2 ttq (este) | 31B | hasta 262K | apache-2.0 | Pesos `.ttq` para Tenstorrent Blackhole |
| google/gemma-4-31B-it (base) | 31B | no disponible en la información | licencia de Google (no confirmada aquí) | Safetensors BF16 en Hugging Face |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | no disponible | Safetensors BF16 en Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos de la misma categoría para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización BFP4 en las capas MLP puede degradar tareas sensibles a precisión no cubiertas por los benchmarks reportados; la verificación se limita a AIME, GPQA, GSM8K, MMLU y recall.
- El paquete está acoplado al hardware Tenstorrent Blackhole QuietBox 2 y al bundle `tt-model-manager` v6; no es portable a GPU ni a runtimes estándar como vLLM o llama.cpp.
- La licencia declarada es Apache 2.0, pero el modelo base de Google puede tener condiciones adicionales de uso; conviene verificar la licencia upstream antes de un uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento ante tool calling o agentes, lo que limita la evaluación para producción en esos escenarios.
- Riesgo de alucinación inherente al modelo base; no se aportan evaluaciones específicas de fidelidad factual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La model card menciona pesos legacy v1 DFlash2 preservados en el historial de git; no se detallan sus diferencias ni su vigencia.
- El tamaño del repositorio (55,2 GB) incluye artefactos adicionales más allá de los tres ficheros principales, lo que puede complicar la descarga selectiva.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/moconnor/Gemma-4-31B-IT-QB2-ttq
- Bundle de serving: https://huggingface.co/moconnor/gemma4-31b-qb2-regen
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo asistente MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
