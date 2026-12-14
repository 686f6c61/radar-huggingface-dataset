# jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF es una variante derivada del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario jcartu dentro del ecosistema WARMIND y del Local Inference Lab. El modelo base es un transformer de tipo MoE (mezcla de expertos) desarrollado por DeepSeek, y esta variante aplica una edicion por subespacios (abliteration) sobre 132 tensores densos de las capas 4 a 36 para eliminar el comportamiento de rechazo, ademas de empaquetar los pesos en un contenedor CSF (lossless) con cuantizacion MXFP4 y FP8.

El objetivo del autor es ofrecer una version sin censura ("uncensored") del modelo, manteniendo la fidelidad numerica de los pesos originales mediante compresion sin perdida, y optimizada para inferencia local en hardware SM120 (RTX PRO 6000). El repositorio ocupa 495,6 GB y esta pensado para su uso con vLLM y con el runtime propietario Flare del autor.

La relevancia de esta ficha es doble: por un lado documenta una practica creciente en la comunidad open source (modelos abliterated para eliminar restricciones de rechazo), y por otro ilustra el uso de tecnicas de compresion sin perdida y edicion de subespacios sobre modelos masivos. La licencia es restrictiva (LiL-1.0) y exige solicitud de acceso con gating, lo que limita su uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), pesos en FP8 + MXFP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE confirmada por tags y escalas MXFP4 por experto) |
| Longitud de contexto | no disponible en la model card (el runtime Flare reporta ventanas de 16K CSF y hasta 128K TTFT en benchmarks) |
| Tipos de cuantizacion | MXFP4 (escalas nativas), FP8, contenedor CSF lossless (16K-chunk, C=64) |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (Local Inference Lab License 1.0) para el contenedor CSF; MIT para los pesos DeepSeek segun la model card |
| Formato de pesos | safetensors (48 shards, 475,3 GiB de descarga), formato Flare Core v6 para el runtime |
| Tamano del repo | 495,6 GB |
| Libreria | vLLM |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer de mezcla de expertos (MoE) con pesos en FP8 y escalas MXFP4 por experto, segun se deduce de las etiquetas y de la estructura de shards del repositorio. La variante de jcartu aplica una edicion por subespacios sobre 132 tensores densos de las capas 4 a 36 (dos familias de tensores, cada una con peso y escala UE8M0, en 33 capas), una tecnica de abliteration que proyecta fuera del espacio de activaciones la direccion asociada al comportamiento de rechazo.

El autor reporta que esta edicion se realizo sobre los pesos "v1.1" verificados del modelo base y que el empaquetado CSF (Chunked Scale Format) es sin perdida: mantiene las escalas originales en lugar de recuantizar, lo que preserva la precision numerica. No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui. La innovacion tecnica destacable es el contenedor CSF con escalas sin perdida y la integracion con el runtime Flare, que permite conmutar por peticion entre el comportamiento "Stock" y el "WARMIND" sin coste adicional de decodificacion.

## Capacidades

- Generacion de texto y razonamiento: el modelo conserva las capacidades del DeepSeek-V4.1-Flash base, incluyendo razonamiento multi-paso (etiquetas think) y generacion de codigo.
- Codigo y matematicas: herencia del modelo base, orientado a tareas de programacion y resolucion de problemas.
- Tool calling / function calling: no confirmado explicitamente en la model card; se asume soporte por herencia del modelo base, pero no esta documentado en esta variante.
- Agentes y razonamiento multi-paso: el modelo base esta disenado para flujos agenticos; esta variante mantiene esa capacidad.
- Multilingue: no disponible (no se documentan idiomas en la model card).
- Modo sin censura: la abliteration elimina el comportamiento de rechazo (de 94/100 a 0/100 en las evaluaciones pareadas del autor), lo que permite respuestas sin restricciones de seguridad.
- Capacidades especiales: conmutacion por peticion entre pesos Stock y WARMIND mediante el runtime Flare; soporte de sidecar de steering para exportaciones personalizadas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando el comportamiento Stock (91/100 rechazos) frente al WARMIND (1/100 rechazos) en el mismo checkpoint, lo que facilita analisis controlados de refusal.
- Evaluacion de tecnicas de compresion sin perdida: el contenedor CSF permite medir el impacto de la cuantizacion MXFP4 y de las escalas sin perdida sobre la calidad, comparando con los pesos nativos en FP8.
- Desarrollo de pipelines de inferencia local de gran escala: con 4x RTX PRO 6000 (96 GB) y el runtime Flare, el modelo sirve peticiones con 19,79M tokens de KV y throughput de 395,9 tok/s en C1, adecuado para entornos de laboratorio.
- Generacion de codigo en entornos controlados: al heredar las capacidades del modelo base y eliminar rechazos, puede usarse en pipelines internos de CI/CD donde se requiere generacion sin filtros de seguridad, siempre que la licencia lo permita.
- Analisis de documentos largos: la ventana de contexto del runtime Flare (hasta 128K TTFT reportado) permite procesar documentos extensos en tareas de resumen o extraccion.
- Benchmarking de hardware SM120: el repositorio incluye mediciones de prefill y decodificacion en 4x RTX PRO 6000, util para validar configuraciones de GPU Blackwell en cargas MoE.
- Estudio de sesgos y robustez: la variante permite analizar como la edicion de subespacios afecta a metricas como TruthfulQA (87,1% a 84,7%) y SQuAD 2.0, relevante para investigacion sobre fidelidad factual.

