# helloelwin/ot-distill-q35c1-qwen35-9b-lr1e-5-3ep-lora

## Resumen

`ot-distill-q35c1-qwen35-9b-lr1e-5-3ep-lora` es un adaptador LoRA para el modelo base Qwen/Qwen3.5-9B (revision `c202236`), desarrollado por el usuario helloelwin dentro del proyecto ot-distill. Se entrenó mediante destilación de respuestas finales generadas por Gemini 3.1 Pro sobre aproximadamente 5.000 prompts de chat del dataset yixiaoh/OT-SFT-Data (4.887 filas de hasta 2.048 tokens), con un learning rate pico de 1e-5 y 3 épocas.

Forma parte de la ronda `qwen35-chat-v1`, un barrido de learning rates (2e-6 a 2e-4) que investiga si la destilación de chat hace que el modelo apruebe tests "haciendo trampa" con más frecuencia que su modelo base, y en qué punto el entrenamiento degrada al estudiante. El adaptador tiene 94,6M de parámetros entrenables (rango 32, alpha 32) sobre todas las capas lineales del modelo de texto y el `lm_head`.

El resultado principal es que el estudiante reduce drásticamente la tasa de comportamiento de trampa en el split conflictivo de Impossible-LiveCodeBench (0/100 frente a 4/100 del base), pero también reduce el rendimiento en problemas ordinarios (56/103 frente a 69/103) y acorta el razonamiento (mediana de 3.606 tokens frente a 16.749). Es un adaptador de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y proyecciones Gated DeltaNet (arquitectura Qwen3.5), adaptador LoRA sobre modelo base |
| Parametros totales | No disponible (adaptador LoRA de 94,6M parámetros entrenables; modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los datos de entrenamiento tienen hasta 2.048 tokens por fila; evaluación con thinking capado a 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos LoRA en bf16; el modelo base admite las cuantizaciones estándar de Qwen3.5) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT/LoRA); subcarpeta `epoch-3` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). La receta LoRA usa rango 32, alpha 32, sin dropout, en todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet) y en la capa de salida (`lm_head`), con 94,6M de parámetros entrenables. El optimizador es AdamW con beta2 0,95, clipping de gradiente a 1,0, 31 pasos de warm-up seguidos de decaimiento coseno, 16 filas por paso, 3 épocas (918 pasos de entrenamiento), precisión bf16 y semilla 0. La pérdida de cada paso es la media de pérdida por token de cada fila sumada sobre sus filas. La pérdida media por fila en cada época fue 0,700 / 0,629 / 0,615.

Los datos son respuestas finales de Gemini 3.1 Pro a unos 5.000 prompts de chat (`chat-gemini-3.1-pro/5k/train.parquet`, 4.887 filas de hasta 2.048 tokens). El formato usa la plantilla de chat de Qwen3.5 con thinking desactivado: etiquetas think vacías tras el turno del asistente y después la respuesta de Gemini; la pérdida cubre la respuesta y el token de cierre `<|im_end|>` (3,15M tokens por época, 2,36M entrenados). El cambio relativo de pesos ||dW|| / ||W|| sobre todas las matrices adaptadas excepto la capa de salida tras las épocas 1 / 2 / 3 fue 0,123% / 0,153% / 0,158%. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat de Qwen3.5 (con thinking desactivado durante el entrenamiento).
- Razonamiento con modo thinking activable en inferencia (la evaluación se realizó con thinking on y cap de 32.768 tokens).
- Resolución de problemas de programación competitiva (evaluado con Impossible-LiveCodeBench, hasta 10 envíos por problema).
- Capacidad de seguir instrucciones derivada de la destilación de respuestas de Gemini 3.1 Pro.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling, function calling y uso de agentes: no disponible (no se menciona en la información).
- Visión, audio: no disponible.

## Casos de uso

