# leonsarmiento/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-5bit-mtp-mlx

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1-5bit-mtp-mlx es una cuantización uniforme de 5 bits en formato MLX del modelo inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, publicada por el usuario leonsarmiento. El modelo base es un merge sin entrenamiento (CADS-Flow) de 16 especialistas de dominio —10 generales y 6 verticales— derivados todos de Qwen/Qwen3.5-4B, que cubren código 3D, razonamiento destilado, OCR de documentos, extracción, razonamiento espacial, médico, comercio electrónico, portugués y lenguas africanas.

La build conserva los cabezales de predicción multi-token (MTP) del fine-tune en bf16 sin cuantizar, de modo que la decodificación especulativa de oMLX se activa de forma nativa sin necesidad de un drafter separado. El paquete ocupa 3,37 GB en un único shard (5,779 bits por peso) e incluye la torre de visión, por lo que admite entradas de imagen y vídeo a través de mlx-vlm.

Su relevancia radica en ofrecer una huella reducida (alrededor de un 33 % menos de disco y RAM que la variante de 8 bits del mismo autor) manteniendo el pipeline multimodal y la aceleración especulativa, aunque con restricciones de licencia y de motor de inferencia que conviene evaluar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (híbrida densa: 24 capas Gated-DeltaNet de atención lineal y 8 capas de atención completa, full_attention_interval 4) |
| Parametros totales | 4B (según el nombre del modelo base; reparto exacto no disponible) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 5 bits afín uniforme, group_size 64; normas y cabezales MTP en bf16 |
| Idiomas soportados | No disponibles en la ficha; el merge incluye especialistas en portugués y lenguas africanas |
| Licencia | other (ocria-1-license), hereda restricciones OpenRAIL-M de llamaindex/OCRia-1 |
| Formato de pesos | safetensors (MLX), 1 shard, 3,37 GB, 5,779 bpw |

## Arquitectura y entrenamiento

El modelo base es un merge CADS-Flow sin entrenamiento adicional que combina 16 especialistas entrenados a partir de Qwen/Qwen3.5-4B. La arquitectura subyacente es híbrida: 32 capas en total, con 24 de atención lineal Gated-DeltaNet y 8 de atención completa, dimensión oculta de 2560, 16 cabezales de consulta y 4 de clave/valor con head_dim 256, `attn_output_gate`, vocabulario de 248.320 tokens y embeddings atados (sin `lm_head` independiente). Conserva la torre de visión del modelo original.

La cuantización aplica 5 bits afín con group_size 64 a todas las capas (atención completa, proyecciones Gated-DeltaNet, MLP, embedding atado y torre de visión), dejando normas y cabezales MTP en bf16. Los 15 tensores `mtp.*` provienen del fine-tune y se verificaron bit a bit frente a Qwen/Qwen3.5-4B (coseno 1,000000), por lo que no hay donante ni reentrenamiento. El error de dequantización medido frente a la fuente BF16 es de 0,0780 de L1 relativo peor caso y correlación 0,99815 (frente a 0,0118 y 0,99995 en la variante de 8 bits, es decir, 6,8 veces mayor), con la torre de visión como caso peor. La plantilla de chat es idéntica byte a byte a la del modelo fuente.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y vídeo (pipeline image-text-to-text con torre de visión preservada).
- Especialización por dominio procedente del merge: código 3D, OCR de documentos, extracción estructurada, razonamiento espacial, dominio médico y comercio electrónico.
- Cobertura multilingüe parcial por los especialistas incluidos (portugués y lenguas africanas), aunque los idiomas oficiales no están declarados.
- Decodificación especulativa nativa mediante los cabezales MTP incluidos (solo operativos en oMLX).
- Soporte de tool calling y agentes: no disponible (el config.json del merge no declara parser de razonamiento ni de herramientas).

## Casos de uso

