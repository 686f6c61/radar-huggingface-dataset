# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.50ep es un modelo de recompensa discriminativo basado en Bradley-Terry, obtenido mediante ajuste fino de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`. Lo publica el usuario gyouk en Hugging Face y se enmarca en el dataset DRRM-RubricHub, en concreto en su subconjunto `medical` con 422.293 ejemplos de entrenamiento y 22.074 de validación.

El modelo no genera texto: es un clasificador de secuencias (`text-classification`) con una única etiqueta numérica que actúa como puntuación de recompensa para ordenar pares de respuestas. Esto lo hace adecuado para pipelines de RLHF, DPO y filtrado de datos, donde se necesita una señal escalar fiable sobre la calidad de una respuesta, en este caso orientada a dominios médicos y a rúbricas de evaluación.

El checkpoint corresponde al 50% de una época (paso 826, época 0,5007), entrenado en 4 GPU H100 de 80 GB con FSDP2 sobre el backbone Llama 3.1 de 8B. Por su tamaño (7.504.928.768 parámetros) y su licencia no especificada, es un candidato relevante para equipos que ya trabajan con la familia Skywork-Reward-V2 y quieren una versión especializada en evaluación médica con rúbricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama 3.1 con cabeza de clasificación (`AutoModelForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens durante entrenamiento (`max_length=16384`, truncado por la derecha); contexto nativo de Llama 3.1: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dataset de entrenamiento etiquetado como `medical`) |
| Licencia | no disponible |
| Formato de pesos | safetensors en FP32 (`torch.float32`, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, un backbone Llama 3.1 de aproximadamente 7,5 mil millones de parámetros, y le añade una cabeza de clasificación con `num_labels=1` para producir una puntuación escalar. El ajuste se realiza con una pérdida Bradley-Terry discriminativa, que compara pares de respuestas y aprende a asignar una puntuación mayor a la preferida.

El entrenamiento emplea PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384` y truncado por la derecha, `global_batch_size=256`, `lr=5e-7`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y una época completa. El cómputo del backbone se realiza en BF16, los pesos maestros en FP32 y la cabeza `score` junto con la pérdida Bradley-Terry en FP32 estricto. Los pesos finales se guardan en FP32 completo, lo que aumenta el tamaño del repositorio (30,0 GB) frente a un checkpoint BF16 equivalente. El dataset de entrenamiento es `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1`, subconjunto `medical`, con 422.293 ejemplos de entrenamiento y 22.074 de validación.

## Capacidades

- Puntuación de recompensa discriminativa: asigna un único valor escalar a un texto o par prompt-respuesta, útil para ordenar candidatos.
- Clasificación de secuencias (`text-classification`) con una etiqueta numérica, compatible con `transformers` y `text-embeddings-inference`.
- Evaluación orientada a rúbricas en dominio médico, heredada del dataset `medical` de RubricHub.
- Manejo de entradas largas de hasta 16.384 tokens en inferencia, coherente con el `max_length` de entrenamiento.
- Integración con código basado en `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Uso en pipelines tipo Bradley-Terry para comparar pares de respuestas (mejor/peor).
- Soporte de `flash_attention_2` indicado en el ejemplo de la model card.
- Tool calling, agentes y razonamiento multi-paso: no disponibles; es un modelo de recompensa, no un generador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Filtrado de datos de entrenamiento en dominio médico: el modelo puntúa pares de respuestas generadas por un LLM y permite descartar las de menor calidad antes de construir datasets de SFT o DPO, aprovechando la especialización en el subconjunto `medical`.
- Recompensa en RLHF/DPO offline: integrado como modelo de recompensa para reordenar o etiquetar preferencias en pipelines de alineamiento con pérdida Bradley-Terry, dado que fue entrenado con ese objetivo.
- Evaluación automática de respuestas a preguntas clínicas: asignar una puntuación escalar a respuestas generadas frente a preguntas de un corpus médico para priorizar candidatos en una revisión humana posterior.
- Sistemas de best-of-N en asistencia sanitaria: generar N respuestas con un LLM y usar este modelo para seleccionar la mejor puntuada antes de mostrarla a un profesional, siempre con supervisión humana.
- Selección de respuestas en asistentes conversacionales: con hasta 16.384 tokens de entrada, se puede puntuar conversaciones multi-turno largas y decidir entre variantes generadas.
- Ajuste fino adicional sobre datos propios: es un punto de partida para reentrenar con rúbricas específicas de una organización, ya que parte de una base ya alineada a Bradley-Terry y a evaluación por rúbricas.
- Benchmarking interno de LLMs: usar las puntuaciones del modelo para comparar modelos generadores en tareas médicas rúbrica a rúbrica en lugar de métricas n-gram.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32 (formato de pesos del repo): aproximadamente 30 GB solo para pesos, más overhead de activaciones; requiere GPU con más de 32 GB si se carga tal cual.
- VRAM estimada en BF16: aproximadamente 15 GB para pesos más activaciones, lo que permite ejecutarlo en una RTX 4090 (24 GB) con secuencias moderadas.
- GPU recomendadas: H100 80 GB y A100 40/80 GB para entrenamiento, inferencia en producción con lotes grandes; RTX 4090 o L40S viables en BF16 para inferencia.
- Cabe en GPU de consumo en BF16 (RTX 4090, 24 GB); en FP32 no cabe en tarjetas de 24 GB.
- Opciones de despliegue: `transformers` (`AutoModelForSequenceClassification`) y `text-embeddings-inference`, que aparecen soportados por las etiquetas del repo. No hay confirmación de soporte con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.50ep) | 7,5 B | 16.384 (entrenamiento) | Reward model Bradley-Terry | no disponible | Hugging Face (0 descargas, 0 likes) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | no disponible en la informacion proporcionada | no disponible | Reward model | no disponible | Hugging Face |
| Otros modelos de la serie DRRM-RubricHub de gyouk | no disponible | no disponible | Reward model | no disponible | Hugging Face (perfil gyouk) |

## Limitaciones y advertencias

- Es un modelo de recompensa: no genera texto, no responde preguntas y no debe usarse como LLM.
- Riesgo de sobreajuste al dominio médico y a la distribución de rúbricas del dataset RubericHub; fuera de ese dominio la puntuación puede no ser fiable.
- Alucinación: al no generar texto no alucina contenido, pero puede asignar puntuaciones altas a respuestas factualmente incorrectas si el dataset de entrenamiento las premiaba.
- Sesgos: no se han documentado análisis de sesgos ni evaluaciones por subgrupos demográficos.
- Licencia no disponible: no se confirma permiso de uso comercial; conviene consultar la licencia del modelo base Skywork antes de desplegarlo en producción.
- El checkpoint corresponde al 50% de la primera época; si la curva de entrenamiento no estaba en su punto óptimo, existirán checkpoints posteriores potencialmente mejores.
- Los pesos están en FP32, lo que duplica los requisitos de almacenamiento y memoria respecto a una versión BF16.
- No hay información sobre idiomas soportados; el entrenamiento parece centrado en inglés por el dataset, con lo que el rendimiento en castellano no está garantizado.
- El modelo no ha publicado benchmarks, por lo que su calidad frente al modelo base no está verificada numéricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr5e-7-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1
- Perfil del autor: https://huggingface.co/gyouk
