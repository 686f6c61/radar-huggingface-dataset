# bcckfdn/cevher3-test-14

## Resumen

cevher3 es un modelo de lenguaje de 1.256 millones de parámetros desarrollado por el usuario bcckfdn y publicado en Hugging Face. Se trata de un modelo de generación de texto basado en la arquitectura Gemma3 con atención de ventana deslizante (SWA, sliding window attention), entrenado específicamente para turco e inglés. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo emplea 34 capas con una dimensión oculta de 1792 y una configuración de cabezas de atención de 28 cabezas de consulta frente a 4 cabezas de clave/valor (GQA, grouped-query attention), lo que reduce el coste de memoria en la caché KV durante la inferencia. Su ventana de contexto alcanza los 8192 tokens y el vocabulario es de 65.536 entradas. El entrenamiento se realizó sobre aproximadamente 31.654 millones de tokens, alcanzando una pérdida de validación de 2,7727.

La relevancia de este modelo radica en su tamaño compacto (1,25B) combinado con una arquitectura moderna derivada de Gemma3 y un enfoque bilingüe turco-inglés, un par de idiomas poco cubierto por los modelos abiertos de gran escala. Su reducido tamaño lo hace apto para despliegue en hardware de consumo, aunque la información pública disponible es limitada y no se han publicado resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Gemma3-SWA (sliding window attention) |
| Parámetros totales | 1.256.312.832 (1,26B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 34 |
| Dimensión oculta | 1792 |
| Cabezas de atención (Q/KV) | 28 / 4 |
| Vocabulario | 65.536 |
| Tokens de entrenamiento | ~31.654 millones |
| Mejor pérdida de validación | 2,7727 |

## Arquitectura y entrenamiento

cevher3 es un transformer decoder-only que sigue la arquitectura Gemma3 con atención de ventana deslizante. La configuración de 34 capas, dimensión oculta de 1792 y ratio de cabezas Q/KV de 28/4 indica el uso de grouped-query attention, que reduce la memoria de la caché KV y acelera la decodificación. La ventana de contexto de 8192 tokens y un vocabulario de 65.536 entradas son coherentes con la familia Gemma3. El modelo se entrenó sobre aproximadamente 31.654 millones de tokens, con una pérdida de validación final de 2,7727.

No se dispone de información pública sobre la composición exacta del dataset de entrenamiento, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones adicionales como decodificación especulativa. La model card únicamente documenta la arquitectura y las métricas de entrenamiento, sin detallar la mezcla de datos ni el proceso de ajuste.

## Capacidades

- Generación de texto en turco e inglés, con soporte conversacional según los tags del modelo.
- Razonamiento y generación de texto general de dominio abierto.
- Soporte de tool calling / function calling: no disponible en la información pública.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información pública.
- Capacidades multilingües limitadas a turco e inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es exclusivamente de texto.
- Compatible con text-generation-inference y endpoints según los tags del repositorio.

## Casos de uso

- Generación de texto y contenido en turco: el modelo puede redactar artículos, resúmenes y respuestas en turco con una ventana de 8192 tokens, adecuada para documentos de longitud media.
- Asistentes conversacionales bilingües turco-inglés: su naturaleza conversacional y su tamaño compacto permiten desplegar chatbots en entornos con recursos limitados.
- Traducción asistida turco-inglés: el modelo puede emplearse como base para tareas de traducción o parafraseo entre ambos idiomas, aunque sin garantías de calidad sin evaluación previa.
- Prototipado rápido en investigación: al ser un modelo de 1,26B parámetros, permite experimentar con fine-tuning y evaluación en una sola GPU de consumo.
- Generación aumentada por recuperación (RAG) en turco: con 8192 tokens de contexto puede incorporar fragmentos de documentos recuperados para responder preguntas sobre ellos.
- Clasificación y etiquetado de texto en turco: mediante prompting, puede adaptarse a tareas de análisis de sentimiento o categorización, aunque requeriría validación empírica.
- Despliegue en entornos con restricciones de memoria: su tamaño permite ejecutarlo en GPUs de consumo de gama media-alta, útil para demos y aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida de validación (2,7727) y el número de tokens de entrenamiento, sin resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más la caché KV para 8192 tokens de contexto (que puede añadir varios GB según el batch).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB para pesos; en 4 bits, aproximadamente 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más de VRAM para fp16 con contexto reducido; en cuantización 4 bits cabría en GPUs con 4 GB.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible). No se han publicado variantes GGUF, por lo que llama.cpp u Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponibles en la información pública.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cevher3 (bcckfdn) | 1,26B | 8192 | tr, en | Apache 2.0 | Hugging Face |
| Gemma 2 2B | 2,6B | 8192 | multilingüe | Gemma license | Hugging Face |
| Qwen2.5 1.5B | 1,5B | 32768 | multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2 1.7B | 1,7B | 8192 | inglés principalmente | Apache 2.0 | Hugging Face |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de resultados de benchmarks de cevher3 que permitan comparar rendimiento real. La principal diferencia de cevher3 es su especialización en turco, frente al enfoque más generalista de las alternativas.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgos; al entrenarse sobre datos no documentados, puede reproducir sesgos presentes en el corpus.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en tareas de conocimiento factual.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está garantizado.
- La model card no documenta el proceso de alineación (RLHF/DPO), por lo que la calidad conversacional y la seguridad de las respuestas no están validadas.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de documentación sobre el dataset de entrenamiento dificulta evaluar su idoneidad en producción.
- El repositorio tiene un tamaño de 17,6 GB, superior al esperado para 1,26B parámetros en fp16 (unos 2,5 GB), lo que sugiere la presencia de múltiples checkpoints o pesos en precisión completa; conviene revisar el contenido antes de descargar.
- No hay variantes cuantizadas publicadas, lo que limita el despliegue en entornos con poca memoria sin trabajo adicional de conversión.

## Enlaces

- Hugging Face: https://huggingface.co/bcckfdn/cevher3-test-14
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
