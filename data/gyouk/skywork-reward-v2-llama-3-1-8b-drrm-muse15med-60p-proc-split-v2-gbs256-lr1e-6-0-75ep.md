# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.75ep

## Resumen

El modelo `gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.75ep` es un modelo de recompensa (reward model) de tipo clasificación de texto, afinado por el usuario `gyouk` a partir de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`. Su función es puntuar pares de respuestas o preferencias en el dominio médico, entrenado con un esquema Bradley-Terry sobre el config `medical` del dataset `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2`.

El modelo cuenta con 7.504.928.768 parámetros de pesos completos (aproximadamente 7,5 mil millones) y se distribuye en formato safetensors dentro de la librería `transformers`, con un tamaño de repositorio de 30,0 GB, lo que sugiere la presencia de múltiples checkpoints o precisiones. Es relevante ahora porque representa una pieza especializada dentro del ecosistema de modelos de recompensa para RLHF y ranking médico, aunque su licencia, idiomas y benchmarks no están documentados en la información disponible.

Este es un checkpoint intermedio (`checkpoint-1575`, equivalente a 0,75 épocas) con configuración de entrenamiento explícita: batch global de 256, learning rate de 1e-6 con decaimiento coseno y 5 % de warmup, weight decay de 1e-3 y longitud máxima de 16 384 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1), cabeza de clasificación con `score.weight` en FP32 sobre backbone en BF16 |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repositorio; el entrenamiento usó Max Length = 16 384 |
| Tipos de cuantizacion | no disponible (solo safetensors en BF16/FP32 según metadatos) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`transformers`), repositorio de 30,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.1 de 8B del modelo base `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, un transformer decoder-only adaptado como reward model mediante una cabeza de puntuación (`score.weight`) que se entrena en FP32 mientras el backbone se mantiene en BF16. La pérdida empleada es del tipo Bradley-Terry, típica de los modelos de preferencia por pares, y el conjunto de entrenamiento corresponde a la configuración `medical` del dataset `DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2`.

El proceso de afinado corresponde a la ejecución de `W&B` `chugyouk/verl-DRRM-rm-ft/runs/slpowz5f`, con batch global de 256, learning rate 1e-6 con decaimiento coseno y 5 % de warmup, weight decay 1e-3 y longitud máxima de 16 384 tokens. El checkpoint resultante (`checkpoint-1575`, 0,75 épocas) es un estado intermedio de entrenamiento, no un modelo final convergido.

## Capacidades

- Puntuación de textos y pares de respuestas en tareas de preferencia (text-classification / reward modeling).
- Entrenamiento específico sobre datos médicos, por lo que su señal de ranking está orientada al dominio sanitario.
- Pipeline `transformers` con `text-classification` y compatibilidad declarada con `text-embeddings-inference` y `endpoints_compatible`.
- Soporte de contextos largos en entrenamiento (hasta 16 384 tokens), útil para pares de documentos extensos.
- No documenta tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.
- No documenta idiomas oficiales soportados.

## Casos de uso

- **Selección de respuestas médicas en RLHF:** el modelo puntúa pares de respuestas generadas por un LLM para construir señales de preferencia en ajuste de alineación (DPO/PPO), aprovechando el dataset médico con el que se afinó.
- **Ranking de respuestas en asistentes clínicos:** filtrar y ordenar candidatos de respuesta de un asistente médico antes de mostrarlos al usuario final, usando la puntuación Bradley-Terry como proxy de calidad.
- **Evaluación automatizada de QA biomédico:** puntuar pares de respuestas en conjuntos de evaluación médica para medir la calidad relativa de distintos modelos sin anotación humana.
- **Filtrado de datos sintéticos médicos:** descartar respuestas de baja calidad generadas por modelos base durante la construcción de datasets para el dominio sanitario.
- **Priorización en pipelines de revisión clínica:** ordenar resúmenes o borradores de informes médicos para que los revisores humanos atiendan primero los casos con menor puntuación.
- **Despliegue como servicio de puntuación:** exponer el modelo mediante `text-embeddings-inference` o endpoints compatibles para consultas de ranking desde un servicio de orquestación de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15-16 GB solo para pesos del backbone (7,5B × 2 bytes) más overhead de activaciones y la cabeza `score.weight` en FP32 para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para contextos de hasta 16 384 tokens.
- En consumer GPU: modelos de 24 GB (RTX 4090, RTX 3090) pueden alojar el modelo en BF16 con contextos moderados o mediante cuantización a 8/4 bits.
- Opciones de despliegue: `transformers` estándar, `text-embeddings-inference` (declarado en tags) y endpoints compatibles; no se documentan instrucciones específicas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyouk/…Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.75ep | 7,5B | 16 384 (entrenamiento) | Reward model médico (Bradley-Terry) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | ~8B | no disponible | Reward model generalista | no disponible en la información | Hugging Face |
| Otros reward models del ecosistema Skywork-Reward-V2 | no disponible | no disponible | Reward models | no disponible | Hugging Face |

La comparativa se limita al modelo base declarado, del que este checkpoint es un afinado intermedio. No hay datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: el uso comercial debe verificarse antes de producción, dado que la licencia del modelo no aparece en los metadatos.
- Es un checkpoint intermedio (0,75 épocas, step 1575) y no un modelo final convergido; su calidad como reward model puede ser inferior a la de la versión final del mismo ajuste.
- Entrenado específicamente en datos médicos de un dataset concreto (`Muse15Med-60p-Proc-split-v2`): su capacidad de generalización fuera del dominio sanitario es incierta.
- Riesgo de sesgos heredados del modelo base Llama 3.1 y del dataset de preferencias, no evaluados en la información disponible.
- No hay resultados de benchmarks publicados que validen su calidad como reward model.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Repositorio de 30 GB con 0 descargas y 0 likes: no hay evidencia comunitaria de uso ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2
