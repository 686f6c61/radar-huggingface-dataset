# Baekpica/NemoChonk-Flash-422B-A24B-Preview-VQ-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-VQ-GGUF es una cuantización experimental de muy bajo bit del modelo Mistral 5 Flash Preview (422B-A24B), un híbrido de atención lineal, atención dispersa y mezcla de expertos latente desarrollado por Mistral. El modelo base tiene una ventana de contexto nativa de 1.048.576 tokens, torre de visión y un bloque de borrador MTP de 3 tokens para decodificación especulativa. Esta versión GGUF, publicada por Baekpica, comprime el checkpoint original de 258 GB a 117,3 GB de partes GGUF mediante cuantización vectorial (hVQ) con retroalimentación de error estilo GPTQ/GPTVQ, almacenando los expertos enrutados a 1,6–2,6 bits por peso.

La relevancia de esta ficha radica en que demuestra que un modelo de 422B parámetros puede ejecutarse en un único DGX Spark de 128 GB con contexto de 1M tokens, manteniendo una fidelidad numérica elevada frente al original (KL media de 4,1e-7 en logits frontera entre 2K y 64K). Es una release claramente experimental, orientada a despliegues con memoria limitada y a la investigación en técnicas de cuantización extrema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: atención lineal (gated deltaproduct), atención dispersa (DSA) y mezcla de expertos latente (MoE) con bloque MTP |
| Parametros totales | 422B (modelo base); pesos completos en metadatos del Hub: 14.883.942.955 |
| Parametros activos | 24B (A24B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | hVQ (vector quantization con calibración ponderada y error feedback GPTQ/GPTVQ); expertos enrutados a 1,6–2,6 bits/peso; resto en BF16/MXFP4 según el checkpoint original |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (partes nombradas con manifiesto, configuración y tokenizador) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de Mistral que combina atención lineal con gated deltaproduct, atención dispersa (DSA) y una mezcla de expertos latente. Incluye un bloque MTP (multi-token prediction) de 3 tokens que actúa como borrador para decodificación especulativa. El checkpoint original pesa 258 GB con expertos enrutados en MXFP4 y el resto en BF16. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

Esta versión GGUF se ha generado con hVQ: primero se construyen codebooks ponderados por calibración y después cada código de experto enrutado se reasigna mediante retroalimentación de error estilo GPTQ/GPTVQ a través de la correlación de entradas del experto. Los expertos enrutados concentran el 96 % de los pesos y se almacenan a 1,6–2,6 bits por peso. El runtime CUDA para esta release se añade mediante el PR #180 de ds4-dfm-rs. La conversión se valida con la referencia de PyTorch en `tools/` y con teacher forcing sobre un conjunto reservado de 30 filas y 134.819 posiciones nunca usadas en calibración.

## Capacidades

- Generación de texto y razonamiento con ventana de contexto de hasta 1.048.576 tokens.
- Capacidades de visión: pipeline image-text-to-text con torre de visión leída desde SSD.
- Decodificación especulativa mediante bloque MTP de 3 tokens.
- Soporte de tool calling y validación de grupos de llamadas a herramientas por parte del servidor.
- Razonamiento multi-paso y uso en agentes con transcripciones largas.
- Capacidades multilingües en 11 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh, ar).
- Atención dispersa con indexador propio que direcciona filas K/V antiguas en SSD más allá de los 524.288 tokens más recientes.
- Modo de dos bancos de texto (`--max-seqs 2 --mtp-mode off`) para concurrencia básica.

## Casos de uso

- Agentes con transcripciones largas: el modelo puede mantener conversaciones de más de 8.000 tokens reutilizando contexto tras reinicios del servidor (el caso medido reutilizó 8.192 tokens de una conversación de 8.531). Adecuado porque el contexto nativo de 1M tokens y el direccionamiento en SSD de K/V antiguas permiten sesiones de agente extensas sin truncar.
- Procesamiento de documentos extensos con visión: el pipeline image-text-to-text y la torre de visión permiten analizar documentos escaneados o capturas dentro de prompts largos, aunque las imágenes deben servirse en el carril serie.
- Generación de código con tool calling: el servidor valida grupos de llamadas a herramientas antes de enviarlos y mantiene las llamadas malformadas en texto, lo que facilita integrarlo en pipelines de CI/CD con llamadas a funciones.
- Despliegue en hardware con memoria limitada: con 103,3 GiB de pesos residentes y el resto en SSD, cabe en un DGX Spark de 128 GB, lo que permite servir un modelo de 422B en una única máquina.
- Análisis de contexto de 1M tokens: útil para resúmenes o preguntas sobre corpus muy grandes; el prefill de 1.047.552 tokens se midió en 14 minutos a 1.248 tokens/s de media.
- Investigación en cuantización extrema: el modelo sirve como banco de pruebas para técnicas hVQ, GPTQ/GPTVQ y error feedback en expertos MoE a 1,6–2,6 bits.
- Asistencia multilingüe: cubre 11 idiomas, adecuado para atención al cliente o traducción en entornos europeos y asiáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay métricas de rendimiento de inferencia y de fidelidad numérica:

