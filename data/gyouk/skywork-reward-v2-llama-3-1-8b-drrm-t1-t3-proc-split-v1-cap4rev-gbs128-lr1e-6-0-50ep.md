# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.50ep

## Resumen
Este modelo es un reward model discriminativo de tipo Bradley-Terry, derivado mediante fine-tuning de `Skywork/Skywork-Reward-V2-Llama-3.1-8B` por el usuario gyouk. La tarea principal es puntuar respuestas individuales con un escalar de recompensa, lo que permite ordenar y seleccionar preferencias en pipelines de RLHF, DPO y evaluacion automatica de modelos de lenguaje. El checkpoint publicado corresponde al 50 % del entrenamiento (`0.50ep`, paso 366 sobre un total de un epoch) y se ha entrenado sobre el subconjunto `medical` del dataset RubricHub de ChuGyouk.

La relevancia de este checkpoint radica en su regimen de entrenamiento cuidadosamente controlado: split de procesos T1-T3 con respuesta disjunta estricta, capado de respuestas por prompt (hasta 4), equilibrado exacto de binarios 50:50 tras el recorte y una penalizacion anti-bloat del 2,7 %. Ademas, el modelo mantiene una cabeza de puntuacion en FP32 mientras el backbone opera en BF16, una practica habitual para evitar perdida numerica en las perdidas Bradley-Terry. El modelo tiene 7.504.928.768 parametros totales segun los metadatos del Hub y se distribuye en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar (`num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length=16384` con truncado por la derecha |
| Tipos de cuantizacion | Pesos guardados en FP32 completo; recomendado BF16 en el backbone + FP32 en la cabeza `score` |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Pipeline | text-classification |
| Biblioteca | transformers |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama 3.1 de 8B, con un transformer decoder-only denso adaptado a una cabeza de clasificacion para recompensa escalar. Se parte de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, que ya es un reward model entrenado con criterios Bradley-Terry, y se realiza un fine-tuning adicional.

El entrenamiento se llevo a cabo con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384` y truncado por la derecha, `global_batch_size=128`, `lr=1e-6`, `weight_decay=1e-3`, scheduler coseno con `warmup=0.05`, 1 epoch, `eval_steps=0.25` y `save_steps=0.25`. La precision combina computo BF16 en el backbone, pesos maestros FP32 y cabeza `score` y perdida Bradley-Terry estrictamente en FP32. El dataset es el subconjunto `medical` de `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-revised`, con split T1-T3 de procesos, respuestas disjuntas entre splits, capado de hasta 4 respuestas por prompt y un 2,7 % adicional anti-bloat. El checkpoint `0.50ep` corresponde al paso 366 (epoch 0,5007).

## Capacidades
- Puntuacion escalar de respuestas para sistemas de RLHF, DPO y evaluacion de modelos.
- Ordenacion de pares de respuestas mediante Bradley-Terry, adecuada para recompensas de preferencia.
- Procesado de secuencias largas hasta 16.384 tokens en entrenamiento (contexto efectivo de inferencia no garantizado en la card).
- Modelo discriminator 000: no es un generador de texto; requiere usar `AutoModelForSequenceClassification` con `num_labels=1`.
- Soporte de cuantizacion BF16 en backbone y FP32 en la cabeza para mantener precision numerica.
- Integracion compatible con `text-embeddings-inference` y `endpoints_compatible` segun los tags del Hub.

## Casos de uso
- **RLHF sobre modelos medicos**: como reward model para guiar el fine-tuning de LLM en dominios clinicos o biomedicales, donde el subconjunto `medical` del dataset de entrenamiento aporta distribucion especifica.
- **Filtrado de respuestas en pipelines de generacion**: puntuar multiples candidatos de un LLM para seleccionar la mejor respuesta antes de mostrarla al usuario.
- **Evaluacion automatica de modelos**: medir la preferencia relativa entre checkpoints candidatos sin depender de anotadores humanos, usando puntuaciones Bradley-Terry consistentes.
- **Re-ranking en sistemas de recuperacion aumentada (RAG)**: ordenar respuestas generadas por distintos sistemas o prompts en funcion de su calidad percibida.
- **Construccion de datasets preferenciales**: generar automaticamente pares ganador-perdedor a partir de puntuaciones del modelo para alimentar entrenamientos DPO o ORPO.
- **Guardrails en produccion**: detectar respuestas de baja calidad o incoherentes antes de exponerlas en un chat, usando el score escalar como senal de confianza.
- **A/B testing de prompts**: comparar prompt engineering optimizando el score del reward model sobre un conjunto fijo de entradas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia BF16 del backbone + FP32 de la cabeza: aproximadamente 15-17 GB, mas overhead de activaciones. En FP32 completo (como se guardan los pesos) se necesita del orden de 30 GB.
- GPU recomendadas: H100, A100 40/80 GB, L40S; en el entrenamiento se usaron 4x H100 80 GB con FSDP2.
- Consumo en consumer GPU: cabe en RTX 4090 24 GB en BF16 (backbone) + FP32 (cabeza) con margen; en RTX 3090 24 GB tambien es viable. En GPUs de 16 GB (RTX 4080) es ajustado y puede requerir cuantizacion adicional no documentada por el autor.
- Despliegue: al ser un modelo de clasificacion, no encaja en motores de generacion tipo vLLM/llama.cpp/Ollama. Las opciones compatibles son `text-embeddings-inference`, `transformers` con `AutoModelForSequenceClassification` y `flash_attention_2`, y servidores de clasificacion tipo TorchServe o FastAPI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.50ep | 7,5 B | No disponible (entrenado con 16.384) | No disponible | HF Hub (repo privado o de reciente creacion, 0 descargas) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 8 B aprox. | No disponible | No disponible | HF Hub |
| Skywork-Reward-Llama-3.1-8B | 8 B aprox. | 8.192 (tipico en la familia, no verificable) | Llama 3.1 Community | HF Hub |
| RewardBench leaderboard (otros reward models 7-8B) | 7-8 B | variable | variable | no disponible |

Compara principalmente parametros y disponibilidad; no se dispone de benchmarks comparativos publicados para este checkpoint especifico.

## Limitaciones y advertencias
- **Licencia no declarada**: la model card no especifica licencia. No usar en produccion comercial sin confirmar los terminos con el autor y con la licencia del modelo base (Skywork).
- **Riesgo de alucinacion**: como reward model no genera texto, pero sus puntuaciones pueden verse sesgadas por distribucion del dataset `medical`. Fuera de dominio, la fiabilidad puede degradarse.
- **Idiomas**: no se declara que idiomas soporta; el entrenamiento proviene de un dataset presumiblemente predominantemente ingles y no se garantiza buen comportamiento en castellano u otros idiomas.
- **Dominio limitado**: el fine-tuning se hizo sobre un subconjunto `medical` de RubricHub; usar en otros dominios puede suponer una caida de precision no cuantificada.
- **Contexto efectivo no verificado**: aunque el entrenamiento empleo 16.384 tokens, no hay evidencia en la card de que el modelo mantenga calidad en secuencias largas en inferencia.
- **Precision numerica**: si se carga en BF16 completo (sin mantener la cabeza `score` en FP32) se puede degradar la precision de las puntuaciones; la propia model card recomienda `model.model.to(torch.bfloat16)` y dejar la cabeza en FP32.
- **Estado del checkpoint**: `0.50ep` es un checkpoint intermedio, no el final del entrenamiento; el rendimiento puede no reflejar el mejor estado.
- **Repo de muy reciente creacion**: 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en comunidad ni validacion externa.
- **Caveat de formato**: es un modelo discriminativo; no debe usarse como generador. Requiere consumir `logits` o salida escalar como score.

## Enlaces
- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-revised
- Referencia general de pickling en multiprocessing (unico resultado de busqueda web encontrado, no relevante al modelo): https://stackoverflow.com/questions/8804830/python-multiprocessing-picklingerror-cant-pickle-type-function
