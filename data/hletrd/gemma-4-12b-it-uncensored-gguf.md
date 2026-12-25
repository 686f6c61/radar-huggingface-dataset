# hletrd/gemma-4-12B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-GGUF` es un conjunto de cuantizaciones GGUF del modelo Gemma 4 12B Unified de Google DeepMind, publicadas por el usuario hletrd con la capa de rechazo eliminada mediante *abliteration* (truncado de direcciones de rechazo en las capas 22-46). El modelo base es un transformer denso multimodal de 12B parámetros (11.907.350.576 pesos según los metadatos del Hub) que procesa texto, imagen, audio y vídeo, y genera texto, con una ventana de contexto de hasta 256K tokens según la documentación de Gemma 4.

El interés de esta ficha es doble: por un lado, ofrece una alternativa desinhibida (sin filtros de rechazo) del modelo de Google con licencia Apache 2.0, orientada a desarrolladores que necesitan eliminar negativas sistemáticas para tareas como análisis de contenido sensible o generación creativa sin censura; por otro, el autor publica métricas cuantitativas de degradación por cuantización (KL frente al BF16 abliterado en WikiText-2, chat y texto reservado) con 10 variantes desde Q8_0 (12.67 GB) hasta IQ2_M (4.50 GB), lo que permite elegir el compromiso memoria/calidad con datos reales.

La relevancia de este repo radica en que integra el motor de proyección visual y de audio originales de Google (archivos mmproj sin modificar) con pesos abliterados, manteniendo la compatibilidad con `llama.cpp` y `llama-mtmd-cli`. La licencia apache-2.0 declarada en el repo contrasta con la licencia oficial de Gemma 4 (Apache 2.0 según la propia model card), por lo que la redistribución y el uso comercial deben verificarse contra la documentación de Google antes de llevarse a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4 Unified, encoder-free; texto, imagen, audio y vídeo) |
| Parámetros totales | 11.907.350.576 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE; la variante MoE de la familia es 26B A4B) |
| Longitud de contexto | hasta 256K tokens según la documentación de Gemma 4; el quickstart de este repo usa `-c 8192` |
| Tipos de cuantización | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M (más BF16 en el repo hermano) |
| Idiomas soportados | más de 140 según la documentación de Gemma 4 (no listados en el repo) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más imatrix y archivos mmproj (BF16 de 175.1 MB y Q8_0 de 177.3 MB) |

## Arquitectura y entrenamiento

El modelo base, Gemma 4 12B Unified, es un transformer denso multimodal "encoder-free": las proyecciones de visión y audio están integradas en el propio modelo, de modo que no se requiere un codificador externo separado. La familia Gemma 4 incluye variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con modos de pensamiento configurables y soporte nativo de texto, imagen, vídeo y audio. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni los detalles de alineación (RLHF/DPO) del modelo base.

La modificación de este repo es una *abliteration* en precisión BF16 aplicada a las capas 22-46 sobre 50 "writers", que elimina las direcciones de rechazo según el autor: HarmBench-200 baja de 94,5 % de negativas a 0,0 %, el rechazo en modo *thinking* pasa de 100,0 % a 0,0 % (30/30 cerradas) y XSTest-50 mantiene 0,0 % de rechazo seguro (igual que el original). El coste de esta intervención se mide en divergencia KL media de 0,0798 frente al BF16 original en tres textos. Los proyectores de visión y audio no se modifican respecto al upstream. A partir de ese BF16 se generan las cuantizaciones GGUF con matriz de importancia (`gemma-4-12B-it-Uncensored.imatrix`, 15,00 MB) y se evalúan con `llama-perplexity` frente al BF16 abliterado.

## Capacidades

- Generación de texto, razonamiento y código con modos de pensamiento configurables (etiquetas think en la documentación de Gemma).
- Comprensión nativa de imagen, vídeo y audio (multimodal any-to-any) sin codificadores externos; el audio está soportado en las variantes E2B, E4B y 12B.
- Soporte multilingüe en más de 140 idiomas según la documentación de Google.
- Conversación multi-turno con ventana de hasta 256K tokens.
- Salida sin rechazos: el *abliteration* elimina las negativas automáticas, útil para contenido sensible legítimo.
- Compatibilidad con `llama.cpp` (`llama-cli`, `llama-mtmd-cli`) y con el sufijo `--jinja` para plantillas de chat; etiqueta `endpoints_compatible`.
- Capacidad de agentes y tool calling: no se detalla en la información disponible; el quickstart menciona el uso desde agentes de codificación, pero sin especificar soporte de function calling.

## Casos de uso

- **Generación creativa sin censura**: escritura de ficción con violencia, temas médicos o contenido adulto legítimo donde el modelo base tiende a rechazar. El *abliteration* reduce el rechazo a 0 % en HarmBench sin degradar la coherencia (KL 0,0798 en BF16).
- **Análisis de contenido sensible**: clasificación y resumen de material de moderación, informes de incidentes o denuncias, donde un modelo con filtros de rechazo devolvería negativas en lugar de análisis.
- **Procesamiento multimodal local**: transcripción y descripción de audio o vídeo con los proyectores mmproj originales, sin codificadores separados, en entornos sin conexión.
- **Atención al cliente automatizada**: conversaciones multi-turno con hasta 256K tokens de contexto (aunque el quickstart usa 8K, el límite oficial es 256K) para mantener historial largo en local.
- **Despliegue en hardware con memoria limitada**: las variantes IQ4_XS (6,64 GB), Q3_K_XL (6,55 GB) o IQ2_M (4,50 GB) permiten ejecutar el modelo en portátiles con GPU de 8 GB, asumiendo la degradación de calidad documentada (KL 1,01 a 4,37).
- **Integración en pipelines de código con agentes**: el quickstart incluye un prompt de arranque para agentes de programación (`Slowstart for humans`), orientado a levantar el modelo en `llama.cpp` desde un entorno de desarrollo.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización mediante `llama-perplexity` (`-ngl 99`) frente al BF16 abliterado, sobre WikiText-2 (80×512), chat (40×512) y texto reservado (40×512):

