# jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF es un conjunto de builds GGUF cuantizados en ultra-bajo bit de DeepSeek-V4.1-Flash-1214, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek y publicado en Hugging Face. El autor de la conversión y del post-entrenamiento es el usuario `jdziat`, que distribuye el modelo bajo licencia MIT con soporte para inglés y chino.

El modelo base tiene 499.422.659.410 parámetros totales según los metadatos del Hub, con una arquitectura de 40 capas, dimensión oculta `H=5120`, dimensión intermedia `I=2304`, un MoE sin podar de 384 expertos con top-6, memoria Engram de 196.6B en las capas 1 y 14, CSA2, mHC de una sola pasada y MTP DSpark alineado. El repositorio ocupa 1348.5 GB y se distribuye en cuatro subdirectorios de variantes cuantizadas que van de 240.00 GiB a 387.97 GiB.

Su relevancia radica en que demuestra que un modelo de casi 500B parámetros puede comprimirse a formatos de 2 bits (QTIP) y 4 bits (FLUTE) manteniendo una fracción muy alta del rendimiento en benchmarks de código: la variante QTIP2 de 282.91 GiB conserva el 91.7% de LiveCodeBench v6 respecto a la referencia MXFP4 de 387.97 GiB. Requiere el runtime Newt, ya que `llama.cpp` upstream no soporta estos formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=5120, I=2304, 384 expertos top-6, CSA2, mHC, Engram, DSpark MTP) |
| Parametros totales | 499.422.659.410 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65536 tokens (valor usado en los ejemplos de despliegue; el modelo base se evalua en 32K) |
| Tipos de cuantizacion | QTIP 2-bit, FLUTE 4-bit, MXFP4, Q8_0 (densos), Q4_K y Q2_K (Engram), SpQR, KBVQ, Super-Expert (SE4) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (shards divididos por variante) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos sin podar y enrutamiento top-6. Incorpora mecanismos propietarios de DeepSeek: memoria Engram de 196.6B parámetros en las capas 1 y 14, atención CSA2, mHC de una sola pasada y un modulo MTP DSpark alineado para decodificacion especulativa. El pipeline de post-entrenamiento descrito incluye SFT con EP=8, DQ-OPD/EOPD, RLVR online con DAPO, WiSE-FT y el MTP DSpark alineado. En la etapa de calibracion EBSS con 128 secuencias multi-dominio se comprobo que podar de 384 a 256 expertos superaba el umbral KL de 0.08 (0.1483), por lo que se conservaron los 384 expertos y se mantuvieron las capas sensibles [0, 1, 14, 39] en MXFP4 nativo.

La etapa de SFT con EP=8 y DQ-OPD/EOPD duro 400 pasos sobre 7,921 filas de entrenamiento que cubren codigo multilingue, depuracion, tool calling DSML de 6 modos y replay general, con CautiousFP32MasterAdamW, schedule WSD-S, regularizacion KL K3 y un boost de 3.0x en el token de parada; la perplejidad de holdout bajo de forma monotona de 1.7919 a 1.7753. Las variantes cuantizadas aplican tecnicas de "healing" (QTIP 2-bit con SE4, KBVQ y SpQR al 0.2%) para recuperar calidad tras la compresion agresiva.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas de codigo: los benchmarks publicados se centran en LiveCodeBench v6, HumanEval, HumanEval+ y MBPP/MBPP+.
- Tool calling / function calling en 6 modos DSML.
- Soporte de agentes y razonamiento multi-paso mediante el modo "think" (etiquetas think) y el parametro `--think-branch-penalty` del runtime.
- Decodificacion especulativa nativa via MTP DSpark alineado.
- Capacidades de depuracion de codigo y generacion multilingue segun el pipeline de SFT.
- No se documentan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 89.71% en LiveCodeBench v6 en la variante MXFP4 y 82.29% en la variante QTIP2 de 2 bits, por lo que puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests y revision de parches con calidad cercana a la referencia a un coste de memoria mucho menor.
- Asistentes de programacion con tool calling: el soporte de 6 modos DSML permite conectar el modelo a herramientas externas (ejecucion de codigo, busqueda, APIs) en flujos agente multi-paso.
- Despliegue en hardware de consumo de gama alta: la variante QTIP2-Engram-Q4_K de 282.91 GiB cabe en 3 nodos de 128 GB Strix Halo (94.3 GiB por nodo) o en 4 GPUs de 96 GB, lo que permite servir un modelo de ~500B en infraestructura no-datacenter.
- Atencion al cliente y conversacion multi-turno: con 65536 tokens de contexto en los ejemplos de despliegue, el modelo puede mantener conversaciones largas con historial extenso en ingles y chino.
- Razonamiento con modo think: el parametro `--think-branch-penalty 0.35` permite controlar la ramificacion de razonamiento en tareas de matematicas y logica.
- Long-context en entornos con VRAM limitada: la variante QTIP2-Engram-Q2_K (240.00 GiB, 80.0 GiB por nodo en 3 nodos) maximiza el headroom de KV cache para despliegues de contexto largo.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye cuatro variantes (QTIP2 Q4_K, QTIP2 Q2_K, FLUTE4 Q2_K, MXFP4 Q4_K) que permiten estudiar la degradacion de calidad por nivel de compresion.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1, greedy, 32K, benchmarks publicos de codigo):

