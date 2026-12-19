# eidonix/NemoChonk-Flash-422B-A24B-Preview-CPTC-2.55bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview-CPTC-2.55bpw-TP2-FLARE es una compresión post-entrenamiento del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario eidonix. Se trata de un modelo MoE de 422.000 millones de parámetros totales con 24.000 millones activos por token, ventana de contexto de 1 millón de tokens, decodificación especulativa MTP-5 y paralelismo de contexto de decodificación DCP2. La compresión aplica cuantización fraccional CPTC-E2M1 a las 36 capas MoE enrutadas del backbone, alcanzando 2,5498 bits por peso (bpw) con compensación de salida por experto plegada y sin QAD, lo que reduce un 40,0 % los bytes de pesos enrutados frente al MXFP4 nativo.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo de 422B en hardware de consumo profesional (2× RTX PRO 6000 Blackwell de 96 GB o 2× DGX Spark GB10) manteniendo una fidelidad alta: KL de 0,02314 nats sobre el vocabulario completo de 262.144 tokens y Top-1 del 95,74 % en evaluación offline. Se publican dos revisiones (gb202 y gb10) que comparten exactamente los mismos 72 shards de pesos MoE empaquetados (60,24 GiB por rango), lo que habilita deduplicación Xet y despliegue sin modificaciones del motor de inferencia.

El modelo conserva visión completa Pixtral, cabeza borrador NVFP4 para MTP y precisión BF16/BF12 en capas densas, atención y lm_head, por lo que es un candidato realista para despliegues multimodales de largo contexto en clústeres pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP-5 (multi-token prediction) y DCP2 (decode context parallelism); backbone de 36 capas MoE enrutadas |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | CPTC-E2M1 fraccional a 2,5498 bpw en capas MoE enrutadas (`per_row_fp16` + compensación de salida por experto plegada); MXFP4 nativo en `mtp_layers.0`; BF16 (gb202) o BF12 (gb10) en densas/atención/lm_head; NVFP4 en cabeza borrador |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | Shards empaquetados CPTC MoE (72 shards, 60,24 GiB/rango); no se indica explícitamente safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 422B parámetros totales y 24B activos por token, 36 capas MoE enrutadas en el backbone y una ventana de contexto de 1M tokens. Incorpora decodificación especulativa MTP-5 (multi-token prediction con 5 tokens por paso) y DCP2 para paralelismo de contexto en decodificación. La revisión FLARE no reentrena el modelo: aplica cuantización post-entrenamiento pura con CPTC-E2M1 (Computed Permutation Trellis Coding), una técnica de cuantización fraccional con decodificación en Tensor Cores E2M1 de 8 registros, `per_row_fp16` y compensación de salida por experto plegada, sin QAD (quantization-aware distillation). El resultado son 2,5498 bpw en las 36 capas MoE enrutadas, un 40,0 % menos de bytes que MXFP4 nativo. La cabeza borrador MTP se mantiene en MXFP4 nativo y las capas densas, de atención y `lm_head` permanecen en BF16 (gb202) o BF12 (gb10). La cuantización CPTC está descrita en el paper arXiv:2611.22019 de Muhammed Fatih Balın.

## Capacidades

- Generación de texto y razonamiento de largo contexto (hasta 1M tokens).
- Procesamiento multimodal image-text-to-text con visión Pixtral completa.
- Razonamiento matemático (5/5 en evaluación live en ambas revisiones).
- Generación de código Python (3/3 en evaluación live en ambas revisiones).
- Tool calling y function calling con estado (5/5 stateful tools en evaluación live).
- Razonamiento multi-paso y agentes (soportado por MTP-5 y contexto largo).
- Recuperación tipo needle-in-a-haystack a 32K (gb202) y 28,6K (gb10).
- Decodificación especulativa MTP-5 (hasta 1,45× de aceleración en C=1 según el autor).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes y contexto de hasta 1M tokens, lo que permite adjuntar historiales largos, capturas o documentos sin truncar.
- Análisis de documentos extensos con visión: al soportar image-text-to-text y 1M de contexto, es adecuado para extraer información de contratos, informes o expedientes con tablas e imágenes embebidas.
- Generación de código en producción: el tool calling con estado (5/5 en evaluación live) y la generación Python (3/3) permiten integrarlo en pipelines de CI/CD como agente que invoca herramientas y valida resultados.
- Agentes autónomos multi-paso: MTP-5 y DCP2 reducen la latencia de decodificación en flujos con muchas llamadas a herramientas, relevante en orquestadores de agentes.
- Razonamiento matemático asistido: útil en tutoría, verificación de cálculos o generación de explicaciones paso a paso, con 5/5 en pruebas live de matemáticas.
- Búsqueda y resumen sobre corpus masivos (RAG de largo alcance): el pool KV usable de 1,65M tokens en gb202 y 4,83M en gb10 permite mantener muchos documentos en contexto sin reindexar.
- Despliegue en clúster pequeño on-premise: las revisiones gb202 (2× RTX PRO 6000) y gb10 (2× DGX Spark) están pensadas para entornos con 2 nodos y 200GbE RoCE, sin necesidad de granjas de GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no son benchmarks estándar tipo MMLU/HumanEval, sino evaluaciones de fidelidad y cualificación live):

