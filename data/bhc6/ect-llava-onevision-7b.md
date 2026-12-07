# bhc6/ECT-LLaVA-OneVision-7B

## Resumen

ECT-LLaVA-OneVision-7B es un adaptador LoRA sobre el modelo multimodal LLaVA-OneVision-7B (backbone Qwen2-7B), desarrollado por el autor bhc6 como parte del trabajo de investigación "Speak When You See It: Proactive Task Assistants Should Wait for Evidence, Not the Clock" (arXiv:2611.30895). El modelo aborda un problema concreto de los asistentes proactivos: decidir cuándo intervenir durante una tarea guiada por vídeo, en lugar de hacerlo según un reloj fijo. El adaptador se entrena con la receta Evidence-Contrastive Training (ECT), que empareja cada ejemplo positivo con un negativo extraído de la misma grabación en el mismo instante temporal, de modo que el tiempo transcurrido por sí solo no pueda separar las etiquetas.

El modelo está especializado en detección de errores y confirmación de finalización de pasos en tareas de cocina egocéntricas, evaluado sobre el Qualcomm Interactive Cooking Dataset (QICD) y el benchmark Ego-MC-Bench. Su relevancia radica en que demuestra que la receta ECT es transferible a otro backbone (LLaVA-OneVision-7B frente al Qwen3-VL-2B del modelo principal del paper) y en que establece una comparación rigurosa frente a políticas "ciegas al vídeo" que solo usan el tiempo y las estadísticas del conjunto de entrenamiento.

