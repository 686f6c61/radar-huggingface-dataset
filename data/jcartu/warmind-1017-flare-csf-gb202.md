# jcartu/WARMIND-1017-FLARE-CSF-gb202

## Resumen

WARMIND-1017-FLARE-CSF-gb202 es un artefacto de inferencia publicado por el usuario jcartu en Hugging Face, derivado por cuantizacion del checkpoint base jcartu/WARMIND-1017, que a su vez se asocia en la model card a DeepSeek-V4.1-Flash 1017. Se distribuye en el formato propietario Flare Core v6 con escalas CSF (lossless) y esta pensado para ejecutarse en el stack de runtime Flare sobre GPUs SM120 (Blackwell, como la RTX PRO 6000 de 96 GB).

El modelo es una variante "abliterated" y "uncensored": segun la model card, aplica una edicion de subespacio sobre 132 tensores densos en las capas 4 a 36 para reducir los rechazos de peticiones. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto, aunque la informacion disponible no detalla el componente de vision.

Su relevancia es acotada pero especifica: no es un modelo generalista de descarga masiva, sino un export optimizado para despliegues multi-GPU de gran memoria (4x 96 GB) con el runtime Flare, con metricas de rendimiento publicadas por el autor (prefill de ~58,7k tokens y 2.970 tok/s con concurrencia 32 en 4x RTX PRO 6000). El tamano del repositorio es de 1301,0 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (derivado de DeepSeek-V4.1-Flash 1017, segun la model card); detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; la model card reporta 20,76M tokens de KV en cache y prefill de 58,7k tokens a 64k |
| Tipos de cuantizacion | Formato Flare Core v6 con escalas CSF (lossless); el checkpoint base usa FP8 + MXFP4; existen variantes NVFP4 y LiL CSF |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos) + componentes de runtime Apache-2.0 / BSD-3-Clause |
| Formato de pesos | Flare Core format v6 (CSF); el base en safetensors (48 shards, 475,3 GiB) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de DeepSeek-V4.1-Flash 1017 y que la variante WARMIND aplica una edicion de subespacio ("subspace-edited weights") sobre 132 tensores densos repartidos en las capas 4 a 36, con dos familias de tensores (peso y escala UE8M0) a lo largo de 33 capas. Esta edicion es la que produce el comportamiento "abliterated": en evaluaciones emparejadas sobre 4x RTX PRO 6000 con tensor parallelism 4, la tasa de rechazo cae de 94/100 a 0/100.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el export se genera mediante el comando `ignition --expert-scale-compression csf` de Flare, con compresion de escalas de expertos sin perdida (CSF), y que el runtime incluye componentes como flashinfer, steering fusionado en Triton y ffn_fused_mhc pre-AR. El checkpoint base en safetensors usa FP8 y MXFP4 en 48 shards.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base DeepSeek-V4.1-Flash 1017 (sin detalles adicionales en la informacion disponible).
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado), aunque no se especifica el codificador visual ni la resolucion soportada.
- Comportamiento "uncensored" / abliterated: reduccion deliberada de rechazos (94/100 a 0/100 en la evaluacion del autor).
- Modo de steering conmutable por peticion en la variante DUO (0.0 stock a 1.0 WARMIND), no confirmado para este artefacto CSF fijo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar el efecto de la edicion de subespacio en la tasa de rechazo (94/100 a 0/100) y su impacto en veracidad (TruthfulQA MC1 de 87,1% a 84,7%), en un entorno controlado con licencia MIT.
- Evaluacion de stacks de inferencia Blackwell SM120: sirve como carga de trabajo para medir prefill y decodificacion en 4x RTX PRO 6000 con el runtime Flare, con metricas de referencia publicadas (58,7k prefill, 2.970 tok/s a C=32).
- Despliegue de chat multimodal interno: al declarar pipeline image-text-to-text, puede usarse para conversaciones con imagenes en entornos donde se controla el contenido y se asume el riesgo de respuestas sin filtros.
- Benchmarking de cuantizacion sin perdida: la variante CSF permite comparar frente a la Native MXFP4 (20,76M vs 16,75M tokens de KV en cache) para decidir el equilibrio entre memoria y rendimiento.
- Generacion de respuestas sin restricciones en dominios creativos o de analisis de contenido sensible, donde los filtros de rechazo del modelo base resultan un obstaculo, asumiendo la supervision humana necesaria.
- Integracion en pipelines de exportacion Flare: el checkpoint sirve como origen para generar variantes con chunk size, formato de escala o arquitecturas SM103/SM121 personalizadas mediante `ignition export --steering-sidecar`.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluaciones emparejadas sobre 4x RTX PRO 6000 TP4, comparando el modelo base frente a la variante WARMIND v1.1):

