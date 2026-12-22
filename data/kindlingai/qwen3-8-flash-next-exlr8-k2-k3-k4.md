# kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4

## Resumen

Qwen3.8-Flash-Next exlr8 (K2/K3/K4) es una cuantización del modelo multimodal Qwen3.8-Flash-Next (`Qwen4ExpForConditionalGeneration`), publicada por kindlingai en el formato propietario exlr8 v2. El modelo base es un MoE híbrido de 48 capas de texto (36 capas de atención lineal Gated DeltaNet y 12 capas de atención completa GQA-12 con indexador disperso QSA de bloque 4), 512 expertos enrutados con top-10 más un experto compartido con puerta por capa, y una torre de visión de 27 capas. La cuantización está pensada para dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), servidos en uno a cuatro nodos.

La particularidad de esta release es que cada experto enrutado y compartido se almacena en tres anchuras trellis (K2, K3 y K4) con el codebook `pmcgx`, y la anchura de servicio se elige en tiempo de carga. Según la model card, los pesos no se pueden usar sin redondeo E4M3: el cargador debe redondear a FP8 E4M3 (round to nearest even, saturando) cada valor que produce el codebook antes de aplicar los vectores laterales, porque el codificador solo buscó sobre valores ya redondeados a E4M3. Un decodificador EXL3 estándar leería pesos mediblemente peores de los mismos bytes.

La release v0.4 empaqueta 364 proyecciones densas y `lm_head` a MXFP8 nativo, y recodifica el rowstore PLE de la capa 1 de BF16 a `nf4_row` (82 bytes/fila, 26,24 GB frente a 102,40 GB), lo que reduce el repositorio en 80,03 GB. El modelo tiene 57.129 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido multimodal: 48 capas de texto (36 Gated DeltaNet de atención lineal + 12 GQA-12 de atención completa con indexador disperso QSA de bloque 4 en capas 3, 7, ..., 47), hyper-conexiones de bajo rango de 4 flujos (`4 × 2560`, rango 320), tabla PLE de 2/3-gramos en capa 1 (`320.001.536 × 160`), torre de visión de 27 capas |
| Parametros totales | no disponible (512 expertos enrutados top-10 + 1 experto compartido por capa; embeddings y LM head sin atar de 248.320 tokens) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados más experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis K2/K3/K4 con codebook `pmcgx` (expertos), MXFP8 nativo (364 proyecciones densas y `lm_head`), `nf4_row` (rowstore PLE capa 1), Q4_0 (drafter DFlash) |
| Idiomas soportados | no disponible |
| Licencia | `qwen-community-1.0` (etiqueta `license: other`) |
| Formato de pesos | exlr8 v2 (safetensors densos + ficheros de expertos + packs binarios); librería `trellis` |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida que combina atención lineal y atención completa: 36 capas Gated DeltaNet y 12 capas GQA-12, con un indexador disperso QSA de bloque 4 aplicado en las capas 3, 7, ..., 47. Incorpora hyper-conexiones de bajo rango con 4 flujos (`4 × 2560`, rango 320), una tabla Per-Layer Embedding de 2/3-gramos en la capa 1 (`320.001.536 × 160` en BF16), 512 expertos enrutados con top-10 más un experto compartido con puerta por capa, embeddings y LM head sin atar de 248.320 tokens, un drafter especulativo MTP de 1 capa de atención completa (`mtp.layers.0`) y una torre de visión de 27 capas (`model.visual.*`).

La cuantización exlr8 v2 almacena los expertos en tres anchuras trellis y requiere redondeo obligatorio a FP8 E4M3 antes de aplicar los vectores laterales. La release incluye además un drafter especulativo paralelo por bloques DFlash en Q4_0 (`drafter/dflash.q4_0.pack`, 523,8 MB), descubierto automáticamente por el motor `gr8` sin flags adicionales, con aceleraciones del 38% en código y del 61-66% en tareas estructuradas o de conteo en decodificación de un solo flujo, con paridad greedy byte a byte del 100%. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo multimodal de tipo image-text-to-text.
- Entrada de imagen mediante torre de visión ViT BF16 de 27 capas con MRoPE 3D intercalado (activable con `GR8_QW38_VISION=1` en el motor `gr8`).
- Decodificación especulativa con drafter MTP de 1 capa (`--mtp 0..3`) para concurrencia multi-flujo y drafter paralelo por bloques DFlash para decodificación de un solo flujo.
- Servicio en paralelo tensorial de TP=1 a TP=4, con escalado en vivo de anchura entre TP=1 y TP=4 mediante `GR8_PTAB=2` y `bin/g6layout`.
- Caché de prefijo y sesión KV en SSD con `O_DIRECT` (`KV_STORE=ssd:...`).
- Streaming asíncrono de filas PLE de la capa 1 desde NVMe local detrás de la capa 0.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes o multilingüismo.

## Casos de uso

