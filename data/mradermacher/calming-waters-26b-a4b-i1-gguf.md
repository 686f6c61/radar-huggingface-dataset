# mradermacher/Calming-Waters-26B-A4B-i1-GGUF

## Resumen

Calming-Waters-26B-A4B-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Sorihon/Calming-Waters-26B-A4B. El nombre indica una arquitectura MoE (Mezcla de Expertos) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token (sufijo A4B), lo que lo sitúa en la categoría de modelos de razonamiento y conversación con coste de inferencia reducido. El repositorio de pesos completos declara 25.971.339.550 parámetros según los metadatos del Hub.

Su relevancia práctica radica en que ofrece variantes cuantizadas (Q2 a Q6, incluyendo formatos IQ y K-quants) con calibración imatrix, lo que permite ejecutar un modelo de ~26B en GPUs de consumo y en entornos con VRAM limitada. El repo ocupa 141,1 GB en total al incluir todas las variantes. La información pública disponible es escasa: la model card del autor base no está incluida en los metadatos y la ficha se limita a un listado de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Transformer con mezcla de expertos, segun nomenclatura A4B) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (segun sufijo A4B; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

La nomenclatura del modelo sugiere una arquitectura de mezcla de expertos (MoE) con alrededor de 26B de parámetros totales y ~4B activos por token, lo que reduce el coste computacional por paso de decodificación frente a un modelo denso del mismo tamaño. No se dispone de información sobre el número de expertos, el mecanismo de enrutamiento, la longitud de contexto nativa ni los detalles de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

Las cuantizaciones de este repositorio se han generado con el pipeline de mradermacher (`quantize_version: 2`, `convert_type: hf`) empleando calibración imatrix (indicada por el sufijo `i1` y la etiqueta `imatrix`), una técnica que pondera la cuantización según la importancia de los tensores, mejorando la calidad en bits bajos respecto a cuantizaciones sin calibración. La etiqueta `nicoboss` aparece en los metadatos de la model card.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`), es decir, puede servirse mediante APIs compatibles con el formato de inferencia estándar.
- Razonamiento y generación de código: capacidad esperable en un modelo de ~26B MoE, aunque no está documentada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las variantes Q4_K_M e IQ4_XS permiten ejecutar un modelo MoE de ~26B con ~4B activos en GPUs de 16-24 GB de VRAM, útil para prototipado y desarrollo sin infraestructura de datacenter.
- Servicio de chat conversacional en producción con coste reducido: al activar solo ~4B parámetros por token, el throughput es mayor que el de un modelo denso de 26B, adecuado para atención al cliente o asistentes de productividad.
- Despliegue en entornos con restricciones de memoria: las variantes Q2_K e IQ2 permiten ejecutar el modelo en equipos con 8-12 GB de VRAM o en CPU con llama.cpp, a costa de una pérdida de calidad notable.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de 20 variantes del mismo modelo, lo que permite medir el impacto de la cuantización en tareas concretas antes de elegir una para producción.
- Integración en pipelines de inferencia con Ollama o llama.cpp: el formato GGUF es directamente consumible por estas herramientas, lo que simplifica el despliegue en estaciones de trabajo y servidores sin GPU dedicada.
- Fine-tuning o destilación sobre el modelo base: los pesos originales en safetensors (repo Sorihon/Calming-Waters-26B-A4B) permiten adaptaciones con LoRA o QLoRA, mientras las cuantizaciones sirven para evaluar el comportamiento antes de invertir en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (MoE ~26B totales, ~4B activos; el peso total debe residir en memoria):
  - Q2_K / IQ2: ~9-11 GB
  - Q3_K_M: ~12-14 GB
  - Q4_K_M / IQ4_XS: ~15-17 GB
  - Q5_K_M: ~18-20 GB
  - Q6_K: ~21-23 GB
  - FP16 (no incluido en este repo): ~52 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB o H100 para mayor contexto o batching; GPUs de 16 GB (RTX 4080, A4000) para Q3_K_M o IQ4_XS.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 12 GB hasta Q5_K_M en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; vLLM y TGI requieren pesos en safetensors o AWQ/GPTQ, no GGUF.
- Latencia y throughput estimados: no disponible. Al ser MoE con ~4B activos, se espera un throughput superior al de un denso de 26B, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Calming-Waters-26B-A4B-i1-GGUF | ~26B totales / ~4B activos | no disponible | no disponible | GGUF (multi-cuant) | Cuantizaciones imatrix de un MoE de ~26B |
| Sorihon/Calming-Waters-26B-A4B | ~26B totales / ~4B activos | no disponible | no disponible | safetensors | Modelo base del que derivan estas cuantizaciones |
| Mixtral 8x7B (referencia de categoria) | ~46,7B totales / ~12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE mas grande y con licencia permisiva |
| Qwen2.5-32B (referencia densa) | ~32B | 128K | Apache 2.0 (segun variante) | safetensors, GGUF | Denso, mayor coste por token que un MoE A4B |

La comparativa con modelos de referencia se ofrece solo como orientación de categoría; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La información pública es mínima: no se documentan licencia, idiomas, contexto ni detalles de entrenamiento, lo que impide confirmar el uso comercial permitido. Verificar la licencia del modelo base (Sorihon/Calming-Waters-26B-A4B) antes de desplegar en producción.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados no se puede estimar la fiabilidad en tareas factuales.
- Las cuantizaciones de 1 y 2 bits (IQ1, IQ2, Q2) degradan notablemente la calidad; no se recomiendan para producción salvo en entornos con memoria muy limitada.
- Al ser un MoE, el peso completo del modelo (~26B) debe cargarse en memoria aunque solo se activen ~4B por token; las estimaciones de VRAM deben basarse en el tamaño total cuantizado, no en los parámetros activos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay información sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos del inglés.
- El tamaño del repo (141,1 GB) obliga a descargar solo la variante GGUF necesaria, no el repositorio completo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Calming-Waters-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Calming-Waters-26B-A4B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
