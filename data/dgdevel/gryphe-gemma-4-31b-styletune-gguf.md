# dgdevel/Gryphe-Gemma-4-31B-StyleTune-GGUF

## Resumen

Gryphe-Gemma-4-31B-StyleTune-GGUF es una colección de cuantizaciones GGUF del modelo Gemma-4-31B-StyleTune, un ajuste fino de estilo realizado por Gryphe sobre la familia Gemma 4 de Google. El repositorio, publicado por el usuario dgdevel, contiene tres variantes de cuantización (MY-Q6_K_XL, MY-Q5_K_M/MY-IQ5_K_M y MY-Q4_K_XL) generadas con llama-quantize a partir de los pesos BF16 de bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF.

El modelo base está orientado a conversación, instrucciones y escritura creativa, con un ajuste de estilo ("style-tune") que busca modular el tono y la voz de las respuestas. Con 32.106.631.740 parámetros (aproximadamente 32.100 millones), es un modelo denso de gran tamaño pensado para ejecutarse en local con llama.cpp y otros runners compatibles con GGUF.

Su relevancia actual radica en que ofrece variantes de cuantización con esquemas de precisión mixta diseñados para mitigar la degradación en contextos largos (hasta 25-30k tokens), manteniendo las primeras y últimas capas en Q8_0 o F32/F16 según la variante, lo que resulta útil para despliegues en hardware con VRAM limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), detalles específicos no disponibles |
| Parámetros totales | 32.106.631.740 (~32,1 mil millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en los metadatos; la model card menciona degradación a partir de 25-30k tokens en cuantizaciones Q4 |
| Tipos de cuantización | GGUF: MY-Q6_K_XL (~28 GB), MY-Q5_K_M / MY-IQ5_K_M (~24 GB), MY-Q4_K_XL (~20 GB); esquemas mixtos Q4_0, Q6_K, Q8_0, F16 y F32 por tensor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde BF16) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Gemma 4 de Google, con 32.106.631.740 parámetros según los metadatos del Hub. La model card no proporciona detalles sobre la arquitectura interna (número de capas, dimensión de atención, uso de atención lineal o híbrida, etc.), por lo que no es posible confirmarlos a partir de la información disponible. Los tensores observados en los comandos de cuantización (attn_k, attn_q, attn_v, attn_output, ffn_up, ffn_down, ffn_gate, token_embd, layer_output_scale, rope_freqs) son consistentes con una arquitectura transformer densa clásica con FFN de tipo SwiGLU.

Gryphe realizó un ajuste fino de estilo ("style-tune") sobre Gemma-4-31B, orientado a conversación, instrucciones y escritura creativa. No se dispone de información sobre el dataset de entrenamiento, número de tokens, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas específicas del ajuste. Las cuantizaciones de dgdevel se generaron con `llama-quantize` aplicando reglas por nombre de tensor para mantener en mayor precisión (Q8_0, F16 o F32) las capas normalización, escalas de salida, frecuencias RoPE y las primeras/últimas capas, con el objetivo declarado de reducir la pereza del modelo cuantizado a Q4 tras 25-30k tokens de contexto.

## Capacidades

- Generación de texto conversacional e instructivo.
- Escritura creativa con estilo modulado mediante el ajuste de estilo de Gryphe.
- Razonamiento y respuesta a instrucciones multi-turno.
- Capacidad multilingüe: no confirmada en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades de visión o audio: no confirmadas en la información disponible.
- Modo de pensamiento ("thinking"): no confirmado en la información disponible.

## Casos de uso

- Escritura creativa asistida: el ajuste de estilo de Gryphe permite generar narrativa, diálogos y descripciones con una voz consistente, adecuado para autores que necesitan borradores con tono controlado.
- Chat conversacional local: con ~32B parámetros en GGUF, puede ejecutarse en estaciones de trabajo con GPU de 24-48 GB para asistentes personales sin dependencia de la nube.
- Generación de contenido editorial: producción de artículos, guiones o copy con instrucciones de estilo, aprovechando la naturaleza instructiva del modelo.
- Prototipado de aplicaciones LLM: al estar en formato GGUF, es compatible con llama.cpp, Ollama y servidores compatibles con endpoints, lo que facilita pruebas locales antes de migrar a producción.
- Análisis y resumen de documentos largos: la variante MY-Q5_K_M conserva las primeras y últimas 8 capas en Q8_0 para mitigar la degradación más allá de 25-30k tokens, útil en tareas de contexto extendido.
- Investigación sobre cuantización: las tres variantes publicadas con esquemas mixtos documentados permiten comparar calidad frente a tamaño y estudiar el impacto de la cuantización en modelos de 32B.
- Despliegue en entornos con VRAM limitada: la variante MY-Q4_K_XL (~20 GB) permite ejecutar el modelo en GPUs de 24 GB (por ejemplo, RTX 4090) con contexto moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20 GB para MY-Q4_K_XL, ~24 GB para MY-Q5_K_M/MY-IQ5_K_M y ~28 GB para MY-Q6_K_XL, sin contar la caché KV, que crece con la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) o RTX 4090 (24 GB) para la variante Q4 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con la variante MY-Q4_K_XL (~20 GB) y contexto limitado; las variantes Q5 y Q6 requieren GPUs de 24-32 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, servidores compatibles con endpoints OpenAI; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| dgdevel/Gryphe-Gemma-4-31B-StyleTune-GGUF | ~32,1B | No disponible | Apache 2.0 | GGUF | Hugging Face |
| Gryphe/Gemma-4-31B-StyleTune (base) | ~32,1B | No disponible | Apache 2.0 | Safetensors (presumible) | Hugging Face |
| bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF | ~32,1B | No disponible | Apache 2.0 | GGUF | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4, es previsible que herede los sesgos del modelo base, pero no se confirma.
- Riesgo de alucinación: no cuantificado; los modelos de 32B en tareas abiertas presentan riesgo de generar contenido plausible pero incorrecto.
- Limitaciones de contexto: la model card advierte de "pereza" en cuantizaciones Q4 tras 25-30k tokens de contexto, lo que sugiere degradación en ventanas largas.
- La variante MY-Q5_K_M/MY-IQ5_K_M con imatrix requiere el fichero imatrix-coding.gguf para la versión con datos; la versión data-free no lo usa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Gemma 4 de Google, que pueden incluir términos adicionales de uso aceptable.
- Caveats para producción: no hay información sobre tool calling, agentes ni multilingüismo verificado; conviene validar estas capacidades antes de desplegar en escenarios que las requieran.
- El repositorio ocupa 120,2 GB, lo que implica descargas grandes si se quieren todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/dgdevel/Gryphe-Gemma-4-31B-StyleTune-GGUF
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-31B-StyleTune
- Cuantizaciones BF16 de referencia: https://huggingface.co/bartowski/Gryphe_Gemma-4-31B-StyleTune-GGUF
