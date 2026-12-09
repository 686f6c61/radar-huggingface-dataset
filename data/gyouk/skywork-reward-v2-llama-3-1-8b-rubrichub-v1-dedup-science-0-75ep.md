# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.75ep es un modelo de recompensa (reward model) de tipo discriminativo basado en la formulacion Bradley-Terry, desarrollado por el usuario gyouk como fine-tuning del modelo Skywork/Skywork-Reward-V2-Llama-3.1-8B. Su funcion es puntuar respuestas generadas por modelos de lenguaje para su uso en pipelines de RLHF, RLAIF o seleccion de respuestas (best-of-N), asignando una puntuacion escalar a un par prompt-respuesta.

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (7.504.928.768 parametros reales segun los pesos en safetensors) y ha sido ajustado sobre el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. Se trata de un checkpoint intermedio (0.75ep, step 417) de un entrenamiento planificado a 1 epoca, orientado a evaluar la calidad de respuestas en dominios cientificos mediante criterios tipo rubrica.

Es relevante porque los reward models especializados por dominio son un componente clave en pipelines de alineamiento y evaluacion automatica. Este checkpoint concreto es un artefacto de investigacion con cero descargas y sin licencia declarada, por lo que debe tratarse como material experimental mas que como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion (`score` head) para reward modeling Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncacion por la derecha) |
| Tipos de cuantizacion | No disponible (pesos guardados en FP32; el autor documenta uso en BF16 para el backbone) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32, incluido `score.weight`) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 de 8B parametros adaptado a clasificacion de secuencias con `num_labels=1`. La cabeza `score` proyecta el estado final a un escalar que se interpreta como recompensa bajo un objetivo Bradley-Terry, comparando pares de respuestas (preferida vs. rechazada). El backbone es un transformer decoder-only estandar con atencion causal; el autor recomienda `flash_attention_2` para inferencia.

El entrenamiento se realizo con PyTorch FSDP2, `max_length=16384` con truncacion por la derecha, `global_batch_size=64`, learning rate `5e-7`, weight decay `1e-3`, schedule coseno con `warmup=0.05` y 1 epoca planificada. La precision combina computo del backbone en BF16 con pesos maestros en FP32 y una cabeza `score` y perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo. El checkpoint publicado corresponde al step 417 (epoca 0.754), es decir, un punto intermedio del entrenamiento, no el modelo final. El dataset de ajuste es el subconjunto `science` de ChuGyouk/RubricHub-RM-Distill-v1-dedup, orientado a destilacion de preferencias guiadas por rubricas.

## Capacidades

- Puntuacion de respuestas: asigna un score escalar a un par prompt-respuesta para ranking y seleccion.
- Evaluacion en dominio cientifico: ajustado especificamente sobre el subconjunto `science`, lo que lo hace adecuado para juzgar respuestas tecnicas y cientificas.
- Reward modeling Bradley-Terry: compatible con pipelines de RLHF/RLAIF y best-of-N.
- Contexto largo: soporta entradas de hasta 16.384 tokens, util para respuestas extensas o prompts con documentos largos.
- Integracion con transformers: cargable con `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun tags del repo).
- No soporta generacion de texto, tool calling ni capacidades de agente: es un modelo discriminativo, no generativo.

## Casos de uso

- Seleccion best-of-N en generacion cientifica: dado un prompt y N respuestas candidatas de un LLM, el modelo las puntua y se selecciona la de mayor score, mejorando la calidad sin reentrenar el generador.
- Filtrado de datos de entrenamiento: puntuar pares prompt-respuesta de un corpus cientifico para descartar respuestas de baja calidad antes de usarlas en SFT.
- RLHF/RLAIF en dominios tecnicos: usar el score como funcion de recompensa en un pipeline de optimizacion de politicas para tareas de ciencia y tecnologia.
- Evaluacion automatica de asistentes cientificos: comparar versiones de un modelo o de un prompt midiendo el score medio sobre un conjunto de evaluacion de dominio cientifico.
- Deteccion de respuestas alucinadas o de baja calidad: respuestas con scores bajos pueden marcarse para revision humana en un sistema de control de calidad.
- Ranking en sistemas de recuperacion aumentada (RAG) cientifico: puntuar respuestas generadas a partir de documentos para elegir la mejor antes de mostrarla al usuario.
- Investigacion sobre reward models: al ser un checkpoint intermedio con configuracion documentada, sirve para estudiar el efecto de la epoca y del subconjunto de datos en la calidad del reward.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para los pesos (7.500 M parametros x 4 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en BF16 (recomendado por el autor): aproximadamente 15 GB para los pesos del backbone, mas la cabeza `score` en FP32 (despreciable) y activaciones.
- GPU recomendadas: A100 40/80 GB o H100 para FP32 completo y contextos de 16k; A100 40 GB o L40S en BF16.
- Consumer GPU: en BF16 cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen limitado para contextos largos; en FP32 no cabe en ninguna consumer actual.
- Opciones de despliegue: transformers con `flash_attention_2`; text-embeddings-inference segun tags; vLLM y llama.cpp no estan documentados para este modelo de reward en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RubricHub science 0.75ep) | 7,5 B | 16.384 | Ciencia (subconjunto) | No disponible | HF, 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 8 B aprox. | No disponible | General | No disponible | HF |
| Reward models Llama-3.1-8B de la familia Skywork-Reward-V2 | 8 B aprox. | No disponible | General | No disponible | HF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (0.75 epoca): no es el modelo final del entrenamiento; su calidad puede ser inferior a la de un checkpoint completo.
- Especializado en dominio cientifico: su rendimiento fuera del subconjunto `science` puede degradarse respecto al modelo base.
- Sin licencia declarada: no hay garantia de uso comercial; debe contactarse con el autor antes de cualquier uso en produccion.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Riesgo de sesgo heredado del modelo base Llama 3.1 y del dataset de destilacion; no se documentan analisis de sesgo.
- Riesgo de alucinacion indirecta: como reward model, puede sobrevalorar respuestas plausibles pero incorrectas si el dataset de preferencias no las penaliza.
- Idiomas no documentados: se desconoce el soporte multilingue real.
- Uso discriminativo unicamente: no genera texto ni soporta tool calling; no debe emplearse como LLM.
- Pesos en FP32: el repositorio ocupa 30 GB, lo que encarece el almacenamiento y la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
