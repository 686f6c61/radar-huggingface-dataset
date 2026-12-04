# guest363/frida-embeddings-v2-2b-int8-onnx

## Resumen

FRIDA-Embeddings-V2-2B INT8 ONNX es una conversión optimizada del modelo de embeddings `ai-forever/FRIDA-Embeddings-V2-2B`, publicada por el usuario guest363. Se trata de una exportación text-only a formato ONNX que elimina el codificador visual del checkpoint original y ofrece dos variantes de pesos: una cuantizada en INT8 para CPU y otra en FP16 para GPU. El objetivo es permitir la ejecución local del modelo sin dependencia de PyTorch, usando únicamente ONNX Runtime (versión 1.21 o superior).

El modelo base emplea la arquitectura Qwen3.5-2B, un híbrido de 24 capas que combina 18 capas de Gated DeltaNet (atención lineal recurrente) con 6 capas de atención completa. Genera embeddings densos de 2048 dimensiones con soporte de truncamiento Matryoshka a 1024 y 512 dimensiones, además de embeddings multivector de 128 dimensiones por token para búsqueda mediante late-interaction (MaxSim). Está orientado a búsqueda semántica y recuperación de información en ruso e inglés.

La relevancia de esta ficha radica en que demuestra un flujo de conversión técnicamente complejo: exportación exacta de Gated DeltaNet a operadores estándar ONNX `Scan/Loop`, cuantización híbrida en un único archivo y preservación de la calidad del modelo original con una pérdida de coseno inferior al 0,3 % en la variante CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-2B híbrida: 18 capas Gated DeltaNet (atención lineal) + 6 capas de atención completa; exportada text-only a ONNX |
| Parametros totales | 2B (heredados del modelo base; el export elimina el codificador visual de 24 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096+ tokens en el grafo exportado (seq_len dinámico de 1 a 4096+) |
| Tipos de cuantizacion | INT8 dinámico per_channel, MatMulNBits 8-bit block=32, GatherBlockQuantized 4-bit block=32 (variante CPU); FP16 (variante GPU) |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT (con aviso adicional de licencia Qwen) |
| Formato de pesos | ONNX (`model_int8.onnx` de 1681,8 MB; `model_fp16.onnx` + `model_fp16.onnx_data` de 3595,6 MB) |

## Arquitectura y entrenamiento

El modelo base FRIDA-Embeddings-V2-2B se construye sobre la arquitectura Qwen3.5-2B, un transformer híbrido que intercala 18 capas de Gated DeltaNet con 6 capas de atención completa. Gated DeltaNet es un mecanismo de atención lineal recurrente que reduce el coste computacional en secuencias largas. La exportación a ONNX convierte el bucle por chunks de las capas recurrentes en operadores estándar `Scan/Loop`, con `chunk_size=16` y una inversión de la matriz triangular inferior `(I + L)^(-1)` mediante 4 multiplicaciones matriciales según la serie de Neumann, lo que permite coincidencia exacta (`cos_mean = 1.000000`) con la implementación de referencia en PyTorch.

El export elimina el codificador visual de 24 capas (297 tensores) del checkpoint original y conserva únicamente el `Qwen3_5TextModel` (320 tensores) más la proyección `2_Dense` (2048 → 128). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base, ya que la model card del export no los detalla. La innovación técnica principal del export es la cuantización híbrida en un solo archivo: la tabla de embeddings `embed_tokens` (248320 × 2048) se comprime con cuantización asimétrica de 4 bits por bloques, 120 de las 187 multiplicaciones matriciales usan QInt8 dinámico y 67 proyecciones sensibles (24 `down_proj` de FFN, 42 `out_proj` y la cabeza `2_Dense`) se protegen con MatMulNBits de 8 bits para evitar la degradación por valores atípicos en las activaciones.

## Capacidades

- Generación de embeddings densos de 2048 dimensiones con normalización L2 y pooling por último token.
- Truncamiento Matryoshka a 1024 y 512 dimensiones sin reentrenamiento.
- Generación de embeddings multivector de 128 dimensiones por token para late-interaction y MaxSim.
- Búsqueda semántica y recuperación de información en ruso e inglés.
- Extracción de características (`feature-extraction`) como tarea principal del pipeline.
- Ejecución sin PyTorch mediante ONNX Runtime estándar (≥ 1.21).
- Dos salidas simultáneas en un solo paso del grafo: `sentence_embedding` y `multivector_embeddings`; la rama `2_Dense` se omite si solo se solicita el embedding denso.
- Compatibilidad con `CUDAExecutionProvider` en GPU NVIDIA (la variante FP16 no presenta pérdida por cuantización, `cos` frente a bf16 = 0,99994).

## Casos de uso

- Búsqueda semántica en corpus rusos e ingleses: el modelo genera embeddings densos de 2048 dimensiones con truncamiento Matryoshka, lo que permite indexar a 512 dimensiones para una primera fase de recuperación rápida y refinar con 2048 dimensiones en una segunda fase.
- Recuperación híbrida con late-interaction: los embeddings multivector de 128 dimensiones por token permiten aplicar MaxSim para reranking fino en sistemas de búsqueda documental, con una calidad de Recall@1 del 0,92 en el conjunto de control del export.
- Despliegue en CPU sin GPU: la variante `model_int8.onnx` en un único archivo de 1681,8 MB se ejecuta con ONNX Runtime en CPU (357,7 ms por texto con 8 hilos y batch de 4), adecuada para entornos sin acelerador hardware.
- Servicio de embeddings en GPU con baja latencia: la variante FP16 alcanza 18,3 ms por texto en una RTX 3080, apropiada para APIs de búsqueda en tiempo real con alto volumen de consultas.
- Duplicados y deduplicación de documentos: la combinación de embeddings densos y multivector permite detectar near-duplicates en corpus bilingües ruso-inglés con umbrales de similitud coseno calibrados.
- Clasificación y clustering de textos: los vectores de 2048 dimensiones sirven como características de entrada para modelos downstream de clasificación temática o agrupamiento semántico en pipelines de análisis documental.
- Sistemas RAG (retrieval-augmented generation): el modelo actúa como recuperador en arquitecturas RAG para dominios en ruso, donde la oferta de modelos de embeddings es más limitada que en inglés.

## Benchmarks y rendimiento

La model card del export proporciona métricas de fidelidad frente al modelo original en bfloat16 y de velocidad, medidas sobre un conjunto de control bilingüe de 12 consultas y 24 documentos (36 textos de hasta 97 tokens, CPU con 8 hilos, batch de 4):

| Variante | Tamano | Carga | ms/texto | cos a bf16 (med./min.) | mv cos | Recall@1 (2048/1024/512/MaxSim) |
|---|---:|---:|---:|---:|---:|---:|
| FP32 ONNX (referencia) | 7185,4 MB | 15,52 s | 606,5 | 0,99996 / 0,99994 | 0,99994 | 1,00 / 1,00 / 1,00 / 0,83 |
| QInt8 dinámico (naíf) | 3259,8 MB | 1,73 s | 260,5 | 0,97178 / 0,94985 | 0,95463 | 1,00 / 1,00 / 1,00 / 0,92 |
| MatMulNBits 4-bit | 1157,1 MB | 2,25 s | 501,8 | 0,98342 / 0,97407 | 0,97587 | 1,00 / 1,00 / 1,00 / 0,92 |
| MatMulNBits 8-bit + Gather 4-bit | 1791,3 MB | 3,02 s | 492,5 | 0,99926 / 0,99855 | 0,99835 | 1,00 / 1,00 / 1,00 / 0,83 |
| QInt8 + protección 24 down_proj | 1666,2 MB | 2,39 s | 319,3 | 0,99230 / 0,98769 | 0,98350 | 0,92 / 0,92 / 0,92 / 0,92 |
| CPU (QInt8 + protección 67 capas) | 1681,8 MB | 2,07 s | 357,7 | 0,99783 / 0,99635 | 0,99481 | 1,00 / 1,00 / 1,00 / 0,92 |
| GPU FP16 (RTX 3080) | 3595,6 MB | 4,24 s (CUDA) | 18,3 | 0,99994 / 0,99954 | 0,99994 | 1,00 / 1,00 / 1,00 / 0,83 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible. Las métricas anteriores miden fidelidad de la cuantización y velocidad, no calidad intrínseca del modelo frente a terceros.

## Requisitos de hardware

- VRAM para la variante GPU FP16: aproximadamente 3,6 GB de pesos más memoria de activaciones; cabe holgadamente en GPUs con 8 GB o más.
- GPU recomendadas: NVIDIA RTX 3080 (medición reportada de 18,3 ms por texto), RTX 4090, A100, H100; requiere `CUDAExecutionProvider`.
- La variante CPU INT8 (1681,8 MB) funciona sin GPU, con 8 hilos de CPU reportados a 357,7 ms por texto.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti y superiores; en CPU, requiere al menos 2 GB de RAM libre para el modelo más overhead de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (≥ 1.21) con `CPUExecutionProvider` o `CUDAExecutionProvider`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de embeddings y no de generación.
- Nota del autor: `DirectML` no soporta el `Reshape` dinámico dentro del `Scan/Loop` de Gated DeltaNet, por lo que en GPU se recomienda CUDA.
- Throughput estimado: en CPU, aproximadamente 2,8 textos por segundo con batch de 4 y 8 hilos; en GPU RTX 3080, aproximadamente 54 textos por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| FRIDA-Embeddings-V2-2B INT8 ONNX (este) | 2B | 4096+ | ru, en | MIT | ONNX (INT8 / FP16) | Text-only, sin PyTorch, Matryoshka y late-interaction |
| ai-forever/FRIDA-Embeddings-V2-2B (base) | 2B | 4096+ | ru, en | MIT | safetensors (bf16) | Incluye codificador visual, requiere PyTorch |
| Qwen3.5-2B (modelo base de la arquitectura) | 2B | No disponible | Multilingüe | No disponible | safetensors | Modelo generativo, no especializado en embeddings |
| Alternativas de embeddings multilingües (p. ej. familia BGE-M3, e5) | 0,3B–7B | 512–8192 | Multilingüe | MIT / Apache 2.0 | safetensors, ONNX | No se dispone de comparación directa de rendimiento en la información proporcionada |

No se dispone de datos de benchmarks comparativos directos con modelos de embeddings de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El export es text-only: se ha eliminado el codificador visual del checkpoint original, por lo que no procesa imágenes.
- Solo soporta ruso e inglés de forma declarada; el rendimiento en otros idiomas no está documentado.
- La variante CPU INT8 presenta una pérdida de fidelidad de coseno de aproximadamente 0,0022 frente a bf16 (0,99783 de media), aceptable para búsqueda pero no idéntica al modelo original.
- El conjunto de evaluación del export es reducido (36 textos), por lo que las métricas de Recall@1 deben tomarse como indicativas y no como benchmark exhaustivo.
- No se han publicado evaluaciones en MTEB ni en otros benchmarks estándar de embeddings.
- El modelo base puede presentar sesgos derivados de sus datos de entrenamiento, no documentados en la información disponible.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir similitudes engañosas en dominios fuera de distribución.
- La licencia MIT permite uso comercial, pero se incluye un aviso de licencia Qwen que conviene revisar para cumplimiento.
- `DirectML` no es compatible con el grafo exportado; en GPU es necesario usar CUDA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guest363/frida-embeddings-v2-2b-int8-onnx
- Modelo base: https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B
- Modelo Qwen3.5-2B (arquitectura base): https://huggingface.co/Qwen/Qwen3.5-2B
