# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-1.00ep es un modelo de recompensa (reward model) de tipo Bradley-Terry discriminativo, obtenido mediante fine-tuning de Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `medical` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas generadas por modelos de lenguaje para tareas de alineamiento (RLHF, RLAIF, best-of-N, filtrado de datos), con especializacion en el dominio medico.

El modelo parte de la arquitectura Llama-3.1-8B (transformer decoder-only con 7.504.928.768 parametros) y anade una cabeza de clasificacion de una sola etiqueta (`score`) que produce un escalar de recompensa. Se entrena con un objetivo Bradley-Terry en precision mixta (backbone BF16, pesos maestros y cabeza de score en FP32) y una longitud maxima de 16.384 tokens, lo que permite evaluar pares de respuestas largas dentro de un mismo contexto.

Es relevante porque los reward models especializados por dominio son piezas clave para pipelines de RLHF en entornos regulados como el sanitario, donde las preferencias genericas no capturan bien criterios de seguridad clinica, exhaustividad o trazabilidad. El checkpoint corresponde a 1 epoca completa sobre el subconjunto medico y se distribuye en safetensors FP32 (30 GB de repositorio), lo que facilita su uso con Transformers y su integracion en infraestructuras de text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.1) con cabeza de clasificacion escalar para reward modeling (Bradley-Terry) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento (max_length=16384, truncamiento por la derecha); contexto nativo del backbone Llama-3.1-8B: 131.072 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo es un reward model discriminativo construido sobre el backbone Llama-3.1-8B, al que se le anade una cabeza lineal de una sola salida (`num_labels=1`) que genera una puntuacion escalar por par (prompt, respuesta). El entrenamiento sigue el paradigma Bradley-Terry: dados pares de respuestas preferidas y rechazadas, se optimiza la probabilidad logistica de que la respuesta preferida reciba mayor score. La innovacion practica esta en la precision: se entrena con computo BF16 en el backbone, pesos maestros FP32 y cabeza de score junto con la perdida Bradley-Terry estrictamente en FP32, lo que reduce el ruido numerico en la senal de recompensa. Los pesos guardados estan en FP32 completo, incluida `score.weight`.

El fine-tuning se realizo con PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y una sola epoca. El dataset de entrenamiento es el subconjunto `medical` de ChuGyouk/RubricHub-RM-Distill-v2-dedup, un corpus de destilacion de preferencias construido con rubricas. El checkpoint publicado corresponde al paso final de la epoca 1.0. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o RLHF posterior sobre el propio reward model.

## Capacidades

- Puntuacion de respuestas: genera un score escalar por par (prompt, respuesta) utilizable para ranking, best-of-N y filtrado de datos.
- Reward modeling Bradley-Terry: entrenado explicitamente para modelar preferencias por pares, no para generar texto libre.
- Especializacion medica: el fine-tuning se realizo sobre el subconjunto `medical` de RubricHub, por lo que las preferencias aprendidas estan sesgadas hacia criterios clinicos y de exhaustividad documental.
- Contexto largo: soporta entradas de hasta 16.384 tokens en entrenamiento, adecuado para respuestas extensas o prompts con mucho contexto.
- Integracion con text-embeddings-inference: el modelo declara compatibilidad con endpoints de TEI para servir puntuaciones como servicio.
- Soporte de tool calling / function calling: no disponible (no es una capacidad del modelo).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa; el modelo solo emite scores.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- RLHF en dominio sanitario: usar el score como recompensa en un pipeline PPO/DPO para ajustar un LLM asistente clinico, penalizando respuestas incompletas o inseguras y premiando exhaustividad y trazabilidad.
- Best-of-N en generacion de informes medicos: generar N candidatos con un LLM y seleccionar el de mayor score para resumir historiales o notas clinicas, reduciendo el riesgo de omisiones.
- Filtrado de datasets medicos: puntuar pares (pregunta, respuesta) en corpus de destilacion y descartar los de baja calidad antes de usarlos en entrenamiento supervisado.
- Evaluacion automatica de asistentes conversacionales: sustituir o complementar evaluaciones humanas en pruebas de regresion de chatbots de salud, comparando puntuaciones entre versiones del modelo generador.
- Reranking en RAG clinico: dado un prompt y varias respuestas candidatas generadas a partir de documentos recuperados, ordenar por preferencia aprendida antes de mostrar al usuario.
- Servicio de scoring via TEI: desplegar el modelo con text-embeddings-inference y exponer un endpoint HTTP que devuelva la recompensa para integrarla en pipelines de CI/CD de evaluacion de LLMs.
- Investigacion en reward modeling: usar el checkpoint como baseline especializado por dominio para estudiar transferencia de preferencias entre dominios general y medico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos, mas activaciones; se recomienda al menos 40 GB para inferencia comoda con `max_length` alto.
- VRAM estimada en BF16 (backbone convertido a BF16, cabeza en FP32): aproximadamente 15-16 GB para pesos, mas cache KV; con contexto de 16.384 tokens y batch pequeno, 24 GB son un minimo razonable.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para produccion; RTX 4090 24 GB para inferencia en BF16 con batch 1 y contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 24 GB o RTX 3090 24 GB con backbone en BF16 y contexto limitado; en FP32 completo no cabe en GPUs de 24 GB.
- Opciones de despliegue: Transformers (`AutoModelForSequenceClassification`), text-embeddings-inference (declarado compatible), y servidores propios con FlashAttention 2 (`attn_implementation="flash_attention_2"`). No se documentan soportes para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-1.00ep | 7,5 B | 16.384 (entrenamiento) | Reward model medico (Bradley-Terry) | no disponible | Hugging Face |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | 7,5 B | 16.384 (entrenamiento) | Reward model general | no disponible | Hugging Face |
| Modelos de recompensa generalistas de 7-8 B (p. ej. variantes de ArmoRM o Nemotron-RM) | 7-8 B | variable | Reward model general | variable | Hugging Face |

La comparativa detallada con benchmarks no esta disponible en la informacion proporcionada; no se han publicado numeros que permitan contrastar rendimiento frente al modelo base ni frente a alternativas.

## Limitaciones y advertencias

- Es un reward model, no un modelo generativo: no debe usarse para producir texto, solo para puntuar respuestas.
- Especializacion estrecha: el fine-tuning se limita al subconjunto `medical`; su comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Licencia no disponible: antes de uso comercial es imprescindible verificar los terminos del modelo base Skywork y del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup, ademas de la licencia del propio checkpoint.
- Riesgo de sobreajuste a rubricas: al entrenarse sobre preferencias destiladas con rubricas, puede premiar respuestas que cumplen la rubrica aunque sean factualmente incorrectas; no sustituye validacion clinica humana.
- Sesgos desconocidos: no se documentan analisis de sesgo por idioma, demografia ni especialidad medica.
- Idiomas no documentados: no hay garantia de calidad en castellano ni en otros idiomas distintos del usado en el dataset de entrenamiento.
- Alucinacion indirecta: el score puede favorecer respuestas fluidas y extensas aunque contengan afirmaciones no verificadas, por lo que su uso en best-of-N debe combinarse con verificacion factual.
- Contexto de entrenamiento limitado a 16.384 tokens con truncamiento por la derecha: respuestas mas largas se recortan y pueden puntuarse de forma incompleta.
- Repositorio de 30 GB en FP32: coste de almacenamiento y de transferencia elevado; la conversion a BF16 para servir requiere pasos manuales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en tareas medicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
- Repositorio Skywork-Reward-V2 (referencia del modelo base): https://github.com/SkyworkAI/Skywork-Reward-V2