- OCR y extracción documental en local: el especialista de OCR y el de extracción permiten procesar documentos e imágenes en un Mac con Apple Silicon sin salida a la nube, con 262K tokens de contexto para documentos largos.
- Asistente multimodal de escritorio: al conservar la torre de visión y ejecutarse en MLX, encaja en aplicaciones locales que combinan capturas, imágenes y texto conversacional.
- Razonamiento matemático y de sentido común en entornos educativos: el merge reporta mejoras notables en MATH-500, GSM8K y MMLU frente a su base, útil para tutores o evaluadores offline.
- Atención al cliente en portugués o lenguas africanas: los especialistas lingüísticos del merge ofrecen cobertura que el Qwen3.5-4B base no tiene de forma específica.
- Análisis de comercio electrónico: el especialista Chinese-EcomQA aporta conocimiento de catálogo y consultas de producto para clasificación o generación de fichas.
- Razonamiento espacial para robótica o visión por computador: el especialista EmbSpatial mejora tareas de localización y relación espacial sobre imágenes.
- Prototipado rápido en portátiles: con 3,37 GB de pesos y decodificación especulativa MTP, es viable servir el modelo en un MacBook con 16 GB de RAM unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para esta cuantización de 5 bits. El autor indica que se añadirán tras las pruebas en oMLX. Como referencia del modelo base (no de esta build), el merge reporta:

| Benchmark | Base Qwen3.5-4B | Uni-Merge 16in1 |
|---|---:|---:|
| MATH-500 | 50,4 | 79,0 |
| MMLU | 57,0 | 83,0 |
| GSM8K | 75,4 | 94,0 |
| MMMU | 40,4 | 56,3 |
| EmbSpatial | 68,60 | 79,60 |
| Chinese-EcomQA | 72,25 | 79,19 |
| ZoomBench | 46,56 | 50,95 |
| olmOCR-Bench | 44,51 | 47,89 |

La retención Common-8 del merge es del 110,62 % respecto a su base. Para la variante de 8 bits del mismo autor se midieron 586,4 tok/s de prefill y 85,0 tok/s de decode con 8,68 GB de pico en MLX; la build de 5 bits debería ser algo más rápida y ligera, pero es una expectativa, no una medición.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 3,37 GB de pesos en disco; el pico en memoria durante la inferencia será superior (la variante de 8 bits alcanza 8,68 GB de pico en MLX), por lo que se recomienda al menos 8 GB de RAM unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con MLX; no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada.
- Opciones de despliegue: oMLX (obligatorio para aprovechar los cabezales MTP) y mlx-vlm 0.8.6. No funciona en LM Studio con aceleración MTP; LM Studio carga el modelo base pero ignora los cabezales MTP.
- Latencia y throughput: no medidos para esta build; la variante de 8 bits reporta 586,4 tok/s de prefill y 85,0 tok/s de decode.
- Recomendación del autor: mantener desactivada la caché KV TurboQuant, ya que MTP no muestra ventaja con ella activada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (5-bit MTP MLX) | 4B | 262K | ocria-1-license (OpenRAIL-M) | MLX safetensors | 3,37 GB, MTP en bf16, solo oMLX |
| Uni-Merge-Qwen3.5-4B-8bit-mtp-mlx | 4B | 262K | ocria-1-license | MLX safetensors | 8,68 GB de pico, error de cuantización 6,8 veces menor |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | 262K | other | safetensors | Modelo fuente sin cuantizar |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | permisiva (según el autor) | safetensors | Hermano de 9B con licencia permisiva |
| Qwen/Qwen3.5-4B | 4B | 262K | no disponible | safetensors | Base original sin merge |

## Limitaciones y advertencias

- Licencia restrictiva: hereda OpenRAIL-M de llamaindex/OCRia-1; no es Apache-2.0, lo que limita el uso comercial según los términos de OpenRAIL. Los hermanos de 9B y 2B sí son permisivos.
- Dependencia de oMLX: los cabezales MTP solo se ejecutan en oMLX; en LM Studio se pierde la aceleración especulativa.
- Benchmarks ausentes: no hay mediciones publicadas para esta cuantización de 5 bits; las cifras del merge corresponden al modelo sin cuantizar.
- Error de cuantización mayor: el peor L1 relativo es de 0,0780 frente a 0,0118 en 8 bits; la torre de visión es el componente más afectado.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios especializados.
- Idiomas no declarados oficialmente, por lo que la cobertura multilingüe debe validarse empíricamente.
- El config.json del merge no declara parser de razonamiento ni de herramientas, por lo que el soporte de tool calling en producción requiere configuración adicional.
- Repositorio recién creado (0 descargas, 0 likes, 0,0 GB reportados en la API), sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-5bit-mtp-mlx
- Modelo base (merge sin cuantizar): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Hermano de 8 bits: https://huggingface.co/leonsarmiento/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-8bit-mtp-mlx
- Hermano de 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Licencia OCRia-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1#acknowledgements--license
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
