# mradermacher/finerich_27B-GGUF

## Resumen

`mradermacher/finerich_27B-GGUF` es una colección de cuantizaciones en formato GGUF del modelo base `inclusionAI/finerich_27B`, publicada por el usuario mradermacher. Se trata de un modelo conversacional de aproximadamente 26.900 millones de parámetros (26.895.998.464 pesos según los metadatos del Hub), empaquetado en un repositorio de 28,3 GB que incluye múltiples variantes de cuantización para su uso con motores de inferencia locales como llama.cpp u Ollama.

El propósito de este repositorio es facilitar el despliegue del modelo original en hardware con memoria limitada, ofreciendo versiones desde F16 hasta Q2_K. No se trata de un modelo entrenado por mradermacher, sino de una conversión estática del modelo de inclusionAI.

La relevancia de esta ficha radica en que permite evaluar rápidamente la disponibilidad, el tamaño y las opciones de cuantización del modelo, aunque la información pública disponible es escasa: no consta licencia, idiomas, pipeline ni resultados de benchmarks en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversión de pesos HF, `convert_type: hf`, `quantize_version: 2`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `inclusionAI/finerich_27B` en los datos proporcionados: no consta si es un transformer denso, un MoE o una arquitectura híbrida, ni se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica disponible corresponde al proceso de cuantización: el repositorio se generó con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que indica una conversión estática desde pesos Hugging Face a GGUF con tensores cuantizados. El campo `vocab_type` aparece vacío en los metadatos.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas, visión o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modos especiales (thinking mode, audio, visión): no disponibles.

## Casos de uso

- Inferencia local en equipos de sobremesa: al disponer de cuantizaciones Q4_K_M, Q3_K_M y Q2_K, el modelo puede ejecutarse con llama.cpp u Ollama en GPUs de consumo con 16-24 GB de VRAM, o incluso en CPU con cuantizaciones bajas.
- Despliegue en servidores sin GPU dedicada: las variantes Q3_K_S y Q2_K permiten servir el modelo en máquinas con RAM abundante pero sin acelerador, útil para prototipos y pruebas internas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye 12 variantes, lo que permite medir la degradación de calidad frente al modelo F16 en tareas conversacionales concretas.
- Integración en pipelines de agentes conversacionales: la etiqueta `conversational` y la compatibilidad con endpoints sugieren su uso como backend de chat en aplicaciones con API compatible con OpenAI.
- Fine-tuning posterior sobre el modelo base: los usuarios pueden descargar el modelo original `inclusionAI/finerich_27B` para ajuste y luego cuantizar con el mismo esquema.
- Investigación sobre eficiencia de cuantización: comparar IQ4_XS frente a Q4_K_M o Q5_K_M en un modelo de ~27B permite estudiar el compromiso entre tamaño y perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa según tamaño y cuantización):
  - F16: ~54 GB (no cabe en GPU de consumo).
  - Q8_0: ~29 GB.
  - Q6_K: ~22 GB.
  - Q5_K_M: ~19 GB.
  - Q4_K_M: ~16-17 GB.
  - Q3_K_M: ~13 GB.
  - Q2_K: ~10 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones Q5_K_M o inferiores.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q5_K_M o Q4_K_M; en RTX 3090 (24 GB) de forma equivalente; en GPUs de 16 GB con Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no son compatibles de forma nativa con GGUF en la mayoría de configuraciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base para establecer una comparativa rigurosa con alternativas de la misma categoría. A modo orientativo, los modelos de ~27B en GGUF suelen compararse con Gemma 2 27B, Qwen2.5 32B o Mistral Small 24B, pero no hay información en los datos proporcionados que permita contrastar parámetros, contexto, rendimiento ni licencia de `finerich_27B` frente a ellos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| finerich_27B (GGUF) | ~27B | no disponible | no disponible | Hugging Face (mradermacher) |
| Gemma 2 27B | 27B | 8K | Gemma Terms | Hugging Face |
| Qwen2.5 32B | 32B | 128K | Apache 2.0 / Qwen | Hugging Face |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar la licencia del modelo base `inclusionAI/finerich_27B` antes de desplegarlo en producción.
- Idiomas no disponibles: no consta qué idiomas soporta el modelo, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Contexto no disponible: se desconoce la ventana máxima, lo que limita el diseño de aplicaciones con contexto largo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks publicados no es posible cuantificarlo.
- Sesgos: no hay información sobre la composición del dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en producción.
- El repositorio es una conversión de terceros (mradermacher) y no el artefacto oficial del autor del modelo; conviene verificar la integridad frente al modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/finerich_27B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_27B
