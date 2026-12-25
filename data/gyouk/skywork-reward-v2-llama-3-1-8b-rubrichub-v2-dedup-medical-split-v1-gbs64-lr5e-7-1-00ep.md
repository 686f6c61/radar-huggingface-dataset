# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-1.00ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-1.00ep es un modelo de recompensa discriminativo de tipo Bradley-Terry, obtenido mediante ajuste fino supervisado del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y esta especializado en el subconjunto medico del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1, que contiene 63.989 ejemplos de entrenamiento y 3.437 de validacion.

El modelo resuelve la tarea de puntuar respuestas generadas por otros LLM en dominios medicos, asignando una puntuacion escalar util para RLHF, ranking de candidatos o filtrado de datos sinteticos. Su relevancia radica en que aplica un esquema de entrenamiento cuidadoso (FSDP2 con 4 GPU H100 de 80 GB, ventana de 16.384 tokens, precisión mixta BF16/FP32 estricta en la cabeza de puntuacion y la perdida Bradley-Terry) sobre un backbone Llama 3.1 de aproximadamente 7.500 millones de parametros.

Al tratarse de un checkpoint experimental de un autor individual, con 0 descargas y 0 "likes" en el momento de la consulta, debe considerarse un artefacto de investigacion mas que un modelo de produccion consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) con cabeza de clasificacion escalar (`num_labels=1`) para recompensa Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens durante el entrenamiento (`max_length=16384`, truncamiento por la derecha); limite nativo de Llama 3.1 no especificado en la informacion disponible |
| Tipos de cuantizacion | No disponible (pesos guardados en FP32 completo; el autor sugiere BF16 para el backbone en inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `transformers`, tamano del repo 30,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model basado en la arquitectura Llama 3.1 de 8B parametros. Sobre ese backbone se ha realizado un ajuste fino con una cabeza de clasificacion de salida unica que produce una puntuacion escalar, entrenada con una funcion de perdida Bradley-Terry (comparacion por pares de respuestas preferidas frente a rechazadas). El entrenamiento se ejecuto con PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384` y truncamiento por la derecha, `global_batch_size=64`, tasa de aprendizaje `5e-7`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y una unica epoca sobre el subconjunto `medical` del dataset RubricHub-RM-Distill-v2-dedup (63.989 ejemplos de entrenamiento, 3.437 de validacion).

La innovacion tecnica destacable es la precision: el backbone se entrena en BF16 con pesos maestros en FP32, mientras que la cabeza `score.weight` y la perdida Bradley-Terry se mantienen estrictamente en FP32. Los pesos guardados estan en FP32 completo (`torch.float32`), lo que explica un repositorio de 30 GB. El autor recomienda en inferencia cargar con `dtype=torch.float32` y convertir despues el backbone a BF16 (`model.model.to(torch.bfloat16)`), conservando la cabeza de puntuacion en FP32.

## Capacidades

- Puntuacion de respuestas (reward scoring): genera un valor escalar para cada respuesta candidata, util para ranking y comparacion por pares.
- Clasificacion de texto orientada a preferencias (`text-classification` en el pipeline de Hugging Face).
- Especializacion en contenido medico: el ajuste se limita al subconjunto `medical` del dataset RubricHub.
- Entrada de contexto largo de hasta 16.384 tokens, adecuada para respuestas extensas o conversaciones con historial amplio.
- Compatible con `text-embeddings-inference` y con `transformers` (`AutoModelForSequenceClassification`, `num_labels=1`), ademas de endpoints compatibles.
- Soporte de Flash Attention 2 (`attn_implementation="flash_attention_2"`) en inferencia.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Ranking de respuestas medicas sinteticas: dado un prompt clinico y varias respuestas candidatas generadas por un LLM, el modelo asigna puntuaciones escalares que permiten ordenarlas y seleccionar la mejor para entrenar un modelo de politica.
- Generacion de datos de preferencia para RLHF: usar las puntuaciones del modelo para construir pares elegidos/rechazados a gran escala en dominios sanitarios sin depender de anotadores humanos.
- Filtrado de datasets medicos: puntuar corpus de preguntas y respuestas (por ejemplo, FAQ farmacologicas o guias clinicas) y descartar aquellos con puntuacion baja antes de incorporarlos a un corpus de entrenamiento.
- Evaluacion automatica de asistentes de salud: comparar respuestas de distintas versiones de un chatbot medico frente a un conjunto fijo de consultas y detectar regresiones en calidad mediante la puntuacion del reward model.
- Destilacion por recompensa: en un pipeline tipo RLAIF, puntuar rollouts de un modelo base y retropropagar la senal de recompensa en un bucle de refuerzo para afinar el comportamiento en tareas clinicas.
- Control de calidad en triaje conversacional: utilizar la puntuacion como umbral para decidir si una respuesta automatizada debe mostrarse al usuario o derivarse a revision humana.
- Re-ranking dentro de un pipeline de recuperacion aumentada (RAG) medico: puntuar varias respuestas candidatas generadas a partir de los mismos fragmentos recuperados y devolver solo la de mayor puntuacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: con pesos en FP32 completos serian necesarios unos 30 GB solo para los pesos; con backbone en BF16 y cabeza en FP32 la huella baja a aproximadamente 15-16 GB de pesos, mas memoria para activaciones y KV cache en funcion de la longitud de contexto.
- Primera opcion para inferencia: una sola GPU con 24 GB o mas (RTX 3090/4090, A10G, L4) es suficiente si se carga el backbone en BF16; para longitudes de contexto proximas a 16.384 tokens conviene una GPU de 40-80 GB (A100, H100) por el coste de activaciones.
- Entrenamiento: segun la model card, el ajuste se realizo con FSDP2 en 4 GPU H100 de 80 GB, lo que indica que reproducir el entrenamiento requiere un nodo multi-GPU de gama alta.
- Despliegue: compatible con `transformers` (clase `AutoModelForSequenceClassification` con `num_labels=1`), `text-embeddings-inference` y endpoints compatibles. No se documenta soporte directo de llama.cpp, Ollama, vLLM o TGI; al ser un modelo de clasificacion, conviene verificar la compatibilidad del motor elegido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Skywork-Reward-V2-Llama-3.1-8B, RubricHub medical split) | 7.504.928.768 | 16.384 tokens (entrenamiento) | Reward model Bradley-Terry especializado en medicina | No disponible | Ajuste de un solo autor sobre un dataset de destilacion por rubricas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | No especificado en la informacion disponible (familia 8B) | No especificado | Reward model generalista | No disponible en la informacion proporcionada | Modelo base del anterior |
| Resto de variantes RubricHub-RM-Distill-v2 | No disponibles | No disponibles | Reward models ajustados sobre el mismo corpus | No disponible | No se han encontrado datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Es un checkpoint experimental publicado por un autor individual con 0 descargas y 0 "likes" en el momento de la consulta; no hay evidencia publicada de su rendimiento.
- No hay resultados de benchmarks publicados; la calidad de la puntuacion no esta cuantificada.
- Sesgos conocidos: no disponibles. Al estar especializado en el subconjunto medico, puede penalizar respuestas correctas fuera de ese dominio.
- Riesgo de alucinacion: no aplica en la generacion de texto (es un modelo discriminativo), pero las puntuaciones pueden amplificar sesgos presentes en los datos de destilacion.
- Licencia no disponible: antes de cualquier uso comercial debe verificarse la licencia del modelo base Skywork-Reward-V2-Llama-3.1-8B y de la familia Llama 3.1 que subyace.
- Longitud de contexto efectiva de 16.384 tokens en entrenamiento; entradas mas largas se truncan por la derecha, lo que puede sesgar la puntuacion de respuestas extensas.
- Los pesos se almacenan en FP32 (30 GB de repositorio); en produccion es necesario aplicar la conversion del backbone a BF16 para evitar un coste de memoria excesivo.
- No se documenta soporte multilingue especifico: la informacion sobre idiomas es "no disponible".
- No se han publicado metricas de latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-1.00ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
