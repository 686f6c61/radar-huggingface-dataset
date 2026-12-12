# kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4

## Resumen

Qwen3.8-Flash-Next · exlr8 (K2/K3/K4) es una cuantización del modelo multimodal Qwen3.8-Flash-Next (Qwen4ExpForConditionalGeneration) desarrollada por kindlingai. El modelo base es un MoE híbrido multimodal de Qwen con 48 capas de texto que combina 36 capas de atención lineal Gated DeltaNet y 12 capas de atención completa GQA-12 con un indexador disperso QSA de bloque 4, además de una torre de visión de 27 capas. Esta versión cuantiza los expertos enrutados y compartidos de las 48 capas al formato exlr8 v2 en tres anchos trellis (K2, K3 y K4), permitiendo elegir el ancho de servicio en tiempo de carga.

La relevancia de esta ficha radica en que el formato exlr8 está diseñado específicamente para dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), servidos en una a cuatro máquinas. El repositorio ocupa 289,5 GB e incluye el drafter especulativo DFlash (Q4_0, 523,8 MB), el drafter MTP de una capa, la torre de visión en BF16 y una tabla PLE de Layer-1 que se transmite desde NVMe local. La licencia es qwen-community-1.0, lo que impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue en producción.

Un detalle crítico del formato: los pesos no se pueden usar sin redondeo E4M3. El cargador debe redondear cada valor producido por el codebook trellis a FP8 E4M3 (round to nearest even, saturating) antes de aplicar los vectores laterales. Un decodificador EXL3 estándar, o cualquiera que omita ese redondeo, lee pesos mediblemente peores de los mismos bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida multimodal: 36 capas Gated DeltaNet (atención lineal) + 12 capas GQA-12 con indexador disperso QSA de bloque 4; 4-stream low-rank hyper-connections (4 × 2560, rank 320); torre de visión de 27 capas |
| Parametros totales | no disponible |
| Parametros activos | 512 expertos enrutados con top-10 routing más un experto compartido con gating por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 v2 con anchos trellis K2 (2,00 bpw), K3 (3,00 bpw) y K4 (4,00 bpw) en codebook pmcgx; PLE Layer-1 en nf4_row (82 bytes/fila); drafter DFlash en Q4_0; dense, vocabulario, MTP y visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (dense y visión), bin (PLE), pack (drafter DFlash); librería trellis |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer híbrido multimodal con 48 capas de texto: 36 capas de Gated DeltaNet (atención lineal) y 12 capas de atención completa GQA-12 con un indexador disperso QSA de bloque 4 situado en las capas 3, 7, ..., 47. Incorpora hyper-connections de bajo rango de 4 flujos (4 × 2560, rank 320), una tabla de embeddings por capa (PLE) de 2/3-gramas de 320.001.536 × 160 en BF16, 512 expertos enrutados con top-10 routing más un experto compartido con gating por capa, embeddings y LM head no atados de 248.320 tokens, un drafter especulativo MTP de una capa con atención completa y una torre de visión de 27 capas.

Esta release de cuantización no entrena el modelo: transforma los expertos enrutados y compartidos de las capas 0-47 al formato exlr8 v2 en tres anchos trellis (K2, K3, K4) dentro del codebook pmcgx. Los prepacks densos incluyen 364 proyecciones densas en dense/exlr8-dense.safetensors y el lm_head en dense/exlr8-vocab.safetensors a MXFP8 nativo, y la fila PLE de Layer-1 se re-codifica de BF16 a nf4_row (82 bytes/fila, 26,24 GB frente a 102,40 GB originales). En conjunto, estos ficheros son 80,03 GB más pequeños. Los ficheros de expertos, las rebanadas de índice, los manifiestos, el drafter MTP, la torre de visión y el drafter DFlash no se modifican respecto a versiones anteriores. La innovación técnica destacable es el drafter especulativo paralelo por bloques DFlash, auto-descubierto por el motor gr8 sin flags adicionales, que aporta +38 % de velocidad en código y +61 a +66 % en tareas estructuradas y de conteo en single-stream, con paridad greedy byte a byte del 100 %.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline image-text-to-text con torre de visión de 27 capas y MRoPE 3D intercalado.
- Procesamiento de imágenes: entrada de imagen con GR8_QW38_VISION=1 en el motor gr8.
- Razonamiento multi-paso y agentes: el modelo base soporta razonamiento multi-step; el drafter MTP permite concurrencia multi-stream con --mtp 0..3.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa: drafter DFlash Q4_0 para single-stream y drafter MTP de una capa para multi-stream.
- Escalado de anchura en vivo: GR8_PTAB=2 y bin/g6layout permiten escalar anchura entre TP=1 y TP=4.
- Caché de prefijo/sesión KV en SSD con O_DIRECT (KV_STORE=ssd:...).
- Streaming asíncrono de filas PLE Layer-1 desde NVMe local detrás de la capa 0.

## Casos de uso