## Benchmarks y rendimiento

Datos reportados por el autor en evaluaciones pareadas sobre 4x RTX PRO 6000 TP4:

| Metrica | Stock (v1.1) | WARMIND (v1.1) | Delta |
|---|---|---|---|
| Tasa de rechazo (refusal) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 fabricacion (prompt estricto) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 fabricacion (prompt plano) | 23,8% | 28,4% | +4,6 pp |
| SQuAD 2.0 precision (answerable) | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia reportado (WARMIND 1.3 DUO, 4x 96 GB SM120, C=64):

| Metrica | Valor |
|---|---|
| VRAM cargada por GPU | 77,55 GiB |
| KV cache | 19,79M tokens / 66,4 GiB |
| Prefill 128K TTFT | 1,901 s |
| Throughput C1 / C8 / C16 | 395,9 / 1.450,6 / 2.131,0 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 77,55 GiB por GPU en configuracion de 4 GPU (WARMIND 1.3 DUO); 80-82 GiB por GPU en las variantes Flare 1.2.
- GPU recomendadas: 4x RTX PRO 6000 (96 GB, SM120) para el runtime Flare; el repositorio de safetensors (475,3 GiB) requiere offload a RAM de host o disco.
- Cabe en consumer GPU: no. El modelo completo no cabe en GPU de consumo (RTX 4090 de 24 GB); se necesita hardware profesional de 96 GB o superior en configuracion multi-GPU.
- Opciones de despliegue: vLLM (libreria declarada), vLLM-Moet, runtime Flare (>= v0.5.0 para 16K Native, >= v0.4.4 para CSF), exportacion con ignition y sidecar de steering.
- Latencia y throughput: 1,901 s de TTFT a 128K; 395,9 tok/s en C1, 1.450,6 tok/s en C8 y 2.131,0 tok/s en C16 (4x RTX PRO 6000).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 (base, DeepSeek) | no disponible | no disponible | MIT (pesos) | safetensors FP8/MXFP4 | Modelo original sin abliteration; comportamiento de rechazo estandar |
| DeepSeek-V4.1-Flash-1017-lossless-CSF (Local Inference Lab) | no disponible | 16K CSF (runtime) | LiL-1.0 | Flare Core v6 | Version sin edicion de subespacios, contenedor CSF lossless |
| WARMIND-1017 v1.1 (jcartu) | no disponible | no disponible | MIT | safetensors FP8 + MXFP4 | Pesos WARMIND sin empaquetado CSF; misma edicion de subespacios |
| Esta variante (abliterated-lossless-CSF) | no disponible | no disponible | LiL-1.0 | safetensors + Flare Core v6 | Abliteration + CSF lossless + gating de acceso |

La comparativa con modelos de otros fabricantes (Qwen, Llama, Mistral) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la abliteration elimina el rechazo, lo que puede aumentar la generacion de contenido danino, sesgado o inexacto sin advertencia; no se documentan evaluaciones de sesgo en la model card.
- Riesgo de alucinacion: la fabricacion en SQuAD 2.0 aumenta entre 1,6 y 4,6 puntos porcentuales respecto al modelo Stock, y TruthfulQA MC1 cae 2,4 puntos, lo que indica una fidelidad factual ligeramente inferior.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados ni la longitud de contexto nativa del modelo; el contexto efectivo depende del runtime Flare (16K CSF, hasta 128K en benchmarks).
- Restricciones de licencia: la licencia LiL-1.0 exige solicitud de acceso con gating y prohibe re-subir, espejar o redistribuir los archivos (seccion 2); el uso comercial esta sujeto a los terminos de Local Inference Lab y a la licencia MIT de los pesos DeepSeek, lo que requiere revision legal.
- Caveat para produccion: el modelo requiere hardware SM120 de 96 GB en configuracion multi-GPU y el runtime Flare propietario para las optimizaciones reportadas; el despliegue con vLLM estandar puede no reproducir el rendimiento documentado.
- Falta de transparencia: no se publican parametros totales, activos, tokens de entrenamiento ni composicion del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo CSF original (Local Inference Lab): https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-lossless-CSF
- WARMIND 1.3 DUO: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- WARMIND 1.2 CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND 1.2 Native: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- WARMIND-1017 v1.1: https://huggingface.co/jcartu/WARMIND-1017
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Coleccion HF de checkpoints: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
