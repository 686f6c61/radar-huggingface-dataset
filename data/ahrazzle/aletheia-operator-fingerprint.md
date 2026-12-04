# ahrazzle/aletheia-operator-fingerprint

## Resumen

`aletheia-operator-fingerprint` es un micro-modelo de embeddings contrastivos desarrollado por Moissanite Labs / Foundation-0 (autor `ahrazzle` en Hugging Face) que transforma descripciones de operadores matematicos y algoritmicos en vectores de 64 dimensiones sobre la esfera unitaria. Su proposito no es generar texto, sino detectar equivalencias estructurales entre dominios cientificos distintos, esquivando el "contrabando" de vocabulario superficial: dos descripciones que comparten terminologia pero describen operadores distintos deben quedar separadas, y dos que describen el mismo operador con vocabulario completamente distinto deben quedar proximas.

El modelo es deliberadamente minusculo: 502.764 parametros en un MLP de tres capas (`3072 -> 160 -> 64`) con cuantizacion INT8 por fila de salida, lo que produce un payload binario de 667.513 bytes (0,6366 MiB). Esta disenado para inferencia en CPU pura, con latencias de 0,6170 ms p50 y 1,5390 ms p99 medidas en un Intel Core i9-11900H, y sin dependencia de GPU (`CUDA_VISIBLE_DEVICES=""`).

Su relevancia actual reside en la combinacion de tres propiedades poco habituales en modelos tan pequenos: entrenamiento contrastivo con adversario de dominio mediante gradient reversal sobre 12 dominios cientificos y 16 clases de operadores estructurales, una AUROC de 0,9693 en el slice duro anti-smuggling (frente a 0,3148 de una linea base TF-IDF/BM25), y una correlacion de Pearson negativa de -0,6007 con el solapamiento lexico superficial. Es, en la practica, un componente de recuperacion y desambiguacion para pipelines de razonamiento cientifico, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con adversario de dominio (gradient reversal), `3072 -> 160 -> 64`, normalizado sobre `S^63` |
| Parametros totales | 502.764 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings por par de entradas, no generativo) |
| Tipos de cuantizacion | INT8 simetrico por fila de salida; sesgos 1D en FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON base64 zero-pickle (`m3_operator_fingerprint_int8.json`), payload binario INT8; sin safetensors ni GGUF |
| Dimension de embedding | 64 (esfera unitaria `S^63`) |
| Dimension de entrada | 3.072 (2.048 hashed char 3-5-grams + 1.024 token buckets filtrados) |
| Huella de pesos INT8 | 667.513 B (0,6366 MiB) binario; 859.703 B (0,8199 MiB) JSON base64 |
| Dependencias de runtime | Python 3, `torch` (CPU), `numpy`; sin `pickle` ni `torch.load` |
| Latencia CPU (i9-11900H) | p50 = 0,6170 ms; p99 = 1,5390 ms |
| Paridad FP32-INT8 | error coseno maximo absoluto = 0,000861 |
| SHA-256 verificado | `27e60215980ae93b2be97a8a2dc921bea0a3f256ab418ebbb078f18c8d487699` |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un SSM: es un perceptron multicapa de tres capas con activacion ReLU que proyecta una representacion textual de 3.072 dimensiones en un embedding de 64 dimensiones normalizado sobre la esfera unitaria. La representacion de entrada se construye en dos bloques: 2.048 buckets de hashing de n-gramas de caracteres (3 a 5) y 1.024 buckets de tokens filtrados por artefactos de dominio, todo ponderado con log-TF-IDF. Sobre la salida se aplica una clasificacion softmax contra centroides de entrenamiento de 16 clases de operadores matematicos (`OP01_MINIMAX_LP_DUALITY` hasta `OP16_FORMAL_PROOF_AXIOM_KERNEL`).

