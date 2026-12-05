# keptn/nemotron-3.5-bolt-74b-a9b-iq8r

## Resumen

Nemotron 3.5 Bolt 74B-A9B IQ8R es una cuantizacion de 8 bits del modelo multimodal NVIDIA Nemotron 3.5 Bolt 74B-A9B, empaquetada en un unico fichero de 73,73 GiB para el motor de inferencia radiance sobre GPUs AMD RDNA4. La publica el usuario keptn, no NVIDIA, y su proposito es hacer ejecutable un modelo de 74.000 millones de parametros con arquitectura MoE (9.000 millones activos) en dos tarjetas de 32 GB de VRAM, algo imposible con los pesos en BF16.

La relevancia de esta ficha es doble: por un lado documenta una ruta de despliegue practica para hardware AMD de consumo y estacion de trabajo (RDNA4, ROCm), un ecosistema tradicionalmente peor cubierto que CUDA; por otro, cuantiza un modelo con vision (torre RADIO), contexto de 262.144 tokens y decodificacion especulativa mediante el drafter LiLiCorr de NVIDIA, con una perdida de calidad medida muy contenida frente al original en BF16.

El modelo base esta post-entrenado a partir de Nemotron 3.5 Super VL 120B-A12B. Esta version (1.1, de 2026-11-16) sustituye el block FP8 de la version 1.0 por expertos en entero de 8 bits rotados y capas lineales IQ8R, y requiere radiance 2.2.0 o superior. No es un modelo nuevo: es un artefacto de cuantizacion y empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y torre de vision RADIO; modelo base NVIDIA Nemotron 3.5 Bolt |
| Parametros totales | 74B (aproximado por el nombre del modelo) |
| Parametros activos | 9B (aproximado por el nombre del modelo) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos en entero de 8 bits rotado con una escala por cada 128 pesos; resto de capas lineales IQ8R (entero de 8 bits rotado, una escala de 8 bits por cada 256 pesos bajo una escala por fila); KV cache en bf16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement 1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Fichero `.rad` propietario del motor radiance (73,73 GiB); no compatible con safetensors, GGUF ni otros runners |
| Drafter especulativo | LiLiCorr de NVIDIA, 7 tokens de borrador |
| Entradas | Texto e imagen |
| Tamano del repo | 157,4 GB |
| Descargas | 124 |
| Fecha de creacion | 2026-10-31 |
| Ultima actualizacion | 2026-11-23 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 74B de parametros totales de los que se activan aproximadamente 9B por token, lo que reduce el coste de computo por token frente a un denso del mismo tamano. Incorpora una torre de vision RADIO para entrada de imagenes y un drafter LiLiCorr de NVIDIA para decodificacion especulativa, entrenado sobre bloques de 8 tokens. El modelo base procede de un post-entrenamiento sobre Nemotron 3.5 Super VL 120B-A12B; no se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO.

Esta publicacion no reentrena nada: convierte los pesos BF16 a formatos enteros de 8 bits con rotaciones (rotated INT8 para expertos, IQ8R para el resto de capas lineales) y los empaqueta en un unico fichero para radiance. La innovacion tecnica relevante es la combinacion de cuantizacion de 8 bits con decodificacion especulativa de 7 tokens y un esquema de placement `expert_tiered` que mantiene parte de los expertos en memoria de host, lo que permite ejecutar el modelo con dos GPUs de 32 GB y 40 GiB de RAM de sistema.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Procesamiento de imagenes (pipeline `image-text-to-text`), con torre de vision RADIO integrada.
- Modo de razonamiento explicito (thinking) desactivable por peticion mediante `chat_template_kwargs`; desactivado por defecto.
- Decodificacion especulativa con el drafter LiLiCorr para acelerar la generacion.
- Contexto largo de hasta 262.144 tokens, con pooling de KV configurable para 2, 4 u 8 secuencias.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Entrada de audio y video: mencionada en la model card como pendiente de medicion; no confirmada.

## Casos de uso

- Despliegue de un MoE de 74B en hardware AMD RDNA4: el fichero permite arrancar el modelo en dos Radeon AI PRO R9700 (32 GB cada una) con 40 GiB de RAM de host, una configuracion viable en estaciones de trabajo ROCm sin GPUs de datacenter.
- Analisis de documentos largos con imagen: con 262.144 tokens de contexto se pueden procesar informes, contratos o expedientes completos junto con sus figuras y tablas en una sola peticion.
- Asistentes conversacionales de contexto amplio: el pool de KV permite 2 secuencias a 262.144 tokens o 8 secuencias a aproximadamente 956.176 tokens compartidos, adecuado para atencion al cliente con historial largo.
- Generacion de texto en produccion con latencia controlada: 100 tokens/s por stream en decodificacion y 3.510 tokens/s de prefill a 24k tokens en dos tarjetas, suficiente para APIs internas de resumen y redaccion.
- Procesamiento batch de imagenes con descripcion textual: catalogacion de imagenes, extraccion de texto de capturas o generacion de pies de foto en pipelines por lotes.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de 8 bits para medir la degradacion frente al BF16 original con `--kld-ref` de radiance, util en equipos que calibran sus propias cuantizaciones.
- Investigacion sobre decodificacion especulativa: permite medir la tasa de aceptacion del drafter LiLiCorr (20-75 % segun tipo de texto) en cargas reales sobre ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de fidelidad frente al BF16 original sobre 80 preguntas de MT-Bench (ambos turnos, 41.586 tokens de respuesta):

