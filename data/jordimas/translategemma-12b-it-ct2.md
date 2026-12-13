# jordimas/translategemma-12b-it-ct2

## Resumen

TranslateGemma 12B IT en formato CTranslate2 es una conversión del modelo de traducción `google/translategemma-12b-it`, un transformer de 12 mil millones de parámetros especializado en traducción automática multilingüe derivado de la familia Gemma 3. La conversión, publicada por el usuario jordimas, mantiene los pesos en bfloat16 (precisión original, sin cuantización) y descarta los pesos de visión, conservando únicamente el submodelo de texto. Está pensada para su uso con CTranslate2, un runtime de inferencia optimizado para CPU y GPU que reduce el consumo de memoria y acelera la decodificación frente a frameworks genéricos.

El modelo resuelve el problema de la traducción automática de alta calidad entre pares de idiomas, con un formato de prompt específico que incluye códigos de idioma de origen y destino. Al estar basado en Gemma 3, hereda la licencia Gemma y está sujeto a los Términos de Uso de Gemma de Google. Su relevancia radica en que ofrece una alternativa de despliegue eficiente (CTranslate2) para un modelo de traducción de 12B, lo que facilita su integración en servicios de traducción en producción con requisitos de latencia y memoria controlados.

La información disponible sobre el modelo base es limitada en esta ficha: no se detallan el número exacto de tokens de entrenamiento, la composición del dataset ni los idiomas concretos soportados, más allá de la etiqueta "multilingual". Se recomienda consultar la model card original de `google/translategemma-12b-it` para esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3), solo submodelo de texto |
| Parametros totales | 12 mil millones (12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (original, sin cuantizar); int8 e int8_float16 opcionales en CTranslate2 |
| Idiomas soportados | multilingüe (lista concreta no disponible) |
| Licencia | Gemma (Términos de Uso de Gemma) |
| Formato de pesos | CTranslate2 (modelo convertido con ct2-transformers-converter) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12B parámetros derivado de la familia Gemma 3, especializado en traducción mediante ajuste de instrucciones (IT). La conversión a CTranslate2 conserva los pesos en bfloat16 y elimina los pesos de visión del modelo original, por lo que solo se soporta la modalidad texto. La conversión se realizó con `ct2-transformers-converter --model google/translategemma-12b-it --quantization bfloat16`, usando CTranslate2 4.9.2 (commit 270f605) y transformers 5.25.1.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card original de Google es la fuente recomendada para esos detalles. La innovación principal de esta conversión es el uso del runtime CTranslate2, que permite decodificación eficiente en CPU y GPU con tipos de cómputo configurables (bfloat16, int8, int8_float16).

## Capacidades

- Traducción automática de texto entre pares de idiomas, con especificación explícita de código de idioma de origen y destino en el prompt.
- Soporte multilingüe (la lista concreta de idiomas no está disponible en la información proporcionada).
- Formato de prompt basado en chat template con campos `source_lang_code` y `target_lang_code`.
- Generación de texto condicionada a instrucciones (modelo IT, instruction-tuned).
- Inferencia eficiente mediante CTranslate2 con `generate_batch`, incluyendo decodificación greedy (`sampling_topk=1`).
- No incluye capacidades de visión (los pesos de visión no se convierten).
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Traducción automática en producción: el modelo se integra vía CTranslate2 con `generate_batch`, lo que permite procesar lotes de frases con decodificación greedy y latencia controlada, adecuado para servicios de traducción de alto volumen.
- Traducción de documentación técnica: al ser un modelo de 12B instruction-tuned, puede traducir textos largos y especializados entre idiomas, manteniendo terminología consistente cuando se le indica el par de idiomas.
- Localización de interfaces y contenidos web: el prompt con `source_lang_code` y `target_lang_code` permite automatizar la traducción de cadenas y textos de producto en pipelines de localización.
- Traducción en entornos con CPU: CTranslate2 está optimizado para CPU, por lo que el modelo puede desplegarse en servidores sin GPU usando `compute_type="int8"` para reducir memoria.
- Servicios de traducción multilingüe: la naturaleza multilingüe del modelo base permite cubrir múltiples pares de idiomas con un solo modelo, simplificando la infraestructura.
- Integración en aplicaciones de mensajería o atención al cliente: traducción en tiempo real de conversaciones multi-turno, usando el chat template del tokenizer para construir los prompts.
- Evaluación y benchmarking de traducción: el modelo se puede usar para generar traducciones de referencia en experimentos con FLORES-200 u otros corpus, como se documenta en la propia model card.

## Benchmarks y rendimiento

La model card proporciona un resultado de traducción inglés-ucraniano sobre FLORES-200 devtest (primeras 400 frases, greedy):

| Benchmark | Métrica | Este modelo (CTranslate2, bf16) | Original (bf16, transformers) |
|---|---|---|---|
| FLORES-200 en→uk devtest (400 frases) | BLEU | 24,06 | 23,88 |
| FLORES-200 en→uk devtest (400 frases) | chrF | 55,81 | 55,66 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB para los pesos de 12B parámetros (12B × 2 bytes), más overhead de activaciones y KV cache.
- Con `compute_type="int8"`: aproximadamente 12 GB para los pesos, más overhead; con `int8_float16` en GPU, un punto intermedio.
- GPU recomendadas: A100 (40/80 GB), H100, y GPUs consumer de gama alta con 24 GB o más (RTX 3090, RTX 4090) para bfloat16; para int8, GPUs con 16 GB podrían ser suficientes.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con bfloat16 (24 GB) o en GPUs de 16 GB con int8.
- Opciones de despliegue: CTranslate2 (requiere versión >= 4.9.2); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jordimas/translategemma-12b-it-ct2 | 12B | no disponible | Gemma | CTranslate2 (bf16) | Solo texto, conversión optimizada |
| google/translategemma-12b-it | 12B | no disponible | Gemma | safetensors (original) | Incluye visión; referencia base |
| Otros modelos de traducción de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, NLLB, M2M-100 o Seamless) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Solo se ha convertido el submodelo de texto; las capacidades de visión del modelo original no están disponibles.
- La lista concreta de idiomas soportados no está detallada en la información proporcionada; la etiqueta "multilingual" es genérica.
- Riesgo de alucinación y errores de traducción inherentes a los modelos generativos, especialmente en dominios especializados o idiomas de bajos recursos.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Gemma: el uso comercial está sujeto a los Términos de Uso de Gemma de Google, que pueden imponer restricciones y obligaciones.
- Requiere CTranslate2 >= 4.9.2; versiones anteriores no son compatibles.
- El uso de cuantización int8 o int8_float16 reduce el uso de memoria pero puede degradar la precisión de la traducción.
- No se documentan limitaciones de longitud de contexto; se desconoce la ventana máxima efectiva.
- La conversión tiene pocas descargas (20) y ningún "like", lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jordimas/translategemma-12b-it-ct2
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- CTranslate2 (repositorio): https://github.com/OpenNMT/CTranslate2
- Términos de Uso de Gemma: https://ai.google.dev/gemma/terms
