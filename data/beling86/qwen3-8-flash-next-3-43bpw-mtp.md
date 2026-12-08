# Beling86/Qwen3.8-Flash-Next-3.43BPW-MTP

## Resumen

Qwen3.8-Flash-Next-3.43BPW-MTP es una cuantizacion de precision mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Beling86 en Hugging Face. Se trata de un checkpoint AutoRound (formato `auto_round:auto_gptq`) pensado para servir el modelo en vLLM sobre GPUs de 64 GB, preservando margen suficiente para la cache KV sin degradar ninguna capa MoE a 2 bits. El resultado es un conjunto de pesos que ocupa 51,25 GiB en GPU (50,22 GiB de backbone mas 1,03 GiB de cabeza MTP), con una media de 3,43 bits por peso.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta guiada por sensibilidad por capa (W3 para expertos enrutados, W4 para proyecciones GDN, W8 para atencion QSA y expertos compartidos, BF16 para embeddings y normas); por otro, incluye una cabeza de decodificacion especulativa MTP cuantizada que permite acelerar la generacion. El modelo base es de tipo MoE con atencion hibrida (QSA mas GDN lineal) y una tabla de embeddings por capa (PLE) que se descarga a memoria de host.

El repositorio tiene 106,3 GB, 54 descargas y ningun like en el momento de la consulta. La licencia y los idiomas no estan declarados en la informacion disponible. El numero de parametros reportado por safetensors es de 14.959.077.795, aunque conviene advertir que la model card describe 48 capas MoE y una tabla PLE de unos 47,7 GiB alojada en CPU, lo que sugiere que el conteo de safetensors no refleja el total real del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (QSA self-attention + GDN linear attention), hyper-connections y Per-Layer Embedding (PLE) |
| Parametros totales | 14.959.077.795 segun safetensors; no disponible el total real del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AutoRound mixto: W3A16 g128 simetrico (expertos enrutados), W4A16 g64 (GDN `in_proj_qkv/z`), W8A16 g128 (GDN `out_proj`, QSA, expertos compartidos), BF16 (gates, normas, embeddings, LM head), FP8 E4M3 (PLE) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato `auto_round:auto_gptq`, compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con 48 capas de expertos enrutados y una combinacion de atencion: QSA (self-attention) y GDN (linear attention), ademas de hyper-connections y una tabla de Per-Layer Embedding (PLE) que en esta cuantizacion se mantiene en FP8 E4M3 con escala global y se descarga a memoria de host. La cuantizacion fue realizada con AutoRound 0.16.1 (SignRound), 400 iteraciones por bloque y 512 muestras de calibracion de 2.048 tokens cada una (1,05 millones de tokens en total), con un conjunto balanceado en cinco dominios: chat, codigo, matematicas, contexto largo y prosa, usando la plantilla ChatML de Qwen. Se uso `best-MSE=False`.

La innovacion principal es el esquema de precision por capa guiado por sensibilidad: los expertos enrutados de las 48 capas MoE se cuantizan a W3 g128 sin ninguna capa en W2; las proyecciones GDN `in_proj_qkv/z` bajan a W4 g64; `out_proj`, QSA y expertos compartidos se mantienen en W8 g128; y gates, normas, embeddings y LM head quedan en BF16. La cabeza MTP (decodificacion especulativa) se cuantiza a W3 g128 para expertos y W8 g128 para atencion y `fc_*`, anadiendo 1,03 GiB. El autor reporta una comprobacion en seco de vLLM INC superada con la configuracion GDN=4b g64, out=8b, QSA=8b g128 y MoE=3b g128.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la model card y el pipeline `text-generation`.
- Razonamiento y matematicas: el conjunto de calibracion incluye dominios especificos de matematicas y el autor reporta KL por dominio.
- Generacion de codigo: dominio de codigo presente en calibracion y evaluacion.
- Contexto largo: dominio de long-context incluido en el conjunto de calibracion.
- Decodificacion especulativa mediante cabeza MTP cuantizada (W3/W8), que acelera la generacion en vLLM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs de 64 GB con margen de cache KV: el checkpoint ocupa 51,25 GiB en GPU, dejando aproximadamente 12 GiB para cache KV en una GPU de 64 GB, lo que permite servir conversaciones de varios turnos con contexto amplio sin recurrir a offloading del backbone.
- Servicio de chat en produccion con vLLM: al estar empaquetado en formato `auto_round:auto_gptq` y validado con la comprobacion en seco de vLLM INC, puede cargarse directamente en vLLM para endpoints compatibles con OpenAI.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP incluida permite que vLLM genere varios tokens por paso, reduciendo la latencia por token en cargas interactivas.
- Evaluacion de tecnicas de cuantizacion mixta: el repositorio documenta tres checkpoints con la misma evaluacion held-out, lo que lo convierte en material util para investigar el compromiso entre bits por peso, KL y acuerdo top-1.
- Razonamiento y generacion de codigo en entornos con VRAM limitada: al mantener QSA y expertos compartidos en W8 y los expertos enrutados en W3, se preserva calidad en tareas de codigo (el autor reporta 95,60% de acuerdo top-1 en el dominio de codigo) con un coste de memoria reducido.
- Procesamiento de contexto largo en servidores con memoria de host abundante: la tabla PLE se descarga a RAM de host (unos 47,7 GiB), por lo que el nodo debe disponer de memoria de sistema suficiente ademas de la GPU.
- Fine-tuning o experimentacion sobre el modelo base cuantizado: al estar en formato transformers con safetensors, puede cargarse con la libreria para inspeccion o adaptacion, aunque el entrenamiento sobre pesos cuantizados no esta documentado.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad frente a BF16 con PLE activo, no benchmarks de tareas estandar. Se evaluo con `KL(P_bf16 || Q_quant)` sobre vocabulario completo en un conjunto held-out de 24 x 1.024 tokens, disjunto del de calibracion.

