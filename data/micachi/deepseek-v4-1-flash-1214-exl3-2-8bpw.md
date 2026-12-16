# micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantización EXL3 del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión 8108c1f477ea07125394e8be834696f6f9b13cfe, publicada el 14 de diciembre de 2026), realizada por el usuario micachi. Se trata de un modelo de arquitectura mixture-of-experts (MoE) de DeepSeek cuantizado a 2.8003 bits por peso efectivos mediante el formato EXL3 (exllamav3 v1.5.4) con asignación de bits por experto de tipo ragged.

La cuantización está diseñada específicamente para servir el modelo en dos nodos NVIDIA DGX Spark (GB10, 128 GB de memoria cada uno) con tensor parallelism TP = 2 conectados mediante RoCE a 200 Gb/s, usando el motor Zig de TensorFold con formato de pack `dsq-1`. El pack ocupa 203,79 GB (189,80 GiB) repartidos en 50 ficheros, e incluye la torre de visión, el aligner y los sesgos de enrutamiento de imagen (`bias_vl`) sin modificar.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de escritorio de gama alta (dos DGX Spark) con un bit allocation agresivo pero selectivo: los expertos enrutados se cuantizan entre 2 y 5 bits (2,77 bpw de media), mientras que las capas densas, cabezas de atención, expertos compartidos y la cabeza de salida mantienen entre 4 y 6 bpw. No es un pack autónomo: requiere las tablas Engram del release 1214 descargadas por separado y un motor de inferencia específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con capas de decodificación especulativa MTP, torre de visión y tablas Engram; arquitectura DeepSeek-V4.1 |
| Parametros totales | No disponible (el recuento de parámetros no está verificado en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la configuración de serving usa `TF_DSV41_KV_MIRROR=131072` y un pool de 2.100.000 tokens, pero no se especifica la ventana de contexto oficial del modelo) |
| Tipos de cuantizacion | EXL3 (exllamav3 v1.5.4, codebook `mul1`, `apply_out_scales=True`); bit allocation ragged por experto: 2-bit (14.732 matrices), 3-bit (27.328), 4-bit (3.836), 5-bit (184); densas a 5,0 bpw; expertos compartidos a 5,38 bpw; cabeza de salida a 6,0 bpw; capas MTP a 4,0 bpw; bpw efectivo 2,8003 |
| Idiomas soportados | No disponible (el mix de calibración incluye un 4% multilingüe, pero no se listan idiomas concretos) |
| Licencia | MIT |
| Formato de pesos | safetensors (pack EXL3 en 50 ficheros, con `SHA256SUMS`), layout `dsq-1` de TensorFold |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE de DeepSeek con pesos densos en BF16/FP8 y expertos enrutados en MXFP4. Incluye capas de decodificación especulativa MTP (multi-token prediction), una torre de visión con aligner y sesgos de enrutamiento de imagen (`bias_vl`), y tablas Engram en las capas 1 y 14 (aproximadamente 95 GiB cada una), que no están incluidas en este repositorio y deben descargarse del release 1214 original.

La cuantización se realizó capa por capa mediante el forward de referencia de DeepSeek-V4.1 (repositorio `jayleaton/deepseek-v41-tensorfold-spark`), con acumulación exacta de Hessian y cuantización distribuida de expertos en 3 GPU (2 × DGX Spark GB10 + 1 × RTX 4070 Ti). El conjunto de calibración consta de 1.279 secuencias (1.219.780 tokens) en formato de chat de DeepSeek-V4.1, con una mezcla por dominio de 24% código, 24% matemáticas y razonamiento científico, 30% llamadas a herramientas, 9% chat, 5% prosa enciclopédica, 4% texto web y 4% multilingüe. Los expertos enrutados (46.080 matrices) reciben bits de forma desigual según su sensibilidad: la mayoría a 3 bits (27.328), seguidos de 2 bits (14.732), 4 bits (3.836) y 5 bits (184), con un error de reconstrucción reportado de `err=0.000053` en la cabeza de salida y `mtp.0.main_proj err=0.000026`.

## Capacidades