El entrenamiento es contrastivo y utiliza un adversario de dominio con gradient reversal sobre 12 dominios cientificos: `astro_cosmo`, `bio_neuro`, `formal_proof`, `fractal_scale`, `general_math`, `geometry_optics`, `hardware_gpu`, `heritage_medieval`, `info_code`, `ml_quant`, `network_graph` y `quantum_physics`. El objetivo es que el embedding capture la estructura del operador y no la terminologia del dominio. La seleccion de arquitectura se hizo estrictamente sobre validacion (AUROC combinada de 1,9096), descartando un MLP residual mas profundo de 1.067.344 parametros que rindio peor en el slice duro. Por higiene de workspace, el stoplist de 34 tokens artefacto se codifica como prefijos SHA-256 de 64 bits y las etiquetas del indice de recuperacion se anonimizan como `anchor_NNN_<hash>`, preservando pesos y puntuaciones con deriva 0,0.

## Capacidades

- Generacion de embeddings de similitud estructural entre descripciones de operadores matematicos y algoritmicos.
- Discriminacion anti-smuggling: separa equivalencia real de coincidencia lexica superficial.
- Invariancia de dominio: el mismo operador descrito en vocabulario de astrofisica, biologia, hardware o fisica cuantica produce embeddings proximos.
- Clasificacion en 16 clases estructurales de operadores (`OP01` a `OP16`).
- Recuperacion y ranking por similitud coseno sobre indices anonimizados (`anchor_NNN_<hash>`).
- Inferencia exclusiva en CPU con latencias sub-milisegundo; no requiere GPU.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto: es un encoder de embeddings, no un LLM.

## Casos de uso

- Deduplicacion semantica de descripciones de algoritmos: en un repositorio de papers o notas tecnicas, indexar cada descripcion con el embedding de 64 dimensiones y agrupar por similitud coseno para detectar el mismo operador descrito con terminologia de dominios distintos.
- Deteccion de plagio conceptual o "smuggling" lexico: usar el score anti-smuggling para marcar pares que comparten vocabulario pero no estructura operatoria, con una AUROC de 0,9693 en el slice duro, muy por encima de la linea base TF-IDF (0,3148).
- Enrutado en pipelines RAG cientificos: clasificar una consulta en una de las 16 clases `OP01`-`OP16` para dirigirla al recuperador o herramienta especializada correspondiente, con latencia p50 inferior a 1 ms.
- Etiquetado automatico de fragmentos en corpus multidisciplinares: asignar clase de operador estructural a pasajes de astrofisica, biologia, criptografia o redes sin depender de anotacion manual por dominio.
- Filtrado previo en busquedas academicas: descartar candidatos con alto solapamiento lexico pero baja equivalencia estructural antes de invocar un modelo mayor, reduciendo coste computacional.
- Validacion de calidad en datasets de matematicas: detectar pares mal etiquetados como equivalentes cuando solo comparten terminologia, usando la correlacion negativa (-0,6007) con el solapamiento lexico como senal de robustez.
- Despliegue en entornos con restricciones de hardware: el payload INT8 de 0,6366 MiB y la dependencia exclusiva de CPU permiten ejecutarlo en dispositivos embebidos o contenedores sin GPU.

## Benchmarks y rendimiento

Evaluacion sobre pares de test estrictamente disjuntos de anclas (`n = 464` pares de 147 anclas no vistas; slice duro anti-smuggling `n_hard_pos = 209`, `n_hard_neg = 170`; corpus total de 2.379 pares sobre 718 anclas unicas). El IDF y el umbral de decision (0,721708) se ajustaron exclusivamente en `train`/`val`.

| Modelo | Parametros | Semilla | AUROC global | PR-AUC global | AUROC duro | F1 duro @0,5 | Pearson negativo `r` (vs lexico) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Corpus BM25 de referencia | 0 | - | 0,2490 | - | 0,0517 | - | - |
| Linea base TF-IDF / BM25 | 0 | - | 0,4546 | 0,4584 | 0,3148 | 0,0873 | +0,7887 (invertida) |
| Linea base Siamesa lineal | 196.672 | 2026 | **0,9562** | **0,9265** | 0,9619 | **0,8967** | -0,3899 |
| **`aletheia-operator-fingerprint` (promovido)** | **502.764** | **42** | 0,9229 | 0,8969 | **0,9693** | 0,8957 (0,9200 @ val `thr=0,7217`) | **-0,6007** |
| MLP residual mas profundo (ablacionado) | 1.067.344 | 2026 | 0,7518 | 0,7087 | 0,8033 | 0,3985 | -0,1462 |
| Control nulo con etiquetas permutadas | 502.764 | 42 | 0,6230 | - | 0,6075 | - | - |