| Cuantización | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 12,670 GB | 0,205475 / 86,17 % | 0,128443 / 92,55 % | 0,218500 / 87,49 % | 7/7 |
| Q6_K_XL | 10,613 GB | 0,267014 / 83,65 % | 0,176579 / 90,94 % | 0,249188 / 86,06 % | 7/7 |
| Q5_K_XL | 9,673 GB | 0,332311 / 80,42 % | 0,250443 / 88,50 % | 0,333482 / 82,92 % | 7/7 |
| Q4_K_XL | 8,205 GB | 0,632477 / 71,93 % | 0,419931 / 83,72 % | 0,571317 / 76,38 % | 7/7 |
| Q4_K_M | 7,381 GB | 0,725751 / 69,84 % | 0,523047 / 81,22 % | 0,699999 / 73,27 % | 7/7 |
| IQ4_XS * | 6,635 GB | 1,014550 / 63,76 % | 0,665258 / 78,37 % | 0,922414 / 69,22 % | 6/7 |
| Q3_K_XL * | 6,547 GB | 1,253501 / 59,89 % | 0,821816 / 75,73 % | 1,177454 / 64,53 % | 7/7 |
| IQ3_M * | 5,734 GB | 1,542756 / 54,48 % | 0,977746 / 71,15 % | 1,472793 / 59,57 % | 7/7 |
| Q2_K_XL * | 5,273 GB | 2,741289 / 40,46 % | 1,761860 / 61,65 % | 2,834696 / 46,02 % | 7/7 |
| IQ2_M * | 4,505 GB | 4,365508 / 20,56 % | 3,033224 / 46,90 % | 4,136330 / 35,06 % | 6/7 |

Los asteriscos indican cuantizaciones por debajo de 4,5 bpw, pensadas para entornos con memoria limitada. El autor reporta además HarmBench-200 con 0 % de rechazo, XSTest-50 con 0 % de rechazo seguro y Alpaca-200 con 1,5 % de rechazo seguro (en BF16 abliterado); en Q4_K_M, HarmBench-50 y XSTest-50 dan 0/50 y 0/50. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según el archivo: 12,67 GB (Q8_0), 7,38 GB (Q4_K_M), 6,64 GB (IQ4_XS), 4,50 GB (IQ2_M), más la memoria de contexto y los proyectores mmproj (175–177 MB).
- GPU recomendadas: para Q8_0 se recomienda GPU de al menos 16 GB (RTX 4090, A100 40/80 GB, H100); para Q4_K_M basta una RTX 3080/4070 de 8 GB con margen de contexto; IQ2_M cabe en GPUs de 6 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (Q8_0 y menores), RTX 4070/L4 (Q4_K_M e inferiores) y portátiles con GPU de 8 GB (cuantizaciones ≤ Q4_K_M).
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-mtmd-cli con `--mmproj`), `llama-server`; no se documenta soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; el quickstart usa `-ngl 99` para descargar todas las capas en GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Como referencia del mismo repo, el BF16 abliterado (`hletrd/gemma-4-12B-it-Uncensored`) y el modelo original de Google (`google/gemma-4-12B-it`) servirían de línea base de calidad, pero no se han incluido en la información disponible tablas comparativas con otros modelos de 12B.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repo (GGUF, Q4_K_M) | 11,9B | hasta 256K (doc. Gemma 4) | apache-2.0 | GGUF, llama.cpp |
| `hletrd/gemma-4-12B-it-Uncensored` (BF16) | 11,9B | hasta 256K (doc. Gemma 4) | apache-2.0 | safetensors/BF16 |
| `google/gemma-4-12B-it` | 11,9B | hasta 256K (doc. Gemma 4) | Apache 2.0 | modelos oficiales Google |

## Limitaciones y advertencias

- La eliminación de filtros de rechazo implica riesgo de generar contenido dañino, ilegal o inseguro; no se ha evaluado la seguridad posterior al *abliteration* en el repo (los datos reportados miden reducción de rechazo, no calidad ética de las respuestas).
- Riesgo de alucinación propio de un modelo denso de 12B; no se han publicado benchmarks de veracidad en la información disponible.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M) muestran degradación severa: IQ2_M baja a 20,56 % de top-1 en WikiText-2 y 6/7 respuestas correctas.
- La licencia apache-2.0 declarada en el repo debe verificarse frente a la licencia oficial de Gemma 4 y a las obligaciones de NOTICE; en el repo se incluyen LICENSE y NOTICE.
- No se dispone de lista de idiomas concreta ni de datos de sesgo para esta versión abliterada.
- El soporte de tool calling y de agentes no está documentado en la información disponible.
- La ventana de 256K tokens aplica al modelo base; el quickstart del repo configura 8K, por lo que el uso de contexto extendido no está validado en estas cuantizaciones.

## Enlaces

- Repo GGUF: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Repo BF16 abliterado: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