| Dominio | Posiciones | KL medio | KL mediana | P99 KL | Acuerdo top-1 | PPL bf16 -> quant |
|---|---:|---:|---:|---:|---:|---:|
| all | 24.552 | 0,11355 | 0,00924 | 1,9539 | 91,13% | 3,507 -> 3,540 (+0,96%) |
| chat | 10.230 | 0,09287 | 0,02619 | 1,0880 | 87,83% | 7,686 -> 7,635 |
| code | 5.115 | 0,11181 | 0,00033 | 2,5067 | 95,60% | 1,842 -> 1,815 |
| math | 5.115 | 0,06561 | 0,00258 | 1,2782 | 94,57% | 2,308 -> 2,369 |
| prose | 4.092 | 0,22733 | 0,00792 | 3,3509 | 89,49% | 1,859 -> 1,974 |

Otros datos reportados: P99.9 KL = 5,5255 y max = 13,872. Comparativa entre checkpoints de la misma serie:

| Checkpoint | Backbone GPU | MTP GPU | Total GPU | KL medio | P99 KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3.48BPW | 51,07 GiB | — | 51,07 GiB | 0,12488 | 2,0779 | 90,92% |
| 3.55BPW-MTP | 51,94 GiB | 1,33 GiB | 53,27 GiB | 0,10734 | 1,7738 | 91,70% |
| 3.43BPW-MTP (este) | 50,22 GiB | 1,03 GiB | 51,25 GiB | 0,11355 | 1,9539 | 91,13% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 51,25 GiB de pesos en GPU (50,22 GiB de backbone mas 1,03 GiB de MTP), mas la cache KV que se configure.
- Memoria de host: aproximadamente 47,7 GiB para la tabla PLE en FP8 E4M3, descargada a RAM por vLLM.
- GPU recomendadas: GPUs de 64 GB, como A100 80 GB (con holgura), H100 80 GB o GPUs profesionales de 64 GB; el checkpoint esta disenado explicitamente para GPUs de 64 GB con margen para cache KV.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 32 GB; requiere al menos 64 GB de VRAM para el conjunto de pesos.
- Opciones de despliegue: vLLM es el destino principal (formato `auto_round:auto_gptq`, comprobacion INC superada); compatible con transformers segun la libreria declarada. llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible; la cabeza MTP esta pensada para decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Qwen3.8-Flash-Next-3.43BPW-MTP | 14.959.077.795 (safetensors) | no disponible | AutoRound mixto W3/W4/W8/BF16/FP8 | no disponible | Hugging Face, 54 descargas |
| Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP | no disponible | no disponible | AutoRound mixto con MTP W4 | no disponible | Hugging Face |
| Beling86/Qwen3.8-Flash-Next-3.48BPW | no disponible | no disponible | AutoRound W3/W8 sin MTP | no disponible | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de la misma categoria; la comparativa se limita a los checkpoints de la misma serie publicados por el autor.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de un uso comercial debe verificarse la licencia del modelo base Qwen/Qwen3.8-Flash-Next.
- Los idiomas soportados no estan declarados; no puede asumirse cobertura multilingue sin verificacion.
- El conteo de parametros de safetensors (14.959.077.795) no parece reflejar el total del modelo base, que incluye 48 capas MoE y una tabla PLE de unos 47,7 GiB; debe tratarse con cautela.
- La evaluacion de fidelidad se basa en KL sobre un conjunto held-out pequeno (24 x 1.024 tokens) y no sustituye a benchmarks de tareas; no hay datos de MMLU, HumanEval o GSM8K.
- El dominio de prosa muestra el peor KL medio (0,22733) y el peor P99 (3,3509), lo que sugiere mayor degradacion en texto libre frente a codigo o matematicas.
- La tabla PLE requiere unos 47,7 GiB de RAM de host; nodos con memoria insuficiente no podran cargar el modelo.
- El checkpoint esta pensado para vLLM; otros motores de inferencia no estan validados y podrian no soportar el formato `auto_round:auto_gptq` ni la cabeza MTP.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada, aunque son inherentes al modelo base.
- El repositorio tiene 54 descargas y ningun like, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Beling86/Qwen3.8-Flash-Next-3.43BPW-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint 3.48BPW: https://huggingface.co/Beling86/Qwen3.8-Flash-Next-3.48BPW
- Checkpoint 3.55BPW-MTP: https://huggingface.co/Beling86/Qwen3.8-Flash-Next-3.55BPW-MTP
