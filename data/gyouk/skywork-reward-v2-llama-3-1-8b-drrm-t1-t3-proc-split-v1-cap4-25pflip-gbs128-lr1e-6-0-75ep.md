# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-0.75ep

## Resumen

Este modelo es un ajuste fino (fine-tune) de un modelo de recompensa discriminativo de tipo Bradley-Terry, derivado de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`. Lo publica el usuario de Hugging Face `gyouk` y no esta asociado a ningun laboratorio corporativo. Su proposito es puntuar respuestas generadas por modelos de lenguaje dentro del dominio medico, usando rubric-based evaluation (evaluacion basada en rubricas) sobre el subconjunto `medical` del dataset DRRM-RubricHub, con un 25% de etiquetas de entrenamiento invertidas de forma aleatoria (label flip) como mecanismo de regularizacion o de estudio de robustez.

La arquitectura subyacente es un Llama-3.1 de 8B (7.504.928.768 parametros totales) reconvertido a clasificador de secuencia con una cabeza `score` de una unica salida en punto flotante de 32 bits. El entrenamiento se realizo con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384`, batch global de 128, `lr=1e-6` y 0,75 epocas (checkpoint en el paso 549). El modelo esta pensado para su uso dentro de pipelines de RLHF/RLVR o como filtro de calidad en generacion medica, no como un modelo generativo.

Su relevancia es limitada y de nicho: las descargas y likes son cero en el momento de la publicacion, la licencia no esta declarada y no existe documentacion de benchmarks. Es un artefacto de investigacion reproducible para estudiar efectos de label flipping en modelos de recompensa medicos, mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama-3.1) adaptado a clasificacion de secuencias con cabeza de puntuacion escalar |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length=16384` con truncado por la derecha |
| Tipos de cuantizacion | No disponible; los pesos se guardan en FP32 completo (`torch.float32`, incluida `score.weight`). El ejemplo de uso recomienda backbone en BF16 y cabeza en FP32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repositorio de 30,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, un reward model denso basado en Llama-3.1-8B y entrenado con la perdida Bradley-Terry para pares de preferencias. El ajuste fino conserva el backbone transformer (BF16 en computo) y una cabeza `score` de una unica salida que se mantiene en FP32 de forma estricta, al igual que el calculo de la perdida Bradley-Terry, lo que evita perdida de precision en la puntuacion final.

El entrenamiento se realizo con PyTorch FSDP2 repartido en 4 GPU NVIDIA H100 de 80 GB, con los siguientes hiperparametros: `max_length=16384` (truncado por la derecha), `global_batch_size=128`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05`, 1 epoca planificada y evaluacion/guardado cada 0,25 epocas. El dataset de entrenamiento es el subconjunto `medical` de `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-25pLabelFlip`, con un limite de 4 ejemplos por prompt (Option B) y un 25% de etiquetas de entrenamiento invertidas aleatoriamente; la validacion se evalua sobre datos limpios (sin inversiones). El checkpoint publicado corresponde al paso 549 (epoca 0,7531).

## Capacidades

- Puntuacion escalar de respuestas: produce una unica puntuacion por par (prompt, respuesta) utilizable como funcion de recompensa o como filtro de calidad.
- Comparacion de pares (Bradley-Terry): soporta el calculo de probabilidad de preferencia entre dos respuestas dado un prompt.
- Evaluacion basada en rubricas en dominio medico: entrenado especificamente con datos de rubricas del subconjunto `medical`.
- Clasificacion via `AutoModelForSequenceClassification` con `num_labels=1`.
- Soporte de `flash_attention_2` en la inferencia para secuencias largas (hasta 16.384 tokens en entrenamiento).
- Integracion con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo, no generativo.

## Casos de uso

