# kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-Attn es una cuantizacion de la comunidad del modelo Qwen/Qwen4-35B-A3B, desarrollada por kenwaylabs. Se trata de una variante Mixture-of-Experts (MoE) multimodal (image-text-to-text) en la que los expertos enrutados se almacenan en NVFP4, mientras que la atencion, la atencion lineal y el experto compartido se mantienen en FP8. El router, los embeddings, el `lm_head`, la capa MTP y el codificador de vision permanecen en BF16. El objetivo es reducir el ancho de banda de memoria por token de 6,7 GB a 3,8 GB manteniendo una calidad cercana a BF16.

El modelo base declara 40.717.134.483 parametros totales (segun safetensors), con un esquema MoE de 35B totales y 3B activos segun la nomenclatura del nombre. Incorpora innovaciones como decodificacion especulativa mediante capa MTP (multi-token prediction), una tabla de n-gramas ("engram") de 20,5 GB y soporte de vision. Esta pensado para despliegue en vLLM con soporte de tool calling y reasoning parser especificos de Qwen4.

La relevancia actual radica en que ofrece un equilibrio entre velocidad y fidelidad a BF16: segun el autor, es aproximadamente un 12% mas lenta que la variante totalmente NVFP4 para un solo usuario, pero iguala a BF16 en sus pruebas de calidad (1.012 aciertos de 1.206 frente a 995 de BF16), lo que la hace adecuada para razonamiento largo y exigente. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal, capa MTP y tabla de n-gramas (engram) |
| Parametros totales | 40.717.134.483 |
| Parametros activos | 3B (segun nomenclatura A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | Probado hasta 32K contexto (solo texto); maximo no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, atencion lineal, experto compartido, `lm_head` del drafter), BF16 (router, embeddings, `lm_head`, capa MTP, codificador de vision) |
| Idiomas soportados | No disponible (probado en ingles y aleman en los benchmarks del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compatible con compressed-tensors y llm-compressor) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B base, que emplea una arquitectura Mixture-of-Experts con atencion lineal combinada con atencion tradicional. La cuantizacion se realizo con las herramientas compressed-tensors y llm-compressor. La estrategia de cuantizacion es mixta: los expertos enrutados usan NVFP4, mientras que los componentes mas sensibles a la precision (atencion, atencion lineal y experto compartido) se mantienen en FP8 para preservar la fidelidad respecto a BF16. Los componentes estructurales (router, embeddings, `lm_head`, capa MTP y codificador de vision) permanecen en BF16.

Entre las innovaciones tecnicas destacan la decodificacion especulativa mediante la capa MTP del propio modelo (con `draft_lm_head_quantization` en FP8 para el drafter), una tabla de n-gramas ("engram") de 20,5 GB que puede residir en GPU o descargarse a disco, y el soporte de atencion lineal. El autor no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base. No se dispone de informacion sobre el proceso de entrenamiento original de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think), con parser de razonamiento `qwen4` en vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision en BF16.
- Tool calling y function calling nativos, con parser `qwen4` y `--enable-auto-tool-choice`.
- Razonamiento matematico (evaluado con MGSM) y conocimiento general (MMLU-Pro, GPQA Diamond).
- Capacidades multilingues: evaluado en ingles y aleman en los benchmarks del autor; lista completa de idiomas no disponible.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Soporte de contexto largo (probado hasta 32K en texto).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Razonamiento cientifico y tecnico de alta exigencia: el modelo mantiene calidad cercana a BF16 en GPQA Diamond (83,8 en ingles) y esta pensado para razonamiento largo y dificil, por lo que encaja en asistentes de investigacion o analisis tecnico donde la fidelidad importa mas que la velocidad maxima.
- Generacion de codigo en produccion: con tool calling nativo y parser `qwen4`, puede integrarse en pipelines de CI/CD o asistentes de IDE que invocan herramientas externas y ejecutan tareas multi-paso.
- Atencion al cliente automatizada multilingue: soporta conversaciones multi-turno con contexto de hasta 32K tokens y ha sido evaluado en ingles y aleman, lo que permite gestionar dialogos largos con historial extenso.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede extraer y razonar sobre informacion de capturas, formularios o diagramas combinados con texto.
- Despliegue en servidores con memoria ajustada: la configuracion `disk_offload` de la tabla engram reduce el uso de VRAM a 21,9 GiB para los pesos, con una penalizacion del 7-12% de velocidad, adecuada para entornos con GPU limitada.
- Servicio de inferencia de alto throughput: con 32 usuarios alcanza 546,7 tok/s totales, apropiado para APIs internas o backends de aplicaciones con concurrencia moderada.
- Razonamiento matematico asistido: evaluado en MGSM con formato de numeros aleman, util para tutores o herramientas de resolucion de problemas paso a paso.

## Benchmarks y rendimiento

Calidad (1.206 preguntas por modelo, thinking activado, hasta 30K tokens por respuesta):

