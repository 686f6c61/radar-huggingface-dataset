# kindlingai/Qwen3.8-Flash-Next-exlr8

## Resumen

Qwen3.8-Flash-Next-exlr8 es una cuantización en formato exlr8 v2 de Qwen3.8-Flash-Next, un modelo multimodal MoE híbrido de Qwen. La publica kindlingai, que mantiene el motor de inferencia exlr8-nativo gr8. El objetivo es servir un modelo de gran tamaño en dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), en configuraciones de una a cuatro máquinas.

El modelo base tiene 48 capas de texto: 36 capas de atención lineal Gated DeltaNet y 12 capas de atención completa GQA-12 con un indexador disperso QSA de bloque 4 en las capas 3, 7, ..., 47. Además incorpora hyper-connections de baja rango de 4 flujos (4 × 2560, rango 320), una tabla de embeddings por capa (PLE) de 2/3-gramos de 320.001.536 × 160 en BF16, 512 expertos enrutados con top-10 más un experto compartido con puerta por capa, embeddings y LM head sin atar de 248.320 tokens, un drafter especulativo MTP de una capa de atención completa y una torre de visión de 27 capas.

La cuantización almacena cada experto enrutado y compartido en tres anchos trellis (K2, K3 y K4) con el codebook pmcgx, y el ancho se elige en tiempo de carga. El repo pesa 289,5 GB e incluye un drafter especulativo paralelo DFlash en Q4_0. Es relevante porque permite ejecutar un MoE multimodal de este tamaño en hardware de memoria unificada de gama estación de trabajo, con perfiles de calidad medidos en KL frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE multimodal: 36 capas Gated DeltaNet (atención lineal) + 12 capas GQA-12 con QSA sparse indexer; hyper-connections 4×2560 rango 320; torre de visión de 27 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (512 expertos enrutados, top-10, más 1 experto compartido con puerta por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 v2 trellis K2/K3/K4 con codebook pmcgx (expertos); MXFP8 nativo (364 proyecciones densas y lm_head); nf4_row (fila PLE de capa 1); Q4_0 (drafter DFlash); BF16 (torre de visión, MTP, PLE) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (dense/exlr8-dense.safetensors, dense/exlr8-vocab.safetensors, dense/vision-bf16.safetensors), binario PLE (ple/exlr8-ple-L001.bin), pack Q4_0 (drafter/dflash.q4_0.pack) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal híbrido de Qwen. Combina atención lineal Gated DeltaNet en 36 capas con atención completa GQA-12 en 12 capas, y añade un indexador disperso QSA de bloque 4 en las capas 3, 7, ..., 47. Usa hyper-connections de baja rango de 4 flujos (4 × 2560, rango 320), una tabla PLE de 2/3-gramos de 320.001.536 × 160 en BF16 y 512 expertos enrutados con top-10 más un experto compartido con puerta por capa. Los embeddings y el LM head (248.320 tokens) no están atados. Dispone de un drafter especulativo MTP de una capa de atención completa y una torre de visión de 27 capas con MRoPE 3D intercalado.

La cuantización exlr8 v2 tiene una restricción crítica: los pesos no se pueden usar sin redondeo E4M3. El loader debe redondear cada valor que produce el codebook trellis a FP8 E4M3 (round to nearest even, saturante) antes de aplicar los vectores laterales. El encoder solo buscó valores redondeados a E4M3, de modo que un decoder EXL3 estándar o cualquier decoder que omita el redondeo lee pesos mediblemente peores de los mismos bytes. Todos los niveles usan el codebook pmcgx. La versión v0.4 empaqueta 364 proyecciones densas y el lm_head a MXFP8 nativo y recodifica la fila PLE de capa 1 de BF16 a nf4_row (82 bytes/fila, 26,24 GB frente a 102,40 GB), reduciendo 80,03 GB. La v0.3 añadió el drafter DFlash Q4_0 (523,8 MB) con paridad greedy byte a byte del 100 %.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE multimodal.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 27 capas en BF16 con MRoPE 3D intercalado.
- Decodificación especulativa: drafter MTP de una capa (multistream) y drafter paralelo DFlash Q4_0 (single-stream).
- Concurrencia multistream mediante MTP con `--mtp 0..3`.
- Caché de prefijo y sesión KV en SSD con `O_DIRECT` (`KV_STORE=ssd:...`).
- Escalado de ancho en vivo entre TP=1 y TP=4 con `GR8_PTAB=2` y `bin/g6layout`.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark o ASUS GX10: el modelo está construido para dispositivos de memoria unificada GB10 en configuraciones de una a cuatro cajas con `./gr8 qw38` a TP=1..4. El perfil `bit200` ocupa 46,4 GB residentes (30,3 GB de expertos por caja a TP=1), lo que permite ejecutarlo en una única máquina de 128 GB de memoria unificada.
- Asistencia multimodal en local: la torre de visión BF16 con MRoPE 3D permite procesar imágenes junto a texto con `GR8_QW38_VISION=1`, adecuado para entornos con requisitos de privacidad donde no se puede enviar la imagen a la nube.
- Generación de código con decodificación especulativa: el drafter DFlash Q4_0 ofrece un +38 % de velocidad en código y +61 a +66 % en tareas estructuradas y de conteo en single-stream, con paridad greedy del 100 %, lo que lo hace apto para autocompletado interactivo.
- Servicio concurrente multiusuario: el drafter MTP graphed de capa 48 con `--mtp 0..3` está pensado para concurrencia multistream, útil en un endpoint de chat con varias sesiones simultáneas.
- Recuperación de contexto en sesiones largas: la caché KV en SSD con `O_DIRECT` permite mantener prefijos de sesión en disco local, útil para asistentes con contexto persistente entre turnos.
- Evaluación de calidad frente a BF16: los perfiles K2/K3/K4 con KL medido (0,0537 / 0,0124 / 0,0046 de media en model-written) permiten elegir el equilibrio entre memoria y fidelidad; `bit400` reduce el PPL de WikiText en un 0,17 % respecto a la referencia BF16 (3,723 frente a 3,729).

## Benchmarks y rendimiento

| Perfil | bpw enrutados | Tamano residente | Expertos/caja (TP=1 / TP=2) | KL model-written (media / mediana) | Top-1 model-written | KL WikiText (media / mediana) | PPL WikiText (ref. 3,729) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 2,00 | 46,4 GB | 30,3 / 15,2 GB | 0,0537 / 0,00743 | 92,60 % | 0,2177 / 0,0557 | 3,845 (+3,11 %) |
| `bit300` | 3,00 | 61,5 GB | 45,4 / 22,7 GB | 0,0124 / 0,00157 | 96,34 % | 0,0796 / 0,0178 | 3,737 (+0,23 %) |
| `bit400` | 4,00 | 76,6 GB | 60,5 / 30,3 GB | 0,0046 / 0,00054 | 97,70 % | 0,0373 / 0,0081 | 3,723 (-0,17 %) |

El tamaño residente incluye todos los expertos enrutados y compartidos de las capas 0-47 al ancho del perfil más 16,0 GB de pesos BF16 densos, vocabulario, MTP y visión (15,1 GB sin visión). El drafter DFlash añade 0,52 GB al cargarse y la fila PLE de capa 1 (102,4 GB) se transmite desde NVMe local. El KL de vocabulario completo en float64 frente a BF16 (248.320 tokens) se midió sobre 65.536 posiciones del conjunto de test de WikiText-2 (32 × 2048).

Mejoras de velocidad con DFlash (v0.3, medido en v0.3 o anterior): +38 % en código y +61 a +66 % en tareas estructuradas y de conteo en single-stream, con paridad greedy byte a byte del 100 %.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria residente: 46,4 GB (`bit200`), 61,5 GB (`bit300`), 76,6 GB (`bit400`), más 0,52 GB si se carga el drafter DFlash.
- La fila PLE de capa 1 (102,4 GB) no se mantiene residente: se transmite de forma asíncrona desde NVMe local detrás de la capa 0.
- Hardware objetivo: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), de una a cuatro máquinas.
- GPU recomendadas: GB10; no se indica compatibilidad con A100, H100 ni RTX 4090 en la información proporcionada.
- Despliegue: motor kindlingai/gr8 con `./gr8 qw38` a TP=1..4; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Escalado: TP=1 a TP=4, incluido escalado de ancho en vivo con `GR8_PTAB=2` y `bin/g6layout`.
- Latencia y throughput: no disponibles como cifras absolutas; solo las mejoras relativas de DFlash indicadas arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/Qwen3.8-Flash-Next-exlr8 | no disponible | no disponible | exlr8 v2 (K2/K3/K4), MXFP8, nf4_row, Q4_0 | qwen-community-1.0 | Hugging Face, 57.129 descargas |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | BF16 | no disponible | Hugging Face (modelo base) |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 v2 (K2/K3/K4) | no disponible | Hugging Face |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 v2 (K2/K3/K4) | no disponible | Hugging Face |

