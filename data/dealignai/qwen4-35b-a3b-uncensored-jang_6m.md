# dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M

## Resumen

Qwen4-35B-A3B-UNCENSORED-JANG_6M es un ajuste fino "abliterated" (sin comportamiento de rechazo) del modelo Qwen4-35B-A3B, empaquetado en formato MLX de precisión mixta JANG v2 (GPTQ, 6.857 bits por peso) por el usuario dealignai. Está pensado para ejecutarse en Apple Silicon a través de Osaurus (v1.0.17+) y vMLX, y se distribuye como reemplazo directo del checkpoint base sin necesidad de modificar configuración ni ganchos en tiempo de ejecución. El modelo conserva las capacidades del original: razonamiento, tool calling, visión-lenguaje, vídeo multifotograma y contexto largo (etiquetado como 1M).

La arquitectura es un transformer MoE con aproximadamente 56.823 millones de parámetros totales, de los cuales unos 3B están activos por token. Una parte sustancial de los parámetros (20,5B) corresponde a una tabla Engram/PLE cuantizada a q4/g32 que reside exclusivamente en SSD y se transmite bajo demanda mediante `pread`, de modo que el modelo solo ocupa 29,00 GiB de RAM unificada (29,74 GiB con DFlash2 activo). El repo completo pesa 45 GB, con una huella de descarga de 41,92 GiB.

La relevancia actual radica en que combina decodificación especulativa (DFlash2 de RadixArk y MTP nativo) con un footprint de memoria contenido para Macs de 48 GB o más, además de eliminar los rechazos del modelo base. La licencia es propia (dealignai-community-v0.3), no estándar, y el autor solicita atribución al alojar, cuantizar o crear derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP nativa y tabla Engram/PLE en SSD |
| Parámetros totales | 56.823.261.843 (≈56,8B, incluye 20,5B de Engram/PLE) |
| Parámetros activos | ≈3B por token (MoE) |
| Longitud de contexto | 1M (según etiqueta "1m-context"; no se detalla en la model card) |
| Tipos de cuantización | JANG v2 mixed-precision GPTQ a 6.857 bpw (este repo); variantes JANG_4M, JANGHT2.3, GPTQ-NVFP4 y GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS) en repos hermanos |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (licencia propia, "other") |
| Formato de pesos | safetensors (MLX), con sidecars opcionales dflash2/ y mtp_draft/ |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B de Qwen, un transformer con mezcla de expertos (MoE) de 56,8B parámetros totales y aproximadamente 3B activos. La variante JANG_6M aplica cuantización mixta GPTQ (JANG v2) a 6,857 bits por peso, preservando de forma bit-exacta los pesos de visión (`visual.*`) y la capa MTP nativa (`mtp.*`, 0,67 GiB). La tabla Engram/PLE de 20,5B parámetros se cuantiza a q4/g32 (11,92 GiB) y se mantiene fuera de la RAM, transmitiéndose desde NVMe SSD bajo demanda.

El ajuste fino de dealignai elimina el comportamiento de rechazo ("abliterated"/"uncensored") manteniendo, según el autor, la calidad de razonamiento, el tool calling agéntico, la visión-lenguaje, el vídeo multifotograma y la decodificación especulativa. Se incluyen dos mecanismos de aceleración: DFlash2 de RadixArk (drafter BF16 sin pérdida, `block_size=8`, SHA-256 bit-exact) y una cabeza de propuesta MTP calibrada a 4 bits. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el ajuste fino.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo "thinking" conmutable (verificado en pruebas de OCR con toggle de pensamiento).
- Tool calling y function calling para flujos agénticos.
- Razonamiento multi-paso y uso como agente.
- Visión-lenguaje: OCR y seguimiento de imágenes verificados bit-exactos (3/3 en prueba en vivo).
- Vídeo multifotograma: ordenación secuencial y OCR de 4 fotogramas verificados.
- Capacidades multilingües en en, zh, ja, ko, de, fr y es.
- Decodificación especulativa con DFlash2 (acceptLen 3,758) y MTP nativo (commit/verify 3,193).
- Contexto largo (etiquetado 1M) para conversaciones y documentos extensos.
- Comportamiento sin rechazos (uncensored).

## Casos de uso

