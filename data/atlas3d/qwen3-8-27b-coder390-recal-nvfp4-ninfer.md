# Atlas3D/Qwen3.8-27B-Coder390-recal-NVFP4-NInfer

## Resumen

Atlas3D/Qwen3.8-27B-Coder390-recal-NVFP4-NInfer es un artefacto cuantizado en formato NInfer v3 (21,95 GB / 20,44 GiB) publicado por Atlas3D bajo licencia Apache-2.0, derivado del fine-tune Coder390 de `nerkyor` sobre Qwen3.8-27B. Empaqueta pesos MLP en NVFP4 W4A4 recalibrados por Atlas3D con NVIDIA ModelOpt 0.46.0, proyecciones de atención y GDN en FP8 copiadas byte a byte del modelo base, embeddings y cabeza LM en FP8-row, torre de visión y cabeza MTP en Q4/Q8 agrupados, y un drafter DFlash2 de `z-lab/Qwen3.8-27B-DFlash2`.

El objetivo es ejecutar el fine-tune de 27B con decodificación especulativa DFlash2 en GPU NVIDIA de 24 GB, manteniendo trazabilidad completa de calibración (manifiestos, logs de validación, registros de conversión y streams de referencia para Blackwell). La recalibración de los 192 pesos MLP sobre un conjunto mixto de código, inglés y chino mejora el dNLL global en -0,0008 nats y reduce la KL media de 0,0315 a 0,0275 frente a la conversión del autor de los códigos.

