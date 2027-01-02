# momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark

## Resumen

NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark es un paquete de despliegue publicado por el usuario momokokong que combina una bifurcación de `spark.cu` (motor de inferencia en CUDA) con checkpoints derivados de la familia NemoChonk-Nano-95B-Heretic y borradores de decodificación especulativa (DFlash2 y EAGLE-3). No se trata de un modelo entrenado desde cero, sino de una distribución orientada a ejecutar un modelo grande (95B, tag `mistral5`) en una única NVIDIA DGX Spark con GB10, `sm_121a` y CUDA 13.1. El repo pesa 0,1 GB, por lo que contiene esencialmente binarios precompilados, parches, scripts de lanzamiento y resultados de pruebas, no los pesos completos.

La relevancia de esta publicación es de ingeniería: documenta mediciones reproducibles de arranque en frío, throughput con 4 y 8 flujos concurrentes, prefill a 8k/32k/64k y pureza de chino tradicional, junto con parches concretos (carga paralela que reduce el arranque de 64,61 s a 34,53 s y la carga de DFlash2 de 3,76 s a 0,27 s, `think_guard`, decodificación de WebP/AVIF/HEIC, soporte de visión con Pixtral y sesgo `--zh-tw-bias -3.0`). Licencia MIT y etiquetas que apuntan a visión, tool calling y decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repo distribuye el motor y los borradores, no la definición del transformer; tags `mistral5`, `nemochonk`) |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | Pool KV configurable: 1M tokens por defecto con `PARALLEL=4`; 2.097.152 tokens con `SPARK_KV_TOKENS=2097152` y `PARALLEL=8` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la model card; las pruebas y parches se centran en chino tradicional (zh-TW) e inglés |
| Licencia | MIT |
| Formato de pesos | No disponible (el repo contiene binarios `aarch64-sm121a-cu131`, parches y JSON de resultados; tamaño del repo 0,1 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento: no hay número de tokens, composición del dataset ni detalles de RLHF o DPO. La información disponible se refiere al stack de inferencia. El paquete se basa en `andginja/spark.cu` v12.1.0 (commit `f2097a3`) e incorpora los PR #80 (carga paralela), #76 (corrección del cierre SSE), #72 (`think_guard` para salida estructurada), #75 (mmap prefault), #57/#64/#68/#70/#78 y la corrección de `--split-compile=0` para CUDA 13.0, además de los parches propios `--zh-tw-bias -3.0`, CJK Band-0/Tier-1-zhTW (156.125 filas), Pixtral con OpenCV `INTER_CUBIC`, `kMaxVisionImgTokens = 65536` y `SPARK_V12_START_EAGLE=1`.

La decodificación especulativa se apoya en dos borradores publicados aparte: DFlash2-Soup70-v13 (mezcla 0,70 × zhTW-v2 + 0,30 × `andginja/DFlash2-v13`) y un drafter EAGLE-3 de 3 taps en zh-TW. Los resultados A/B muestran que la combinación con Soup70 mejora el throughput agregado de 8 flujos de 324,64 a 372,97 tok/s (+48,33) y el de 4 flujos de 187,09 a 195,65 tok/s, con una puntuación `DIAG MEAN` de 106,30 frente a 109,50 en la variante sin mezcla.

## Capacidades

- Generación de texto en chino tradicional e inglés con sesgo configurable (`--zh-tw-bias -3.0`) y filtros CJK por bandas para reducir contaminación con chino simplificado.
- Visión: soporte multimodal mediante Pixtral, con remuestreo `INTER_CUBIC`, decodificación de WebP, AVIF y HEIC, y un límite de `kMaxVisionImgTokens = 65536`.
- Tool calling: las pruebas registran `Tools PASS 3/3` en todas las variantes medidas.
- Salida estructurada con `think_guard` para evitar truncamientos erróneos en el bloque de razonamiento (etiquetas think).
- Decodificación especulativa con DFlash2 y EAGLE-3 de 3 taps, activable mediante `SPARK_V12_START_EAGLE=1`.
- Servidor compatible con API OpenAI: endpoint `/v1/tokenize` con soporte de `messages`, streaming SSE y gestión de errores HTTP 400 ante imágenes corruptas.
- Concurrencia multi-flujo: 4 flujos por defecto (pool KV de 1M) y 8 flujos con pool de 2M tokens.
- Razonamiento de varios pasos: no hay evidencia documentada específica en la información disponible.

## Casos de uso

- Despliegue local en DGX Spark: ejecutar un modelo de 95B en un único nodo GB10 de 128 GB de memoria unificada LPDDR5X, usando el binario precompilado `aarch64-sm121a-cu131` y el script `launch_heretic_v12.sh` sin necesidad de recompilar.
- Servicio de chat en chino tradicional: el sesgo `-3.0` y el filtrado Band-0/Tier-1-zhTW están diseñados para mantener pureza zh-TW (las pruebas reportan 0 caracteres simplificados), lo que encaja en atención al cliente para mercados de Taiwán.
- Procesamiento de documentos con imágenes: la ruta de visión Pixtral con WebP/AVIF/HEIC permite ingerir capturas, facturas o escaneos en formatos modernos y responder sobre ellos con hasta 65.536 tokens de imagen.
- Inferencia con muchos usuarios concurrentes: el pool KV de 2M tokens y `PARALLEL=8` permiten servir 8 sesiones simultáneas con un throughput agregado medido de 372,97 tok/s en zh-TW, adecuado para un servidor de pruebas o un equipo interno.
- Automatización con herramientas: el soporte de tool calling (3/3 en las pruebas) permite integrar el modelo en agentes que invocan APIs o funciones locales.
- Evaluación de decodificación especulativa: los JSON en `results/` (42 archivos, incluidas las ejecuciones Arm 27, 28, 29a, 29b y 29c) sirven como referencia reproducible para comparar borradores DFlash2 frente a EAGLE-3 en hardware GB10.
- Prefill de contextos largos: las mediciones de prefill a 8k, 32k y 64k (9580, 10800 y 10686 respectivamente en Arm 28) permiten dimensionar cargas de resumen o análisis de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones internas de inferencia:

| Metrica | A28 (v12.0.1 + zhTWv2) | A29a (v12.1 + zhTWv2) | A29b (v12.1 + v13) | A29c (v12.1 + Soup70) |
|---|---|---|---|---|
| Arranque en frio / carga DFlash2 | 64,61 s / 3,76 s | 34,35 s / 0,27 s | 34,76 s / 0,27 s | 34,53 s / 0,27 s |
| DIAG MEAN (10 preguntas, 1 flujo) | 107,91 | 109,50 | 104,99 | 106,30 |
| conc_4_zh (throughput total) | 187,09 | 183,17 | 179,05 | 195,65 |
| diag.c8_zh (8 flujos, total) | 324,64 | 329,46 | 335,44 | 372,97 |
| T2W C1 (mediana / agregado) | 142,47 / 129,60 | 141,91 / 128,23 | 140,38 / 128,56 | 142,16 / 130,39 |
| Pureza zh-TW / Vision / Tools / tb32 | 0 / PASS / 3/3 / False | 0 / PASS / 3/3 / False | 0 / PASS / 3/3 / False | 0 / PASS / 3/3 / True |

| Metrica (Arm 27 vs Arm 28) | Arm 27 (v12.0.0) | Arm 28 (v12.0.1) | Diferencia |
|---|---|---|---|
| DIAG MEAN | 104,96 | 107,91 | +2,95 tok/s |
| conc_4_zh total / TTFT medio | 180,46 / 274,1 ms | 187,09 / 176,2 ms | +6,63 / -97,9 ms |
| diag.c8_zh 8 flujos zh-TW | 319,81 | 324,64 | +4,83 tok/s |
| Prefill 8k / 32k / 64k | 9509 / 10770 / 10673 | 9580 / 10800 / 10686 | Mejora en todo el rango |

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GB10, arquitectura `sm_121a`, 128 GB de memoria unificada LPDDR5X y CUDA 13.1; el binario es `aarch64`.
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo de 95B más el pool KV de 1M–2M tokens debe caber en los 128 GB unificados del DGX Spark.
- GPU recomendadas: DGX Spark (GB10) es el único destino documentado; no hay datos para A100, H100 ni RTX 4090.
- Tarjetas de consumo: no disponible; el binario compilado para `sm_121a` no es portable a GPU convencionales sin recompilación.
- Opciones de despliegue: `spark.cu` (bifurcación de andginja) con binario precompilado y parche unificado; servidor compatible con API OpenAI; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT medio de 176,2 ms en `conc_4_zh` (Arm 28); prefill de 9580–10800 tok/s entre 8k y 64k; 372,97 tok/s agregados con 8 flujos usando Soup70.
- Cremación en frío documentada: 34,53 s con la carga paralela de v12.1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Heretic (este paquete) | 95B (no disponible el desglose) | Pool KV de 1M–2M tokens configurable | 372,97 tok/s en 8 flujos zh-TW (medido en GB10) | MIT | Hugging Face, repo de 0,1 GB con binarios y parches |
| NemoChonk-Nano-95B-Heretic + DFlash2-zhTW-v2 | 95B | Pool KV de 1M–2M | 324,64 tok/s en 8 flujos (medido) | MIT | Hugging Face (borrador) |
| NemoChonk-Nano-95B-Heretic + EAGLE3-3Tap-zhTW | 95B | Pool KV de 1M–2M | No disponible | MIT | Hugging Face (borrador) |
| `andginja/spark.cu` (motor base) | No aplica (motor) | No disponible | Base sobre la que se aplican los parches | No disponible | GitHub, release v12.1.0 |

No se han publicado comparaciones con otras familias de modelos de 95B en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo (0,1 GB); sin los checkpoints de origen no es posible ejecutarlo.
- El binario precompilado está atado a `aarch64`, `sm_121a` y CUDA 13.1: no funciona en hardware x86, en GPU con otra arquitectura ni con versiones de CUDA distintas sin recompilar.
- No se documentan los datos de entrenamiento ni las capacidades multilingües fuera de zh-TW e inglés; el soporte de otros idiomas es una incógnita.
- El sesgo `--zh-tw-bias -3.0` y los filtros CJK están pensados para chino tradicional y pueden penalizar la generación en otros registros o variedades del chino.
- Riesgo de alucinación: no se publican evaluaciones de fiabilidad; las métricas de `DIAG MEAN` son de velocidad, no de calidad de respuesta.
- La licencia MIT del repositorio cubre el paquete de despliegue; la licencia de los pesos originales y de los borradores DFlash2/EAGLE-3 debe verificarse por separado antes de uso comercial.
- Los parches afectan a la salida del servidor (SSE, `think_guard`, `/v1/tokenize`): fallos en la aplicación del parche pueden truncar respuestas estructuradas.
- No hay cifras de latencia p99 ni de estabilidad en sesiones de muy larga duración; las mediciones son de ejecuciones puntuales con 10 preguntas por variante.

## Enlaces

- Hugging Face: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-spark-cu-v12-DGX-Spark
- GitHub Fork v12.1.0-heretic-visfix-cjk: https://github.com/momokokong/spark.cu/tree/v12.1.0-heretic-visfix-cjk
- Drafter DFlash2-zhTW-v2 / soup70-v13: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-DFlash2-zhTW-v2
- Drafter EAGLE-3 zh-TW de 3 taps: https://huggingface.co/momokokong/NemoChonk-Nano-95B-Heretic-EAGLE3-3Tap-zhTW
- Upstream `andginja/spark.cu`: https://github.com/andginja/spark.cu
- Release v12.1.0 de upstream: https://github.com/andginja/spark.cu/releases/tag/v12.1.0
