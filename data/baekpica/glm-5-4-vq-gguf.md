# Baekpica/GLM-5.4-VQ-GGUF

## Resumen

GLM-5.4-VQ-GGUF es una cuantización experimental en formato GGUF del modelo GLM-5.4 de Z.ai (zai-org), un transformer con arquitectura de bucle (loop transformer) y mezcla de expertos (MoE) que, según la model card del autor de la conversión, cuenta con 754.000 millones de parámetros totales. La conversión la firma Baekpica y aplica una técnica propia denominada hVQ (vector quantization con codebooks ponderados por calibración y reasignación de errores al estilo GPTQ/GPTVQ) para comprimir los 256 expertos enrutados de cada capa hasta 1,5-1,6 bits por peso.

El resultado es un checkpoint que pasa de 1,51 TB en BF16 a 157 GB de ficheros GGUF, lo que permite ejecutarlo en una única DGX Spark de 128 GB mediante offload de expertos a SSD. El modelo conserva el bloque MTP (multi-token prediction para decodificación especulativa), la torre de visión y una ventana de contexto de 1.048.576 tokens, pero la propia model card advierte de que se trata de investigación exploratoria en cuantización de bajo bit y no de un recambio directo del modelo original.

Su relevancia radica precisamente en eso: demuestra la viabilidad de servir un modelo MoE gigante en hardware de escritorio con memoria unificada y almacenamiento NVMe, sacrificando fidelidad respecto al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (loop transformer) y mezcla de expertos (MoE); MLA, atención dispersa (DSA), bloque MTP |
| Parametros totales | 754.000 millones (según model card); 17.649.718.274 en metadatos de pesos completos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M); velocidad medida hasta 512K |
| Tipos de cuantizacion | 1,5-1,6 bits por peso en expertos enrutados (los expertos concentran el 97% de los pesos); hVQ (vector quantization + error feedback GPTQ/GPTVQ); imatrix como calibración |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko) |
| Licencia | glm-5.4-license (categoría "other" en el Hub) |
| Formato de pesos | GGUF (dividido en partes); repo de 157,1 GB |

## Arquitectura y entrenamiento

La arquitectura base es un loop transformer MoE de Z.ai con 256 expertos enrutados por capa, Multi-head Latent Attention (MLA), atención dispersa (DSA), un bloque MTP para decodificación especulativa y torre de visión. El modelo original se distribuye en BF16 (1,51 TB). El proceso de cuantización de Baekpica construye codebooks ponderados por calibración y después reasigna cada código de experto enrutado con retroalimentación de error al estilo GPTQ/GPTVQ usando la correlación de entrada del experto. No se poda ningún experto.

No se dispone de detalles sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. El modelo de referencia es zai-org/GLM-5.4.

## Capacidades

- Generación de texto y razonamiento con "reasoning effort" configurable (`low`, `high`, `max`); el modelo siempre dispone de un tramo de razonamiento (etiquetas think) que el servidor puede cerrar.
- Soporte de tool calling / function calling con el formato de la API de OpenAI (`tools`, respuestas en `tool_calls`).
- Entrada de imágenes mediante `image_url` en base64; el vídeo no se ha probado.
- Ventana de contexto de 1.048.576 tokens (la velocidad solo está medida hasta 512K; ninguna ejecución ha llenado 1M).
- Capacidad multilingüe limitada a inglés, chino y coreano.
- Conversación multi-turno y uso agéntico con razonamiento de varios pasos (soportado por el runtime ds4-dfm-rs con servidor compatible con OpenAI y Anthropic).

## Casos de uso

- Investigación en cuantización de bajo bit: comparar hVQ frente a cuantizaciones GGUF de 4 bits usando KL por posición y tasa de coincidencia top-1 sobre texto de validación no empleado en calibración.
- Evaluación de offload de expertos a SSD: estudiar cómo la lectura bajo demanda de expertos enrutados afecta a latencia y throughput en un único DGX Spark de 128 GB.
- Procesamiento de documentos largos en local: analizar datos de hasta 512K tokens sin salir del equipo, aprovechando la ventana de 1M y la atención dispersa.
- Experimentación con decodificación especulativa: probar el bloque MTP con `--mtp-draft 2` para medir la ganancia en tokens por segundo frente a decodificación sin borrador (5,9 a 7,2 tok/s a 2K).
- Asistentes conversacionales con tool calling: integrar el servidor OpenAI-compatible de ds4-dfm-rs como backend para agentes que llamen a herramientas externas.
- Prototipos de visión-lenguaje sobre hardware consumer: procesar imágenes por `image_url` en base64 en un escenario de baja concurrencia.
- Validación de arquitecturas MoE de gran tamaño: usar la conversión sin poda para estudiar el comportamiento del router con 256 expertos por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta fidelidad respecto al checkpoint BF16 original mediante teacher forcing sobre texto no usado en calibración:

| Texto de validación | Posiciones | KL (nats/posición) | Mismo token top-1 | NLL original → release |
|---|---:|---:|---:|---:|
| Texto generado por el modelo (asistant turns en su formato de chat) | 39.100 | 0,2974 | 83,6% | 1,000 → 1,089 |
| Documentos (texto web, código, artículos largos) | 57.302 | 0,6984 | 74,2% | 0,930 → 1,538 |