- Despliegue en DGX Spark y ASUS GX10: el formato exlr8 está diseñado para memoria unificada de clase GB10; el motor gr8 sirve la release con ./gr8 qw38 en TP=1 a TP=4, eligiendo el ancho trellis (K2, K3 o K4) en tiempo de carga según la memoria disponible.
- Inferencia multimodal en el borde: con GR8_QW38_VISION=1 y la torre de visión BF16 de 27 capas, el modelo procesa entradas image-text-to-text en una sola caja, adecuado para análisis de documentos o imágenes en entornos con recursos limitados.
- Servicio multi-stream concurrente: el drafter MTP graphed de Layer-48 (--mtp 0..3) permite atender varias peticiones simultáneas manteniendo latencia aceptable, útil en APIs de chat con varios usuarios.
- Decodificación single-stream de baja latencia: el drafter DFlash Q4_0 auto-descubierto aporta +38 % en código y +61 a +66 % en tareas estructuradas y de conteo, adecuado para asistentes de código interactivos.
- Escalado horizontal en clústeres pequeños: con TP=1 a TP=4 y descarga por caja de la parte correspondiente del repositorio (incluido el drafter DFlash), se puede desplegar en una a cuatro máquinas sin reconfigurar el modelo.
- Caché de sesión persistente: con KV_STORE=ssd:... y O_DIRECT sobre SSD, se mantienen prefijos y sesiones largas en disco, útil para asistentes con contexto conversacional prolongado.
- Cuantización progresiva según presupuesto: los perfiles bit200 (46,4 GB residentes), bit300 (61,5 GB) y bit400 (76,6 GB) permiten elegir el equilibrio entre tamaño y calidad (KL media de 0,0537, 0,0124 y 0,0046 respectivamente).

## Benchmarks y rendimiento

| Perfil | bpw enrutado | Tamano residente | Expertos/caja (TP=1 / TP=2) | KL media / mediana (model-written) | Top-1 (model-written) | KL media / mediana (wikitext) | PPL wikitext (ref 3,729) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bit200 | 2,00 | 46,4 GB | 30,3 / 15,2 GB | 0,0537 / 0,00743 | 92,60 % | 0,2177 / 0,0557 | 3,845 (+3,11 %) |
| bit300 | 3,00 | 61,5 GB | 45,4 / 22,7 GB | 0,0124 / 0,00157 | 96,34 % | 0,0796 / 0,0178 | 3,737 (+0,23 %) |
| bit400 | 4,00 | 76,6 GB | 60,5 / 30,3 GB | 0,0046 / 0,00054 | 97,70 % | 0,0373 / 0,0081 | 3,723 (-0,17 %) |

El tamaño residente cuenta todos los expertos enrutados y compartidos de las capas 0-47 en los anchos del perfil más 16,0 GB de pesos densos, vocabulario, MTP y visión en BF16 (15,1 GB sin visión; el drafter DFlash añade 0,52 GB al cargarse; la PLE Layer-1, 102,4 GB, se transmite desde NVMe local). La KL de vocabulario completo en float64 frente a BF16 (248.320 tokens) se mide sobre 65.536 posiciones de test de WikiText-2.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 46,4 GB (bit200), 61,5 GB (bit300) o 76,6 GB (bit400) de tamaño residente, más 0,52 GB del drafter DFlash si se carga; la PLE Layer-1 (102,4 GB) se transmite desde NVMe local y no reside en memoria.
- GPU recomendadas: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), servidos en una a cuatro cajas.
- Cabe en GPU consumer: no disponible; el formato está orientado a GB10 y no se documenta compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: motor kindlingai/gr8 (exlr8-nativo) con ./gr8 qw38 en TP=1 a TP=4; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el drafter DFlash aporta +38 % en código y +61 a +66 % en tareas estructuradas y de conteo en single-stream; no se publican cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next · exlr8 (K2/K3/K4) | 512 expertos top-10 + 1 compartido; totales no disponibles | no disponible | exlr8 v2, safetensors/bin/pack | qwen-community-1.0 | Hugging Face, motor gr8 |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 v2 | no disponible | Hugging Face |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 v2 | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | BF16 | qwen-community-1.0 | Hugging Face |

Los dos modelos GLM comparten el mismo formato exlr8 v2 y la descripción byte a byte del cargador; las diferencias de carga respecto a Qwen3.8-Flash-Next se detallan en la sección Loading de la model card. No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no se pueden usar sin redondeo E4M3: el cargador debe redondear cada valor del codebook trellis a FP8 E4M3 (round to nearest even, saturating) antes de aplicar los vectores laterales; un decodificador EXL3 estándar lee pesos mediblemente peores.
- Licencia qwen-community-1.0: restricciones de uso comercial que deben revisarse en el fichero LICENSE antes de cualquier despliegue en producción.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe sin verificación adicional.
- Longitud de contexto no disponible: no se puede planificar el dimensionamiento de KV cache ni el truncado sin datos del modelo base.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; aplican los riesgos habituales del modelo base.
- Dependencia del motor gr8: el formato exlr8 v2 no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Requiere NVMe local para la PLE Layer-1 (102,4 GB) y, opcionalmente, para la caché KV en SSD.
- Las cifras de tamaño y velocidad se midieron en v0.3 o anteriores; la v0.4 reduce 80,03 GB el repositorio pero no actualiza esas mediciones.
- El set_id de manifiestos identifica el conjunto de pesos v0.2/v0.3; las recetas gr8 fijan la revisión 0734c70fe395f663812b8d6ca1d18bf1855eb125 o anterior.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor gr8: https://github.com/kindlingai/gr8
- Documentación QWEN38 del motor: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Receta 1× DGX Spark: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next/dgx-spark/1x/exlr8-gr8
- Modelo hermano GLM-5.3: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Modelo hermano GLM-5.3-Flash: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
