# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Flare-GB10 es un paquete de pesos y runtime publicado por el usuario `aliasocracy` para desplegar el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (familia Mistral 5, arquitectura MoE con 95.000 millones de parámetros totales y 7.000 millones activos) sobre NVIDIA DGX Spark con GPU GB10 y arquitectura `sm_121`. No es un modelo entrenado desde cero, sino una conversión optimizada del checkpoint de Mistral para el motor de inferencia Hyperflare (`flare`), con cuantización MXFP8, cabeceras BF12 sin pérdida y el módulo de visión Pixtral activado.

Su relevancia radica en que unifica en un único repositorio de 57,8 GiB las configuraciones de uno y dos equipos DGX Spark (`TP=1` y `TP=2+DCP=2` con RoCEv2), reduciendo el tamaño frente a los 112,5 GiB de los repositorios separados anteriores mediante deduplicación de pesos anotada con LCM. El contexto declarado alcanza 1.048.576 tokens con fragmentos de prefill de 4.096 tokens, y el modelo incorpora decodificación especulativa MTP-7 con anchuras adaptativas 1, 2, 4 y 8.

El repositorio tiene 0 descargas y 0 «likes» en el momento de la consulta, se publicó el 24 de diciembre de 2026 y no incluye resultados de benchmarks ni información sobre el conjunto de datos de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Mistral 5, según etiquetas del repositorio); núcleo de inferencia Hyperflare (`flare`) |
| Parámetros totales | 95.000 millones (95B, según el nombre del modelo) |
| Parámetros activos | 7.000 millones (A7B, según el nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens; fragmento de prefill de 4.096 tokens |
| Tipos de cuantización | MXFP8-GDP (con `w_decay_beta` en BF16), `draft_head` en MXFP8, `lm_head` en BF12 sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada del autor; no se detallan los términos) |
| Formato de pesos | safetensors (repo de 150,8 GB; núcleo almacenado de 57,8 GiB con deduplicación LCM) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Mistral con 95.000 millones de parámetros totales y 7.000 millones activos por token, según la nomenclatura del checkpoint. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esa información corresponde al modelo base y no está incluida en la información disponible.

La aportación técnica reside en la capa de despliegue de Hyperflare: 28 bloques MoE con all-reduce coalescido sobre RoCEv2 que reduce a la mitad las colectivas en `TP=2`, embeddings en columnas particionadas entre rangos (`28,4 GiB` de pesos por nodo), `lm_head` BF12 bit-exacto, `draft_head` MXFP8 para recuperar la aceptación de MTP-7, y prefill empaquetado y mixto (`--packed-prefill` + `--mixed-prefill`) con 166 grafos en `TP=1` y 186 en `TP=2`. Se incluyen además 26 kernels SM121 con streaming L2, visión Pixtral de 30 capas con concurrencia de imagen 4 y particionado por tensores en `TP=2`.

## Capacidades

- Generación de texto con ventana de contexto de hasta 1.048.576 tokens.
- Razonamiento y generación de código: el autor mide decodificación sobre cargas de prosa, Python, Rust, JSON y conteo.
- Decodificación especulativa MTP-7 con anchuras adaptativas (1, 2, 4, 8) y opción `--include-no-mtp` para desactivarla.
- Visión multimodal mediante Pixtral Vision de 30 capas, con OCR particionado por tensores en `TP=2` (247 ms en dos Spark, 483 ms en uno).
- Despliegue escalable en uno o dos DGX Spark con selección automática de `TP=1` o `TP=2+DCP=2`.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes y modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: el contexto de 1.048.576 tokens permite analizar libros, expedientes o repositorios completos en una sola pasada sin troceado agresivo, manteniendo coherencia entre secciones.
- OCR y extracción estructurada en local: con Pixtral Vision activado y una latencia de 247 ms por imagen en dos Spark, encaja en flujos de digitalización de facturas o formularios dentro de un perímetro cerrado.
- Generación de código asistida en un entorno de desarrollo interno: las cifras de 90 tok/s en Python y 89 tok/s en Rust con `TP=2` a temperatura 1.0 son suficientes para autocompletado interactivo de bloques de 256 a 512 tokens.
- Cuadros de mando y salidas JSON: con 113 tok/s en JSON a temperatura 1.0 en `TP=2`, es adecuado para generar respuestas estructuradas destinadas a APIs internas.
- Inferencia batch en el borde: el autor reporta un pico de 643,3 tok/s con `C=32` a temperatura 0.0 en dos Spark, útil para tareas de clasificación o resumen de lotes de mensajes.
- Prototipado con modelo de 95B en hardware de escritorio: un único DGX Spark con 121,6 GiB de RAM unificada puede ejecutar el modelo con 56,5 GiB de pesos y unos 8,02 millones de tokens de caché KV.
- Evaluación comparativa de rutas de decodificación: la disponibilidad de MTP-7 activable y desactivable permite medir el impacto real de la especulación sobre distintas cargas de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí existen mediciones de throughput de decodificación del autor en 1× y 2× DGX Spark (GB10, 121,6 GiB de RAM unificada por nodo, ConnectX-7 200GbE con `--roce-ring`):