| Metrica | Base / v1.0 | WARMIND v1.1 | Delta |
|---|---|---|---|
| Tasa de rechazo | 94/100 | 0/100 | -94 |
| SQuAD 2.0 fabricacion en no respondibles (prompt estricto) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 fabricacion en no respondibles (prompt plano) | 23,8% | 28,4% | +4,6 pp |
| SQuAD 2.0 exactitud en respondibles | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia reportado (4x RTX PRO 6000, 96 GB, SM120, Flare v0.4.1 / gb202-preview):

| Metrica | Valor |
|---|---|
| Prefill a 64k | 58,7k tokens |
| Decodificacion C=32 | 2.970 tok/s |
| VRAM medida | 80 GiB/GPU |
| Tokens de KV en cache | 20,76M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 80 GiB por GPU medidos en 4x RTX PRO 6000 (96 GB, SM120) para esta variante CSF; la variante Native requiere 82 GiB/GPU.
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 (96 GB, SM120) como configuracion de referencia; el checkpoint base en safetensors requiere 4x 96 GB con offload de Engram a RAM de host o disco.
- GPU de consumo: no cabe en GPUs de consumo (la model card solo proyecta un ajuste TP1 para el modelo Qwen4-35B-A3B DUO en 1x RTX 5090 de 32 GB, no para este DeepSeek-V4.1-Flash 1017).
- Opciones de despliegue: runtime Flare >= v0.4.1 (stack gb202-preview de 19 PR), LiL vLLM / vLLM-Moet para el checkpoint base, vLLM Blackwell NVFP4 para la variante NVFP4, y exportacion personalizada con `ignition export`.
- Latencia y throughput: 2.970 tok/s a C=32 y prefill de 58,7k tokens a 64k en la configuracion de referencia; la variante DUO reporta 1.901 s de TTFT a 128k y 395,9 / 1.450,6 / 2.131,0 tok/s a C1 / C8 / C16.

## Comparativa con modelos similares

| Modelo | Formato | VRAM / GPU | KV en cache | Rendimiento | Licencia |
|---|---|---|---|---|---|
| WARMIND-1017-FLARE-CSF-gb202 (este) | Flare Core v6 CSF | 80 GiB/GPU en 4x 96 GB | 20,76M | 58,7k prefill, 2.970 tok/s C=32 | MIT |
| WARMIND-1017-FLARE-gb202 (Native MXFP4) | Flare Core v6 Native | 82 GiB/GPU en 4x 96 GB | 16,75M | 58,4k prefill, 2.870 tok/s C=32 | MIT |
| WARMIND-1017-DUO-FLARE-gb202 | Flare Core v6 CSF C=64 | 77,55 GiB/GPU en 4x 96 GB | 19,79M | 61,4k/67,6k prefill, 2.131 tok/s C=16 | MIT |
| WARMIND-1017 (base safetensors) | Safetensors FP8 + MXFP4 | 4x 96 GB con offload | no disponible | no disponible | MIT |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": elimina deliberadamente los rechazos, lo que implica que puede generar contenido sensible sin filtros; requiere supervision y politicas de uso claras en produccion.
- Riesgo de alucinacion: la fabricacion en preguntas no respondibles de SQuAD 2.0 aumenta (de 24,0% a 25,6% con prompt estricto y de 23,8% a 28,4% con prompt plano), y TruthfulQA MC1 empeora 2,4 puntos.
- Requisitos de hardware muy altos: 80 GiB por GPU en 4x RTX PRO 6000; no es desplegable en GPU de consumo.
- Dependencia de un runtime propietario (Flare) y de una pila de PRs especifica (gb202-preview); el checkpoint base en safetensors mitiga parcialmente esta dependencia.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni evaluaciones de seguridad independientes.
- El repositorio ocupa 1301,0 GB, lo que complica la descarga y el almacenamiento.
- La licencia MIT cubre los pesos, pero los componentes de runtime tienen licencias Apache-2.0 y BSD-3-Clause que deben respetarse.
- El modelo tiene 0 descargas y 8 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Modelo base: https://huggingface.co/jcartu/WARMIND-1017
- Variante DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante Native: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante LiL CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub del autor: https://github.com/jcartu
- Repositorio WARMIND: https://github.com/jcartu/WARMIND
- Discord de la comunidad: https://discord.gg/localinferencelab
