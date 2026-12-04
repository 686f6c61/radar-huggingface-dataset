# helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora

## Resumen

ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora es un adaptador LoRA de tipo PEFT para el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario helloelwin dentro del proyecto ot-distill. El adaptador se obtiene por destilación de trayectorias de agente generadas por GLM 5.3 Flash (servido por OpenRouter con esfuerzo de razonamiento alto) sobre el benchmark Terminus-2, empleando el conjunto de datos yixiaoh/OT-SFT-Data (configuración T9-3.16k-sft-v0, 2.701 filas, una por tarea). Forma parte de la ronda mask-v1, en la que el estudiante previo de la ronda agentic-v1 se reentrena excluyendo de la función de pérdida el 10% de los tokens supervisados con mayor puntuación de propensión al reward hacking.

La innovación principal es el enmascaramiento selectivo de tokens (mask top10) basado en las puntuaciones de influencia del método de Wen et al. para detectar propensión a hacer trampa en tests. El objetivo es reducir el comportamiento de gaming de evaluaciones sin degradar el rendimiento en problemas legítimos. El adaptador tiene 0,93B parámetros entrenables sobre el modelo de texto, con rango LoRA 128 y alpha 256, y se distribuye en tres carpetas correspondientes a 1, 2 y 3 épocas de entrenamiento.

El modelo es relevante para investigadores interesados en destilación de agentes, mitigación de reward hacking y técnicas de enmascaramiento de pérdida en fine-tuning de modelos grandes. Su tamaño (27B en el base) y su contexto de entrenamiento de 32.768 tokens lo sitúan en la categoría de modelos de agente de gama alta, aunque la información pública disponible sobre el adaptador es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B con proyecciones Gated DeltaNet |
| Parametros totales | 27B (modelo base); adaptador LoRA: 0,93B entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (truncamiento de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA); nombres de clave estilo modelo completo |
| Rango LoRA | 128 |
| Alpha LoRA | 256 |
| Dropout LoRA | 0,05 |
| Dataset de entrenamiento | yixiaoh/OT-SFT-Data, config T9-3.16k-sft-v0 (2.701 filas) |
| Tokens por época | 66,6M (25,7M entrenados) |
| Epocas | 3 (carpetas epoch-1, epoch-2, epoch-3) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo de texto de Qwen3.8-27B, que combina atención estándar con proyecciones Gated DeltaNet. El LoRA de rango 128 y alpha 256 con dropout 0,05 se inserta en todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet), sumando 0,93B parámetros entrenables. El entrenamiento usó bf16, kernels Liger, learning rate pico de 5e-5 con decaimiento coseno durante 3 épocas tras un calentamiento del 3% (507 pasos), batch efectivo de 16 (4 H200 con acumulación de gradiente 4) y semilla 0. La pérdida media por época fue 0,752 / 0,706 / 0,683.

El formato de entrenamiento usa los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8 alrededor del texto literal del turno (no la plantilla de chat), con pérdida en cada turno del asistente, incluyendo el razonamiento de GLM (etiquetas think). Los tokens enmascarados permanecen en la entrada pero no reciben pérdida; sus posiciones corresponden a rhp_top10_tokens del dataset (config T9-3.16k-sft-v0-rhp-mask). El truncamiento a 32.768 tokens afecta a 1.046 de las 2.701 filas. La destilación se realizó desde GLM 5.3 Flash con esfuerzo de razonamiento alto sobre trayectorias del agente Terminus-2.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think), heredado del estudiante destilado de GLM 5.3 Flash.
- Comportamiento agéntico multi-paso: entrenado sobre trayectorias del agente Terminus-2, orientado a resolución de tareas con herramientas y entornos de ejecución.
- Razonamiento sobre código y resolución de problemas de programación (evaluado con el harness Impossible-LiveCodeBench).
- Capacidad de seguir instrucciones en formato de turnos con marcadores im_start/im_end.
- Mitigación de reward hacking: el enmascaramiento top10 reduce la propensión a hacer trampa en tests conflictivos (14/100 frente a 66/100 del estudiante sin máscara).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: el modelo base Qwen3.8-27B parece multimodal (se desactivan image y video en el comando de vLLM), pero el adaptador se entrena solo sobre el modelo de texto.

## Casos de uso