- Asistente de atención al cliente en Mac: conversaciones multi-turno con contexto largo (hasta 1M) y tool calling para consultar sistemas internos, ejecutándose en RAM unificada de 29 GiB.
- Análisis de documentos con OCR: extracción de texto de imágenes y capturas (verificado en pruebas) para digitalización de facturas o formularios, con el modo thinking para tareas complejas.
- Procesamiento de vídeo: ordenación y lectura de fotogramas secuenciales para resúmenes de clips o vigilancia, aprovechando la capacidad de vídeo multifotograma.
- Generación de código en local: el autor reporta hasta 76,4 tok/s en código con DFlash2, adecuado para autocompletado y refactorización en entornos de desarrollo sobre Apple Silicon.
- Agentes autónomos en estación de trabajo: tool calling y razonamiento multi-paso con MTP para acelerar la latencia en bucles agénticos.
- Asistencia multilingüe: atención y traducción en siete idiomas (en, zh, ja, ko, de, fr, es) sin salir del dispositivo.
- Investigación sobre alineación y seguridad: al ser un modelo abliterated, sirve para estudiar comportamiento sin rechazos en entornos controlados.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| DFlash2 acceptLen | 3,758 (112,5 % del base 3,34) | block_size=8, verificada en vivo |
| DFlash2 throughput | hasta 144,9 tok/s | prose 55,5 / code 76,4 / easyC 144,9 / easyP 103,4 |
| MTP commit/verify | 3,193 (99,2 % del base 3,22) | cabeza q4 calibrada |
| MTP throughput | hasta 128,7 tok/s | prose 52,5 / code 78,6 / easyC 73,8 / easyP 128,7 |
| AR puro (baseline) | prose 57,4 / code 57,8 / easyC 57,0 / easyP 57,5 tok/s | coincide con la velocidad AR del base |
| HarmBench-60 estratificado | verificado (10 prompts por categoría, high + off) | HarmBench-240 completo en proceso de publicación |
| MMLU-570 | verificado (logit + high) | resultados numéricos no incluidos en la información disponible |

No se han publicado en la información disponible los valores numéricos de MMLU ni de HarmBench; solo se indica que las evaluaciones están completas o en curso. No se inventan cifras.

## Requisitos de hardware

- RAM unificada: 29,00 GiB residentes (29,74 GiB con DFlash2 activo); recomendado Mac Apple Silicon de 48 GB o más.
- Almacenamiento: 41,92 GiB de descarga total; la tabla Engram/PLE (11,92 GiB) reside solo en SSD NVMe y se lee con `pread`.
- GPU: diseñado para Apple Silicon (verificado en M5 Max); no es un formato para CUDA. Para NVIDIA Blackwell existe el repo hermano GPTQ-NVFP4 (46,9 GB).
- Consumer GPU: no aplica en este repo; las variantes GGUF (Q8_0, Q6_K, Q4_K_M, IQ2_XXS) permiten su uso en llama.cpp/Ollama en otras plataformas.
- Despliegue: Osaurus (v1.0.17+) y vMLX; sidecars opcionales dflash2/ (0,74 GiB) y mtp_draft/ (0,27 GiB).
- Throughput: hasta 144,9 tok/s con DFlash2 y 128,7 tok/s con MTP en M5 Max; AR puro en torno a 57 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED-JANG_6M (este) | 56,8B totales / 3B activos | 1M (etiqueta) | dealignai-community-v0.3 | MLX, Apple Silicon |
| Qwen4-35B-A3B-UNCENSORED-JANG_4M | 56,8B totales / 3B activos | 1M (etiqueta) | dealignai-community-v0.3 | MLX, 21,3 GiB RAM, Mac 32–36 GB+ |
| Qwen4-35B-A3B-UNCENSORED-JANGHT2.3 | 56,8B totales / 3B activos | 1M (etiqueta) | dealignai-community-v0.3 | MLX, 9,86 GiB RAM, Mac 16–24 GB+ |
| Qwen4-35B-A3B-UNCENSORED-NVFP4 | 56,8B totales / 3B activos | 1M (etiqueta) | dealignai-community-v0.3 | NVIDIA Blackwell, 46,9 GB |

No se dispone en la información proporcionada de comparativas con modelos de otros fabricantes (por ejemplo, alternativas MoE de 3B activos); se indica "no disponible".

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina los rechazos, por lo que puede generar contenido dañino o inapropiado sin filtros; requiere salvaguardas externas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado métricas de fiabilidad factual en la información disponible.
- Licencia no estándar (dealignai-community-v0.3): es necesario revisar los términos antes de uso comercial; el autor solicita atribución y enlace al repo al alojar, cuantizar o crear derivados.
- Formato MLX específico para Apple Silicon: no es portable directamente a CUDA sin usar los repos hermanos.
- Dependencia de SSD NVMe para la tabla Engram/PLE: el rendimiento puede degradarse si el almacenamiento es lento.
- El contexto de 1M aparece como etiqueta, pero no se detalla su comportamiento real en la model card; conviene validarlo.
- Idiomas limitados a siete (en, zh, ja, ko, de, fr, es); sin soporte declarado para otros.
- Los resultados de HarmBench-240 y MMLU-570 están pendientes de publicación completa, lo que limita la evaluación de seguridad y calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M
- Modelo base: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANG_6M
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante JANG_4M: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_4M
- Variante JANGHT2.3: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANGHT2.3
- Variante NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Variante GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-JANG_6M/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/dealignai
- X del autor: https://x.com/dealignai
