# MistVVK/Inkling-2-Mini-QSA-Twindex

## Resumen

Inkling-2-Mini-QSA-Twindex no es un modelo de lenguaje, sino un artefacto de calibración offline en formato `.twx` (TWX1 v1) para el indexador QSA del modelo Inkling-2-Mini. Lo publica el usuario MistVVK y deriva del indexador `inkling2-qsa-indexer-v3.bin` alojado en `tamanekokoro/Inkling-2-Mini-QSA-Indexer`. Su función es proporcionar las matrices de proyección y vectores medios necesarios para que el motor de inferencia XeStrata aplique la técnica Twindex de selección gruesa-a-fina sobre atención dispersa de contexto largo.

El artefacto contiene, para cada una de las 8 capas QSA de atención completa (visitas 5, 11, 17, 23, 29, 35, 41 y 47), un vector medio y dos matrices de proyección de 64 x 128 ajustadas mediante PCA sobre la métrica de query con equilibrado de Hadamard (D = 128 a 64, regularización 1e-6). El fichero resultante ocupa 528.448 bytes y está indexado por el SHA-256 del fichero del indexador QSA, lo que garantiza su correspondencia con los pesos concretos del indexador.

Es relevante porque permite reducir el consumo de VRAM de la caché de índices en atención dispersa de contexto largo (hasta 100,9 MiB de ahorro en ventanas de 128K) manteniendo en la mayoría de configuraciones una equivalencia bit a bit con la atención QSA nativa. No obstante, al tratarse de un artefacto de calibración y no de un modelo generativo, las fichas habituales de parámetros, contexto o benchmarks de lenguaje no aplican directamente; los datos disponibles son métricas de fidelidad y de rendimiento del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de calibración para indexador QSA (atención dispersa) de Inkling-2-Mini; no es un modelo de lenguaje |
| Parametros totales | no disponible (no aplica; el fichero pesa 528.448 bytes) |
| Parametros activos | no aplica |
| Longitud de contexto | Depende del modelo anfitrión Inkling-2-Mini; evaluado a 16K, 64K y 128K |
| Tipos de cuantizacion | El artefacto es independiente de la cuantización del modelo; validado con fp32, bf16, fp16, int8 y nvfp4 en el modelo anfitrión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.twx` (formato TWX1 v1), fichero `b1d68173617821a7ce4a110c3ce3a4335fdce331b8d217f1d17517302c2725f7.twx` |

## Arquitectura y entrenamiento

El artefacto se genera mediante un ajuste de calibración sobre 131.072 tokens repartidos en 2 particiones disjuntas, con 32.768 bloques agrupados y 15.864 consultas por cabeza y capa, a través de las 8 capas QSA. Para cada capa se calcula un vector medio y dos matrices de proyección de 64 x 128 mediante PCA sobre la métrica de query con equilibrado de Hadamard (D = 128 a 64, reg = 1e-6), incorporando pesos positivos por cabeza `w_head[h] / sqrt(128)` en la métrica de query. La configuración QSA subyacente usa NoPE (`idx_rot = 0`), `sink = 16` (4 bloques) y `local = 256` (64 bloques).

La reproducibilidad está verificada: el fichero se generó dos veces con `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` y ambas copias se compararon byte a byte con `cmp`. El script de calibración (`twindex_fit.py`) está disponible en el repositorio `MistVVK/llm-weight-tools` bajo licencia 0BSD. La energía compartida media del ajuste es del 81,1% (rango 75,4%–89,1%) y la varianza explicada media del PCA sobre la métrica de query es del 98,54% (rango 96,25%–99,26%).

## Capacidades

- Proporciona selección gruesa-a-fina de bloques para atención dispersa QSA en contexto largo mediante el motor XeStrata.
- Reduce el uso de VRAM de la caché de índices: 27,1 MiB frente a 128,0 MiB en ventanas de 128K (ahorro de 100,9 MiB) y 22,5 MiB frente a 64,0 MiB en 64K (ahorro de 41,5 MiB).
- Mantiene la fidelidad de la atención: masa de atención @1280 del 99,12% en 64K y del 98,14% en 128K (fp32/fp16/int8), con 99,04% y 97,94% en nvfp4 respectivamente.
- Equivalencia bit a bit con la atención QSA nativa en varias configuraciones de hardware (Intel Arc Pro B70 a 128K y 16K, NVIDIA RTX 4070 a 16K, NVIDIA L4 en modo Auto y ForceOn a 64K).
- Autocomprobación offline de puntuación exacta frente a GPU con 99,9998% de coincidencia sobre 2.048 consultas.
- Compatible con las variantes `.strata` y GGUF de Inkling-2-Mini que compartan los mismos pesos del indexador QSA.
- No ofrece generación de texto, razonamiento, código ni capacidades multimodales por sí mismo: esas capacidades pertenecen al modelo anfitrión.

## Casos de uso

- Despliegue de Inkling-2-Mini con contexto de 128K en GPU con VRAM limitada: el artefacto reduce la caché de índices en 100,9 MiB, lo que permite ajustar el presupuesto de memoria para pesos y caché KV en tarjetas de gama media.
- Servicio de inferencia de contexto largo en Intel Arc Pro B70: con `--kv int8`, `nvfp4` y `hot = 4096`, se obtiene salida bit a bit idéntica a la QSA nativa con 148,2 tok/s de prefill y 7,25 tok/s de decodificación.
- Procesamiento de código fuente extenso (C++/SYCL) en ventanas de 128K: la evaluación held-out sobre fuente pura muestra una masa de atención @2048 del 99,19%, adecuada para tareas de análisis y completado sobre repositorios grandes.
- Evaluación de documentos y Python en ventanas de 64K: con una masa de atención @1280 del 99,12% y un `mean_KL` de 0,003471 en RX 9060 XT, es viable para pipelines de resumen y extracción sobre corpus documentales.
- Investigación sobre atención dispersa: el artefacto y el script de calibración permiten reproducir el ajuste y comparar variantes de selección de bloques (sink y local) en distintos tamaños de ventana.
- Integración en entornos con GPUs NVIDIA L4: en modo Auto y ForceOn a 64K se mantiene la equivalencia bit a bit con 162,7 tok/s de prefill y 9,28 tok/s de decodificación, útil para despliegues en cloud con aceleradores de bajo consumo.
- Validación de pipelines de cuantización: al ser independiente de la cuantización del modelo anfitrión, sirve para verificar que las variantes int8 y nvfp4 conservan la fidelidad de la atención.

## Benchmarks y rendimiento

| Metrica | Ventana | Valor |
|---|---|---|
| Masa de atención @1280 (fp32/bf16/fp16/int8) | 64K held-out (docs + Python) | 99,12% |
| Masa de atención @1280 (nvfp4) | 64K held-out | 99,04% |
| Masa de atención @1280 (fp32/fp16/int8) | 128K held-out (C++/SYCL) | 98,14% |
| Masa de atención @1280 (nvfp4) | 128K held-out | 97,94% |
| Masa de atención @2048 (fp32/fp16/int8) | 128K held-out | 99,19% |
| Masa de atención @2048 (nvfp4) | 128K held-out | 99,13% |
| Autocomprobación offline vs GPU (`sel_blocks`) | 2.048 consultas | 99,9998% |
| Varianza explicada PCA (media) | Calibración | 98,54% (96,25%–99,26%) |
| Energía compartida media | Calibración | 81,1% (75,4%–89,1%) |

Rendimiento en motor real:

| Hardware | Ventana | VRAM (Twindex vs nativa) | mean_KL | Top-1 | PPL | Prefill / decode |
|---|---|---|---|---|---|---|
| Intel Arc Pro B70 | 128K | 27,1 vs 128,0 MiB | 0,000000 | 100,00% | 1,0001 (+0,000%) | 148,2 / 7,25 tok/s |
| Intel Arc Pro B70 (small-config) | 16K | no disponible | 0,000010 | 100,00% | no disponible | 52,4 / 8,73 tok/s |
| AMD RX 9060 XT | 64K | 22,5 vs 64,0 MiB | 0,003471 (max 0,031139) | 100,00% | 2,1282 a 2,1087 (-0,917%) | 177,3 / 14,12 tok/s |
| AMD RX 9060 XT | 128K | 27,1 vs 128,0 MiB | 0,000000 | 100,00% | 1,1245 (+0,000%) | 89,2 / 9,24 tok/s |
| NVIDIA RTX 4070 | 16K | no disponible | 0,000000 | 100,00% | no disponible | 555,2 / 23,43 tok/s |
| NVIDIA L4 (Auto y ForceOn) | 64K | 22,5 vs 64,5 MiB (ForceOn) | 0,000000 | 100,00% | 1,4348 (+0,000%) | 162,7 / 9,28 tok/s |

## Requisitos de hardware

- El artefacto en sí ocupa 528.448 bytes y no requiere VRAM adicional más allá de las estructuras del motor XeStrata.
- El requisito real depende del modelo anfitrión Inkling-2-Mini y de la ventana de contexto; las pruebas cubren 16K, 64K y 128K.
- GPUs validadas: Intel Arc Pro B70, AMD Radeon RX 9060 XT, NVIDIA RTX 4070 y NVIDIA L4.
- Despliegue mediante el motor XeStrata (LGPL-3.0-or-later); el fichero se coloca en `<data>/models/twindex/` o se referencia con `XESTRATA_TWINDEX` / `XESTRATA_TWINDEX_DIR`.
- Configuraciones de referencia: `--kv int8`, `nvfp4`, `hot = 4096`; en Arc Pro B70 16K se usó la small-config con `8192 MiB` y `NO_XMX=1`.
- Throughput observado: desde 555,2 tok/s de prefill en RTX 4070 a 16K hasta 89,2 tok/s en RX 9060 XT a 128K; decodificación entre 7,25 y 23,43 tok/s según hardware y ventana.

## Comparativa con modelos similares

| Alternativa | Tipo | Ventana evaluada | VRAM de índices | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-QSA-Twindex | Artefacto de calibración Twindex | 16K–128K | 27,1 MiB (128K) / 22,5 MiB (64K) | Apache 2.0 | Hugging Face |
| QSA nativa (sin Twindex) | Atención dispersa del modelo anfitrión | 16K–128K | 128,0 MiB (128K) / 64,0 MiB (64K) | Apache 2.0 (indexador) | Incluida en Inkling-2-Mini |
| Indexador QSA original (`inkling2-qsa-indexer-v3.bin`) | Pesos del indexador | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otras técnicas de offloading de caché de índices en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona por sí mismo; requiere el modelo anfitrión Inkling-2-Mini y el motor XeStrata.
- El artefacto está vinculado por SHA-256 al fichero concreto `inkling2-qsa-indexer-v3.bin`; usar otro indexador invalida la calibración.
- La capa L00 (visita 5) concentra la mayor pérdida de fidelidad en 128K: 92,72% de masa de atención @1280 frente a una media de 98,69% en L01..L07.
- En RX 9060 XT a 64K se observa una divergencia no nula (`mean_KL` = 0,003471, `max_KL` = 0,031139) y una variación de perplejidad del -0,917%; no es equivalencia bit a bit.
- Los resultados dependen del hardware y de la configuración del motor (`M`, `sink_blocks`, `local_blocks`, `hot`); no se garantizan fuera de las combinaciones probadas.
- La licencia Apache 2.0 aplica al artefacto, pero el código del motor XeStrata es LGPL-3.0-or-later y el script de calibración es 0BSD; conviene revisar cada componente por separado para uso comercial.
- No hay datos publicados sobre sesgos, alucinación o cobertura idiomática, ya que esas propiedades corresponden al modelo anfitrión y no al artefacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MistVVK/Inkling-2-Mini-QSA-Twindex
- Modelo base (indexador QSA): https://huggingface.co/tamanekokoro/Inkling-2-Mini-QSA-Indexer
- Motor XeStrata: https://github.com/MistVVK/XeStrata
- Script de calibración: https://github.com/MistVVK/llm-weight-tools
- Paper Twindex: arXiv:2611.25078
