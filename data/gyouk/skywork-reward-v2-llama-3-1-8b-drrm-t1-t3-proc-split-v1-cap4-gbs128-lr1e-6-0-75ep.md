# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.75ep

## Resumen
Se trata de un checkpoint de tipo reward model (modelo de recompensa) discriminativo basado en Bradley-Terry, obtenido mediante fine-tuning del modelo `Skywork/Skywork-Reward-V2-Llama-3.1-8B` del autor gyouk y publicado en Hugging Face con fecha de diciembre de 2026. Su arquitectura es un transformer tipo Llama-3.1 de aproximadamente 7.500 millones de parámetros (7.504.928.768 según los metadatos del Hub), ajustado para tareas de clasificación de texto con una cabeza de puntuación escalar (`score`), lo que permite puntuar respuestas y ordenar pares de completaciones.

El caso de uso inmediato es la evaluación y el entrenamiento de sistemas de IA mediante RLHF o ranking de respuestas en el dominio médico: el autor indica que el ajuste se realizó sobre el subconjunto `medical` del dataset `DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap`, con un protocolo estricto de separación de respuestas entre particiones, anti-bloat y un reparto equilibrado 50:50 de bins. Es relevante porque los modelos de recompensa específicos de dominio son piezas clave para evaluar y alinear modelos generativos en aplicaciones sanitarias.

El contexto de entrenamiento es de 16.384 tokens con truncamiento por la derecha, y los pesos se guardan íntegramente en FP32 (aproximadamente 30 GB en el repo, correspondientes a la cabeza y el backbone en precisión completa). En el momento de la consulta el modelo tiene 0 descargas y 0 likes, por lo que se trata de una publicación reciente y sin validación comunitaria aún.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Llama-3.1 (derivado de Skywork/Skywork-Reward-V2-Llama-3.1-8B) con cabeza de clasificación escalar (`score`) |
| Parámetros totales | 7.504.928.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurada en entrenamiento con truncamiento por la derecha) |
| Tipos de cuantización | No disponible (los pesos publicados están en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponibles (no se declara cobertura multilingüe específica) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 30,0 GB) |

## Arquitectura y entrenamiento
El modelo parte de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, un transformer decoder-only de la familia Llama-3.1 con 7.500 millones de parámetros, al que se le aplica un ajuste supervisado como reward model discriminativo siguiendo el esquema Bradley-Terry: se puntúan pares (respuesta preferida, respuesta rechazada) con una cabeza `score` y se optimiza la pérdida de log-verosimilitud logística sobre la diferencia de puntuaciones. La cabeza de puntuación y la pérdida se mantienen estrictamente en FP32, mientras que el cómputo del backbone se ejecuta en BF16, con pesos maestros en FP32.

El entrenamiento se llevó a cabo con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con un batch global de 128, tasa de aprendizaje 1e-6, weight decay 1e-3, planificador coseno con warmup del 5 % y una duración de 1 epoch (checkpoint al 0,75 epoch, step 549, epoch 0,7531). Los datos provienen del dataset `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap`, subconjunto `medical`, con separación estricta de respuestas entre conjuntos, control anti-bloat, un máximo de 4 pares por prompt y un reparto exacto 50:50 en bins tras el cap. No se documenta el uso de RLHF ni DPO adicionales, ni el número total de tokens o pares vistos durante el entrenamiento.

## Capacidades
- Puntuación escalar de respuestas de texto para ranking y evaluación (reward modeling) mediante Bradley-Terry.
- Clasificación de texto de una entrada con salida numérica (`num_labels=1`), apta para ordenar pares de completaciones.
- Evaluación especializada en el dominio médico, al haberse ajustado sobre el subconjunto `medical` del dataset de entrenamiento.
- Procesamiento de entradas de hasta 16.384 tokens, con truncamiento por la derecha.
- Integración con la librería `transformers` mediante `AutoModelForSequenceClassification` y soporte de `flash_attention_2`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints del Hub (`endpoints_compatible`).
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponibles documentadas.

