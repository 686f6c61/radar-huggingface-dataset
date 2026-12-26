# leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-5bit-mtp-mlx

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-5bit-mtp-mlx es una cuantización uniforme de 5 bits en formato MLX del modelo de fusión sin reentrenamiento inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicado por el usuario leonsarmiento. El modelo base combina mediante un merge CalibFlow (λ_gen=1.0, 2-Pass) dieciséis especialistas de dominio (diez generales y seis verticales) derivados todos de Qwen/Qwen3.5-9B, cubriendo código, matemáticas, seguimiento de instrucciones, GUI grounding, OCR, salidas estructuradas, razonamiento espacial, traducción, medicina, lenguas africanas y comercio electrónico multimodal. La arquitectura es un híbrido denso de 32 capas que alterna 24 capas de atención lineal Gated-DeltaNet con 8 capas de atención completa, con una torre de visión preservada y 262.000 tokens de contexto.

Lo distintivo de esta publicación es que hornea las cabezas MTP (Multi-Token Prediction) de Qwen en precisión bf16 sin cuantizar, de modo que la decodificación especulativa Lightning MTP de oMLX se active de forma nativa sin necesidad de descargar un modelo drafter separado. El conjunto pesa 7,14 GB en dos shards con 5,914 bits por peso, aproximadamente un 33 % menos de disco y RAM que el hermano de 8 bits del mismo autor.