Los dos modelos GLM comparten el formato exlr8 v2 con este release, aunque la model card no detalla las diferencias de carga en Qwen3.8-Flash-Next.

## Limitaciones y advertencias

- Los pesos no se pueden usar sin redondeo E4M3: un decoder EXL3 estándar o cualquier decoder que omita el redondeo round to nearest even saturante lee pesos mediblemente peores de los mismos bytes.
- Todos los niveles usan el codebook pmcgx; no se admite otro codebook.
- La fila PLE de capa 1 (102,4 GB) requiere NVMe local y se transmite de forma asíncrona; sin ese almacenamiento el modelo no se puede servir.
- El perfil `bit200` degrada el PPL de WikiText un 3,11 % respecto a BF16 y el top-1 model-written baja al 92,60 %; para producción de alta fidelidad conviene `bit300` o `bit400`.
- El tamaño del repo (289,5 GB) exige almacenamiento considerable y la descarga por caja se hace por partes desde el repositorio.
- Las cifras de tamaño y velocidad de la model card se midieron en v0.3 o anteriores; la v0.4 cambia el empaquetado de las proyecciones densas y la fila PLE.
- Licencia qwen-community-1.0: consultar el archivo LICENSE antes de uso comercial; no se detallan las restricciones en la información disponible.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor gr8: https://github.com/kindlingai/gr8
- Documentación QWEN38 en gr8: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Receta de Qwen3.8-Flash-Next: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Modelo relacionado glm-5.3-exlr8-k2-k3-k4: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Modelo relacionado glm-5.3-flash-exlr8-k2-k3-k4: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