| Metrica | Este fichero (v1.1) | v1.0 (FP8) | w4a8 | iq2-nvidia |
|---|---|---|---|---|
| KL media | 0,00122 | 0,00301 | 0,00399 | 0,0416 |
| KL percentil 99 | 0,0163 | 0,0361 | 0,0479 | 0,468 |
| Token top identico | 99,0 % | 98,4 % | 98,1 % | 94,2 % |
| Ratio de perplejidad | x1,000 | x1,000 | x1,000 | x1,017 |

Rendimiento medido en dos Radeon AI PRO R9700 a 300 W, radiance 2.1.0 con PR #389, KV bf16, 7 tokens de borrador, thinking desactivado, BetterBench 0.6.1, temperatura 0,7:

| Metrica | 2 tarjetas |
|---|---|
| Decodificacion, un stream | 100,0 tokens/s (mediana) |
| Prefill a 24k tokens | 3.510 tokens/s |
| 4 streams, total | 82 tokens/s |

## Requisitos de hardware

- VRAM: dos GPUs de 32 GB como minimo (probado en Radeon AI PRO R9700); el fichero ocupa 73,73 GiB y parte de los expertos reside en RAM de host.
- RAM de host: 40 GiB libres con `host-pool-mib: 40960` en dos tarjetas (20 GiB por tarjeta).
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4) es la unica configuracion probada; no hay mediciones en una ni en cuatro tarjetas.
- GPU de consumo: no cabe en una GPU consumer de 24 GB (RTX 4090) ni en soluciones de una sola tarjeta de 32 GB segun los datos disponibles; no hay soporte documentado para CUDA.
- Software: radiance 2.2.0 o superior, imagen Docker `stilldeadcode/radiance:2.2.0`, ROCm sobre AMD RDNA4.
- Opciones de despliegue: exclusivamente el motor radiance; no hay ficheros GGUF, safetensors ni soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 100 tokens/s por stream en decodificacion; 3.510 tokens/s de prefill a 24k; 82 tokens/s agregados con 4 streams (menos que un solo stream). Mediciones con `max-model-len: 65536`.
- Memoria de contexto: con `max-model-len: 262144` y KV bf16, el pool admite 524.288 tokens con 2 secuencias, 1.048.576 con 4 y 956.176 con 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| keptn/nemotron-3.5-bolt-74b-a9b-iq8r | 74B totales / 9B activos | 262.144 | `.rad` (INT8/IQ8R) | 2x RDNA4 32 GB | OpenMDW 1.1 |
| keptn/nemotron-3.5-bolt-74b-a9b-w4a8 | 74B totales / 9B activos | no disponible | `.rad` (W4A8) | no disponible | OpenMDW 1.1 |
| keptn/nemotron-3.5-bolt-74b-iq2-nvidia | 74B totales / 9B activos | no disponible | `.rad` (IQ2) | no disponible | OpenMDW 1.1 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B totales / 9B activos | 262.144 | safetensors BF16 | GPUs de datacenter | OpenMDW 1.1 |

Las tres cuantizaciones de keptn comparten modelo base y difieren en fidelidad y huella: IQ8R es la mas fiel (KL media 0,00122) y la mas pesada; IQ2 es la mas ligera y la mas degradada (KL media 0,0416, 94,2 % de coincidencia en el token top). No hay datos de benchmarks de tareas para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Dependencia total del motor radiance: el fichero `.rad` no es portable a vLLM, llama.cpp, Ollama, TGI ni transformers; sin radiance 2.2.0 o superior el artefacto es inutilizable.
- Compatibilidad de version: radiance 1.17.0 y anteriores no pueden cargar la version 1.1; deben usar la revision `v1.0`, que es block FP8.
- Cobertura de hardware muy limitada: solo se ha probado en dos Radeon AI PRO R9700; una y cuatro tarjetas no estan medidas y no hay soporte documentado para NVIDIA.
- Requiere 40 GiB de RAM de host adicionales a la VRAM, lo que descarta equipos con menos memoria de sistema.
- El rendimiento multi-stream es pobre: 4 streams rinden 82 tokens/s en total, menos que un unico stream a 100 tokens/s.
- Las metricas de velocidad se tomaron con `max-model-len: 65536` y las de memoria con 262.144; no se midieron conjuntamente.
- La tasa de aceptacion del drafter varia entre el 20 % y el 75 % segun el tipo de texto (menor en prosa, mayor en JSON), por lo que la aceleracion no es uniforme.
- Imagenes, audio y video no estan medidos; solo se confirma que el modelo arranca, responde y lee una imagen en radiance 2.2.0.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la informacion disponible.
- La licencia OpenMDW 1.1 aparece como `other` en Hugging Face; conviene revisar el texto completo antes de un uso comercial.
- Repositorio con solo 124 descargas y 0 likes: ecosistema de usuarios muy reducido y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-iq8r
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Cuantizacion W4A8: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-w4a8
- Cuantizacion IQ2: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-iq2-nvidia
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- Pull request #389 de radiance: https://codeberg.org/StillDeadcode/radiance/pulls/389
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