Es relevante porque muestra una receta reproducida de cuantización que preserva un mecanismo de aceleración de inferencia habitualmente descartado al cuantizar, y porque verifica bit a bit que las cabezas MTP provienen del propio fine-tune y no de un modelo donante. No obstante, el paquete depende de oMLX: LM Studio carga el modelo pero ignora las cabezas MTP, perdiendo la aceleración. El repositorio tiene 0 descargas y 0 likes, y su model card indica que aún no se han publicado benchmarks de esta cuantización concreta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida densa: 24 capas de atención lineal Gated-DeltaNet + 8 capas de atención completa (full_attention_interval: 4), 32 capas totales; torre de visión preservada |
| Parametros totales | No disponible (modelo base denominado "9B"; hidden_size 4096, vocab 248320, lm_head sin atar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | 5 bits afín uniforme con group_size 64 en todas las capas cuantizadas; normas y cabezas MTP en bf16 sin cuantizar; 5,914 bits por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 2 shards, 7,14 GB |

## Arquitectura y entrenamiento

El modelo es un `Qwen3_5ForConditionalGeneration` de arquitectura híbrida: 32 capas con 24 capas de atención lineal Gated-DeltaNet y 8 de atención completa intercaladas cada cuatro capas (`full_attention_interval: 4`). Usa 16 cabezas de query y 4 de KV con head_dim 256, `attn_output_gate` activo y vocabulario de 248.320 tokens. Conserva la torre de visión, por lo que admite entradas de imagen y vídeo vía mlx-vlm.

El modelo base se generó sin entrenamiento mediante un merge CalibFlow (λ_gen=1.0, 2-Pass) que fusiona 16 especialistas de dominio afinados desde Qwen/Qwen3.5-9B. La presente build es una cuantización de 5 bits de ese merge, no un reentrenamiento. Las 15 cabezas MTP se injertaron en bf16 en el último shard con precisión bit-exacta respecto al fine-tune de origen (cosine 1,000000, diferencia nula, incluidas las normas RMSNorm a escala +1,0 en convención MLX). El config declara `mtp_num_hidden_layers: 1` y `mtp_use_dedicated_embeddings: false`. Deliberadamente se mantienen en bf16: cuantizarlas degradaría la tasa de aceptación del borrador, que es el origen real de la aceleración. La plantilla de chat es byte-idéntica al fuente. No constan detalles del dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas, reforzada por los especialistas fusionados (código/razonamiento, matemáticas, seguimiento de instrucciones).
- Capacidades multimodal de image-text-to-text: OCR, GUI grounding, razonamiento espacial, comercio electrónico multimodal y texto-imagen.
- Intensificación del modo de razonamiento y del uso de herramientas en la receta de servicio de Qwen (`--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`).
- Aplicaciones verticales fusionadas: medicina, traducción y lenguas africanas.
- Razonamiento multi-paso y agentes dependientes de un contexto largo hasta 262.000 tokens.
- Decodificación especulativa Lightning MTP nativa en oMLX (cabezas MTP embebidas, 2 tokens especulativos según la receta de Qwen).
- Generación de salidas estructuradas y grounding de interfaz gráfica.

## Casos de uso

- Atención al cliente automatizada: gestionaría conversaciones multi-turno mediante los 262.000 tokens de contexto, combinando seguimiento de instrucciones y multilingüismo; encaja por la ventana extensa, aunque no hay mediciones de latencia de esta build.
- Generación de código en producción: los especialistas de código/razonamiento y matemáticas, junto con el tool calling (`qwen3_coder`) y el razonamiento asistido, permiten integrarlo en pipelines de CI/CD como asistente de revisión o generación de parches.
- OCR y digitalización documental: la torre de visión preservada y las capacidades de OCR permiten extraer texto y estructura de imágenes y PDFs, con salida estructurada.
- Automatización de interfaz gráfica (GUI agents): el specialista de GUI grounding y las capacidades multimodales permiten localizar elementos en capturas de pantalla para flujos RPA.
- Análisis de comercio electrónico multimodal: verificar fichas de producto con imágenes y texto mediante el especialista multimodal de e-commerce y la ventana de contexto amplia para catálogos.
- Asistencia médica documental: el especialista médico fusionado puede apoyar la extracción y resumen de informes, aunque el uso clínico queda sujeto a validación profesional.
- Traducción y localización: el especialistas de traducción y lenguas africanas cubre localización multilingüe, con la ventana de 262.000 tokens para documentos largos.
- Agentes autónomos de larga duración: el razonamiento multi-paso con decodificación especulativa MTP en oMLX reduce el coste por token en tareas de agente.

## Benchmarks y rendimiento

Esta cuantización de 5 bits **no ha sido evaluada con benchmarks**; la model card indica que los resultados se añadirán tras pruebas en oMLX y que las tablas del hermano de 8 bits no son representativas de esta build. Se recogen como referencia las cifras que el modelo base reporta sobre Qwen/Qwen3.5-9B (no son mediciones de esta cuantización):

| Benchmark | Qwen3.5-9B (base) | Uni-Merge 16in1 (fuente) |
|---|---:|---:|
| MATH-500 | 51.2 | 81.0 |
| GSM8K | 69.8 | 95.4 |
| MMLU | 67.2 | 84.6 |
| LiveCodeBench | 26.9 | 38.3 |
| ScreenSpot-Pro | 41.75 | 46.87 |
| HR-Bench-4K | 72.62 | 78.63 |
| EmbSpatial | 70.40 | 81.60 |
| PathVQA | 36.90 | 37.30 |

Error de cuantización medido frente al fuente BF16 (13 tensores comprobados): peor rel-L1 de 0,0811 y peor correlación de 0,99804 para esta build de 5 bits, frente a 0,0118 y 0,99995 del hermano de 8 bits; la torre de visión es el tensor de peor caso. Como rendimiento orientativo (no de esta build), el hermano de 8 bits mide 333,4 tok/s en prefill y 92,3 tok/s en decode con 12,41 GB de pico MLX; se espera que la de 5 bits sea algo más rápida y ligera, pero es una expectativa, no una medición.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete ocupa 7,14 GB en disco (2 shards); el pico de memoria en MLX es superior al tamaño de pesos, con referencia de 12,41 GB para la build de 8 bits.
- GPU/gama recomendada: se sirve mediante MLX, por lo que el objetivo son Apple Silicon; no constan cifras para GPUs NVIDIA (A100, H100, RTX 4090).
- Cabe en hardware consumer de Apple Silicon con suficiente memoria unificada (la build de 8 bits usa ~12,4 GB de pico; esta de 5 bits debería ser menor, sin dato exacto).
- Despliegue: **oMLX requerido** para aprovechar MTP; LM Studio carga el modelo pero ignora las cabezas MTP, perdiendo la aceleración. La librería declarada es mlx y usa mlx-vlm 0.8.6 para multimodal.
- Latencia y throughput: sin mediciones para esta cuantización; referencia del hermano de 8 bits: 333,4 tok/s prefill y 92,3 tok/s decode. Mantener desactivado TurboQuant KV cache con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-5bit-mtp-mlx (este) | No disponible ("9B") | 262.000 | 5 bits MLX + MTP bf16 | Apache 2.0 | 7,14 GB, requiere oMLX para MTP; sin benchmarks |
| leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx | No disponible | 262.000 | 8 bits MLX + MTP bf16 | Apache 2.0 | Hermano de 8 bits, ~12,4 GB pico, con benchmarks |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | No disponible | 262.000 | Pesos completos (fuente BF16) | No disponible | Modelo base del merge, referencia de calidad |
| Qwen/Qwen3.5-9B | No disponible | 262.000 | Pesos completos | No disponible | Base original sobre la que se afinaron los 16 especialistas |

## Limitaciones y advertencias

- Esta cuantización de 5 bits no tiene benchmarks propios; el rendimiento de calidad debe considerarse no verificado y el error de cuantización es ~6,9 veces el de la build de 8 bits (peor rel-L1 de 0,0811).
- Dependencia fuerte de oMLX: en LM Studio las cabezas MTP se ignoran y se pierde la decodificación especulativa.
- La fusión CalibFlow puede provocar interferencia entre especialistas y sesgos heredados de cada dominio (médico, comercial, lingüístico); se recomienda evaluación por tarea.
- Riesgo de alucinación no medido para esta build; sin datos de RLHF/DPO que atenúen el riesgo.
- Idiomas soportados no disponibles en la información; la ventana extensa no garantiza retención efectiva de contexto.
- Licencia Apache 2.0 permite uso comercial, pero el origen y la licencia del modelo base no se detallan en la información.
- El repositorio tiene 0 descargas y 0 likes; la receta no ha sido validada por la comunidad y el chat template, aunque byte-idéntico, no declara en config los parsers de razonamiento ni de tool calls (hay que fijarlos manualmente: `qwen3` y `qwen3_coder`).
- TurboQuant KV cache debe permanecer desactivado con MTP; de lo contrario, no aporta ventaja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-5bit-mtp-mlx
- Modelo base (fuente del merge): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Hermano de 8 bits: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-8bit-mtp-mlx
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
