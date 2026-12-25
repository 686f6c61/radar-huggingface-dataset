# kusurichan/qwen4-gemma4-transplant-hf

## Resumen

`qwen4-gemma4-transplant-hf` es un modelo experimental de tipo Mixture of Experts (MoE) publicado por el usuario kusurichan en Hugging Face. Se trata de una "trasplante" (port) de componentes de la familia Gemma 4 sobre el cuerpo principal de Qwen4-35B-A3B, según indica la model card del autor. El resultado se distribuye en formato safetensors en 16 shards con un total de 160,77 GB.

El modelo combina la arquitectura `Qwen4MoeForConditionalGeneration` con innovaciones de Gemma 4: tablas PLE (Per-Layer Embeddings) de n-gramas (137 por capa), capas conv1d y atención mixta linear/full con intervalo 4. La model card menciona una variante previa en GGUF F16 de 15,9 GB con 48,6 tok/s, perplejidad de 8,31 y una "tasa de caos multilingüe" del 25 %.

Su relevancia es limitada: no tiene descargas ni likes, la licencia no está declarada y la propia model card describe el resultado como caótico en multilingüe. Se trata de un experimento de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Qwen4MoeForConditionalGeneration (256 expertos + shared expert, QSA indexer, HC, MTP) con PLE n-gram, conv1d y atención mixta linear/full (intervalo 4) de Gemma 4 |
| Parametros totales | No disponible de forma explícita; el identificador sugiere 35B totales (35B-A3B), no verificado |
| Parametros activos | No disponible de forma explícita; el identificador sugiere 3B activos (A3B), no verificado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Safetensors (pesos sin cuantizar); existe una variante GGUF F16 del autor, no incluida en este repo |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (16 shards, 160,77 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen4-35B-A3B, un transformer MoE con hidden size 2048, 256 expertos enrutados más un shared expert, un indexador QSA, mecanismo HC y cabezal MTP (multi-token prediction). Sobre este backbone se trasplantan módulos de la familia Gemma 4: tablas PLE de n-gramas con 137 entradas por capa, capas convolucionales conv1d y una atención híbrida que alterna atención linear y full attention cada 4 capas. La model card informa de que las 12 de 12 capas o módulos previstos "aterrizaron" (12/12 着地) en la arquitectura `Qwen4MoeForConditionalGeneration`.

No hay información sobre el proceso de entrenamiento: no se indica número de tokens, composición del dataset, si hubo fine-tuning, RLHF o DPO. El trasplante se presenta como una operación de injerto de pesos y componentes entre dos familias de modelos, sin describir metodología de destilación o ajuste. Tampoco se documenta si el modelo fue evaluado tras el injerto en benchmarks estándar.

## Capacidades

- Generación de texto en formato safetensors, presumiblemente compatible con la arquitectura Qwen4MoE.
- Soporte de MTP (multi-token prediction) según la descripción del backbone, aunque no se detalla si está activado.
- Atención híbrida linear/full (intervalo 4) heredada del trasplante de Gemma 4.
- Tablas PLE de n-gramas por capa (137 por capa) como mecanismo de representación condicionada por capa.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo thinking ni razonamiento matemático.
- El autor advierte de un "caos multilingüe" del 25 % en la variante GGUF de referencia, lo que sugiere degradación lingüística.

## Casos de uso

- Investigación sobre trasplantes de arquitecturas híbridas: el modelo sirve como objeto de estudio para analizar si los módulos PLE n-gram, conv1d y atención mixta de Gemma 4 son compatibles con un backbone Qwen4MoE sin reentrenamiento.
- Experimentación en inferencia MoE a gran escala: con 160,77 GB de pesos en safetensors, permite probar pipelines de carga en shards y técnicas de paralelismo de expertos en infraestructura multi-GPU.
- Estudio de degradación lingüística: la métrica de caos multilingüe del 25 % documentada por el autor puede reproducirse para caracterizar el efecto del trasplante sobre la coherencia en distintos idiomas.
- Comparación de mecanismos de atención: al mezclar atención linear y full cada 4 capas, resulta útil para medir coste computacional y calidad frente a un Qwen4 estándar.
- Pruebas de perplejidad como validación de integridad: la variante GGUF reporta ppl 8,31, lo que permite usar la perplejidad como señal de que los pesos se fusionaron correctamente en caso de repetir el proceso con safetensors.
- No se recomienda para aplicaciones de producción (atención al cliente, generación de código, agentes, etc.) por la ausencia de licencia, benchmarks y calidad lingüística verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato numérico de la model card es la referencia a la variante GGUF F16 del mismo trasplante: 15,9 GB, 48,6 tok/s, perplejidad 8,31 y caos multilingüe del 25 %. No se detallan weights exactos del checkpoint safetensors ni el hardware empleado en esa medición.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo pesa 160,77 GB en safetensors, lo que exige al menos esa cantidad de memoria de dispositivo para carga completa en BF16/FP16, más overhead de activaciones y KV cache.
- GPU recomendadas para carga completa: múltiples A100 80 GB, H100 80 GB o H200; el reparto en 16 shards sugiere paralelismo de tensor o de expertos en nodo multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 ni en tarjetas homólogas para el checkpoint safetensors. La variante GGUF F16 de 15,9 GB del autor sí cabe en GPU de consumo, pero no está incluida en este repo.
- Despliegue: no se documenta soporte en vLLM, TGI, llama.cpp u Ollama para estos safetensors. Existe una variante GGUF del autor (fuera de este repo) que presume uso con llama.cpp, ejecutada en un Intel Core i5 según la model card.
- Latencia: 48,6 tok/s en la variante GGUF F16 referida por el autor, sobre hardware Core i5 no especificado; no hay cifras para los safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-gemma4-transplant-hf (este) | ~35B totales / ~3B activos (no verificado) | No disponible | Ppl 8,31 en variante GGUF (fuente: autor) | No disponible | HF, safetensors 160,77 GB |
| Qwen4-35B-A3B (backbone original) | 35B totales / 3B activos | No disponible en la info | No disponible | No disponible | No disponible |
| Gemma 4 26B-A4B (origen del trasplante) | 26B totales / 4B activos | No disponible | No disponible | No disponible | No disponible |
| qwen4-gemma4-transplant-f16.gguf (variante del autor) | Igual al trasplante | No disponible | 48,6 tok/s, ppl 8,31, caos multilingüe 25 % | No disponible | No disponible como enlace directo |

Los modelos comparables concretos no están disponibles en la información proporcionada; las filas del backbone y de Gemma 4 se derivan únicamente de las menciones textuales de la model card.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso de uso comercial ni siquiera de uso personal. Contactar al autor antes de cualquier uso.
- Sin benchmarks ni evals publicados: imposible comparar con Qwen4 o Gemma 4 estándar.
- Caos multilingüe del 25 % en la variante GGUF del autor; el comportamiento en safetensors no se ha medido.
- Perplejidad 8,31 es una cifra relativamente alta para modelos de este tamaño; puede indicar degradación tras el injerto.
- El proceso de trasplante no está documentado (ni tokenizador, ni cómo se alinearon embeddings entre Qwen4 y Gemma 4), lo que dificulta reproducirlo.
- Parámetros totales y activos no están verificados; cualquier estimación de VRAM debe partir del tamaño real del repo (160,77 GB).
- 0 descargas y 0 likes en el momento de la consulta; el modelo se publicó y actualizó el mismo día (25-12-2026), por lo que no ha sido validado por la comunidad.
- Riesgo de alucinación elevado: cualquier modelo híbrido con componentes trasplantados sin reentrenamiento suele tener problemas de coherencia.
- No hay garantía de que los safetensors sean directamente compatibles con transformers, vLLM o llama.cpp sin un `trust_remote_code` y una implementación específica de `Qwen4MoeForConditionalGeneration` con el trasplante.

## Enlaces

- Hugging Face: https://huggingface.co/kusurichan/qwen4-gemma4-transplant-hf
- Variante GGUF citada en la model card: no disponible como enlace directo
- Modelo de origen Qwen4-35B-A3B: no disponible como enlace directo en la información proporcionada
- Modelo de origen Gemma 4 26B-A4B: no disponible como enlace directo en la información proporcionada
- Paper, blog, demo o repositorio adicional: no disponibles
