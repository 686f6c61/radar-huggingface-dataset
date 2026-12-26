# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.50ep

## Resumen

Este modelo es un ajuste fino del reward model discriminativo `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, publicado por el usuario gyouk en Hugging Face. Se trata de un clasificador de secuencias de una sola etiqueta (`num_labels=1`) entrenado con la perdida Bradley-Terry para puntuar respuestas, orientado al dominio medico (`medical`). Su proposito es servir como modelo de recompensa para puntuar pares de respuestas y alimentar pipelines de RLHF/RLAIF o filtrado de datos sinteticos, no para generar texto.

El checkpoint corresponde al 50 % de la primera epoca (`0.50ep`, paso 366, epoca 0.502) y se entreno sobre el subconjunto `medical` del dataset `DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap`, con un diseno estricto de separacion de respuestas, control anti-bloat (`total <=4/prompt`) y muestreo natural T1:T3. Cuenta con aproximadamente 7,5 mil millones de parametros derivados de Llama 3.1 8B y una longitud maxima de entrenamiento de 16.384 tokens.

Su relevancia es practica para investigadores que necesitan un reward model especializado en contenido medico y desean replicar o continuar el entrenamiento: la model card documenta de forma exhaustiva la configuracion de FSDP2, el regimen de precision mixta y un modo de inferencia de referencia con backbone en BF16 y cabeza de puntuacion en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Llama 3.1 8B, con cabeza de clasificacion de una etiqueta (`num_labels=1`) para puntuacion discriminativa Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento (`max_length=16384`, truncamiento por la derecha); ventana de inferencia no disponible |
| Tipos de cuantizacion | no disponible; los pesos se publican en FP32, y la model card indica uso de backbone en BF16 con cabeza en FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 30,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Skywork/Skywork-Reward-V2-Llama-3.1-8B` y anade una cabeza lineal de regresion escalar (`score`) para producir un unico valor de recompensa por prompt-respuesta. Es un reward model discriminativo entrenado con perdida Bradley-Terry, no un modelo generativo: no se emplea para completar texto, sino para ordenar preferencias entre respuestas candidatas. El dataset de entrenamiento es el subconjunto `medical` de `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap`, construido con nucleo de respuestas disjuntas, mitigacion de sobre-representacion (maximo 4 items por prompt), mezcla natural T1:T3 y un bin 50:50 tras el corte.

El entrenamiento se llevo a cabo con PyTorch FSDP2 sobre 4 GPUs H100 de 80 GB, con `max_length=16384`, `global_batch_size=128`, tasa de aprendizaje `1e-6`, `weight_decay=1e-3`, programacion coseno con `warmup=0.05`, una epoca, y evaluacion y guardado cada 0,25 epocas. El regimen de precision combina computo del backbone en BF16, pesos maestros en FP32 y cabeza `score` y perdida Bradley-Terry estrictamente en FP32. Los pesos finales guardados estan en FP32 completo, incluido `score.weight`.

## Capacidades

- Puntuacion de recompensa escalar para pares prompt-respuesta mediante la cabeza de clasificacion (`num_labels=1`).
- Ordenacion por preferencia de respuestas candidatas usando Bradley-Terry, apta para generar etiquetas de ranking o para filtrado de datos.
- Evaluacion de contenido en el dominio medico, dado el subconjunto de entrenamiento.
- Entrada de texto de hasta 16.384 tokens, util para conversaciones y respuestas largas.
- Compatible con la libreria `transformers` (`AutoModelForSequenceClassification`) y con text-embeddings-inference segun las etiquetas del repositorio.
- Soporte de `flash_attention_2` como `attn_implementation` en la inferencia de referencia.
- No soporta generacion de texto libre, tool calling, vision ni audio: es un clasificador de secuencias.

## Casos de uso

- Puntuacion de pares en RLHF o RLAIF: el modelo asigna un score escalar por prompt-respuesta, lo que permite construir el recompensa de un pipeline de ajuste por preferencias en modelos generativos medicos.
- Filtrado de datos sinteticos: dado un conjunto de respuestas candidatas generadas, se usa como filtro para conservar las de mayor score y descartar las de baja calidad antes de construir datasets de ajuste.
- Evaluacion de respuestas de asistentes sanitarios: en un entorno de evaluacion offline, se puntuan respuestas de un modelo generativo frente a un conjunto de referencia y se mide la preferencia media.
- Seleccion best-of-N en generacion de respuestas medicas: para cada prompt se muestrean N respuestas y se elige aquella con mayor score del reward model, reduciendo salidas de baja calidad.
- Deteccion de respuestas problemáticas en un corpus: scores bajos de forma sistemática pueden señalar respuestas inseguras o poco informativas dentro de un dataset etiquetado.
- Banco de validacion para investigacion en reward modeling: al ser un checkpoint en `0.50ep` de un entrenamiento documentado, sirve como referencia base para comparar hiperparametros, epocas y subconjuntos.
- Analisis de sensibilidad a longitud: con `max_length=16384`, se pueden comparar scores de respuestas cortas y largas para evaluar si el modelo penaliza sistematicamente la extension.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos se publican en FP32, lo que supone aproximadamente 30 GB solo para los pesos; con backbone en BF16 (cerca de 15 GB) y cabeza en FP32, el uso de memoria baja sustancialmente, aunque no se han publicado cifras medidas.
- GPU recomendadas: la model card documenta entrenamiento en 4x H100 80 GB con FSDP2; para inferencia no se detalla una configuracion objetivo.
- Encaje en GPU de consumo: no confirmado; con pesos en FP32 completos (unos 30 GB) no cabe en GPUs de consumo de 24 GB sin cuantizacion, y la model card no publica recetas de cuantizacion.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, e integracion con text-embeddings-inference segun las etiquetas del repositorio; el uso de la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-...-0.50ep | 7,5 B | 16.384 en entrenamiento | Reward model Bradley-Terry (dominio medico) | no disponible | Hugging Face (repo publico) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 7,5 B (confirmado?) | no disponible | Reward model base | no disponible | Hugging Face |
| OpenAI mod. GPT-4o, Llama 3.1 8B instruct | 8 B | no disponible | Generacion base con utilidad como juez-prompt | licencia MIT (Llama 3.1) | Amplia disponibilidad |

Nota: los dos primeros comparten arquitectura base, y el modelo analizado se obtiene por finetuning del segundo; no se han aportado benchmarks comparativos para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Es un clasificador de recompensa: no genera texto y no debe usarse como modelo de chat.
- Entrenado sobre el subconjunto `medical`; su comportamiento fuera de ese dominio no esta documentado.
- No hay resultados de benchmarks publicados, por lo que no es posible cuantificar su calidad frente al modelo base.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial; conviene consultar los terminos de los modelos bases (Skywork y Llama 3.1) antes de produccion.
- Pesos en FP32 completo (repo de 30 GB), lo que encarece el almacenamiento y la descarga.
- El checkpoint corresponde a la epoca 0.50: no se ha documentado cual es el checkpoint final ni si se recomienda otra epoca para produccion.
- Riesgo de sobreajuste al dataset de entrenamiento (nucleo de respuestas disjuntas y seleccion anti-bloat); la generalizacion a distribuciones distintas esta sin validar.
- No hay informacion sobre sesgos ni sobre rendimiento en idiomas distintos del ingles (idiomas no disponibles).
- El uso como recompensa en RLHF en produccion introduce el riesgo de recompensa-hacking y de favorecer respuestas largas si el modelo no esta calibrado fuera de su distribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap
- Resultado de busqueda web no relevante (WhatsApp): https://www.whatsapp.com/?lang=fr