Rendimiento en una DGX Spark (memoria unificada, 128 GB):

| Contexto | Tokens nuevos prompt | Prefill tok/s | Decode tok/s | Decode sin borradores |
|---:|---:|---:|---:|---:|
| 2K | 2K | 197 | 7,2 | 5,9 |
| 4K | 2K | 200 | 8,6 | 5,5 |
| 8K | 4K | 380 | 8,7 | 6,1 |
| 16K | 8K | 496 | 5,5 | 6,1 |
| 32K | 16K | 529 | 6,1 | 4,9 |
| 64K | 32K | 518 | 6,6 | 5,2 |
| 128K | 64K | 501 | 7,2 | no disponible |
| 256K | 128K | 464 | 7,1 | no disponible |
| 512K | 256K | 397 | 3,3 | no disponible |

Promedio 2K-64K: 387 tok/s prefill y 7,1 tok/s decode (dos repeticiones adicionales dieron 387/7,0 y 386/7,1). Medido con ds4-bench a 300-2.200 MHz, una sesión, hasta dos borradores MTP, 64 tokens greedy por punto.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 157,1 GB; no cabe completo en 128 GB de la DGX Spark, que retiene hasta el 73% de los bytes de expertos en memoria a contextos cortos el resto se lee de SSD.
- GPU recomendada por el autor: DGX Spark (GB10) con NVMe local como requisito práctico; no se documentan otras GPU.
- En GPU consumer: no disponible (el modelo no está pensado para GPUs de escritorio con VRAM discreta; la cuantización está orientada a memoria unificada con offload a SSD).
- Opciones de despliegue: runtime ds4-dfm-rs (`ds4-server`) con soporte CUDA (`CUDA_ARCH=sm_121`), interfaz compatible con OpenAI y Anthropic, soporte de `--mtp-mode on --mtp-draft 2`, `--max-seqs 1`.
- Latencia: prefill de 197 a 529 tok/s según contexto; decode de 3,3 a 8,7 tok/s. Los prompts cortos esperan al SSD: a 2K tokens se leen unos 60 GB en 10 segundos. Los contextos largos ralentizan la decodificación porque las claves y valores permanecen en memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-VQ-GGUF (esta ficha) | 754.000 M (MoE, 256 expertos/capa) | 1M | GGUF hVQ 1,5-1,6 bits | glm-5.4-license | Hub (12.198 descargas, 3 likes) |
| GLM-5.4 original (zai-org/GLM-5.4) | 754.000 M (MoE) | 1M | BF16 (1,51 TB) | glm-5.4-license | Hub |
| Cuantizaciones GGUF de 4 bits | no disponible | no disponible | GGUF 4 bits | no disponible | no disponible |

No se dispone de datos de modelos comparables alternativos en la información proporcionada.

## Limitaciones y advertencias

- Cuantización experimental de bajo bit: los expertos enrutados, el 97% de los pesos, están a 1,5-1,6 bits por peso; se observan razonamientos que entran en bucle o no terminan, texto roto a mitad de carácter (representado como `�`), cambios de idioma a mitad de palabra y respuestas más débiles en general.
- No es un reemplazo directo del modelo original: el propio autor lo califica como investigación exploratoria de cuantización.
- Los ficheros pueden cambiar: cualquier archivo puede ser sustituido por una nueva revisión; para fijar una versión hay que descargar un commit concreto (`--revision`).
- Riesgo de alucinación incrementado respecto al BF16 original, como reflejan la KL de 0,30-0,70 nats por posición y la caída del NLL de 1,000 a 1,089 en texto generado y de 0,930 a 1,538 en documentos.
- Idiomas: solo inglés, chino y coreano; no se declara soporte de castellano.
- Contexto: aunque se reservan 1.048.576 tokens, la velocidad solo está medida hasta 512K y ninguna ejecución ha llenado 1M.
- Licencia: glm-5.4-license (categoría "other"); es necesario revisar el fichero LICENSE antes de uso comercial.
- En producción: con `--max-seqs 1` la concurrencia es limitada; los tiempos de lectura de SSD (unos 10 s a 2K tokens) penalizan prompts cortos; el almacenamiento debe ser NVMe local.
- Los datos de parámetros difieren entre la model card (754.000 millones) y los metadatos del Hub (17.649.718.274 pesos completos); no se aclara la discrepancia en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Baekpica/GLM-5.4-VQ-GGUF
- Modelo base: zai-org/GLM-5.4
- Runtime ds4-dfm-rs: https://github.com/Baekpica/ds4-dfm-rs
- PR #184 (soporte de GLM-5.4 en ds4-dfm-rs): https://github.com/Baekpica/ds4-dfm-rs/pull/184
- Registros de velocidad: https://github.com/Baekpica/ds4-dfm-rs/tree/ee3f4a6f48361f610802f077f0208c1a07a62f84/speed-bench
- Documentación de campañas del motor: https://github.com/Baekpica/ds4-dfm-rs/blob/ee3f4a6f48361f610802f077f0208c1a07a62f84/docs/evidence/campaigns/2026-12/glm54-gb10.md
- Tabla de comunidad / discusiones: https://huggingface.co/Baekpica/GLM-5.4-VQ-GGUF/discussions