Es relevante porque combina un modelo de 27B con cuantización agresiva W4A4 y decodificación especulativa para caber en 24 GB, pero la propia model card declara que no supera la puerta de validación completa (falla 3 de 16 umbrales por stream en wikitext), que no hay benchmarks de código ejecutados y que el soporte para RTX 4090 está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención/GDN (arquitectura Qwen3.8-27B, segun el modelo base); incluye torre de visión y cabeza MTP |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens configurados en el ejemplo de servicio (`--max-context 16384`); validado en RTX 3090 a 8.448 con KV cache BF16; contextos > 12K sin evaluar |
| Tipos de cuantizacion | NVFP4 W4A4 (MLP), FP8 (atención/GDN, embeddings y lm_head en FP8-row), Q4/Q8 agrupado (visión y MTP), BF16/FP32 (norms y control GDN) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`, 1.270 objetos); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una conversión cuantizada, no un entrenamiento nuevo. Los pesos provienen de `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2` (revisión BF16 `7bb84cd2`), un fine-tune de Qwen3.8-27B orientado a código. Atlas3D recalibró los 192 pesos MLP (64 capas) con NVIDIA ModelOpt 0.46.0 usando la configuración `NVFP4_W4A4_WEIGHT_LOCAL_HESSIAN_CFG` y 512 × 4.096 tokens con atención/GDN simulada en FP8. Las 208 proyecciones de atención y GDN se copiaron byte a byte desde los códigos FP8 de `nerkyor`; embeddings y lm_head se recodificaron a FP8-row; norms y control GDN permanecen en BF16/FP32; la torre de visión y la cabeza MTP usan Q4/Q8 agrupado. El drafter DFlash2 procede de `z-lab/Qwen3.8-27B-DFlash2` (`50307d4c`) y los ficheros de tokenizer se sustituyeron por los de `Qwen/Qwen3.8-27B` (`8c0b3d30`).

El conjunto de calibración (manifiesto `calibration/MANIFEST.json`, sha256 `57e641c5...`) contiene 162 muestras de `m-a-p/CodeFeedback-Filtered-Instruction` (Apache-2.0), 9 trazas sintéticas verificadas de agente de química (Atlas3D), 85 de `abisee/cnn_dailymail` 3.0.0 (Apache-2.0), 86 de `HuggingFaceFW/fineweb` sample-10BT (ODC-BY) y 170 de `HuggingFaceFW/fineweb-2` `cmn_Hani` (ODC-BY). Se excluyeron Wikipedia, PG19 y zhwiki por solapamiento de n-gramas de 12 tokens del 0,004%. La innovación técnica principal es el empaquetado NInfer v3 con decodificación especulativa DFlash2 (`--spec dflash2 --draft-tokens 15 --lm-head-draft`) y KV cache `k8v4`.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de pensamiento eficiente heredado del fine-tune EfficientThink (etiquetas think).
- Generación y asistencia de código, dado el origen Coder390 del fine-tune.
- Entrada imagen-texto a texto (pipeline `image-text-to-text`) mediante torre de visión cuantizada en Q4/Q8, aunque su calidad no está evaluada.
- Decodificación especulativa con drafter DFlash2 y cabeza MTP para acelerar la inferencia.
- Compatibilidad con KV cache cuantizada `k8v4` en el motor Cinference.
- No disponible: soporte verificado de tool calling, function calling, agentes multi-paso o capacidades de audio (la model card menciona 7 ejecuciones de agente en RTX 3090, pero 6 de 7 divergieron de Blackwell).

## Casos de uso

- Asistencia de código en local sobre GPU de 24 GB: el artefacto cabe en 20,44 GiB y permite servir el fine-tune Coder390 con Cinference usando decodificación especulativa DFlash2, útil para autocompletado y generación de funciones en estaciones de trabajo con una sola GPU.
- Evaluación de cuantización NVFP4 W4A4: los manifiestos de calibración, logs de validación y streams de referencia de Blackwell permiten reproducir y auditar el impacto de la recalibración frente a otras conversiones del mismo modelo base.
- Investigación en decodificación especulativa: el drafter DFlash2 integrado y los parámetros `--draft-tokens 15 --lm-head-draft` sirven para medir ganancias de throughput y tasas de aceptación en corpus de código.
- Procesamiento de documentación técnica bilingüe inglés-chino: con 16.384 tokens de contexto configurados, el modelo puede resumir o responder preguntas sobre ficheros y documentación en ambos idiomas.
- Pipelines de conversión y verificación de artefactos: los scripts de `conversion/` y `validation/` (copias archivísticas saneadas) documentan el flujo ModelOpt 0.46.0 para replicar el empaquetado NInfer v3.
- Análisis de imágenes con texto asociado: el pipeline `image-text-to-text` permite experimentar con la torre de visión cuantizada, siempre que se asuma que su calidad no está evaluada.
- Referencia para despliegue en Blackwell: los streams de tokens greedy en `references/` permiten comprobar la fidelidad de una instalación de Cinference en RTX PRO 6000.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LiveCodeBench, SWE-bench) en la información disponible. La model card indica explícitamente que no hay benchmarks de código ejecutados ni revisión humana. Los únicos datos de validación son de perplejidad y divergencia de logits:

| Metrica | Resultado | Umbral | Estado |
|---|---|---|---|
| dNLL global | +0,0184 | <= +0,0210 | Pasa |
| KL media | 0,0275 | <= 0,0484 | Pasa |
| KL p99 | 0,317 | <= 0,630 | Pasa |
| Top-1 | 92,65% | >= 91,16% | Pasa |
| dNLL por stream wikitext-00/02/03 | no disponible | pre-registrados | Falla 3 de 16 |
| dNLL vs conversion del autor | -0,0008 nats | n/a | Mejora |
| KL media vs conversion del autor | 0,0315 -> 0,0275 | n/a | Mejora |

La validación se ejecutó con `ninfer-ppl-1m-v1` (496 ventanas, 1.044.557 tokens) en RTX PRO 6000 Blackwell, más 32 prompts greedy de una sola pasada.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 21,95 GB (20,44 GiB); en RTX 3090 de 24 GB el pico medido es de 21.344 MiB con DFlash2 y 19.560 MiB sin él, con KV cache BF16 a 8.448 tokens de contexto.
- GPU validadas: RTX PRO 6000 Blackwell (validación completa de precisión y streams de referencia) y RTX 3090 de 24 GB (aceptada en una build no publicada del motor, con 6 de 7 ejecuciones de agente divergentes de Blackwell).
- RTX 4090: pendiente de probar (`PENDING`).
- No cabe en GPU consumer de menos de 24 GB sin reducir contexto o cuantización adicional.
- Despliegue: motor Cinference (fork de NInfer) en el commit `383e5dbbaf927b562b11d7d48dbe4d10c1bf39bd`, Linux/CUDA, mediante `ninfer-serve`. Las releases upstream de NInfer no están probadas. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa DFlash2 con 15 tokens de borrador está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-Coder390-recal-NVFP4-NInfer | 27B | 16.384 configurado; > 12K sin evaluar | NVFP4 W4A4 + FP8 + Q4/Q8 | Apache-2.0 | Publicado; RTX 4090 pendiente; sin benchmarks de código |
| nerkyor/Qwen3.8-27B-Coder390-EfficientThink-...-DFlash2 | 27B | no disponible | BF16 (modelo base) | no disponible | Modelo base del que deriva este artefacto |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4 | no disponible | Ancla de referencia de la validación |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible (drafter) | no disponible | no disponible | no disponible | Fuente del drafter DFlash2 |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No supera la puerta de validación completa: falla 3 de 16 umbrales por stream (`wikitext-00/02/03`) frente al ancla `nvidia/Qwen3.8-27B-NVFP4`, aunque pasa los 4 límites globales.
- No hay benchmarks de código ejecutados (LiveCodeBench, SWE-bench) ni revisión humana; la evaluación se limita a perplejidad con teacher forcing y 32 prompts greedy.
- La sustitución del tokenizer altera la codificación en escrituras con marcas combinantes (18.048 de 62.224 cadenas de prueba, con 0 diferencias de decodificación); se desconoce qué patrón de división usó el fine-tune original.
- La cuantización NVFP4 W4A4 puede degradar la precisión frente al BF16 original; la recalibración solo mejora -0,0008 nats de dNLL frente a la conversión del autor.
- El shard de calibración de web china conserva spam de apuestas y SEO residual.
- Visión, calidad de la cabeza MTP, muestreo no greedy, concurrencia, prefix caching y contextos superiores a 12K no están evaluados.
- Los resultados en RTX 3090 provienen de una build no publicada del motor y no se reproducen desde el commit público de Cinference; 6 de 7 ejecuciones de agente divergieron de Blackwell.
- Los scripts de `conversion/` y `validation/` son copias archivísticas saneadas y no se ejecutan sin editar.
- Riesgo de alucinación y sesgos: no hay evaluación específica; el modelo base es un fine-tune de código sobre un modelo de 27B, con los sesgos habituales del corpus de entrenamiento (no detallado).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el fine-tune de `nerkyor` deben verificarse por separado, ya que su licencia figura como "no disponible" en la información proporcionada.
- En producción, la dependencia de un fork comunitario (Cinference) en un commit concreto y la falta de soporte en motores estándar (vLLM, llama.cpp) elevan el riesgo operativo.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-Coder390-recal-NVFP4-NInfer
- Modelo base (fine-tune): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Tokenizer de origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor Cinference: https://github.com/satellitedown/cinference
- Commit de Cinference usado: `383e5dbbaf927b562b11d7d48dbe4d10c1bf39bd`