- Generación de texto en modo conversacional y de continuación, con pipeline `text-generation`.
- Razonamiento y matemáticas: el mix de calibración dedica un 24% a matemáticas y razonamiento científico, lo que sugiere soporte para tareas de razonamiento multi-paso.
- Generación y edición de código: el 24% del calibrado es código, y el benchmark `greedy_code` alcanza 102,65 tok/s en el pack.
- Llamadas a herramientas (tool calling): el 30% del calibrado son llamadas a herramientas, la mayor proporción del mix.
- Capacidades de agente y razonamiento multi-paso: el diseño de serving incluye `TF_DSV41_SESSION_LCP_RESUME=1` y decodificación con árbol (`TF_DSV41_TREE=2`), orientados a sesiones agénticas.
- Capacidades multilingües: el mix incluye un 4% multilingüe y el benchmark `ja_chat_t08_nuc` evalúa chat en japonés; no se detallan los idiomas soportados.
- Visión: la torre de visión, el aligner y los sesgos `bias_vl` están incluidos sin modificar en `native.safetensors`, activables con `TF_DSV41_IMAGES=native` y `TF_DSV41_BIAS_VL=/model`.
- Decodificación especulativa: capas MTP cuantizadas a 4,0 bpw y decodificación con árbol (`TF_DSV41_TREE=2`).
- Memoria extendida mediante tablas Engram (capas 1 y 14), que deben descargarse y empaquetarse por separado con `scripts/pack_engram.py`.

## Casos de uso

- Servicio de chat conversacional en local con dos DGX Spark: el pack está dimensionado para TP = 2 en dos GB10 de 128 GB; con el motor Zig y `TF_DSV41_KV_MIRROR=131072` se obtienen 60,89 tok/s en chat japonés y 58,16 tok/s en prosa inglesa, suficiente para uso interactivo de un equipo pequeño.
- Generación de código en pipelines de desarrollo: con 102,65 tok/s en `greedy_code` y 74,75 tok/s en `code_t06_nuc`, el modelo es adecuado para autocompletado y generación de funciones en entornos de desarrollo integrados, siempre que se acepte el despliegue en dos nodos.
- Agentes con tool calling: el 30% del calibrado son llamadas a herramientas y el serving incluye reanudación de sesión (`TF_DSV41_SESSION_LCP_RESUME=1`), lo que permite mantener conversaciones agénticas multi-turno con estado persistente.
- Edición verbatim de documentos: el benchmark `verbatim_edit` evalúa tareas de edición de texto literal, útil para reescritura controlada de documentación técnica o corrección de borradores.
- Razonamiento matemático y científico: el 24% de calibración en matemáticas y ciencia, junto con las tablas Engram, permite abordar problemas de varios pasos en entornos de investigación con datos que no pueden salir de la infraestructura local.
- Análisis de imágenes en local: al incluir la torre de visión y los sesgos `bias_vl` sin modificar, el pack puede procesar entradas de imagen activando `TF_DSV41_IMAGES=native`, útil para clasificación o descripción de capturas en flujos internos.
- Investigación sobre cuantización extrema: el repositorio incluye la receta de reproducción (`micachi/deepseek-v41-flash-1214-exl3-recipe`), por lo que sirve como referencia para estudiar asignación ragged de bits por experto y su impacto en calidad.

## Benchmarks y rendimiento

Los únicos datos publicados son de velocidad de decodificación en un solo turno, medidos en TensorFold Zig con 2 × DGX Spark a TP = 2 (`TF_DSV41_POOL_TOKENS=2100000`, `TF_DSV41_EXPERT_TOPP=0.85`, `TF_DSV41_KV_MIRROR=131072`, `TF_DSV41_TREE=2`, `TF_DSV41_HYBRID_SPARK=1`, `TF_DSV41_FORESPARK=1`, `TF_DSV41_L2PF=1`, `TF_DSV41_SESSION_LCP_RESUME=1`):

