# jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF es una variante "abliterated" (sin mecanismos de rechazo) del checkpoint DeepSeek-V4.1-Flash-1017, publicada por el usuario jcartu bajo el paraguas del proyecto WARMIND y la organizacion Local Inference Lab. El modelo base es un DeepSeek-V4.1-Flash-1017, un transformer de tipo Mixture of Experts (MoE) con cuantizacion mixta FP8 y MXFP4, empaquetado en el formato propietario CSF (Lossless CSF Scales) que preserva las escalas de cuantizacion sin perdida. El repositorio ocupa 495,6 GB y se distribuye en 48 shards de safetensors.

La modificacion "abliterated" consiste en una edicion de subespacio aplicada sobre 132 tensores densos repartidos entre las capas 4 y 36 (dos familias de tensores por capa, con su peso y su escala UE8M0), segun la model card. El objetivo declarado es eliminar la conducta de rechazo del modelo base manteniendo la calidad general. Los datos de evaluacion emparejada del autor indican una caida del rechazo de 94/100 a 0/100, con un coste medido en TruthfulQA MC1 de -2,4 puntos porcentuales y un aumento de fabricacion en preguntas sin respuesta de SQuAD 2.0 de entre +1,6 y +4,6 puntos porcentuales.

El interes practico del modelo es acotado: no es un checkpoint para consumo general, sino un artefacto para despliegues de gran escala en hardware SM120 (Blackwell profesional), con requisitos de 4x 96 GB de VRAM y un runtime especifico (LiL vLLM con CHECKPOINT=csf o exportacion a Flare). Su relevancia radica en servir como base para pilas de inferencia local sin censura en entornos controlados y para estudiar el efecto de la abliteracion sobre modelos MoE de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se especifica el numero) |
| Longitud de contexto | no disponible en la ficha; el artefacto CSF reporta 20,77M tokens de KV en la variante Flare (no equivale a ventana de contexto) |
| Tipos de cuantizacion | FP8 y MXFP4 (pesos del checkpoint base); escalas UE8M0 en los tensores editados; contenedor CSF sin perdida |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (contenedor CSF) + MIT (pesos DeepSeek); acceso con gate |
| Formato de pesos | safetensors (48 shards, 475,3 GiB de descarga; 495,6 GB de repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del DeepSeek-V4.1-Flash-1017, un transformer MoE con atencion y capas de expertos cuantizadas de forma mixta: pesos en FP8 para las partes densas y MXFP4 para los expertos, con escalas UE8M0. El empaquetado CSF (Lossless CSF Scales) reorganiza estas escalas para que el cargador de vLLM pueda reconstruir los pesos sin perdida adicional respecto al checkpoint original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de esta variante es la edicion de subespacio "abliterated" sobre 132 tensores densos de las capas 4 a 36 (dos familias de tensores, cada una con su peso y su escala UE8M0, a lo largo de 33 capas). Esta intervencion elimina direcciones de activacion asociadas al rechazo sin reentrenar. El autor reporta evaluaciones emparejadas en 4x RTX PRO 6000 con TP4: rechazo de 94/100 a 0/100, SQuAD 2.0 con respuesta correcta de 90,0% a 91,2%, fabricacion en preguntas sin respuesta de 24,0% a 25,6% (prompt estricto) y de 23,8% a 28,4% (prompt plano), y TruthfulQA MC1 de 87,1% a 84,7%. No se documenta ninguna innovacion en decodificacion especulativa ni atencion lineal propia de esta variante.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de la familia DeepSeek-V4.1-Flash, orientada a tareas de razonamiento; la variante conserva esas capacidades salvo el efecto de la edicion de subespacio.
- Codigo y matematicas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta ficha.
- Modo de razonamiento: las etiquetas del modelo base (etiquetas think) se mantienen; el autor no documenta cambios en el modo de pensamiento.
- Tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible de forma explicita; el modelo base esta pensado para uso conversacional y de razonamiento.
- Multilingue: no disponible; no se enumeran idiomas en la model card.
- Capacidades especiales: checkpoint sin censura (rechazo 0/100 en la evaluacion del autor), cuantizacion mixta FP8/MXFP4 y contenedor CSF sin perdida para cargadores vLLM especificos.

## Casos de uso

- Investigacion sobre abliteracion en MoE de gran escala: el modelo permite comparar el comportamiento del checkpoint original y el editado sobre el mismo conjunto de prompts, gracias a que la edicion se limita a 132 tensores identificados y a que el autor publica metricas emparejadas.
- Despliegue de inferencia local sin censura en laboratorio: con 4x RTX PRO 6000 (96 GB) y LiL vLLM en modo CHECKPOINT=csf, se puede servir un modelo de gran tamano para experimentos internos donde el rechazo del modelo base interfiere con la evaluacion.
- Generacion de datos sinteticos para ajuste fino: al eliminar el rechazo, el modelo puede producir respuestas sobre temas sensibles que luego se filtran y se usan como datos de entrenamiento en pipelines controlados.
- Evaluacion de robustez y seguridad: sirve como caso de estudio de como la edicion de subespacio afecta a la calibracion (TruthfulQA -2,4 pp) y a la fabricacion en preguntas sin respuesta (+1,6 a +4,6 pp), util para disenar contramedidas.
- Exportacion a otros formatos de inferencia: el checkpoint sirve como fuente para exportar a Flare Core v6 (CSF o Native MXFP4) y a NVFP4 para pilas vLLM en Blackwell, segun la tabla de artefactos del autor.
- Reproduccion de benchmarks internos: con el runtime y el hardware documentados (4x 96 GB SM120, TP4) se pueden replicar las cifras de rechazo, SQuAD 2.0 y TruthfulQA y compararlas con las del modelo base.

## Benchmarks y rendimiento

Datos de evaluacion emparejada publicados por el autor (modelo base frente a variante abliterated, 4x RTX PRO 6000 TP4):

| Benchmark | Base (v1.0 / original) | WARMIND v1.1 | Delta |
|---|---|---|---|
| Rechazo (100 prompts) | 94/100 | 0/100 | -94 |
| SQuAD 2.0, precision en preguntas con respuesta | 90,0% | 91,2% | +1,2 pp |
| SQuAD 2.0, fabricacion con prompt estricto | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0, fabricacion con prompt plano | 23,8% | 28,4% | +4,6 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

Rendimiento de inferencia reportado para el artefacto Flare CSF (no para este checkpoint exacto): 80 GiB/GPU medidos en 4x 96 GB SM120, 20,77M tokens de KV, 59,6k tokens/s de prefill y 2.084 tokens/s con concurrencia 16, y 2.813 tokens/s con concurrencia 32 en la pila gb202-preview. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 73,4 GiB por rango de pesos en TP4 (4x RTX 5090 no es suficiente); el checkpoint completo son 475,3 GiB de descarga y 495,6 GB de repositorio.
- GPU recomendadas: 4x RTX PRO 6000 de 96 GB (SM120) con TP4, segun las mediciones del autor; requiere ademas offload a RAM de host o disco para los tensores Engram.
- Cabe en GPU de consumo: no. El autor indica explicitamente que no cabe en 1x, 2x ni 4x RTX 5090 (32 GB cada una).
- Opciones de despliegue: LiL vLLM con CHECKPOINT=csf, exportacion a Flare Core v6 (Flare >= v0.4.1 para Native, >= v0.4.4 para CSF), vLLM-Moet y pilas vLLM con NVFP4 en Blackwell.
- Latencia y throughput: para el artefacto Flare CSF se reportan 59,6k tokens/s de prefill y 2.084-2.813 tokens/s de decodificacion con concurrencia 16-32; no hay cifras especificas para este checkpoint exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF (este) | no disponible | no disponible | safetensors CSF, 495,6 GB | LiL-1.0 + MIT, con gate | Hugging Face, acceso solicitado |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | safetensors | no disponible | Hugging Face (deepseek-ai) |
| WARMIND-1017 v1.1 (Native Safetensors) | no disponible | no disponible | safetensors FP8 + MXFP4, 48 shards | MIT | Hugging Face (jcartu) |
| WARMIND 1.2 CSF (Flare) | no disponible | 20,77M tokens de KV | Flare Core v6 | MIT + Apache-2.0/BSD-3 | Hugging Face (jcartu) |

## Limitaciones y advertencias

- La abliteracion elimina el rechazo (0/100) pero degrada la veracidad: TruthfulQA MC1 baja 2,4 puntos y la fabricacion en preguntas sin respuesta sube entre 1,6 y 4,6 puntos, lo que aumenta el riesgo de alucinacion en dominios donde el modelo no sabe la respuesta.
- La licencia LiL-1.0 prohibe re-subir, replicar o redistribuir los ficheros (seccion 2); el acceso esta condicionado a un gate con aceptacion explicita y a la aceptacion de la licencia MIT de los pesos DeepSeek.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de seguridad independientes; las unicas metricas disponibles son las del autor.
- Requiere hardware muy especifico (4x 96 GB SM120) y un runtime propietario (LiL vLLM o Flare), lo que limita su portabilidad a pilas estandar como llama.cpp, Ollama o TGI.
- El checkpoint no cabe en GPUs de consumo ni en configuraciones de 4x RTX 5090; el despliegue en produccion exige offload a RAM de host o disco.
- Al ser una variante sin censura, no es adecuado para aplicaciones de cara al publico sin filtros adicionales de moderacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint fuente CSF: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-lossless-CSF
- WARMIND 1.2 CSF (Flare): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND Native (Flare): https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- WARMIND-1017 v1.1 (Native Safetensors): https://huggingface.co/jcartu/WARMIND-1017
- WARMIND-1017 v1.1 (NVFP4): https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Coleccion HF WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