| Metrica | gb202 (2× RTX PRO 6000) | gb10 (2× DGX Spark) |
|---|---|---|
| KL offline (vocab completo 262.144, dev_eval[0:256]) | 0,02314 nats [0,02117; 0,02518], mediana 0,01607 | no reportado |
| Top-1 offline | 95,74 % | no reportado |
| tool_call KL / Top-1 | 0,01385 / 98,62 % | no reportado |
| sampled_eos KL / Top-1 | 0,00386 / 98,99 % | no reportado |
| KL live | 0,02083 nats (96,17 % Top-1) | 0,02503 nats (95,80 % Top-1) |
| Matemáticas live | 5/5 | 5/5 |
| Python live | 3/3 | 3/3 |
| Needle | 1/1 a 32K | 1/1 a 28,6K |
| Stateful tools | 5/5 | 5/5 |
| Prefill 32K | 4.717 tok/s | 1.504 tok/s (8K: 1.558 tok/s) |
| Decodificación C=1 | 80,0 tok/s (2K, 1,45× MTP-5); 71,5 tok/s (32K) | 17,8–20,1 tok/s |
| Throughput C=16 | 285,9 common-span (373,1 sum) tok/s | 84,9 common-span (111,7 sum) tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estática por rango: 86,55 GiB en gb202 (2× RTX PRO 6000 Blackwell de 96 GB, SM120) y 84,99 GiB en gb10 (2× DGX Spark GB10 SM121).
- Pool KV usable: 1,65M tokens (15,2 GiB, MTP-5) o 1,69M (MTP-0) en gb202; 4,83M tokens (21,0 GiB/GPU) en gb10.
- Tamaño total del núcleo: 168,56 GiB (gb202) y 163,70 GiB (gb10).
- GPU recomendadas: 2× RTX PRO 6000 Blackwell (96 GB, SM120) o 2× NVIDIA DGX Spark (GB10, SM121) con dual-rail 200GbE RoCE. No cabe en GPU de consumo (RTX 4090, 24 GB) ni en una única A100/H100 de 80 GB.
- Despliegue: perfiles `gb202-tp2` (TP2 + DCP2 + MTP-5/MTP-0) y `gb10-tp2-cluster` (TP2 + DCP2 + MTP-5); el autor indica que no requiere modificaciones del motor de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (80,0 tok/s C=1 en gb202 a 2K; 17,8–20,1 tok/s C=1 en gb10).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-CPTC-2.55bpw-TP2-FLARE | 422B / 24B activos | 1M | KL 0,02314 nats, Top-1 95,74 % (offline) | mistral-5-ecosystem-open-weight-license | Hugging Face (eidonix) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B activos | 1M | no disponible en esta ficha | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Alternativas de 400B+ MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada; la única comparación directa posible es frente al modelo base, del que se conoce el tamaño y la licencia pero no resultados de benchmarks.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo base entrenado con datos web, es esperable un sesgo similar al del base, pero no está cuantificado.
- Alucinación: no hay evaluación de alucinación reportada; los datos de fidelidad KL miden proximidad al base, no veracidad.
- Contexto e idioma: la lista de idiomas soportados no está disponible; la evaluación needle se limita a 32K (gb202) y 28,6K (gb10), muy por debajo de la ventana nominal de 1M.
- Licencia: mistral-5-ecosystem-open-weight-license (other); es necesario revisar `LICENSE.md` antes de uso comercial, ya que las condiciones no se detallan en la ficha.
- Cuantización: 2,5498 bpw es una compresión muy agresiva; aunque la KL es baja, la pérdida de fidelidad en tareas fuera de las evaluadas no está medida.
- Hardware: requiere 2 nodos con 96 GB por GPU o 2× DGX Spark con enlace 200GbE RoCE; no es desplegable en GPU de consumo estándar.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado/actualizado en diciembre de 2026; no hay evidencia de uso en producción por terceros.
- Dependencia de kernels: el rendimiento declarado asume el kernel de producción T2 y Tensor Cores E2M1; otros motores pueden no reproducir estas cifras.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-CPTC-2.55bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Paper CPTC: https://arxiv.org/abs/2611.22019
- Licencia: LICENSE.md en el repositorio de Hugging Face
