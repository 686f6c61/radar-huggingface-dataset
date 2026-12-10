# abhirajratna/anlp-a2-moe-v1

## Resumen

anlp-a2-moe-v1 es un modelo de traducción automática decoder-only entrenado desde cero por el usuario abhirajratna en el contexto de un trabajo académico de la asignatura ANLP (Advanced Natural Language Processing). El modelo traduce vietnamita a inglés y japonés a inglés, y forma parte de una familia de cinco variantes que difieren únicamente en la capa feed-forward, lo que lo convierte en un artefacto experimental orientado a comparar configuraciones de FFN más que en un modelo listo para producción.

A pesar del sufijo "moe" en su identificador, la model card indica que esta variante concreta emplea un FFN denso de dos capas con anchura oculta de 2048 y que los 33.563.136 parámetros están activos en cada token. La arquitectura es un transformer decoder-only de 8 capas, dimensión de modelo 512 y 8 cabezas de atención, con un vocabulario compartido de 16.384 tokens byte-level BPE para los tres idiomas.

Su relevancia es fundamentalmente didáctica y de investigación: demuestra que un modelo de apenas 33 millones de parámetros, entrenado con unos 114 millones de tokens en 3 épocas, puede alcanzar BLEU de 44,11 en vi→en y 34,11 en ja→en sobre el split de test. Es un punto de referencia útil para estudiar el efecto de distintas capas FFN con un presupuesto de cómputo muy reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (FFN denso de 2 capas, anchura oculta 2048) |
| Parámetros totales | 33.563.136 |
| Parámetros activos | 33.563.136 (no es MoE pese al nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | vietnamita (vi), japonés (ja), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,1 GB), con código de carga en `code/part1/` |

Otros datos técnicos: 8 capas, d_model 512, 8 cabezas de atención, vocabulario de 16.384 tokens (byte-level BPE compartido vi/ja/en), pico de learning rate 0,0005, 9.933 pasos de entrenamiento.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 8 capas, d_model de 512 y 8 cabezas de atención. La variante v1 usa una capa feed-forward densa de dos capas MLP con anchura oculta de 2048; las otras cuatro variantes de la familia cambian solo esta capa, lo que permite aislar su impacto en la calidad de traducción. El tokenizador es un BPE byte-level de 16.384 entradas compartido entre vietnamita, japonés e inglés, lo que evita fragmentaciones asimétricas entre pares de idiomas.

El entrenamiento se realizó desde cero sobre el dataset belumind/en-vi-ja-curated-500k-triplets, con 114.291.660 tokens no-pad procesados en 3 épocas y 9.933 pasos, y un pico de learning rate de 0,0005. La model card no documenta el uso de RLHF, DPO ni ninguna fase de alineación posterior; tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El formato de entrada es `<|vi|> origen <|en|>` (o `<|ja|> ...`), y el modelo continúa generando la traducción al inglés hasta `<|eos|>`.

## Capacidades

- Traducción vietnamita → inglés y japonés → inglés con un único modelo y tokenizador compartido.
- Generación autoregresiva decoder-only con decodificación greedy documentada.
- Manejo de tres idiomas en un vocabulario BPE byte-level de 16.384 tokens.
- Formato de prompt con tokens especiales de idioma (`<|vi|>`, `<|ja|>`, `<|en|>`, `<|eos|>`).
- Carga reproducible mediante el código incluido en el repo (`load_pretrained` y `tokenizers.Tokenizer.from_file`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica vi→en: el modelo puede procesar textos de dominio general con BLEU de 44,11 en el split de test, adecuado para borradores que luego revise un humano.
- Localización de contenido japonés a inglés: con BLEU de 34,11 y chrF de 58,07, sirve para pretraducir fichas de producto o entradas de blog antes de la edición final.
- Prototipado académico de pipelines de traducción: su tamaño de 33M parámetros permite entrenar y evaluar variantes en una sola GPU, útil para experimentos de ablación de arquitectura.
- Generación de pares paralelos sintéticos: se puede usar para aumentar datasets de vi-en o ja-en con revisión posterior, dado su bajo coste de inferencia.
- Baseline en investigación de eficiencia: sirve como referencia para comparar técnicas de destilación, cuantización o arquitecturas MoE frente a un FFN denso.
- Despliegue en entornos con recursos mínimos: al ocupar 0,1 GB en safetensors, cabe en CPU y en GPUs de gama baja para traducción por lotes de baja latencia.

## Benchmarks y rendimiento

Split de test: 24.792 tripletas (49.584 traducciones). Firma sacreBLEU: `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp|version:2.6.0`.

| Métrica | vi→en | ja→en | Global |
|---|---|---|---|
| Perplejidad (tokens objetivo) | 3,367 | 4,354 | 3,829 |
| BLEU (greedy) | 44,11 | 34,11 | 39,15 |
| chrF (greedy) | 63,89 | 58,07 | 60,98 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,5M parámetros ≈ 134 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer y también en CPU; el repo de 0,1 GB permite ejecución en portátiles sin GPU dedicada.
- Opciones de despliegue: el código propio del repo (`code/part1/`) con PyTorch y la librería `tokenizers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| anlp-a2-moe-v1 | 33,5M | no disponible | vi, ja, en | no disponible | Traducción decoder-only desde cero, FFN denso |
| Otras variantes de la familia ANLP A2 (4 modelos) | 33,5M (presumiblemente) | no disponible | vi, ja, en | no disponible | Misma arquitectura, distinta capa FFN |
| MarianMT (Helsinki-NLP) | ~74M (modelos base) | 512 tokens aprox. | múltiples pares | Apache 2.0 / MIT según variante | Transformer encoder-decoder especializado en traducción |
| NLLB-200 distilled 600M | 600M | 512 tokens | 200 idiomas | CC-BY-NC 4.0 | Traducción multilingüe masiva |

La comparación con MarianMT y NLLB se ofrece como referencia de categoría; no se dispone de evaluaciones cruzadas en el mismo split para establecer una comparación de rendimiento directa.

## Limitaciones y advertencias

- El nombre "moe" es engañoso: la model card confirma que esta variante usa un FFN denso, no un mixture-of-experts.
- Solo traduce hacia inglés; no soporta en→vi, en→ja ni traducción entre vi y ja.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido.
- No se documenta la longitud de contexto máxima, lo que dificulta planificar el truncado en producción.
- Riesgo de alucinación y de traducciones literales en dominios especializados (legal, médico, técnico) no representados en el dataset de entrenamiento.
- El dataset de entrenamiento es una selección curada de 500k tripletas; puede introducir sesgos de dominio y de registro.
- El modelo es un artefacto académico con 9 descargas y 0 likes; no hay evidencia de validación externa ni mantenimiento.
- La decodificación evaluada es greedy; no se reportan resultados con beam search ni muestreo.
- No se documentan salvaguardas, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhirajratna/anlp-a2-moe-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/belumind/en-vi-ja-curated-500k-triplets
- Repositorio sacreBLEU (firma de evaluación): https://github.com/mjpost/sacrebleu
- Librería tokenizers: https://github.com/huggingface/tokenizers