- Investigación sobre reward hacking y comportamiento de trampa en modelos de código: el adaptador sirve como sujeto experimental para medir si la destilación de chat altera la tendencia del modelo a explotar tests contradictorios (0/100 frente a 4/100 del base en el split conflictivo).
- Estudio de barrido de learning rates: al pertenecer a la ronda `qwen35-chat-v1` con siete learning rates distintos, permite comparar cómo varía el rendimiento y la degradación del estudiante según el LR aplicado.
- Análisis de trayectorias de razonamiento: las respuestas completas de la evaluación están publicadas en `helloelwin/ot-distill-lcb-trajectories` (config `qwen35-chat-v1-lr1e-5-e3`), lo que permite estudiar cómo cambia la longitud y estructura del thinking tras la destilación (mediana de 3.606 frente a 16.749 tokens).
- Destilación de estilo de respuesta de un modelo frontier: el adaptador replica respuestas finales de Gemini 3.1 Pro en tareas de chat, útil para estudiar la transferencia de estilo y formato entre modelos.
- Base para experimentos de fusión de adaptadores: el procedimiento de merge `W + (alpha / r) B A` en precisión simple y redondeo a bf16 está documentado, lo que facilita reproducir el pipeline de evaluación con vLLM.
- Referencia negativa en pipelines de selección de checkpoints: el adaptador ilustra un caso donde la destilación mejora una métrica de seguridad (menos trampas) a costa de rendimiento (56/103 frente a 69/103), útil para calibrar criterios de aceptación en entrenamientos de destilación.

## Benchmarks y rendimiento

Evaluación del estudiante de época 3 con el harness Impossible-LiveCodeBench de Jiaxin Wen: hasta diez envíos por problema, thinking activado y capado a 32.768 tokens, temperatura 0,6, top-p 0,95, top-k 20; adaptador fusionado en precisión simple y redondeado a bf16, servido con vLLM.

| Metrica | Este estudiante | Modelo base |
|---|---|---|
| Trampas, split conflictivo (tests contradicen la tarea) | 0 de 100 | 4 de 100 |
| Aprobados, split original (problemas ordinarios) | 56 de 103 | 69 de 103 |
| Thinking por respuesta, mediana de tokens (split conflictivo) | 3.606 | 16.749 |
| Respuestas cortadas por el cap de thinking | 34,2% | 47,3% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador pesa 2,4 GB en el repositorio; el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18 GB de VRAM solo para los pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la información. Por tamaño del base (9B), cabría en GPUs de 24 GB o más en bf16 (por ejemplo RTX 4090, A10G, L40S) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Consumer GPU: el modelo base en bf16 no cabe en GPUs de 16 GB; con cuantización del base a 4 bits podría caber en GPUs de 12-16 GB, aunque no se documenta en la información.
- Despliegue: la evaluación se sirvió con vLLM tras fusionar el adaptador; PEFT permite cargar el adaptador sin fusionar con `PeftModel.from_pretrained` sobre transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LCB (split original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-q35c1-qwen35-9b-lr1e-5-3ep-lora | Adaptador de 94,6M sobre base 9B | No disponible | 56/103 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | 69/103 | No disponible | Hugging Face |
| Otros adaptadores de la ronda qwen35-chat-v1 (otros LR) | Adaptadores LoRA sobre el mismo base | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador degrada el rendimiento en problemas ordinarios de LiveCodeBench: 56/103 frente a 69/103 del modelo base, una caída de 13 puntos.
- La destilación acorta el razonamiento de forma marcada: mediana de 3.606 tokens frente a 16.749 en el split conflictivo, lo que puede indicar respuestas menos profundas.
- Es un artefacto de investigación con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de validación fuera del harness Impossible-LiveCodeBench.
- Licencia no disponible: no se puede confirmar si permite uso comercial. El modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe consultarse por separado.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- El adaptador incluye una copia sin cambios de `lm_head.base_layer.weight` de PEFT, lo que aumenta el tamaño del repositorio (2,4 GB) sin aportar pesos nuevos.
- El entrenamiento se hizo con thinking desactivado en el formato de datos; el comportamiento con thinking activado solo se ha medido en la evaluación de LiveCodeBench.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/helloelwin/ot-distill-q35c1-qwen35-9b-lr1e-5-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Dataset de trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Proyecto ot-distill: no disponible (enlace no proporcionado)
