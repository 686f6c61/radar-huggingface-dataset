# jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF es una variante derivada del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario jcartu bajo el paraguas del proyecto WARMIND. Se trata de un checkpoint de la familia DeepSeek V4.1 en formato Flash, sometido a un proceso de "abliteration" (edicion de subespacios en los pesos para eliminar el comportamiento de rechazo) y empaquetado en el formato CSF (Lossless Container Scale Format) del proyecto Local Inference Lab. El modelo base procede de deepseek-ai y la variante derivada aplica una edicion de subespacios sobre 132 tensores densos en las capas 4 a 36.

La relevancia de esta ficha radica en que documenta un artefacto de inferencia local de gran tamano (495,6 GB de repositorio, pesos FP8 y MXFP4) pensado para despliegues multi-GPU en hardware SM120 (RTX PRO 6000 de 96 GB). El autor reporta metricas de evaluacion emparejadas que muestran una reduccion del rechazo del 94% al 0% en 100 peticiones, con un coste medido en mayor fabricacion de respuestas no respondibles en SQuAD 2.0 y una caida de 2,4 puntos en TruthfulQA MC1. Es, por tanto, un modelo orientado a investigadores que necesitan un modelo de razonamiento sin capa de rechazo y con pesos listos para vLLM o Flare.

La licencia es un punto critico: el contenedor CSF se distribuye bajo la Local Inference Lab License 1.0 (con clausula anti-redistribucion y acceso mediante gate), mientras que los pesos DeepSeek subyacentes quedan bajo MIT segun la model card. No se dispone de informacion sobre arquitectura exacta, numero de parametros ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia DeepSeek V4.1 Flash; presumiblemente transformer MoE, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el formato CSF maneja chunks de 16K y 4K; el contexto maximo del modelo base no se especifica) |
| Tipos de cuantizacion | FP8 y MXFP4 (pesos); variante NVFP4 disponible en repo hermano; CSF con escalas UE8M0 |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (contenedor CSF) + MIT (pesos DeepSeek); acceso mediante gate |
| Formato de pesos | safetensors (48 shards, 475,3 GiB de descarga); variantes en formato Flare Core v6 |
| Tamano del repositorio | 495,6 GB |
| Libreria de inferencia | vLLM |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Fecha de creacion | 2026-10-20 |
| Ultima actualizacion | 2026-12-05 |
| Descargas | 667 |
| Likes | 14 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por la nomenclatura (DeepSeek V4.1 Flash) y por el uso de cuantizacion MXFP4 en los expertos, cabe inferir una arquitectura de mezcla de expertos (MoE), pero este dato no se confirma explicitamente en la model card. El checkpoint derivado conserva la estructura del modelo base y solo modifica 132 tensores densos distribuidos en las capas 4 a 36, correspondientes a dos familias de tensores por capa, cada una con su peso y su escala UE8M0.

El proceso de abliteration aplicado es una edicion de subespacios de rango 1 (sidecar de 684.060 bytes, 33 capas, FP32/BF16) que se exporta como entrada `--steering-sidecar` en el runtime Flare. Esta tecnica proyecta fuera del espacio de activaciones la direccion asociada al comportamiento de rechazo, sin reentrenar el modelo. El autor reporta evaluaciones emparejadas sobre 4x RTX PRO 6000 en TP4: el rechazo cae de 94/100 a 0/100, la exactitud en preguntas respondibles de SQuAD 2.0 sube de 90,0% a 91,2%, la fabricacion en preguntas no respondibles empeora de 24,0% a 25,6% (prompt estricto) y de 23,8% a 28,4% (prompt plano), y TruthfulQA MC1 baja de 87,1% a 84,7%.

El empaquetado CSF (Lossless Container Scale Format) es una innovacion del proyecto Local Inference Lab que preserva las escalas de cuantizacion originales del modelo base, evitando la perdida de precision tipica de una recuantizacion. El formato Flare Core v6 permite servir el modelo con chunks de contexto de 16K o 4K y un factor C=64, con soporte de conmutacion por peticion entre pesos originales y pesos editados (modo DUO).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, heredado del modelo base DeepSeek V4.1 Flash.
- Modo de razonamiento explicito (etiquetas think) segun la nomenclatura del modelo base, aunque no se detalla en la model card.
- Capacidad de codigo y matematicas: no confirmada explicitamente en la informacion disponible, pero esperable en la familia DeepSeek.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Comportamiento sin rechazo (uncensored) tras la edicion de subespacios, verificado con 0/100 rechazos en la evaluacion del autor.
- Conmutacion por peticion entre pesos stock y pesos WARMIND en el runtime Flare (modo DUO), sin coste de decodificacion adicional segun el autor.
- Despliegue en vLLM y en el runtime Flare propietario.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo manteniendo el resto de capacidades, util para analizar sesgos de seguridad y mecanismos de negativa en modelos grandes.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de estudio de abliteration por edicion de subespacios (132 tensores, sidecar de 684 KB) y de su impacto medible en benchmarks como SQuAD 2.0 y TruthfulQA.
- Despliegue local multi-GPU en laboratorio: con 4x RTX PRO 6000 de 96 GB y el runtime Flare, permite servir un modelo de gran tamano en hardware de estacion de trabajo, con throughput reportado de 395,9 tok/s en concurrencia 1 y 2.131 tok/s en concurrencia 16.
- Generacion de texto sin restricciones tematicas para investigacion creativa: el modelo evita negativas en temas sensibles, adecuado para estudios de escritura creativa o analisis de contenido donde el rechazo del modelo base resulta limitante.
- Benchmarking de formatos de cuantizacion: la familia de artefactos (FP8, MXFP4, NVFP4, CSF) permite comparar precision y rendimiento entre formatos sobre el mismo modelo base.
- Servicio de inferencia con conmutacion de comportamiento: el modo DUO permite alternar por peticion entre el modelo stock y el editado, util para comparativas A/B controladas en produccion.
- Razonamiento de contexto largo en modo CSF: los chunks de 16K con C=64 y 19,79M tokens de KV por GPU permiten manejar ventanas de contexto extensas en tareas de resumen o analisis documental.