Perfil energetico (telemetria provisional no controlada en portatil, `provenance_tag = UNCONTROLLED_LAPTOP_NOT_CLAIMED`):

| Hardware | Carga | Tiempo | Potencia media | Energia por inferencia |
|---|---|---|---:|---:|
| Intel Core i9-11900H (CPU, 45 W TDP, 0 GPU) | Entrenamiento multi-semilla y ablacion completos | 15,49 s | no registrada | no registrada |
| Intel Core i9-11900H (CPU, 45 W TDP, 0 GPU) | Scoring de pares INT8 | 0,6170 ms p50 | no registrada | no registrada |

## Requisitos de hardware

- VRAM: 0 GB. El modelo es exclusivamente CPU (`CUDA_VISIBLE_DEVICES=""`).
- Memoria RAM: inferior a 10 MB para pesos (0,8199 MiB en JSON base64) mas el overhead de `torch` y `numpy`.
- GPU recomendadas: ninguna; el modelo no usa GPU ni la necesita.
- Cabe en cualquier CPU consumer; la latencia de referencia (0,6170 ms p50) se midio en un Intel Core i9-11900H.
- Opciones de despliegue: script Python propio con `torch` (CPU) y `numpy`, cargando el JSON zero-pickle; no hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo ni usa safetensors/GGUF.
- Throughput: no publicado de forma explicita; con p50 de 0,6170 ms por par, el techo teorico ronda las 1.600 puntuaciones por segundo y nucleo, sujeto a contencion y overhead de Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC duro | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `aletheia-operator-fingerprint` | 502.764 | no aplica | 0,9693 | Apache 2.0 | Hugging Face (custom) |
| Linea base Siamesa lineal | 196.672 | no aplica | 0,9619 | no disponible | solo como referencia interna del paper |
| MLP residual profundo (ablacionado) | 1.067.344 | no aplica | 0,8033 | no disponible | solo como referencia interna |
| TF-IDF / BM25 | 0 | no aplica | 0,3148 | no aplica | disponible en cualquier stack |

No se dispone de comparacion con modelos de embeddings publicos de proposito general (por ejemplo, familias tipo Sentence-BERT o E5) en la informacion proporcionada; la unica comparativa disponible es interna al propio trabajo.

## Limitaciones y advertencias

- Modelo solo en ingles: el hash de n-gramas de caracteres y los buckets de tokens estan calibrados sobre texto en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No es un modelo generativo: no produce texto, no razona de forma autoregresiva y no soporta tool calling ni agentes.
- Sesgos de dominio: entrenado sobre 12 dominios cientificos concretos; el comportamiento fuera de ese conjunto (derecho, humanidades no medievales, industria) es desconocido.
- Riesgo de falsos positivos en descripciones muy cortas o con vocabulario tecnico muy estandarizado, donde el embedding de 64 dimensiones puede colapsar estructuras distintas.
- La AUROC global (0,9229) es inferior a la de la linea base Siamesa lineal (0,9562); el modelo se promovio por su rendimiento en el slice duro, no en el global. Conviene evaluar ambos regimenes antes de adoptarlo.
- La telemetria energetica es no controlada y no debe citarse como claim de eficiencia.
- El formato de pesos (JSON base64 zero-pickle) no es compatible con ecosistemas estandar (safetensors, GGUF) ni con servidores de inferencia convencionales; requiere integracion manual.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna ni SLA; el autor no publica evaluacion en produccion.
- El SHA-256 de los artefactos debe verificarse antes de cargar pesos de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-operator-fingerprint
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-operator-fingerprint/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
