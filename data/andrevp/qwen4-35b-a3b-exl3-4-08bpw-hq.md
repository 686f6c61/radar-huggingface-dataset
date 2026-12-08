# andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ

## Resumen

Qwen4-35B-A3B-EXL3-4.08bpw-HQ es una cuantización EXL3 (ExLlamaV3) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario andrevp. El modelo base es un transformer híbrido de tipo Mixture-of-Experts (MoE) con capacidades de visión (pipeline image-text-to-text) y una longitud de contexto nativa de 1.048.576 tokens. La cuantización emplea el cuantizador ExLlamaV3 1.5.1 con codebook `mul1` y modo `--hq`, logrando una tasa efectiva de 4,08 bits por peso en el tronco.

El objetivo de esta versión es permitir la ejecución completa del modelo en una única GPU de 24 GB de VRAM, algo imposible con los pesos en BF16. Para ello se cuantizan los expertos enrutados del MoE a 4 bpw, mientras que las capas de atención, atención lineal y expertos compartidos se mantienen a 6 bpw para preservar calidad. Además, la tabla PLE de n-gramas (K=4) se separa en un fichero independiente de ~9,9 GB que puede residir en RAM del host o transmitirse por streaming desde NVMe.

Es relevante ahora porque demuestra que un modelo MoE multimodal de 35B parámetros (10.264.895.104 parámetros reales en safetensors) puede desplegarse en hardware de consumo de gama alta, con decodificación especulativa mediante una cabeza MTP y soporte de contexto largo mediante streaming de caché KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas de tronco (3x GatedDeltaNet + 1x QSA, atención híbrida), hyper-connections de 4 flujos, 256 expertos enrutados (top-8 activos) + 1 experto compartido, capa PLE 2 (row_dim=128), cabeza MTP especulativa híbrida de 1 capa, torre de visión de 27 capas |
| Parametros totales | 10.264.895.104 (dato real de safetensors) |
| Parametros activos | top-8 de 256 expertos enrutados + 1 compartido (activos por token; total de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | EXL3 1.5.1 (`mul1`, `--out_scales always`); tronco efectivo 4,08 bpw; expertos enrutados 4 bpw; GDN/QSA/expertos compartidos 6 bpw; lm_head 6 bpw; embed_tokens en BF16 sin cuantizar; MTP 4 bpw (atención/compartidos 6 bpw, fc_embedding/fc_hidden 8 bpw); torre de visión 6 bpw; tabla PLE K=4 en trellis |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE híbrido que combina capas de atención lineal GatedDeltaNet con capas QSA (atención con estado) en una proporción de 3 a 1 sobre 40 capas de tronco. Incorpora hyper-connections de 4 flujos, 256 expertos enrutados con activación top-8 más un experto compartido, y una capa PLE (probablemente un mecanismo de embedding de n-gramas) con `row_dim=128`. Incluye además una torre de visión de 27 bloques ViT con merger, lo que habilita la entrada de imágenes junto con texto.

La cuantización EXL3 emplea calibración con 250 filas y 2048 columnas, y aplica escalas de salida (`--out_scales always`). El tronco cuantizado ocupa aproximadamente 20,5 GB en disco (distribuido en tres safetensors de 7,7, 8,0 y 3,4 GB), mientras que la tabla PLE de n-gramas K=4 se almacena aparte en 9,84 GiB (160.003.584 filas x 128, en 128 shards). La cabeza MTP de 1 capa actúa como drafter especulativo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto nativo de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión de 27 capas.
- Razonamiento y matemáticas: el smoke test reportado produce salida coherente en Python y matemáticas.
- Decodificación especulativa mediante cabeza MTP (num_draft_tokens configurable, por ejemplo 2).
- Soporte de caché KV cuantizada en Q8 con streaming entre RAM fijada y VRAM (`EXL3_KV_STREAM=1`), esencial para contexto largo en GPUs de 24 GB.
- Gestión de la tabla PLE en RAM del host o por streaming desde NVMe (`EXL3_NGRAM_STREAM`).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: el modelo cabe en una única GPU de 24 GB (verificado en RX 7900 XTX con 19,90 GiB asignados en carga estándar), lo que permite ejecutar un MoE multimodal de 35B en estaciones de trabajo domésticas sin servidores multi-GPU.
- Análisis de documentos largos con imágenes: gracias al contexto nativo de 1.048.576 tokens y a la torre de visión, se pueden procesar informes extensos con figuras, tablas escaneadas y texto en una sola pasada, usando streaming de caché KV para no agotar la VRAM.
- Asistente de código y matemáticas en local: el smoke test reportado muestra salida coherente en Python y matemáticas; útil para autocompletado y resolución de problemas en entornos sin conexión.
- Procesamiento batch de conversaciones: con `max_batch_size=10` y `max_history=4` el modelo mantiene 22,27 GiB de VRAM, lo que permite servir varias conversaciones concurrentes en una sola GPU.
- Investigación en cuantización: la ficha de calibración (RFN 0,005275–0,035911, SQNR 41,32–72,05 dB, media 48,07 dB) permite estudiar el impacto de 4 bpw frente a 6 bpw en distintas capas del tronco.
- Prototipado de pipelines multimodales: la compatibilidad con tokenizer de Hugging Face y el pipeline image-text-to-text facilitan integrar el modelo en prototipos con transformers/ExLlamaV3.
- Evaluación de decodificación especulativa: la cabeza MTP de 1 capa permite medir ganancias de throughput con `num_draft_tokens` ajustable en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K, etc. no aparecen en la model card). Los únicos datos medidos son de fidelidad de cuantización y velocidad de decodificación:

