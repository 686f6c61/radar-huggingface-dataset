# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-1.00ep es un modelo de recompensa discriminativo (reward model) de tipo Bradley-Terry, obtenido mediante ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `medical` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (63.989 ejemplos de entrenamiento y 3.437 de validacion). Lo publica el usuario de Hugging Face `gyouk` y esta pensado para puntuar respuestas y construir preferencias en el dominio biomedico y sanitario.

El modelo parte de una arquitectura Llama-3.1-8B con cabeza de clasificacion de una sola etiqueta (`num_labels=1`) y 7.504.928.768 parametros de pesos completos. En lugar de generar texto, produce una puntuacion escalar por par (consulta, respuesta), lo que permite ordenar candidatos, alimentar pipelines de RLHF o DPO y filtrar respuestas en entornos clinicos. Su relevancia actual radica en que es un checkpoint final de una receta reproducible (FSDP2, 4x H100 80GB, batch global 64, learning rate 1e-6, una epoca) y en que conserva pesos en FP32 completos con una cabeza `score` en FP32 separada del backbone en BF16.

Se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, por lo que debe tratarse como material de evaluacion y no como componente listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama-3.1 con cabeza de clasificacion (`AutoModelForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; durante el entrenamiento se uso `max_length=16384` con truncado por la derecha |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en FP32 (`torch.float32`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 30,0 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino discriminativo del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B, que a su vez se apoya en Llama-3.1-8B. La cabeza es una unica salida escalar entrenada con perdida Bradley-Terry sobre pares de preferencia, lo que convierte al modelo en un evaluador de respuestas en lugar de un generador. El pipeline declarado en el Hub es `text-classification` y el modelo es compatible con `text-embeddings-inference` y con endpoints, aunque su funcion real es la puntuacion de respuestas.

El entrenamiento se realizo sobre el subconjunto `medical` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (63.989 ejemplos de entrenamiento, 3.437 de validacion), con PyTorch FSDP2 en 4x H100 80GB, `max_length=16384` con truncado por la derecha, batch global de 64, learning rate 1e-6, weight decay 1e-3, schedule coseno con calentamiento del 5 % y una unica epoca. La precision de entrenamiento combino calculo BF16 en el backbone con pesos maestros en FP32, manteniendo la cabeza `score` y la perdida Bradley-Terry estrictamente en FP32. El checkpoint publicado corresponde a la epoca 1.0 (step `final`) y los pesos guardados estan en FP32 completo, incluido `score.weight`.

## Capacidades

- Puntuacion escalar de respuestas (reward scoring) para pares consulta-respuesta en dominios medicos y sanitarios.
- Ordenacion de candidatos y construccion de preferencias para pipelines de RLHF, DPO o rejection sampling.
- Clasificacion y filtrado de respuestas generadas por otros modelos en evaluacion de calidad.
- Razonamiento implicito sobre contenido clinico heredado del backbone Llama-3.1-8B ajustado sobre datos medicos.
- Acepta entradas de hasta 16.384 tokens en la configuracion de entrenamiento, util para historiales clinicos largos o registros de conversacion extensos.
- No es un modelo generativo: no produce texto, codigo ni tool calling.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso

- Filtrado de respuestas medicas en un pipeline de datos sinteticos: puntuar multiples candidatos generados por un LLM y conservar las de mayor recompensa antes de entrenar un modelo clinico.
- Entrenamiento con DPO o RLHF en un asistente sanitario: usar las puntuaciones como senal de recompensa para alinear un generador con respuestas clinicamente preferidas.
- Evaluacion automatica de resumenes de informes clinicos: comparar resumenes candidatos frente a la nota original y seleccionar el mas fiel segun la puntuacion del reward model.
- Gestion de colas de triaje en atencion primaria: ordenar borradores de respuesta a consultas de pacientes para que un profesional revise primero los casos con mayor ambiguedad.
- Control de calidad en generacion de documentacion regulatoria: descartar borradores que el modelo puntua como menos consistentes con la evidencia disponible antes de la revision humana.
- Investigacion sobre datasets medicos de preferencia: reproducir la receta para obtener checkpoints comparables y medir el efecto del ajuste especifico de dominio frente al modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B.
- Servicio interno de puntuacion via `text-embeddings-inference` o endpoints compatibles, integrado en un sistema que ordena respuestas candidatas antes de mostrarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluacion de preferencias, y unicamente declara el tamano de los splits de entrenamiento y validacion.

## Requisitos de hardware

- Pesos publicados en FP32 completo: aproximadamente 30 GB en disco y en VRAM si se cargan tal cual (7.504.928.768 parametros x 4 bytes).
- Carga recomendada por el autor: backbone en BF16 (unos 15 GB) con la cabeza `score` en FP32, con `dtype=torch.float32` y `attn_implementation="flash_attention_2"`.
- Entrenamiento observado en 4x H100 80GB con FSDP2, `max_length=16384` y batch global 64.
- Inferencia en una H100 80GB o A100 80GB sin problemas; en A100 40GB o RTX 4090 (24 GB) cabe en BF16 si se ajusta `max_length`, aunque en FP32 completo cabe en tarjetas de 40 GB o mas.
- Despliegue: `transformers` con `AutoModelForSequenceClassification`; el Hub declara compatibilidad con `text-embeddings-inference` y endpoints. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-1.00ep | 7.504.928.768 | no disponible (16.384 en entrenamiento) | no disponible | Ajuste especifico en dominio medico; 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 8B (clase 7,5B segun el ajuste) | no disponible | no disponible | Modelo base generalista del que parte este checkpoint |
| Otros reward models de dominio medico | no disponible | no disponible | no disponible | No se dispone de informacion de alternativas comparables |

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin aclaracion del autor.
- Modelo de investigacion con 0 descargas y 0 likes; no hay evidencia publica de validacion en produccion.
- Es un modelo discriminativo: no genera texto, codigo ni llamadas a herramientas.
- Se ha ajustado exclusivamente sobre el subconjunto `medical`; su comportamiento fuera del dominio sanitario no esta documentado.
- Riesgo de alucinacion y de sesgos propios de los datos de preferencia del dominio medico; no sustituye la revision de un profesional sanitario.
- Los pesos se publican en FP32, lo que duplica el requisito de memoria frente a cargas habituales en BF16.
- No se especifican idiomas soportados ni resultados de benchmarks; la evaluacion debe realizarse con datos propios.
- El contexto real de inferencia no esta garantizado aunque el entrenamiento usara 16.384 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de ajuste: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