| Metrica | Valor |
|---|---|
| Prefill a 64K (GB10, DGX Spark) | 1.542,16 tokens/s (pico); 1.502,78 en el barrido de 65.472 |
| Decode a 64K con 3 propuestas MTP | 37,03–37,40 tokens/s |
| Decode a 1.047.552 tokens | 17,73 tokens/s |
| Prefill a 1.047.552 tokens | 1.109,67 tokens/s en el último tramo; 1.248 tokens/s de media en 14 minutos |
| Decode plano a 64K (build anterior) | 17,45 tokens/s |
| KL media de logits frontera 2K–64K vs build anterior | 4,1e-7 (mismo top choice) |
| KL por chunks de 96 filas en este build | 2,7e-6 |
| Tiempo hasta primer token tras resultados de herramienta de 2–5K tokens | reducción del 16–19 % |
| Memoria disponible al final de la ejecución de 1M | ≥ 4,28 GiB |
| Acuerdo de top choices en intercambio de herramienta de referencia | 98/144 al leer definición, 37/37 al generar llamada, 14/15 al responder |

## Requisitos de hardware

- VRAM/RAM: 103,3 GiB de pesos residentes; el resto (tabla de tokens, torre de visión y K/V antiguas más allá de 524.288 tokens) se lee de SSD. El checkpoint original completo son 258 GB.
- GPU recomendadas: DGX Spark con GB10 (128 GB) es el objetivo declarado y el hardware medido.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 con 24 GB, etc.) por el tamaño de los pesos residentes.
- Opciones de despliegue: servidor ds4-dfm-rs con CUDA (`make cuda-spark`, `./ds4-server --cuda -m "$MODEL" ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; el decode depende del prompt y de la tasa de aceptación de propuestas MTP (64 tokens requirieron 17 pasos de verificación a 64K y 24 a 1M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-VQ-GGUF | 422B totales, 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | GGUF (hVQ, 1,6–2,6 bits en expertos) | Hugging Face, 12.198 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales, 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Checkpoint original 258 GB (MXFP4 + BF16) | Hugging Face (modelo base) |
| Otros modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Release experimental de bajo bit: los expertos enrutados están a 1,6–2,6 bits por peso, muy por debajo de los cuantizados GGUF de 4 bits habituales; la calidad puede degradarse en tareas sensibles.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; el acuerdo limitado con el target CUDA (98/144, 37/37, 14/15) sugiere que la fidelidad no es perfecta en todos los pasos.
- Recuperación de un prompt completo de 1M tokens no está probada; solo se verificó la recuperación desde 131.151 tokens no cacheados.
- El rendimiento depende del prompt y de la aceptación de propuestas MTP; a partir de 524.288 tokens el paso de decode lee filas K/V de SSD.
- Imágenes fijas y MTP requieren el carril serie; la concurrencia se limita a dos bancos de texto con MTP desactivado.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license; revisar el archivo LICENSE.md antes de uso comercial.
- Requiere hardware específico (DGX Spark/GB10) y el runtime ds4-dfm-rs; no hay soporte documentado para vLLM, llama.cpp u Ollama.
- Los datos de entrenamiento, sesgos y composición del dataset del modelo base no están disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Baekpica/NemoChonk-Flash-422B-A24B-Preview-VQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- PR de runtime CUDA: https://github.com/Baekpica/ds4-dfm-rs/pull/180
- Código fuente probado: https://github.com/Baekpica/ds4-dfm-rs/tree/cf5657a86055d1c273a50af6a44f5b99cebf5fa8
- CSV de velocidad 2K–64K: https://github.com/Baekpica/ds4-dfm-rs/blob/cf5657a86055d1c273a50af6a44f5b99cebf5fa8/speed-bench/gb10_spark_nemochonk_hvq_68a3b46d_mtp3.csv
- CSV de velocidad 64K–1M: https://github.com/Baekpica/ds4-dfm-rs/blob/cf5657a86055d1c273a50af6a44f5b99cebf5fa8/speed-bench/gb10_spark_nemochonk_hvq_68a3b46d_mtp3_long.csv
- Documentación de campaña de optimización: https://github.com/Baekpica/ds4-dfm-rs/blob/cf5657a86055d1c273a50af6a44f5b99cebf5fa8/docs/evidence/campaigns/2026-12/nemochonk-optimization.md
- Límites y switches del runtime: https://github.com/Baekpica/ds4-dfm-rs/blob/cf5657a86055d1c273a50af6a44f5b99cebf5fa8/docs/models/nemochonk-vq.md
