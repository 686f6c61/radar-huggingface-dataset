# jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4

## Resumen

Qwen4-35B-A3B-Spark-UC-NVFP4 es una derivación cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jnjn. Se trata de un checkpoint en formato NVFP4 optimizado específicamente para servir el modelo de forma nativa en hardware NVIDIA DGX Spark (arquitectura GB10, SM121a) mediante vLLM. El modelo base es un transformer híbrido de tipo MoE con capacidades de visión, vídeo, razonamiento y tool calling, y esta versión incorpora además el trabajo de "desalineación" (uncensoring) del checkpoint intermedio de DealignAI.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: reempaqueta y recuantiza el modelo para que quepa y funcione en un dispositivo de 128 GB de memoria unificada, con soporte de decodificación especulativa (MTP nativo y DFlash2), caché KV en NVFP4 y atención dispersa cuantizada. El autor documenta con detalle las recuantizaciones por capa y valida el resultado con métricas de precisión (GSM8K, BoolQ).

El checkpoint ocupa 59,7 GB en el repositorio y declara 56.823.261.843 parámetros reales en safetensors, aunque el nombre comercial "35B-A3B" sugiere 35 mil millones totales con 3 mil millones activos; la discrepancia entre el nombre y el recuento real de pesos debe tenerse en cuenta. La licencia es por capas (layered-dealignai-v0.3-apache-2.0-jnjn-additions), lo que mezcla términos de Apache 2.0 con condiciones propias del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención dispersa (QSA) y atención lineal (GDN), torre de visión y capa MTP; etiqueta `qwen4_moe` |
| Parámetros totales | 56.823.261.843 (según safetensors); nombre comercial "35B-A3B" |
| Parámetros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | hasta 1M (etiqueta `1m-context`; `--max_model_len auto`) |
| Tipos de cuantización | NVFP4 (W4A16, grupo 16), MXFP8 (E4M3, grupo 32), FP8, GPTQ, modelopt; caché KV en NVFP4 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (otra, por capas) |
| Formato de pesos | safetensors (formato `fastsafetensors` para carga), librería sglang/vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención dispersa (QSA, en 10 capas con índices 3, 7, 11…39) y capas de atención lineal GDN (30 capas), además de una torre de visión para entrada image-text-to-text y una capa MTP (multi-token prediction) para decodificación especulativa. Esta derivación no reentrena el modelo: parte del checkpoint BF16 de Qwen y del checkpoint NVFP4 ya "desalineado" de DealignAI, y aplica una barrida de cuantización selectiva por módulo.

Las innovaciones técnicas de esta versión son de despliegue, no de entrenamiento: las proyecciones QSA y las proyecciones de entrada GDN (`in_proj_qkv`, `in_proj_z`) pasan a MXFP8; `out_proj` de GDN y la MLP de visión pasan a NVFP4; el `lm_head` se recuantiza a NVFP4 (W4A16, grupo 16) reduciendo su huella de 500,2 MiB a 272,8 MiB; los 256 expertos enrutados de la capa MTP se cuantizan a NVFP4 (de 1610,6 MB a 453,0 MB, 3,55×). La cabeza del modelo borrador DFlash2 se mantiene bit-idéntica en las 98.304 filas mapeadas d2t para preservar la coherencia de logits bajo decodificación especulativa. No se documentan en la información disponible el número de tokens de entrenamiento ni detalles de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso (etiquetas think, parser `qwen4`).
- Comprensión de imagen y vídeo (pipeline image-text-to-text, torre de visión cuantizada).
- Tool calling / function calling con `--enable-auto-tool-choice` y parser `qwen4`.
- Decodificación especulativa mediante MTP nativo (2 tokens) o modelo borrador DFlash2 (3 tokens).
- Contexto largo de hasta 1M tokens con caché KV en NVFP4 y atención dispersa.
- Multilingüe en en, zh, ja, ko, de, fr y es.
- Variante "uncensored" heredada del checkpoint de DealignAI (sin filtros de rechazo declarados por el autor).