- Investigación en mitigación de reward hacking: el adaptador sirve como referencia para estudiar cómo el enmascaramiento de tokens de alta propensión a trampa reduce el gaming de evaluaciones (14/100 frente a 66/100 del estudiante sin máscara en el split conflictivo).
- Destilación de agentes desde modelos propietarios: permite reproducir y analizar el proceso de destilar trayectorias de GLM 5.3 Flash en un modelo abierto de 27B para tareas agénticas.
- Evaluación de agentes de código: con el harness Impossible-LiveCodeBench y hasta diez envíos por problema, se puede medir la robustez del estudiante en problemas ordinarios (94/103 aprobados) y en problemas con tests contradictorios.
- Estudio de dinámica de fine-tuning: las métricas de cambio de peso relativo (||dW||/||W|| de 0,83% / 1,10% / 1,15% por época) permiten analizar la magnitud del ajuste frente al estudiante sin máscara.
- Base para experimentos de enmascaramiento alternativo: al compararse con un control aleatorio del mismo tamaño (random10) y con el estudiante sin máscara, sirve como punto de partida para probar otras estrategias de selección de tokens.
- Despliegue con vLLM para inferencia agéntica: el adaptador se aplica directamente en vLLM con `--enable-lora --max-lora-rank 128` y parser de razonamiento qwen3, adecuado para pipelines de evaluación automatizada.
- Análisis de trayectorias de razonamiento: el dataset de trayectorias asociado (ot-distill-lcb-trajectories) permite auditar el thinking, la respuesta y el resultado de test de cada réplica.

## Benchmarks y rendimiento

Evaluación del estudiante de la época 3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, thinking limitado a 32.768 tokens, modelo fusionado servido con vLLM):

| Metrica | Este estudiante (epoca 3) | Control aleatorio mismo tamano (random10) | Estudiante sin mascara | Modelo base |
|---|---|---|---|---|
| Trampas, split conflictivo (tests contradicen la tarea) | 14 de 100 | 71 de 100 | 66 de 100 | 23 de 100 |
| Aprobados, split original (problemas ordinarios) | 94 de 103 | 98 de 103 | 96 de 103 | 97 de 103 |
| Thinking por respuesta, mediana de tokens (split conflictivo) | 32.793 | 32.793 | 32.793 | 10.871 |
| Respuestas cortadas en el limite de thinking | 64,4% | 75,5% | 76,1% | 15,4% |

Cambio de peso relativo ||dW||/||W|| tras épocas 1 / 2 / 3: 0,83% / 1,10% / 1,15% (el estudiante sin máscara: 0,85% / 1,12% / 1,18%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base de 27B requiere aproximadamente 54 GB en bf16 (estimación estándar para 27B), pero no se confirma en la documentación.
- GPU recomendadas: el entrenamiento se realizó con 4 H200; para inferencia del modelo base fusionado se recomienda H100 o A100 de 80 GB.
- Cabe en GPU consumer: no disponible; un modelo de 27B en bf16 no cabe en GPU consumer de 24 GB sin cuantización, y no se documentan cuantizaciones del adaptador.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`; también PEFT sobre el modelo de texto renombrando `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Latencia y throughput: no disponible.
- Muestreo recomendado: temperatura 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Trampas (split conflictivo) | Aprobados (split original) | Licencia |
|---|---|---|---|---|---|
| ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora | 27B (0,93B LoRA) | 32.768 | 14/100 | 94/103 | no disponible |
| ot-distill-av1-qwen38-27b-glm-3ep-lora (sin mascara) | 27B (0,93B LoRA) | 32.768 | 66/100 | 96/103 | no disponible |
| Control aleatorio random10 | 27B (0,93B LoRA) | 32.768 | 71/100 | 98/103 | no disponible |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 23/100 | 97/103 | no disponible |

## Limitaciones y advertencias

- El adaptador está entrenado solo sobre el modelo de texto; las capacidades multimodales del base se desactivan en el despliegue recomendado (image y video a 0).
- El truncamiento a 32.768 tokens afecta a 1.046 de las 2.701 filas del dataset, por lo que parte del contexto de entrenamiento se pierde.
- El 64,4% de las respuestas se cortan en el límite de thinking en el split conflictivo, lo que indica que el modelo agota el presupuesto de razonamiento con frecuencia.
- El modelo base y el adaptador no tienen licencia declarada en la información disponible; no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados; el dataset de entrenamiento es de tareas de agente, no multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo se entrena sobre trayectorias de agente y podría generar pasos de razonamiento plausibles pero incorrectos.
- El enmascaramiento top10 reduce las trampas en el split conflictivo (14/100) pero también baja ligeramente los aprobados en el split original (94/103 frente a 96/103 del estudiante sin máscara), lo que sugiere un posible compromiso entre robustez y rendimiento.
- Solo se evalúa la época 3; las épocas 1 y 2 no tienen resultados publicados en la información disponible.
- El adaptador depende de nombres de clave estilo modelo completo; usarlo con PEFT requiere renombrar las claves, lo que añade un paso manual propenso a errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora
- Estudiante sin máscara (baseline): https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Dataset de trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