| Metrica | Valor |
|---|---|
| RFN por capa del tronco (40 capas) | 0,005275 – 0,035911 (media 0,014233) |
| SQNR por capa del tronco | 41,32 – 72,05 dB (media 48,07 dB) |
| RFN de la tabla PLE (K=4) | 0,06549 (verificación bit-exact de 16.384 filas) |
| Velocidad de decodificación (smoke test, batch=1, greedy, RX 7900 XTX) | 50,59 tok/s en primera ejecución en frío |

## Requisitos de hardware

- VRAM estimada: ~19,90 GiB en carga estándar; ~22,27 GiB de pico (22,42 GiB) con `max_history=4` y `max_batch_size=10` en caché KV Q8 de 64K.
- RAM del host: ~12,5–12,8 GiB si la tabla PLE K=4 reside en RAM (`EXL3_NGRAM_STREAM=0`); si se hace streaming desde NVMe, se requiere almacenamiento rápido.
- GPU verificada: AMD RX 7900 XTX (24 GB) con la rama `feat/qwen4-35b-a3b` de `phoenixhaxor/exllamav3-rocm-moe`.
- GPU recomendadas: cualquier GPU con 24 GB o más (RTX 4090, RX 7900 XTX, A100, H100). En GPUs de menos de 24 GB no cabe el tronco completo en VRAM.
- Cabe en GPU de consumo: sí, en modelos de 24 GB (RTX 4090, RX 7900 XTX) con la configuración indicada.
- Opciones de despliegue: ExLlamaV3 (librería nativa, `exllamav3`), con soporte de `Qwen4MoeForConditionalGeneration` y PLE dinámico `row_dim=128`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 50,59 tok/s en decodificación batch=1 greedy (primera ejecución en frío); no se reportan cifras para batch mayor ni para contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.08bpw-HQ (este) | 10.264.895.104 reales (MoE 35B nominal) | 1.048.576 | apache-2.0 | Hugging Face, librería exllamav3 | Cuantización EXL3 4,08 bpw, multimodal, cabe en 24 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B nominal (MoE) | 1.048.576 | apache-2.0 | Hugging Face | Pesos sin cuantizar; requiere mucha más VRAM |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Requiere una build específica de ExLlamaV3 con soporte de `Qwen4MoeForConditionalGeneration` y PLE dinámico `row_dim=128`; las builds estándar pueden no cargar el modelo.
- La tabla PLE K=4 añade ~9,9 GiB de RAM del host si se mantiene residente; sin suficiente RAM, el streaming desde NVMe introduce latencia adicional.
- El contexto de 1.048.576 tokens solo es viable con streaming de caché KV (`EXL3_KV_STREAM=1`) en GPUs de 24 GB; el rendimiento en contexto largo no se ha reportado.
- El smoke test de velocidad (50,59 tok/s) corresponde a una primera ejecución en frío con batch=1; el throughput en producción con batches mayores no está medido.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; es un riesgo inherente a los modelos generativos.
- Limitaciones de idioma: los idiomas soportados no están declarados en la model card.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los artefactos de tokenizer promovidos desde `tokenizer-compat/`.
- La cuantización a 4 bpw en expertos enrutados introduce error medible (RFN medio 0,014233 en el tronco); para tareas sensibles a la precisión conviene comparar con la versión base o con bitrates superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ExLlamaV3 con soporte Qwen4 MoE (rama ROCm): https://github.com/phoenixhaxor/exllamav3-rocm-moe (rama `feat/qwen4-35b-a3b`)