- Filtrado de calidad en generacion medica: puntuar respuestas candidatas de un LLM medico y quedarse con las de mayor puntuacion antes de mostrarlas a un profesional. Es adecuado porque fue ajustado concretamente sobre datos de rubricas medicas.
- Reordenacion (reranking) en pipelines RAG clinicos: puntuar los borradores generados por un modelo base y seleccionar la respuesta con mayor recompensa.
- Entrenamiento RLHF/RLVR en dominio sanitario: servir como reward model para PPO, GRPO o DPO indirecto en un bucle de entrenamiento sobre dialogos medicos.
- Estudio de robustez frente a ruido en etiquetas: el 25% de label flip permite evaluar la degradacion de la recompensa en presencia de anotaciones erroneas, algo util en investigacion sobre calidad de datos.
- Auditoria de datasets rubrica-por-rubrica: usar la puntuacion escalar como proxy de adherencia a criterios clinicos definidos en cada rubrica.
- Investigacion academica sobre reward models: punto de partida reproducible (semilla, hiperparametros y checkpoint documentados) para comparar estrategias de entrenamiento en 8B.
- Deteccion de respuestas alucinadas en entornos cerrados: combinando la puntuacion con umbrales calibrados sobre el conjunto de validacion limpio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de evaluacion (ni exactitud de preferencias, ni correlacion con anotadores humanos, ni tasas de error en el subconjunto medico), y la busqueda web no proporciona datos adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 GB en FP32 (el repositorio ocupa 30,0 GB en safetensors). En BF16 el backbone ocupa unos 15 GB, y con la cabeza en FP32 apenas se anaden unos pocos MB.
- GPU recomendadas: NVIDIA H100 80GB o A100 80GB para FP32 completo o secuencias muy largas. Con BF16 en el backbone caben modelos de 24 GB como la RTX 4090 o la A10G, siempre que la secuencia no sea excesivamente larga.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 en BF16 con `flash_attention_2` y secuencias moderadas. No cabe en GPUs de 16 GB en BF16.
- Opciones de despliegue: `transformers` (segun el ejemplo de la model card), `text-embeddings-inference` (el repo esta marcado como compatible) y endpoints gestionados de Hugging Face.
- Latencia y throughput: no disponibles. Se espera un orden de magnitud similar al de Llama-3.1-8B en BF16 en tareas de clasificacion, pero no hay medidas publicadas.
- Entrenamiento de referencia: 4x H100 80GB con FSDP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`gyouk/...DRRM...0.75ep`) | 7,5B | No disponible (entrenado a 16.384) | No disponible | No disponible | Repo individual, 0 descargas |
| `Skywork/Skywork-Reward-V2-Llama-3.1-8B` (modelo base) | 8B | Hasta 131.072 tokens (Llama-3.1), contexto efectivo no verificado | No disponible en esta ficha | Resultados publicados por Skywork, no verificados aqui | Repositorio oficial de Skywork |
| Reward models medicos alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa mas directa es con el modelo base, del que este fine-tune hereda arquitectura y tamano (7,5B de pesos reportados frente a los 8B nominales de Llama-3.1-8B). No se dispone de datos de benchmarks del fine-tune que permitan afirmar mejoria o degradacion respecto al base en el dominio medico.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial libre; hay que consultar el repositorio del modelo base (`Skywork/Skywork-Reward-V2-Llama-3.1-8B`) para las condiciones heredadas.
- Entrenamiento con un 25% de etiquetas invertidas de forma aleatoria: la puntuacion resultante puede estar calibrada hacia la moderacion y no reflejar fielmente la preferencia humana optima; el propio autor indica que la evaluacion se realiza sobre validacion limpia, no que la recompensa sea limpia.
- Sin benchmarks publicados ni validacion externa: no hay evidencia cuantitativa de la calidad de la recompensa en dominio medico.
- Dominio acotado a `medical` (rubricas clinicas): no es un reward model generalista y puede dar puntuaciones poco fiables fuera de ese dominio.
- Riesgo de sesgo: los datasets de rubricas medicas dependen de anotadores humanos, con posible sesgo cultural, linguistico y hacia estilos de respuesta concretos.
- Uso limitado a clasificacion: no genera respuestas ni ejecuta herramientas; usarlo fuera de un pipeline de reward o reranking no tiene sentido.
- Guardado en FP32 completo (30 GB): el despliegue en produccion exige convertir a BF16 o cuantizar, lo que puede degradar la puntuacion de la cabeza `score` si no se mantiene en FP32.
- Truncado por la derecha a 16.384 tokens: respuestas o prompts mas largos pierden informacion sin aviso.
- Uso en aplicaciones clinicas reales: no debe emplearse como unico criterio de decision medica; se trata de un artefacto experimental sin garantias regulatorias.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-25pFlip-gbs128-lr1e-6-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-25pLabelFlip
- Paper de reference de Skywork-Reward-V2: no disponible en la busqueda realizada
- Otros enlaces relevantes: no disponibles; la busqueda web devolvio unicamente un resultado no relacionado (Lidl France).