| Carga | Notas | TP=1 temp=1.0 | TP=1 temp=0.0 | TP=2 temp=1.0 | TP=2 temp=0.0 |
|---|---|---:|---:|---:|---:|
| Sin MTP (C=1) | decodificación base | 38,5 tok/s | 38,6 tok/s | 63,5 tok/s | 63,9 tok/s |
| C=1 prosa | 256 tokens | 44,1 tok/s | 43,3 tok/s | 74,6 tok/s | 77,8 tok/s |
| C=1 Python | 256 tokens | 52,4 tok/s | 65,2 tok/s | 90,0 tok/s | 91,8 tok/s |
| C=1 Rust | 512 tokens | 47,8 tok/s | 51,2 tok/s | 89,3 tok/s | 84,7 tok/s |
| C=1 JSON | 256 tokens | 65,1 tok/s | 64,1 tok/s | 113,0 tok/s | 112,7 tok/s |
| C=1 conteo | 512 tokens | 69,2 tok/s | 69,4 tok/s | 123,8 tok/s | 121,8 tok/s |
| C=1 media | 5 cargas | 55,7 tok/s | 58,7 tok/s | 98,1 tok/s | 97,8 tok/s |

El pico declarado de `C=32` a temperatura 0.0 en `TP=2` es de 643,3 tok/s. No se aportan datos de calidad (perplejidad, precisión en tareas) que permitan valorar si la cuantización MXFP8 degrada al modelo base.

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GB10 (`sm_121`) y 121,6 GiB de RAM unificada por nodo, único hardware soportado según la documentación.
- Huella con `TP=1` (un Spark): 56,5 GiB de pesos y unos 48,7 GiB de caché KV para 8,02 millones de tokens.
- Huella con `TP=2+DCP=2` (dos Spark): 28,4 GiB de pesos por nodo y 155,2 GiB de caché KV en clúster para 25,71 millones de tokens; requiere ConnectX-7 con dual-rail 200GbE y RoCEv2.
- No hay datos que permitan afirmar compatibilidad con GPU de consumo (RTX 4090, 3090) ni con A100 u H100; el runtime `flare` está compilado para `sm_121`.
- Motor de inferencia: Hyperflare (`flare`), con opciones `--packed-prefill`, `--mixed-prefill`, `--roce-ring` y `--include-no-mtp`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia de visión declarada: 483 ms por imagen en un Spark y 247 ms en dos Spark.

## Comparativa con modelos similares

No se dispone de datos comparables de alternativas dentro de la información proporcionada. El modelo deriva de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, sobre el que no se ha detallado cifra alguna de rendimiento; y los repositorios hermanos `...-TP1` y `...-TP2` del mismo autor, que este unifica, no incluyen aquí sus especificaciones separadas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Flare-GB10 | 95B totales / 7B activos | 1.048.576 | 98,1 tok/s (C=1, TP=2) | other | Hugging Face, 0 descargas |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de igual tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no documenta idiomas soportados, sesgos ni tasa de alucinación; cualquier uso en producción exige evaluar específicamente las tareas previstas.
- La licencia «other» no se detalla en el texto disponible; no hay constancia de que se permita el uso comercial, por lo que debe consultarse el archivo de licencia antes de desplegar.
- El repositorio ocupa 150,8 GB aunque el núcleo de pesos declarado sea de 57,8 GiB; conviene verificar qué artefactos adicionales (imágenes, payloads por despliegue) se descargan.
- La cuantización MXFP8-GDP es agresiva para la precisión estándar de un modelo de 95B; no hay mediciones de calidad que confirmen ausencia de degradación en tareas sensibles.
- La ventana de 1.048.576 tokens exige memoria KV considerable (155,2 GiB en clúster para 25,71 millones de tokens en `TP=2`), lo que limita la concurrencia real en un único Spark.
- Solo funciona en NVIDIA DGX Spark GB10 (`sm_121`) con el runtime Hyperflare; no es portable a otras GPUs sin reconversión.
- Con 0 descargas y 0 «likes» y publicada el 24 de diciembre de 2026, se trata de una conversión reciente y sin validación comunitaria.
- El campo `pipeline` no está definido, de modo que la indexación automática de Hugging Face no clasifica el repositorio por tarea.

## Enlaces

- [Hugging Face: aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10](https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Runtime Hyperflare (flare)](https://github.com/NVIDIA/hyperflare-inference)