| Celda de benchmark | Tokens de prompt | Mediana 1214 (mejor) | ms/rnd | tok/rnd | Referencia 1017 (`flash17`) |
|---|---:|---:|---:|---:|---:|
| `greedy_code` | 53 | 102,65 tok/s (103,24) | 40,14 ms | 4,08 | 101,44 tok/s |
| `ja_chat_t08_nuc` | 74 | 60,89 tok/s (61,32) | 30,82 ms | 1,87 | 67,48 tok/s |
| `en_prose_t08_nuc` | 39 | 58,16 tok/s (58,25) | 33,52 ms | 1,94 | 63,11 tok/s |
| `code_t06_nuc` | 50 | 74,75 tok/s (74,95) | 37,98 ms | 2,81 | 72,32 tok/s |
| `verbatim_edit` | No disponible (tabla truncada) | No disponible | No disponible | No disponible | No disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el pack completo ocupa 203,79 GB (189,80 GiB) en disco; las 40 capas de decodificador suman 193,38 GB (180,10 GiB), `head-mtp.safetensors` 7,59 GB (7,07 GiB) y `native.safetensors` 2,80 GB (2,61 GiB). A esto hay que añadir las tablas Engram del release 1214 (capas 1 y 14, ~95 GiB cada una) descargadas aparte, y el pool de tokens de serving (`TF_DSV41_POOL_TOKENS=2100000`).
- GPU recomendadas: 2 × NVIDIA DGX Spark (GB10, 128 GB cada una) con TP = 2 y enlace RoCE de 200 Gb/s. La cuantización se generó usando además una RTX 4070 Ti como tercera GPU.
- Cabe en GPU de consumo: no en una sola GPU de consumo; el diseño exige dos nodos DGX Spark. La RTX 4070 Ti solo aparece en el proceso de cuantización, no en el serving.
- Opciones de despliegue: exclusivamente el motor Zig de DeepSeek-V4.1 de TensorFold con admisión de packs `dsq-1` (repositorio `jayleaton/deepseek-v41-tensorfold-spark`). Según la model card, exllamav3 estándar y vLLM no pueden cargar este pack directamente por la arquitectura DeepSeek-V4.1 y los anchos de bits ragged por experto.
- Latencia y throughput: 102,65 tok/s en `greedy_code`, 74,75 tok/s en `code_t06_nuc`, 60,89 tok/s en chat japonés y 58,16 tok/s en prosa inglesa, con 30,82–40,14 ms por ronda y entre 1,87 y 4,08 tokens por ronda según la celda.
- Requisitos adicionales: copia idéntica byte a byte del repositorio en ambos nodos (con `SHA256SUMS`), directorios `PREPARED_DIR`, `STATE_DIR` y `CACHE_DIR` nuevos (no reutilizar los de `flash17`), regenerar `engram-token-map.bin` con `tf-dsv41-token-map` y empaquetar las tablas Engram con `scripts/pack_engram.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | No disponible (MoE, bpw efectivo 2,8003) | No disponible | 102,65 tok/s en `greedy_code`; 58–75 tok/s en el resto de celdas | MIT | Hugging Face, 0 descargas, 3 likes; requiere motor TensorFold Zig |
| jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw (`flash17`) | No disponible (mismo bit allocation 2,8003 bpw) | No disponible | 101,44 tok/s en `greedy_code`; 63–72 tok/s en el resto de celdas | No disponible | Hugging Face; mismo diseño de serving 2 × DGX Spark |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face, revisión `8108c1f` |

La comparativa se limita a las variantes del mismo modelo base presentes en la información proporcionada. No se dispone de datos de modelos de otras familias para comparar.

## Limitaciones y advertencias

- No es un pack autónomo: no incluye las tablas Engram (capas 1 y 14, ~95 GiB cada una), que deben descargarse de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y empaquetarse con `scripts/pack_engram.py`.
- Requiere regenerar `engram-token-map.bin` contra el `tokenizer.json` y `config.json` de este pack; los assets `aot/`, `rope.bin`, `sigs.json` y `engram-host.bin` pueden reutilizarse de `flash17`.
- Incompatibilidad con motores estándar: exllamav3 estándar y vLLM no cargan el pack directamente; solo funciona con el motor Zig de TensorFold con admisión `dsq-1`.
- Hardware muy específico: exige 2 × DGX Spark (GB10, 128 GB) con TP = 2 y RoCE a 200 Gb/s, con copias idénticas byte a byte del repositorio en ambos nodos.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que cuantifiquen el impacto de la cuantización a 2,8003 bpw; los expertos enrutados bajan hasta 2 bits en 14.732 matrices, lo que puede degradar tareas sensibles.
- Idiomas: no se listan los idiomas soportados oficialmente; el mix de calibración solo incluye un 4% multilingüe, por lo que el rendimiento fuera de inglés y japonés (único idioma no inglés evaluado en los benchmarks) es incierto.
- Contexto: no se especifica la longitud de contexto oficial; la configuración de serving (`TF_DSV41_KV_MIRROR=131072`, pool de 2.100.000 tokens) no equivale necesariamente a la ventana del modelo.
- Estado de directorios: hay que usar `PREPARED_DIR`, `STATE_DIR` y `CACHE_DIR` nuevos; reutilizar los de `flash17` (1017) puede provocar errores por pesos o ficheros de calibración incompatibles.
- Licencia MIT: permite uso comercial, pero el modelo base y los repositorios de terceros (jayleaton, turboderp-org) tienen sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que el soporte comunitario y la validación independiente son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta de cuantización: https://github.com/micachi/deepseek-v41-flash-1214-exl3-recipe
- Pack de referencia `flash17`: https://huggingface.co/jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw
- Motor TensorFold Zig para DeepSeek-V4.1: https://github.com/jayleaton/deepseek-v41-tensorfold-spark
- exllamav3: https://github.com/turboderp-org/exllamav3