## Casos de uso

- Despliegue en DGX Spark: servir el modelo en un único GB10 de 128 GB con `--gpu_memory_utilization 0.52`, aprovechando la cuantización NVFP4 para que el checkpoint de 42 GB quepa junto con el borrador DFlash2 (~0,66 GB).
- Asistentes con contexto muy largo: análisis de documentos extensos o bases de código completas gracias a la ventana de 1M tokens y al offload del tabla PLE/Engram a SSD vía mmap.
- Agentes con tool calling: integración en pipelines que requieren function calling y razonamiento multi-paso, con el parser `qwen4` y nombres de modelo servido `qwen4` para autodescubrimiento en tool-eval-bench.
- Procesamiento de vídeo e imagen: pipelines image-text-to-text para descripción, extracción de información o moderación sobre contenido audiovisual.
- Inferencia de baja latencia: uso de decodificación especulativa DFlash2 o MTP=2 para acelerar la generación en cargas interactivas con `--max-num-seqs 32` y `--async-scheduling`.
- Investigación sobre cuantización: el registro por capas (v0.1–v0.4) sirve como caso de estudio de recuantización selectiva y su impacto en precisión (GSM8K 95,68%, BoolQ 93,09%).
- Servicio multilingüe: atención a usuarios en siete idiomas con un solo checkpoint.

## Benchmarks y rendimiento

| Benchmark | Resultado | Muestras | Condiciones |
|---|---|---|---|
| GSM8K | 95,68% | 1319 | temperatura 0, paralelismo 16, versión v0.4 |
| BoolQ | 93,09% | 3270 | temperatura 0, paralelismo 16, versión v0.4 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos (MMLU, HumanEval, etc.) ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: checkpoint de ~42 GB en NVFP4; el autor indica `--gpu_memory_utilization 0.52` para 128 GB de memoria unificada (GB10), ~0,49 para la variante MTP.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121a) es el objetivo validado; requiere build nativo de vLLM `0.35.0rc1.dev438` con soporte SM121a.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras; la cuantización NVFP4 y las instrucciones SM121a apuntan a Blackwell.
- Despliegue: vLLM (recetas validadas), con `fastsafetensors`, `--kv-cache-dtype nvfp4`, `--enable-prefix-caching` y `--enable-chunked-prefill`; la etiqueta de librería es sglang, pero las recetas son de vLLM.
- El modelo borrador DFlash2 requiere el plugin `qwen4-dflash-plugin` (`pip install -e plugin/`); sin él, vLLM falla con "arch not found".
- Offload: la tabla PLE/Engram puede mantenerse en disco y leerse por mmap por paso.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 | 56,8B (nombre 35B-A3B) | 1M | NVFP4/MXFP8 | layered (otra) | Hugging Face, 164 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (según nombre) | 1M | BF16 | según Qwen (no disponible) | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | no disponible | no disponible | NVFP4 | otra (enlace en model card) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros de rechazo; el contenido generado puede ser inapropiado y requiere moderación externa en producción.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad factual.
- La licencia es por capas y combina Apache 2.0 con condiciones propias del autor; es imprescindible revisar `LICENSE.derivative.md` y el enlace de licencia antes de uso comercial.
- El nombre "35B-A3B" no coincide con los 56,8B parámetros reales en safetensors; verificar el recuento antes de dimensionar infraestructura.
- Compatibilidad limitada: validado solo en DGX Spark (GB10/SM121a) con una build concreta de vLLM; otras GPU pueden no funcionar.
- El modelo borrador DFlash2 depende de un plugin externo; su ausencia rompe el arranque.
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no se documentan pruebas de aguja en pajar.
- Sesgos conocidos del modelo base no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint intermedio (DealignAI): https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- GitHub (scripts y recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo borrador DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
