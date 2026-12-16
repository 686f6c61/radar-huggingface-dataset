# kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4

## Resumen

Qwen3.8-Flash-Next-exlr8-k2-k3-k4 es una cuantización del modelo multimodal Qwen3.8-Flash-Next publicada por kindlingai en formato exlr8 v2, un esquema de cuantización tipo trellis con codebook `pmcgx` que almacena cada experto enrutado y compartido a tres anchuras (K2, K3 y K4) y permite elegir la anchura en tiempo de carga. El modelo base, `Qwen4ExpForConditionalGeneration`, es un MoE multimodal híbrido con 48 capas de texto (36 de atención lineal Gated DeltaNet y 12 de atención completa GQA-12 con indexador disperso QSA), 512 expertos enrutados con top-10, un experto compartido por capa, torre de visión de 27 capas y vocabulario de 248.320 tokens.

La relevancia de esta release es de infraestructura más que de modelado: está diseñada específicamente para dispositivos con memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), servida en uno a cuatro nodos con paralelismo tensorial, y reduce el peso residente a 46,4-76,6 GB según el perfil de anchura. Incluye además un drafter especulativo paralelo DFlash en Q4_0 (523,8 MB) que, según el autor, aporta hasta un 38 % de aceleración en código y un 61-66 % en tareas estructuradas o de conteo con paridad greedy byte a byte.