- Servicio en clúster de DGX Spark o ASUS GX10: el modelo está construido específicamente para dispositivos de memoria unificada de clase GB10, con perfiles de anchura que permiten ajustar el tamaño residente entre 46,4 GB y 76,6 GB según la memoria disponible por nodo.
- Despliegue escalado en TP=1 a TP=4: el motor `gr8` sirve la release con `./gr8 qw38` y reparte los expertos por nodo (30,3 GB/box en TP=1 frente a 15,2 GB/box en TP=2 con el perfil `bit200`), lo que permite servir el modelo en uno a cuatro equipos.
- Inferencia multimodal de bajo consumo de memoria: la torre de visión de 27 capas en BF16 y el MRoPE 3D intercalado permiten procesar imágenes junto con texto en un entorno de memoria unificada, con 15,1 GB de pesos densos sin visión.
- Decodificación interactiva de un solo flujo: el drafter DFlash en Q4_0 acelera la generación de código un 38% y las tareas estructuradas o de conteo un 61-66%, con paridad greedy byte a byte, útil en asistentes de programación y extracción estructurada.
- Concurrencia multi-flujo: el drafter MTP de 1 capa con `--mtp 0..3` está pensado para servir varias peticiones simultáneas, adecuado para APIs de chat con múltiples usuarios.
- Caché de prefijos largos en SSD: la caché KV con `O_DIRECT` permite reutilizar prefijos de sesión entre peticiones, útil en agentes o conversaciones de contexto extenso que repiten instrucciones de sistema.
- Evaluación de calidad frente a anchura: los perfiles `bit200`, `bit300` y `bit400` permiten elegir el compromiso entre tamaño residente y fidelidad al modelo BF16 (KL media de 0,0537, 0,0124 y 0,0046 respectivamente), lo que facilita desplegar en hardware más limitado aceptando mayor degradación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de fidelidad de la cuantización frente al modelo BF16, medidas sobre 65.536 posiciones de test de WikiText-2 (32 × 2048) con KL en `float64` sobre el vocabulario completo de 248.320 tokens:

| Perfil | bpw enrutados | Tamano residente | Expertos/box (TP=1 / TP=2) | KL media / mediana | Top-1 | KL WikiText media / mediana | PPL WikiText (ref 3,729) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 2,00 | 46,4 GB | 30,3 / 15,2 GB | 0,0537 / 0,00743 | 92,60% | 0,2177 / 0,0557 | 3,845 (+3,11%) |
| `bit300` | 3,00 | 61,5 GB | 45,4 / 22,7 GB | 0,0124 / 0,00157 | 96,34% | 0,0796 / 0,0178 | 3,737 (+0,23%) |
| `bit400` | 4,00 | 76,6 GB | 60,5 / 30,3 GB | 0,0046 / 0,00054 | 97,70% | 0,0373 / 0,0081 | 3,723 (-0,17%) |

El tamaño residente incluye todos los expertos enrutados y compartidos de las capas 0-47 más 16,0 GB de pesos BF16 densos, vocabulario, MTP y visión (15,1 GB sin visión). El drafter DFlash añade 0,52 GB cuando se carga y el rowstore PLE de la capa 1 (102,4 GB) se sirve en streaming desde NVMe local. No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: entre 46,4 GB y 76,6 GB de tamaño residente según el perfil (`bit200` a `bit400`), más 0,52 GB si se carga el drafter DFlash. El rowstore PLE de la capa 1 (102,4 GB) se transmite en streaming desde NVMe local, por lo que requiere almacenamiento local rápido.
- GPU recomendadas: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), en configuraciones de uno a cuatro equipos.
- Cabe en GPU de consumo: no disponible; la release está orientada a hardware GB10 y no se documenta soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: motor `kindlingai/gr8` con `./gr8 qw38` a TP=1 hasta TP=4, con escalado en vivo de anchura (`GR8_PTAB=2`, `bin/g6layout`), caché KV en SSD (`KV_STORE=ssd:...`) y visión con `GR8_QW38_VISION=1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; se documentan aceleraciones relativas del drafter DFlash de +38% en código y +61-66% en tareas estructuradas o de conteo en un solo flujo, con paridad greedy del 100%.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4 | exlr8 v2 (trellis K2/K3/K4) | no disponible (MoE 512 expertos top-10) | no disponible | qwen-community-1.0 | Objetivo GB10, TP=1..4, drafter DFlash Q4_0 |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | exlr8 v2 | no disponible | no disponible | no disponible | Comparte formato exlr8 con esta release |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | exlr8 v2 | no disponible | no disponible | no disponible | Comparte formato exlr8 con esta release |

Los dos modelos GLM-5.3 exlr8 son las únicas alternativas documentadas con el mismo formato de cuantización y el mismo motor; no se dispone de datos de parámetros, contexto ni rendimiento para comparar más allá del formato compartido.

## Limitaciones y advertencias

- La licencia es `qwen-community-1.0` con etiqueta `license: other`; no se detallan en la información disponible las restricciones de uso comercial, por lo que conviene revisar el fichero `LICENSE` antes de desplegar en producción.
- Los pesos no funcionan sin redondeo a FP8 E4M3: un decodificador EXL3 estándar o cualquier decodificador que omita el redondeo leerá pesos mediblemente peores de los mismos bytes. El formato es propietario y requiere el motor `gr8`.
- La release está orientada a hardware de clase GB10; no hay soporte documentado para GPU de consumo ni para motores estándar como vLLM o llama.cpp.
- El rowstore PLE de la capa 1 (102,4 GB) debe servirse en streaming desde NVMe local, lo que exige almacenamiento rápido y añade dependencia de disco en el arranque y la inferencia.
- El perfil `bit200` degrada la perplejidad de WikiText un +3,11% frente a BF16 (3,845 frente a 3,729); el perfil `bit400` es el único que iguala o mejora ligeramente la referencia (-0,17%).
- No se documentan sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto; estos datos figuran como no disponibles.
- Las cifras de tamaño y velocidad publicadas se midieron en la versión v0.3 o anterior; la v0.4 cambia el empaquetado de pesos densos y PLE, por lo que las cifras de rendimiento pueden no reflejar exactamente la release actual.
- Las recetas `gr8` fijan la revisión `0734c70fe395f663812b8d6ca1d18bf1855eb125` o anterior; el `set_id` del manifiesto identifica el conjunto de pesos v0.2/v0.3.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor gr8: https://github.com/kindlingai/gr8
- Documentación de Qwen3.8 en gr8: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Receta Qwen3.8-Flash-Next: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Release hermana GLM-5.3 exlr8: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Release hermana GLM-5.3 Flash exlr8: https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
