# Hiep3215/HiepOCR-1B

## Resumen

HiepOCR-1B es un modelo de visión-lenguaje (VLM) especializado en OCR, desarrollado por el usuario Hiep3215, orientado a la extracción de texto de documentos vietnamitas en dispositivos de borde. Forma parte de un ecosistema de tres modelos (HiepOCR de 3B, HiepOCR-1B y HiepOCR-Camera) y se posiciona como la variante ultraligera para inferencia en CPU, portátiles y hardware de bajos recursos, con latencias declaradas de 0,96 a 1,39 segundos por imagen en una RTX 5080.

El modelo resuelve el problema de digitalizar documentos estructurados en vietnamita —tablas en Markdown, extracción JSON estricta y notas manuscritas cortas— manteniendo un tamaño reducido. Los pesos reales en safetensors suman 629.697.920 parámetros (aproximadamente 0,63B), aunque el autor lo comercializa como "1B". Se distribuye bajo licencia Apache 2.0 y con artefactos GGUF para despliegue en llama.cpp.

Su relevancia actual radica en la combinación de un tamaño muy contenido, cuantizaciones de hasta 469 MB (Q4_K_M) y un rendimiento declarado en tablas y JSON que supera a modelos genéricos más grandes como Qwen2-VL-2B o Qwen2.5-VL-3B en las pruebas del propio autor. No obstante, la información pública es escasa: cero likes, 737 descargas y una model card con datos de benchmark limitados a conjuntos de 20 muestras en las pruebas de estructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (VLM tipo transformer con proyector visual; detalles no publicados) |
| Parámetros totales | 629.697.920 (según safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (según ejemplo de llama-server con `-c 4096`) |
| Tipos de cuantización | GGUF Q4_K_M, Q8_0, F16; pesos originales en safetensors |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que es un modelo image-text-to-text basado en transformers con un proyector visual (mmproj) requerido para el despliegue en llama.cpp. El preprocesado de imagen descrito en el código de ejemplo emplea un esquema de parches dinámicos de 448×448 píxeles con hasta 6 bloques más miniatura, normalización ImageNet y redimensionado bicúbico, un patrón habitual en VLMs de la familia Qwen2-VL. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El autor no publica detalles sobre la innovación técnica ni sobre el proceso de alineación. La información disponible se limita a los resultados declarados: en tablas Markdown alcanza un 0,07% de CER con 20/20 salidas válidas, y en JSON estricto un 4,67% de CER también con 20/20 válidas sobre documentos estructurados no vistos. El modelo se ofrece en tres artefactos GGUF (Q4_K_M de ~469 MB, Q8_0 de ~644 MB y F16 de ~1,2 GB) más un proyector visual F16 de ~592 MB.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre documentos en vietnamita, con soporte declarado también para inglés.
- Conversión de tablas a Markdown con alta fidelidad estructural según las pruebas del autor.
- Extracción de datos en JSON estricto, orientada a formularios y documentos estructurados.
- Reconocimiento de escritura manuscrita corta: notas, recibos y formularios.
- Comprensión de imágenes de documentos (pipeline image-text-to-text).
- Inferencia en CPU y dispositivos de borde gracias a las cuantizaciones GGUF.
- Capacidad conversacional (etiqueta `conversational` en los tags del repo).
- Soporte de despliegue compatible con endpoints y llama.cpp mediante `llama-server`.

No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking, audio ni visión general más allá del OCR de documentos.

## Casos de uso

- Digitalización de facturas y recibos: el modelo puede extraer campos estructurados en JSON estricto a partir de la imagen de un recibo, con un CER declarado del 4,67% en JSON y 20/20 salidas válidas, lo que permite alimentar sistemas de contabilidad sin postprocesado complejo.
- Procesamiento de formularios administrativos vietnamitas: la extracción JSON estricta facilita el volcado directo a bases de datos o ERP, reduciendo la necesidad de reglas manuales de parseo.
- Conversión de tablas de documentos a Markdown: útil para pipelines de RAG o publicación web, con un CER declarado del 0,07% en tablas sobre documentos no vistos.
- Digitalización de notas manuscritas cortas: adecuado para notas de campo, albaranes o apuntes breves, aunque el autor recomienda el modelo de 3B para ensayos manuscritos densos de varios párrafos.
- Despliegue en dispositivos de borde y Raspberry Pi: con la cuantización Q4_K_M de ~469 MB, el modelo puede ejecutarse en hardware con poca RAM y sin GPU, lo que habilita OCR local en kioscos, escáneres o terminales de punto de venta.
- OCR por lotes en CPU en servidores sin GPU: la latencia declarada de 0,96 a 1,39 s/imagen en RTX 5080 y la disponibilidad de llama.cpp permiten montar servicios de digitalización masiva con coste de infraestructura bajo.
- Preprocesado de documentos para pipelines de IA: la salida Markdown y JSON estricta encaja como paso previo a sistemas RAG o de extracción de entidades sobre corpus documentales vietnamitas.

## Benchmarks y rendimiento

Resultados declarados por el autor en documentos estructurados no vistos (20 muestras):

| Modelo | Tabla Markdown (CER) | JSON estricto (CER) | Latencia media (RTX 5080) |
|---|---|---|---|
| HiepOCR-1B (v2) | 0,07% (20/20 válidas) | 4,67% (20/20 válidas) | 0,96–1,39 s/imagen |
| HiepOCR-3B (v4) | 0,00% (20/20 válidas) | 0,00% (20/20 válidas) | 1,51–2,10 s/imagen |
| Qwen2-VL-2B-Instruct | 6,23% (20/20 válidas) | 11,38% (20/20 válidas) | 1,62–1,87 s/imagen |
| Qwen2.5-VL-3B-Instruct | 37,01% (20/20 válidas) | 7,46% (20/20 válidas) | 1,99–2,69 s/imagen |

Comparativa con Vintern-3B-R-beta en benchmarks estándar de VLM y OCR:

| Benchmark | Muestras | HiepOCR-1B (v2) | Vintern-3B-R-beta | HiepOCR-3B (v4) |
|---|---|---|---|---|
| vi-MTVQA | 250 | 44,1 (34,7 s) | 48,4 (52,2 s) | 47,7 (59,9 s) |
| DocVQA val | 300 | 56,6 (29,8 s) | 65,1 (47,3 s) | 64,4 (54,4 s) |
| InfoVQA val | 300 | 40,2 (37,4 s) | 50,4 (63,7 s) | 49,8 (72,7 s) |
| TextVQA val | 300 | 55,9 (19,1 s) | 63,8 (32,5 s) | 63,0 (34,3 s) |
| ChartQA test | 300 | 52,0 (17,3 s) | 65,0 (33,0 s) | 63,3 (34,1 s) |
| OCRBench | 1000 | 635/1000 (114,3 s) | 709/1000 (202,1 s) | 693/1000 (198,5 s) |

Los datos provienen exclusivamente de la model card del autor; no hay validación independiente publicada. Las pruebas de estructura se basan en solo 20 muestras, lo que limita la significación estadística.

## Requisitos de hardware

- VRAM estimada: no requiere GPU para las cuantizaciones GGUF; en F16 los pesos ocupan ~1,2 GB más ~592 MB del proyector visual, por lo que caben holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: el autor reporta latencias en RTX 5080; cualquier GPU consumer con 4–6 GB de VRAM es suficiente para F16. Para CPU, la cuantización Q4_K_M (~469 MB) es la opción recomendada.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM; también en Raspberry Pi y dispositivos de borde con la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp mediante `llama-server` con `--mmproj`, Transformers con `trust_remote_code=True`, y endpoints compatibles según los tags del repo.
- Latencia y throughput: 0,96–1,39 s/imagen en RTX 5080 según el autor; en CPU la latencia no está publicada, aunque el autor la sitúa como apta para edge con la cuantización Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | OCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiepOCR-1B | 629,7 M | 4096 | 635/1000 | Apache 2.0 | Hugging Face + GGUF |
| Qwen2-VL-2B-Instruct | ~2B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-3B-Instruct | ~3B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Vintern-3B-R-beta | ~3B | no disponible | 709/1000 | no disponible | Hugging Face |

HiepOCR-1B es el más pequeño de la comparativa y el único con artefactos GGUF publicados para edge. En las pruebas del autor supera a Qwen2-VL-2B y Qwen2.5-VL-3B en tablas y JSON estrictos, pero queda por debajo de Vintern-3B-R-beta en todos los benchmarks estándar reportados (OCRBench, DocVQA, InfoVQA, TextVQA, ChartQA y vi-MTVQA). La comparación con Qwen no incluye resultados en benchmarks estándar, solo las pruebas de estructura del autor.

## Limitaciones y advertencias

- Los benchmarks de tablas y JSON se basan en solo 20 muestras, por lo que los porcentajes de CER tienen baja significación estadística y no deben extrapolarse sin validación propia.
- No hay validación independiente de los resultados; todos los datos provienen de la model card del autor.
- El modelo está especializado en vietnamita e inglés; no se documenta rendimiento en otros idiomas.
- Para escritura manuscrita densa de varios párrafos el autor recomienda explícitamente el modelo HiepOCR de 3B, no esta variante.
- El contexto de 4096 tokens limita el tamaño de documento procesable en una sola pasada.
- Riesgo de alucinación en documentos degradados, rotados o con baja resolución no está cuantificado en la información disponible.
- No se documentan sesgos conocidos ni evaluaciones de robustez o seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte documentado.
- El repositorio tiene cero likes y 737 descargas, lo que sugiere poca adopción y escasa comunidad de validación.
- El nombre comercial "1B" no coincide con los 629,7 M de parámetros reales en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hiep3215/HiepOCR-1B
- Repositorio GitHub: https://github.com/hieple241/HiepOCR1
- Modelo hermano HiepOCR (3B): https://huggingface.co/Hiep3215/HiepOCR
- Modelo hermano HiepOCR-Camera: https://huggingface.co/Hiep3215/HiepOCR-Camera