El repositorio ocupa 289,5 GB e incluye pesos densos, expertos, torre de visión, drafter MTP y una tabla PLE de 102,4 GB que se transmite desde NVMe local. La licencia es `qwen-community-1.0`, no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 48 capas de texto (36 Gated DeltaNet de atención lineal + 12 GQA-12 de atención completa con indexador disperso QSA en capas 3, 7, ..., 47), hyper-connections de 4 flujos (4 x 2560, rango 320), torre de visión de 27 capas, drafter MTP de 1 capa |
| Parametros totales | no disponible (el repositorio ocupa 289,5 GB; no se indica el recuento de parámetros del modelo base) |
| Parametros activos | no disponible (512 expertos enrutados con top-10 más 1 experto compartido con compuerta por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 v2 con codebook `pmcgx` en anchuras K2, K3 y K4 para expertos; MXFP8 nativo para 364 proyecciones densas y `lm_head`; `nf4_row` (82 bytes/fila) para la fila PLE de capa 1; Q4_0 para el drafter DFlash; BF16 para torre de visión y drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (densos, visión), binarios propios exlr8 (`ple/exlr8-ple-L001.bin`), pack Q4_0 (`drafter/dflash.q4_0.pack`), slices de índice y manifiestos; librería `trellis` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mezcla de atención lineal y atención completa. Las 36 capas Gated DeltaNet sustituyen a la atención cuadrática en la mayor parte de la profundidad, mientras que 12 capas GQA-12 mantienen atención completa y en las capas 3, 7, ..., 47 incorporan un indexador disperso QSA con bloque de tamaño 4. La capa MoE usa 512 expertos enrutados con top-10 y un experto compartido con compuerta por capa. A esto se añade una tabla de embeddings por capa (PLE) de 2/3-gramos en la capa 1 de dimensiones 320.001.536 x 160 en BF16, embeddings y LM head independientes de 248.320 tokens, hyper-connections de 4 flujos con rango 320 y una torre de visión de 27 capas con MRoPE 3D intercalado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta release es el formato exlr8 y su integración con motores de inferencia: decodificación especulativa doble (drafter MTP de capa 48 con grafos para concurrencia multi-stream y drafter DFlash paralelo por bloques para decodificación single-stream), transmisión asíncrona de las filas PLE desde NVMe local por detrás de la capa 0, caché de prefijo KV en SSD con `O_DIRECT` y escalado en vivo de la anchura de cuantización entre TP=1 y TP=4.

Un detalle crítico del formato: los pesos **no se pueden usar sin redondeo E4M3**. Todo valor producido por el codebook trellis debe redondearse a FP8 E4M3 (round to nearest even, saturando) antes de aplicar los vectores laterales; el codificador buscó solo sobre valores ya redondeados, de modo que un decodificador EXL3 estándar o cualquier decodificador que omita el redondeo lee pesos mediblemente peores de los mismos bytes.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Entrada multimodal de imagen: torre de visión ViT de 27 capas en BF16 con MRoPE 3D intercalado, activada con `GR8_QW38_VISION=1`.
- Razonamiento y generación de código: el autor reporta aceleraciones del drafter DFlash del +38 % en código.
- Tareas estructuradas y de conteo: +61 a 66 % de velocidad single-stream con el drafter DFlash.
- Decodificación especulativa: drafter MTP de capa 48 (`--mtp 0..3`) para concurrencia multi-stream y drafter DFlash Q4_0 paralelo para single-stream, ambos con paridad greedy byte a byte.
- Despliegue con paralelismo tensorial de TP=1 a TP=4, con escalado de anchura en vivo mediante `GR8_PTAB=2` y `bin/g6layout`.
- Caché de prefijo/sesión KV en SSD (`KV_STORE=ssd:...`) con `O_DIRECT`.
- No se documenta soporte de tool calling, function calling, modo thinking ni audio en la información disponible.

## Casos de uso

- Inferencia multimodal en DGX Spark o ASUS GX10: el perfil `bit200` deja un peso residente de 46,4 GB (30,3 GB de expertos en TP=1), lo que permite servir el modelo completo en un único dispositivo de memoria unificada de clase GB10 con la tabla PLE transmitida desde NVMe local.
- Servicio multi-nodo con paralelismo tensorial: con TP=2 los expertos bajan a 15,2 GB por caja en `bit200` y 22,7 GB en `bit300`, habilitando despliegues de 2 a 4 nodos con escalado de anchura en vivo sin recargar pesos.
- Asistentes de código en producción: el drafter DFlash aporta un +38 % de velocidad en generación de código con paridad greedy byte a byte, lo que reduce la latencia percibida en autocompletado y revisión de código sin cambiar las salidas.
- Tareas de extracción estructurada y conteo: el +61-66 % de aceleración single-stream en tareas estructuradas y de conteo hace viable el procesamiento de documentos o formularios con latencia interactiva.
- Análisis de imágenes con contexto conversacional: la torre ViT de 27 capas con MRoPE 3D permite flujos de pregunta-respuesta sobre imágenes dentro de conversaciones multi-turno.
- Caché de sesiones largas en SSD: `KV_STORE=ssd:...` con `O_DIRECT` permite reutilizar prefijos KV entre peticiones, útil en agentes o chats con prompts de sistema extensos.
- Selección de compromiso calidad/memoria por perfil: `bit200` (KL media 0,0537, PPL WikiText 3,845), `bit300` (KL 0,0124, PPL 3,737) y `bit400` (KL 0,0046, PPL 3,723) permiten elegir el punto de operación según el presupuesto de memoria del nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son métricas de fidelidad de la cuantización frente al modelo en BF16, medidas sobre 65.536 posiciones de test de WikiText-2 con vocabulario completo de 248.320 tokens en `float64`:

| Perfil | bpw enrutados | Tamano residente | Expertos / caja (TP=1 / TP=2) | KL modelo (media / mediana) | Top-1 modelo | KL WikiText (media / mediana) | PPL WikiText (ref. 3,729) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bit200` | 2,00 | 46,4 GB | 30,3 / 15,2 GB | 0,0537 / 0,00743 | 92,60 % | 0,2177 / 0,0557 | 3,845 (+3,11 %) |
| `bit300` | 3,00 | 61,5 GB | 45,4 / 22,7 GB | 0,0124 / 0,00157 | 96,34 % | 0,0796 / 0,0178 | 3,737 (+0,23 %) |
| `bit400` | 4,00 | 76,6 GB | 60,5 / 30,3 GB | 0,0046 / 0,00054 | 97,70 % | 0,0373 / 0,0081 | 3,723 (-0,17 %) |

El tamaño residente incluye todos los expertos de las capas 0-47 a la anchura del perfil más 16,0 GB de pesos densos, vocabulario, MTP y visión en BF16 (15,1 GB sin visión). El drafter DFlash añade 0,52 GB cuando se carga. Las cifras de tamaño y velocidad se midieron en la versión v0.3 o anterior.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 46,4 GB (`bit200`), 61,5 GB (`bit300`) y 76,6 GB (`bit400`) de peso residente, más 0,52 GB si se carga el drafter DFlash y 102,4 GB de tabla PLE que se transmiten desde NVMe local (no residentes).
- GPU objetivo: dispositivos de memoria unificada de clase NVIDIA GB10 (DGX Spark, ASUS GX10), en configuraciones de 1 a 4 cajas con TP=1 a TP=4.
- No se documenta compatibilidad con GPU consumer (RTX 4090 u otras) ni con A100/H100; el motor `kindlingai/gr8` está orientado a DGX Spark.
- Opciones de despliegue: `kindlingai/gr8` con `./gr8 qw38`, que descarga la parte correspondiente a cada caja desde el repositorio y auto-descubre el drafter DFlash. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se requiere NVMe local para la tabla PLE de 102,4 GB y, opcionalmente, para la caché KV en SSD.
- Latencia y throughput: no se publican cifras absolutas; solo aceleraciones relativas del drafter DFlash (+38 % en código, +61-66 % en tareas estructuradas y de conteo en single-stream).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 K2/K3/K4 + MXFP8 + nf4_row + Q4_0 | qwen-community-1.0 | Hugging Face, motor gr8 (GB10) |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 K2/K3/K4 (mismo formato) | no disponible | Hugging Face |
| kindlingai/glm-5.3-flash-exlr8-k2-k3-k4 | no disponible | no disponible | exlr8 K2/K3/K4 (mismo formato) | no disponible | Hugging Face |

Los dos modelos GLM comparten el formato exlr8 y su descripción a nivel de bytes con esta release, por lo que son las alternativas más directamente comparables en cuanto a esquema de cuantización y motor de servicio. No se dispone de datos de parámetros, contexto ni rendimiento de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son inutilizables sin el redondeo E4M3 descrito en el formato: un decodificador EXL3 estándar o cualquier decodificador que omita el redondeo lee pesos mediblemente peores de los mismos bytes.
- Requiere el motor `kindlingai/gr8` y hardware de clase GB10; no hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni GPU consumer.
- La tabla PLE de 102,4 GB debe transmitirse desde NVMe local, lo que impone un requisito de almacenamiento y de ancho de banda de disco.
- El perfil `bit200` degrada la perplejidad de WikiText un +3,11 % y reduce el top-1 al 92,60 %; solo `bit300` y `bit400` mantienen la degradación por debajo del 0,25 %.
- Las cifras de tamaño y velocidad publicadas se midieron en v0.3 o anterior; la versión v0.4 cambia el empaquetado de proyecciones densas, `lm_head` y la fila PLE, y las recetas `gr8` fijan la revisión `0734c70fe395f663812b8d6ca1d18bf1855eb125` o anterior.
- La licencia `qwen-community-1.0` no es una licencia permisiva estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni longitud de contexto efectiva.
- El repositorio tiene solo 1 like y 49.840 descargas, con una fecha de creación posterior a la de actualización de la mayoría de alternativas; la madurez del ecosistema de herramientas alrededor del formato exlr8 es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor gr8: https://github.com/kindlingai/gr8
- Documentación de Qwen3.8 en gr8: https://github.com/kindlingai/gr8/blob/main/docs/QWEN38.md
- Especificación del formato exlr8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Receta 1x DGX Spark: https://github.com/kindlingai/recipes/tree/main/qwen3.8-flash-next/dgx-spark/1x/exlr8-gr8
- Modelo relacionado (GLM 5.3): https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Modelo relacionado (GLM 5.3 Flash): https://huggingface.co/kindlingai/glm-5.3-flash-exlr8-k2-k3-k4