| Benchmark | BF16 | NVFP4 | NVFP4-FP8-Attn (este) | RadixArk NVFP4 |
|---|---|---|---|---|
| GPQA Diamond, ingles (198) | 79,8 | 77,8 | 83,8 | 81,8 |
| GPQA Diamond, aleman (198) | 84,3 | 77,8 | 81,3 | 83,3 |
| MMLU-Pro (280) | 80,4 | 82,9 | 82,9 | 83,9 |
| MMLU-ProX, aleman (280) | 76,4 | 75,7 | 79,3 | 75,4 |
| MGSM, aleman (250) | 92,4 | 90,0 | 92,4 | 92,4 |
| Correctas de 1.206 | 995 | 977 | 1.012 | 1.004 |
| GPQA thinking, tokens mediana (ingles / aleman) | 695 / 828 | 941 / 1.142 | 776 / 783 | 764 / 756 |
| KLD medio vs BF16, Wikitext-2 / ingles / aleman | - | 0,108 / 0,119 / 0,155 | 0,053 / 0,064 / 0,084 | 0,046 / 0,056 / 0,077 |
| Mismo siguiente token que BF16, ingles / aleman | - | 87,9% / 85,4% | 91,8% / 89,2% | 92,3% / 89,7% |

Velocidad (misma maquina, mismos flags de vLLM):

| Metrica | NVFP4 | NVFP4-FP8-Attn (este) | RadixArk NVFP4 (solo expertos) |
|---|---|---|---|
| 1 usuario, texto real (ingles / aleman / codigo), tok/s | 88,4 | 77,3 | 63,9 |
| 1 usuario, tok/s | 81,4 | 72,3 | 59,4 |
| 32 usuarios, tok/s total | 546,7 | 546,7 | 521,1 |
| Espera primer token, 1 / 32 usuarios | 0,26 s / 5,4 s | 0,26 s / 4,6 s | 0,27 s / 6,2 s |
| 1 usuario sin MTP, tok/s | 58,0 | 51,8 | 41,0 |

En 2x RTX 3090 (variante NVFP4, no esta): 240 tok/s con 1 usuario en texto real, 1.495 tok/s totales con 32 usuarios, y aproximadamente 3.100 tok/s con 128 usuarios y MTP desactivado. La tasa de aceptacion de drafts MTP fue del 78-80% en texto real.

## Requisitos de hardware

- VRAM estimada: pesos, tabla engram y drafter ocupan 43,1 GiB con la tabla en GPU; con `disk_offload` los pesos bajan a 21,9 GiB (tabla en disco), con 7-12% menos velocidad.
- GPU recomendadas: configuracion probada en 2x RTX 3090 con tensor parallel 2 (variante NVFP4). Para esta variante FP8-Attn se requiere hardware compatible con FP8 (no especificado en la informacion disponible).
- Cabe en GPU de consumo: si, en 2x RTX 3090 segun las pruebas del autor, aunque con la variante NVFP4; para esta variante no se detalla.
- Opciones de despliegue: vLLM con imagen `vllm/vllm-openai:qwen4` (Qwen4 no esta en una release estable de vLLM). Compatible con compressed-tensors y llm-compressor.
- Latencia y throughput: 72,3 tok/s con 1 usuario y 546,7 tok/s totales con 32 usuarios; espera de primer token de 0,26 s (1 usuario) y 4,6 s (32 usuarios).
- Flags recomendados: `--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8`, decodificacion especulativa MTP con 1 token, `--max-num-seqs 128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (correctas/1.206) | Velocidad 1 usuario (tok/s) | Licencia |
|---|---|---|---|---|---|
| NVFP4-FP8-Attn (este) | 40,7B totales | 32K probado | 1.012 | 72,3 | Apache-2.0 |
| Qwen4-35B-A3B NVFP4 (kenwaylabs) | 40,7B totales | 32K probado | 977 | 81,4 | Apache-2.0 |
| RadixArk NVFP4 (solo expertos) | No disponible | No disponible | 1.004 | 59,4 | No disponible |
| Qwen4-35B-A3B BF16 (base) | 40,7B totales | No disponible | 995 | No disponible | Apache-2.0 |

## Limitaciones y advertencias

- Solo se probo texto hasta 32K de contexto; el rendimiento multimodal y con contextos mayores no esta validado.
- La cuantizacion introduce desviaciones respecto a BF16 (KLD medio de 0,053-0,084), aunque el autor la considera dentro del ruido.
- Con una sola respuesta muestreada por pregunta, el margen de ruido es de aproximadamente ±1 punto en los benchmarks.
- Es una cuantizacion de la comunidad, no afiliada a Qwen; no hay garantias de soporte oficial.
- Requiere una imagen de vLLM no publicada en release estable (`vllm/vllm-openai:qwen4`), lo que anade riesgo operativo en produccion.
- La tabla engram de 20,5 GB consume VRAM significativa; sin `disk_offload` el despliegue exige 43,1 GiB.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se desconoce si el modelo base impone restricciones adicionales (no detalladas).
- Idiomas soportados no documentados oficialmente; solo se evaluaron ingles y aleman.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Variante NVFP4 completa: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