El adaptador tiene un tamaño de repositorio de 0,6 GB y se distribuye bajo licencia de investigación restringida (qicd-research-only), lo que limita su uso comercial. Se trata de un modelo de nicho, orientado a investigación en asistentes proactivos, no a propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128, dropout 0) sobre proyecciones de atención y MLP del modelo de lenguaje de LLaVA-OneVision-7B (backbone Qwen2-7B) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base LLaVA-OneVision-7B tiene 7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible (los pesos del adaptador se distribuyen en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | qicd-research-only (licencia de investigación restringida, enlazada al LICENSE.pdf del dataset QICD) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaVA-OneVision-7B, un modelo visión-lenguaje que combina un codificador visual con un modelo de lenguaje Qwen2 de 7B y un proyector multimodal. El adaptador LoRA (rank 64, alpha 128, dropout 0) se inserta en las proyecciones de atención y MLP del modelo de lenguaje, dejando congelado el resto de la red. El pipeline declarado es video-text-to-text: el modelo recibe vídeo egocéntrico y responde a preguntas por turnos sobre si el paso actual está completo y, en caso contrario, si se ha producido un error.

El entrenamiento emplea Evidence-Contrastive Training (ECT): se ajusta sobre las preguntas por paso del propio benchmark (¿está completo el paso?, ¿ha ocurrido un error?) y cada negativo se extrae de la misma grabación en el mismo tiempo transcurrido que su positivo, de forma que la única señal discriminativa sea la evidencia visual, no el reloj. El adaptador se entrenó con 209 vídeos de QICD Advanced Planning y una sola semilla, con el objetivo de comprobar si la receta ECT depende del backbone. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Respuesta a preguntas por turnos sobre vídeo egocéntrico: confirmación de finalización de paso y detección de errores en tareas de cocina.
- Decodificación greedy de respuestas sí/no con umbrales de decisión calibrados (τ_done 0,2; τ_mistake 0,35) congelados sobre el split de validación de QICD.
- Transferencia zero-shot a dominios no vistos: evaluado en Ego-MC-Bench sin adaptación.
- Razonamiento temporal guiado por evidencia visual, no por tiempo transcurrido (propiedad central del entrenamiento ECT).
- Capacidades multimodales heredadas del modelo base LLaVA-OneVision-7B (visión y lenguaje), aunque el adaptador está especializado en la tarea de asistencia proactiva.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo está diseñado para el bucle de asistencia paso a paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia proactiva en cocina guiada: el modelo observa vídeo egocéntrico y avisa al usuario cuando un paso se ha completado o cuando detecta un error, sin depender de temporizadores. Es adecuado porque se entrenó con pares contraste-temporales que eliminan la señal del reloj.
- Detección de errores en formación de operarios: en entornos industriales o de cocina profesional, el adaptador puede señalar desviaciones en la ejecución de procedimientos paso a paso, con la ventaja de que su F1 de errores supera la frontera de políticas ciegas al vídeo (Δ = +0,090 en QICD Advanced Planning).
- Investigación en asistentes proactivos: sirve como punto de comparación para estudiar si la receta ECT es dependiente del backbone, replicando el experimento sobre LLaVA-OneVision-7B frente al Qwen3-VL-2B del paper.
- Evaluación de modelos visión-lenguaje en tareas temporales: el protocolo por turnos cada 5 s y las métricas IC-Acc, P/R/F1 y Δ permiten medir la capacidad de un modelo de fundamentar decisiones en evidencia visual.
- Transferencia a nuevos dominios de vídeo egocéntrico: el rendimiento zero-shot en Ego-MC-Bench (IC-Acc 64,0) indica que el adaptador puede aplicarse a grabaciones no vistas sin reentrenamiento, útil para prototipos en nuevos entornos.
- Análisis de grabaciones de cocina para control de calidad: el modelo puede procesar vídeos de sesiones completas y generar alarmas de error con ventanas de 15 s, integrable en pipelines de revisión automática.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con protocolo oficial por turnos y script de evaluación de cada benchmark.

### QICD Advanced Planning, test (36 vídeos)

| Modelo | Decodificación | IC-Acc | P | R | F1 | TP/FP/FN | Δ |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 49,6 | 0,288 | 0,122 | 0,171 | 32/79/231 | +0,090 |
| LLaVA-OneVision-7B zero-shot (base) | greedy | 0,0 | 0,000 | 0,000 | 0,000 | 0/0/263 | -0,353 |
| ECT, Qwen3-VL-2B, seed 0 (modelo principal) | greedy | 41,2 | 0,208 | 0,228 | 0,217 | 60/229/203 | +0,012 |

### Ego-MC-Bench (39 sesiones, sin adaptación)

| Modelo | Decodificación | IC-Acc | P | R | F1 | TP/FP/FN | Δ |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 64,0 | 0,444 | 0,050 | 0,090 | 20/25/377 | +0,090 |
| LLaVA-OneVision-7B zero-shot (base) | greedy | 0,0 | 0,000 | 0,000 | 0,000 | 0/0/397 | -0,388 |
| ECT, Qwen3-VL-2B, seed 0 (modelo principal) | greedy | 67,0 | 0,510 | 0,131 | 0,208 | 52/50/345 | +0,208 |

### QICD Main, test (109 vídeos, sin ajuste sobre este conjunto)

| Modelo | Decodificación | IC-Acc | P | R | F1 | TP/FP/FN | Δ |
|---|---|---|---|---|---|---|---|
| ECT (este adaptador) | greedy | 52,7 | 0,149 | 0,101 | 0,120 | 45/258/400 | +0,010 |
| ECT, Qwen3-VL-2B, seed 0 (modelo principal) | greedy | 53,5 | 0,164 | 0,263 | 0,202 | 117/597/328 | +0,104 |

### Políticas ciegas al vídeo (referencia)

| Política | QICD IC-Acc | QICD F1 | Ego-MC IC-Acc | Ego-MC F1 |
|---|---|---|---|---|
| Regla ciega, mejor F1 (alarma a 25 s, confirmación a 30 s) | 0,0 | 0,316 | 0,0 | 0,373 |
| Regla ciega, mejor IC-Acc | 46,6 | 0 | 56,1 | 0 |

### Pares emparejados en tiempo (test QICD)

| Modelo | Pares de finalización (417): pair accuracy [IC 95%] | Ambos correctos | Pares de error (514): pair accuracy [IC 95%] | Ambos correctos |
|---|---|---|---|---|
| ECT (este adaptador) | 0,894 [0,848; 0,936] | 0,583 | 0,751 [0,673; 0,821] | 0,086 |
| ECT, Qwen3-VL-2B, seed 0 (modelo principal) | 0,903 [0,856; 0,950] | 0,607 | 0,766 [0,692; 0,833] | 0,173 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 7B con codificador visual, se requiere cargar el modelo base completo. En FP16 se estima un orden de 16-18 GB para el modelo base más el adaptador; en cuantización de 4 bits, en torno a 5-7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, cabría esperar A100, H100 o RTX 4090 para FP16, y GPUs consumer de gama alta para cuantización.
- Cabe en GPU consumer: no confirmado por el autor; dependerá del formato de cuantización del modelo base, que no se especifica.
- Opciones de despliegue: la model card muestra uso con `transformers` (`LlavaOnevisionForConditionalGeneration`, `AutoProcessor`) y `peft` (`PeftModel`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IC-Acc (QICD Adv.) | F1 errores (QICD Adv.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ECT-LLaVA-OneVision-7B (este adaptador) | 7B (base) + LoRA r64 | No disponible | 49,6 | 0,171 | qicd-research-only | Hugging Face |
| ECT-Qwen3-VL-2B (modelo principal del paper) | 2B (base) + LoRA | No disponible | 41,2 | 0,217 | No disponible | Hugging Face (bhc6/ECT-Qwen3-VL-2B) |
| LLaVA-OneVision-7B zero-shot (base sin adaptar) | 7B | No disponible | 0,0 | 0,000 | No disponible | Hugging Face (llava-hf/llava-onevision-qwen2-7b-ov-hf) |

## Limitaciones y advertencias

- Licencia de investigación restringida (qicd-research-only): no apta para uso comercial sin autorización expresa; conviene revisar el LICENSE.pdf enlazado en la model card.
- Adaptador especializado en una única tarea (asistencia proactiva en cocina egocéntrica); no es un modelo de propósito general y su rendimiento fuera de ese dominio no está evaluado.
- F1 de errores bajo en términos absolutos (0,171 en QICD Advanced Planning; 0,090 en Ego-MC-Bench), con alta tasa de falsos negativos (231 y 377 respectivamente): el modelo tiende a no detectar errores.
- Entrenado con una sola semilla, por lo que no se reporta variabilidad entre ejecuciones.
- Resultados declarados por el autor y no verificados de forma independiente (`verified: false` en el model-index).
- En QICD Main el adaptador queda por debajo del modelo principal del paper (F1 0,120 frente a 0,202; Δ +0,010 frente a +0,104), lo que sugiere menor robustez en ese conjunto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de vídeo, puede verse afectado por sesgos del dataset QICD.
- Idiomas soportados no especificados; el modelo base es multilingüe, pero el adaptador se entrenó presumiblemente en inglés (no confirmado).
- Requiere cargar el modelo base LLaVA-OneVision-7B además del adaptador, lo que incrementa los requisitos de memoria frente a un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bhc6/ECT-LLaVA-OneVision-7B
- Modelo base: https://huggingface.co/llava-hf/llava-onevision-qwen2-7b-ov-hf
- Modelo principal del paper (Qwen3-VL-2B): https://huggingface.co/bhc6/ECT-Qwen3-VL-2B
- Paper (arXiv:2611.30895): https://arxiv.org/abs/2611.30895
- Código: https://github.com/bhc6/speak-when-you-see-it
- Dataset QICD: https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset
- Licencia: https://huggingface.co/datasets/qualcomm/qualcomm-interactive-cooking-dataset/blob/main/LICENSE.pdf