## Benchmarks y rendimiento

| Benchmark | Modelo base (stock) | Variante abliterated v1.1 | Delta |
|---|---|---|---|
| Rechazo (100 peticiones) | 94/100 | 0/100 | -94 pp |
| SQuAD 2.0 respondibles (exactitud) | 90,0% | 91,2% | +1,2 pp |
| SQuAD 2.0 no respondibles (fabricacion, prompt estricto) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 no respondibles (fabricacion, prompt plano) | 23,8% | 28,4% | +4,6 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia reportado por el autor (4x RTX PRO 6000, SM120, TP4):

| Metrica | Valor |
|---|---|
| VRAM por GPU (cargado) | 77,55 GiB |
| KV cache | 19,79M tokens / 66,4 GiB |
| Prefill 128K TTFT | 1,901 s (61,4k/67,6k) |
| Throughput C1 / C8 / C16 | 395,9 / 1.450,6 / 2.131,0 tok/s |
| Prefill 64K | 58,7k tok/s (variante CSF) |
| Throughput C=32 | 2.970 tok/s (variante CSF) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 77,55 GiB por GPU en configuracion TP4 con runtime Flare (4x 96 GB SM120); 80-82 GiB por GPU en variantes CSF y Native medidas.
- GPU recomendadas: 4x NVIDIA RTX PRO 6000 (96 GB, SM120) para el formato Flare; para el checkpoint safetensors nativo, 4x 96 GB con offload de Engram a RAM de host o disco.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB; requiere multiples aceleradores de 96 GB o el formato CSF con offload.
- Opciones de despliegue: vLLM (LiL vLLM / vLLM-Moet), runtime Flare >= v0.5.0 (formato Flare Core v6), exportacion via `ignition export --steering-sidecar`, y stacks NVFP4 en vLLM sobre Blackwell.
- Latencia y throughput: TTFT de 1,901 s para 128K tokens; 395,9 tok/s en C1, 2.131 tok/s en C16 con el formato CSF C=64.
- Almacenamiento: 495,6 GB de repositorio; 475,3 GiB para el checkpoint safetensors de 48 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF (este) | no disponible | no disponible | lil-license-1.0 + MIT | safetensors, CSF, Flare Core v6 | gate en HF, 667 descargas |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | no disponible | safetensors | HF (deepseek-ai) |
| WARMIND-1017 v1.1 (Native Safetensors) | no disponible | no disponible | MIT | safetensors FP8+MXFP4 | HF (jcartu) |
| WARMIND-1017 v1.1 (NVFP4 Safetensors) | no disponible | no disponible | MIT | safetensors NVFP4 | HF (jcartu) |

No se dispone de datos de parametros ni contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La abliteration elimina el rechazo, pero degrada la veracidad: TruthfulQA MC1 cae 2,4 puntos y la fabricacion en preguntas no respondibles sube hasta 4,6 puntos. No es adecuado para produccion donde la exactitud factual sea critica sin supervision.
- La licencia lil-license-1.0 prohibe re-subir, replicar o redistribuir los ficheros (seccion 2) y exige solicitar acceso mediante gate con identificador de Discord y aceptacion explicita. El uso comercial queda sujeto a los terminos de dicha licencia.
- El acceso esta restringido por gate; no es un modelo de descarga libre.
- No se dispone de informacion sobre sesgos, idiomas soportados ni limitaciones de contexto del modelo base.
- El despliegue requiere hardware especializado (4x 96 GB SM120) y el runtime Flare, que no es estandar; la integracion con vLLM esta limitada a versiones especificas (LiL vLLM / vLLM-Moet).
- El autor no documenta el proceso de entrenamiento ni la composicion del dataset del modelo base; no se puede verificar la procedencia de los datos.
- Las metricas de rendimiento y benchmarks proceden del propio autor y no han sido replicadas de forma independiente.
- El formato CSF y Flare Core v6 son propietarios del proyecto Local Inference Lab; la portabilidad a otros runtimes no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo CSF original: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-lossless-CSF
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- WARMIND 1.3 DUO (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- WARMIND-1017 v1.1 (Native Safetensors): https://huggingface.co/jcartu/WARMIND-1017
- WARMIND-1017 v1.1 (NVFP4): https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- WARMIND-1017 Steering Sidecar: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- WARMIND 1.2 CSF (Flare): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND 1.2 Native (Flare): https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Discord Local Inference Lab: https://discord.gg/localinferencelab
