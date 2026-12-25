# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.25ep

## Resumen

El modelo `Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.25ep`, publicado por el usuario gyouk en Hugging Face, es un ajuste fino (fine-tuning) del reward model discriminativo Skywork-Reward-V2-Llama-3.1-8B, orientado a la clasificacion de preferencias mediante el enfoque Bradley-Terry y especializado en el ambito medico. El modelo resuelve la tarea de puntuar respuestas generadas por otros LLM para alineacion (RLHF/RLAIF) o para filtrado y seleccion de respuestas (best-of-N) en dominios clinicos o sanitarios.

Es relevante porque aplica el esquema de entrenamiento discriminativo de Skywork-Reward-V2 sobre un corpus especifico con rubricas (`medial` subset del dataset DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1), un conjunto con 422.293 ejemplos de entrenamiento y 22.074 de validacion, con un checkpoint intermedio de 0.25 epocas (step 413). La arquitectura se mantiene en su base Llama 3.1 de 8B con cabeza de clasificacion `score` de un solo logit, lo que permite puntuar pares (respuesta, contexto) de forma discriminativa y eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de un logit (`num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens (`max_length=16384`, con truncado por la derecha) |
| Tipos de cuantizacion | no disponible en la informacion del repositorio; los pesos se guardan en FP32, compatible con tecnicas estandar de cuantizacion a BF16/FP16/INT8/INT4 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32 completos, incluida la cabeza `score.weight`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama 3.1 (transformer decoder-only) heredada de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, con la cabeza de clasificacion sustituida por un head `score` de un unico logit empleado en el modelo de Bradley-Terry. El entrenamiento se realizo con PyTorch FSDP2 sobre 4x H100 80 GB, con un batch global de 256, tasa de aprendizaje de 5e-7, `weight_decay=1e-3` y un schedule cosine con `warmup=0.05` durante 1 epoca (el checkpoint guardado corresponde a 0.25 epocas, step 413, epoch 0.2504).

El entrenamiento combina computo en BF16 en el backbone con pesos maestros en FP32 y la cabeza `score` y la perdida Bradley-Terry se mantienen estrictamente en FP32. Los pesos finales se guardan completos en `torch.float32`. El dataset de entrenamiento es el subconjunto `medial` (medical) del repositorio `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1`, con 422.293 ejemplos de entrenamiento y 22.074 de validacion. No se documenta el uso de RLHF, DPO ni tecnicas adicionales mas alla del ajuste supervisado con perdida Bradley-Terry.

## Capacidades

- Puntuacion discriminativa de pares (respuesta, contexto) mediante el head `score` de un logit.
- Clasificacion de preferencias dentro del esquema Bradley-Terry, utilizada en pipelines de RLHF/RLAIF.
- Seleccion best-of-N de respuestas generadas por otro LLM, especialmente en dominios clinicos o medicos.
- Ajuste sobre rubricas: el dataset de entrenamiento esta derivado de RubricHub, lo que sugiere uso en evaluacion guiada por rubricas.
- Soporte de contexto largo hasta 16.384 tokens (util para historiales clinicos extensos en el prompt).
- Integracion a traves de `transformers` (`AutoModelForSequenceClassification`) y compatible con `text-embeddings-inference` y endpoints.
- Compatibilidad con `flash_attention_2` para inferencia eficiente.

## Casos de uso

- Filtrado best-of-N en generacion clinica: dado un conjunto de N respuestas candidatas a una consulta medica, puntuar cada par (consulta, respuesta) con el modelo y seleccionar la de mayor score; el contexto de 16.384 tokens permite incluir historiales clinicos extensos en el prompt.
- Entrenamiento RLHF en ambito sanitario: usar el modelo como reward model en PPO u otros algoritmos, aprovechando su ajuste sobre el subconjunto `medical` del dataset DRRM-RubricHub para alinear LLM genericos con preferencias medicas.
- Evaluacion automatica de asistentes medicos: puntuar las respuestas de un chatbot sanitario frente a un conjunto de referencia y detectar respuestas de baja calidad antes de su despliegue.
- Seleccion de respuestas en RAG clinico: cuando el pipeline RAG devuelve varias respuestas basadas en documentos distintos, reordenar por score del reward model para priorizar la mas fiable.
- Construccion de datasets de preferencias: utilizar el modelo como anotador automatico para generar pares preferidos/rechazados a partir de salidas de LLM y ampliar datasets de entrenamiento.
- Monitorizacion de calidad en produccion: puntuar periodicamente muestras de conversaciones reales de un asistente de salud para detectar degradaciones del sistema generador.
- Clasificacion auxiliar en triaje textual: usar el score como senal adicional para decidir si una respuesta generada cumple las rubricas asociadas al caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32 (formato de guardado): aproximadamente 30 GB para los 7,5B parametros mas el overhead; en BF16 se reduce a unos 15 GB, y en cuantizacion INT8/INT4 a ~8 GB / ~5 GB respectivamente.
- GPU recomendadas: A100 40 GB o 80 GB, H100 80 GB (empleadas en el entrenamiento con FSDP2 sobre 4x H100); para inferencia en BF16 una RTX 4090 de 24 GB resulta suficiente.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) usando BF16 en el backbone y FP32 en la cabeza `score`, tal como indica la model card.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-embeddings-inference` (segun los tags del repositorio), y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1 (este) | 7,5B | 16.384 | Reward model Bradley-Terry medico | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 7,5B | no disponible en esta ficha | Reward model Bradley-Terry general | no disponible | Hugging Face (Skywork) |
| Otros reward models Llama 3.1 8B de la familia Skywork-Reward-V2 | 7,5B | no disponible | Reward model Bradley-Terry | no disponible | Hugging Face (Skywork) |

## Limitaciones y advertencias

- Es un modelo altamente especializado: los datos de entrenamiento pertenecen al subcampo `medical` de DRRM-RubricHub, por lo que su desempeno fuera del dominio clinico no esta garantizado.
- Checkpoint intermedio: 0.25 epocas (step 413) de un plan de 1 epoca; puede no estar completamente convergido ni ser la mejor version del proceso.
- Los pesos se almacenan en FP32 (unos 30 GB en el repo), lo que incrementa los requisitos de almacenamiento y descarga.
- No hay datos publicados de benchmarks ni de evaluacion de sesgos.
- Riesgo de alucinacion de la senal de recompensa: al no existir evaluacion cuantitativa, el modelo puede sobrevalorar respuestas plausibles pero incorrectas en contextos clinicos sensibles.
- Licencia no disponible: debe verificarse antes de cualquier uso comercial o en produccion.
- Idiomas soportados no disponibles; no se confirma soporte castellano.
- El modelo no genera texto: es un clasificador de recompensa. Su uso previsto es como componente de pipelines, no como LLM conversacional.
- Sin garantias de robustez adversarial: no se documenta entrenamiento frente a jailbreaks ni prompts manipulados.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1