| Benchmark | MXFP4 (387.97 GiB) | QTIP2 Q4_K (282.91 GiB) |
|---|---|---|
| LiveCodeBench v6 | 89.71% (157/175) | 82.29% |
| LCB v6 Easy | 100.0% | 100.0% |
| LCB v6 Medium | 92.31% | 88.46% |
| LCB v6 Hard | 82.50% | 68.75% |
| HumanEval | 95.10% | 93.90% |
| HumanEval+ | 90.90% | 88.41% |
| MBPP | 92.10% | 89.95% |
| MBPP+ | 78.60% | 76.98% |

La variante QTIP2 retiene el 91.7% de LiveCodeBench v6 y el 97-99% de EvalPlus respecto a la referencia MXFP4. No se han publicado resultados de benchmarks para las variantes FLUTE4-Engram-Q2_K ni QTIP2-Engram-Q2_K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada por variante: QTIP2-Engram-Q2_K 240.00 GiB (80.0 GiB por nodo en 3 nodos Strix Halo), QTIP2-Engram-Q4_K 282.91 GiB (94.3 GiB por nodo en 3 nodos, ~33.7 GiB libres), FLUTE4-Engram-Q2_K 345.05 GiB, MXFP4-Engram-Q4_K 387.97 GiB.
- GPU recomendadas: 4x 96 GB (por ejemplo A100 80GB no cabe en una sola; se necesitan 4x 96 GB o 512 GB de host), 4x 128 GB de memoria unificada, o 3x 128 GB Strix Halo para la variante QTIP2.
- No cabe en GPU de consumo individual (RTX 4090 de 24 GB): el modelo minimo ocupa 240 GiB.
- Opciones de despliegue: runtime Newt (`newt`, `llama-cli`, `llama-server`, `llama-tp-worker`) con soporte para Linux x86_64/aarch64 (CPU/CUDA/ROCm/Vulkan), macOS arm64 Metal y Windows x64 Vulkan. `llama.cpp` upstream no soporta estos formatos.
- Paralelismo tensorial distribuido: soporte de 3 nodos via `--tp 3 --tp-rank` sobre USB4 o Ethernet.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 499.422.659.410 | no disponible | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF (este) | 499.422.659.410 | 65536 (ejemplos de despliegue) | MIT | Hugging Face (jdziat), 4 variantes GGUF |
| Otros modelos de ~500B MoE | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base frente a sus cuantizaciones.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se documenta cobertura de otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados se limitan a tareas de codigo.
- La licencia MIT permite uso comercial, pero el runtime Newt y los formatos propietarios (QTIP, FLUTE, Engram, CSA2, DSpark MTP) no son compatibles con `llama.cpp` upstream, lo que limita la portabilidad.
- Los requisitos de memoria (minimo 240 GiB) excluyen el despliegue en una unica GPU de consumo; el despliegue en 3 nodos Strix Halo requiere configuracion de paralelismo tensorial distribuido.
- La variante QTIP2 de 2 bits degrada el rendimiento en LiveCodeBench Hard de 82.50% a 68.75%, una caida notable en tareas dificiles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados declarados.
- El modelo se publica como finetune del base con pipeline de post-entrenamiento propio del autor; la reproducibilidad de las etapas DQ-OPD/EOPD y DAPO RLVR no esta detallada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Newt: https://github.com/jdziat/newt
- Releases de Newt: https://github.com/jdziat/newt/releases