## Casos de uso
- Alineación de modelos médicos mediante RLHF/DPO: el modelo actúa como recompensa para puntuar respuestas candidatas en un pipeline de preferencias, aprovechando sus 16.384 tokens de contexto para cubrir conversaciones clínicas largas.
- Filtrar y ordenar respuestas candidatas en un sistema de atención médica automatizada: dado un par de respuestas generadas por un LLM, el modelo devuelve una puntuación que permite seleccionar la más adecuada según los criterios aprendidos del dataset médico.
- Construcción de datasets de preferencias: un equipo de investigación puede usar el modelo para etiquetar pares de respuestas y crear datos de entrenamiento preferencial con mínimo esfuerzo humano.
- Evaluación interna de chatbots sanitarios: el reward model sirve como métrica automática de calidad frente a casos de prueba, complementando evaluaciones automáticas basadas en reglas o LLM-as-judge.
- Fine-tuning de asistentes clínicos en entornos con datos limitados: al estar especializado en el dominio médico, puede proporcionar señal de recompensa más fiable que reward models genéricos en prompts de salud.
- Investigación en robótica del razonamiento médico: el modelo permite estudiar cómo cambia la puntuación de respuestas ante variaciones de estructura (longitud, detalle, formato) gracias al control anti-bloat aplicado durante el ajuste.
- Despliegue como servicio de puntuación: la compatibilidad con Text Embeddings Inference y endpoints del Hub permite exponer un endpoint HTTP que reciba texto y devuelva un score para integrarlo en plataformas de evaluación continua.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 30 GB en FP32 (según el tamaño del repo y la configuración de pesos completos en `torch.float32`). Como el autor documenta un uso de backbone en BF16, una inferencia mixta (backbone BF16, cabeza FP32) se sitúa en el entorno de 15–16 GB de VRAM, sin contar memoria de activaciones.
- GPU recomendadas: el entrenamiento se realizó con 4× H100 80 GB; para inferencia de pesos FP32 completos se requiere una GPU con al menos 32 GB (A100 40 GB, H100, L40S). Para la ejecución mixta en BF16 bastaría una gama con 16–24 GB.
- Compatibilidad con GPU de consumo: la versión BF16 (sin cuantizar) podría ejecutarse en RTX 4080/4090 de 16–24 GB; los pesos FP32 completos no caben en GPU de consumo de 24 GB sin descarga a memoria de sistema.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (documentado), `flash_attention_2`, y Text Embeddings Inference (tag `text-embeddings-inference`). No se documenta soporte para vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DRRM T1-T3 Proc split v1 cap4) | 7.504.928.768 | 16.384 tokens | Reward model Bradley-Terry (dominio médico) | No disponible | Hugging Face, publicación reciente |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7.500 millones aprox. | No disponible en la información proporcionada | Reward model general | No disponible | Hugging Face |
| ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap (dataset) | No aplica (dataset) | No aplica | Dataset de entrenamiento | No disponible | Hugging Face |

La comparativa con alternativas de la misma categoría (otros reward models de 7–8 B como Skywork-Reward-V2-Llama-3.1-8B o Qwen3-Reward) no puede elaborarse con datos verificados: la información disponible no incluye benchmarks propios del modelo ni resultados publicados de los competidores en el contexto de esta ficha.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo se ha ajustado exclusivamente sobre el subconjunto `medical` del dataset; puede presentar sesgos hacia patrones de respuesta propios del dominio clínico y penalizar respuestas correctas pero con estilo distinto.
- Riesgo de alucinación de puntuaciones: al ser un reward model, la salida es un score escalar que no está calibrado fuera de la distribución del entrenamiento; puntuaciones extremas deben interpretarse con cautela.
- Limitaciones de contexto: el entrenamiento se hizo con `max_length=16384` y truncamiento por la derecha; entradas más largas pierden información sin aviso explícito.
- Los idiomas soportados no están documentados, por lo que el comportamiento fuera del inglés o castellano no puede garantizarse.
- Licencia no disponible: antes de cualquier uso comercial o en producción es imprescindible verificar las condiciones del modelo base `Skywork/Skywork-Reward-V2-Llama-3.1-8B` y del autor; la ausencia de licencia explícita supone un riesgo legal.
- Procedencia dudosa del dataset: el dataset de entrenamiento lleva el nombre de un modelo `Qwen3.5-9B` no investigado en este contexto, por lo que conviene auditar su origen y calidad antes de confiar en el reward model.
- Estado de publicación: 0 descargas y 0 likes en el momento de la consulta; se trata de un checkpoint de investigación sin validación externa ni benchmarks publicados.
- Precisión: el autor documenta que los pesos publicados están en FP32 (30 GB); cargar el modelo en BF16 reduce el uso de memoria pero introduce una desviación respecto a la precisión de entrenamiento, y la cabeza `score` debe mantenerse en FP32 para preservar la fidelidad de las puntuaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4-gbs128-lr1e-6-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap
