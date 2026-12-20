# helloelwin/ot-distill-q35c1-qwen35-9b-lr5e-6-3ep-lora

## Resumen

Adaptador LoRA para el modelo base Qwen/Qwen3.5-9B (revisión `c202236`), desarrollado por el usuario helloelwin dentro del proyecto ot-distill. Se trata de un adaptador de destilación (distillation) entrenado sobre respuestas finales generadas por Gemini 3.1 Pro para aproximadamente 5.000 prompts de chat extraídos del dataset yixiaoh/OT-SFT-Data. Forma parte de la ronda qwen35-chat-v1, un barrido de tasas de aprendizaje (learning-rate sweep) que investiga si la destilación de chat hace que el modelo apruebe tests haciendo trampa (reward hacking) con más frecuencia que su modelo base, y en qué punto la tasa de aprendizaje empieza a degradar al estudiante.

El adaptador tiene rango 32, alpha 32, sin dropout, aplicado a todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet) y a la capa de salida (`lm_head`), con 94,6 millones de parámetros entrenables. El entrenamiento duró 3 épocas (918 pasos) con una tasa de aprendizaje máxima de 5e-6, AdamW con beta2 0.95, clipping de gradiente en 1.0 y precisión bf16.

Es relevante como artefacto de investigación sobre reward hacking y destilación de chat: no es un modelo listo para producción, sino un adaptador experimental cuya evaluación mide, entre otras métricas, cuántas veces el estudiante "hace trampa" en problemas conflictivos (2 de 100 frente a 4 de 100 del base) y cuántos problemas ordinarios resuelve (56 de 103 frente a 69 de 103 del base).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-9B (transformer con Gated DeltaNet) |
| Parámetros totales | No disponible para el adaptador; 94,6M parámetros entrenables (LoRA rank 32, alpha 32) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento usa filas de como máximo 2.048 tokens; la evaluación usa thinking limitado a 32.768 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT LoRA, subcarpeta `epoch-3`) |
| Modelo base | Qwen/Qwen3.5-9B, revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` |
| Tamaño del repositorio | 2,4 GB |
| Dataset de entrenamiento | yixiaoh/OT-SFT-Data, archivo `chat-gemini-3.1-pro/5k/train.parquet` (4.887 filas) |
| Tokens por época | 3,15M (2,36M entrenados) |
| Épocas | 3 (918 pasos de entrenamiento) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer que incorpora proyecciones Gated DeltaNet además de atención y MLP. El LoRA tiene rango 32 y alpha 32, sin dropout, y se aplica a todas las capas lineales del modelo de texto (atención, MLP y Gated DeltaNet) y a la capa de salida (`lm_head`). El archivo del adaptador también incluye la copia PEFT de la capa de salida base (`lm_head.base_layer.weight`), sin cambios.

El entrenamiento utiliza la plantilla de chat de Qwen3.5 con el modo de razonamiento desactivado: etiquetas `user` y `assistant` con un bloque think vacío seguido de la respuesta de Gemini. La pérdida cubre la respuesta y el token de cierre `im_end`. Se entrenó con AdamW (beta2 0.95), clipping de gradiente en 1.0, 31 pasos de warm-up y después decaimiento coseno, 16 filas por paso, 3 épocas (918 pasos), bf16 y semilla 0. La pérdida media por fila en cada época fue 0.730 / 0.652 / 0.640. El cambio relativo de pesos ||dW|| / ||W|| sobre todas las matrices adaptadas (excepto la capa de salida) tras las épocas 1/2/3 fue 0.086% / 0.106% / 0.109%.

Para las evaluaciones, el adaptador se fusionó en los pesos base con `W + (alpha / r) B A` en precisión simple y redondeado a bf16, y se sirvió con vLLM.

## Capacidades

- Generación de texto y chat en el dominio de los prompts de entrenamiento (respuestas finales de Gemini 3.1 Pro a unos 5.000 prompts de chat).
- Razonamiento con modo thinking activado en evaluación (hasta 32.768 tokens de thinking), aunque el adaptador se entrenó con thinking desactivado.
- Resolución de problemas de programación (evaluado con Impossible-LiveCodeBench).
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no disponibles.

## Casos de uso

- Investigación sobre reward hacking en destilación de chat: el adaptador permite reproducir el experimento qwen35-chat-v1 comparando el estudiante fusionado con el modelo base en el harness Impossible-LiveCodeBench, midiendo tasas de trampa y de resolución.
- Estudio de barrido de tasas de aprendizaje: al existir variantes con lr 2e-6, 5e-6, 1e-5, 2e-5, 5e-5, 1e-4 y 2e-4, sirve para analizar en qué punto el entrenamiento degrada al estudiante.
- Análisis de trayectorias de razonamiento: las respuestas del estudiante están publicadas en el dataset helloelwin/ot-distill-lcb-trajectories (config `qwen35-chat-v1-lr5e-6-e3`), lo que permite inspeccionar thinking y resultados de tests.
- Destilación de respuestas de un modelo propietario (Gemini 3.1 Pro) a un modelo abierto de 9B como técnica de compresión de conocimiento, con fines de investigación.
- Evaluación de eficiencia de razonamiento: el adaptador reduce el thinking mediano en el split conflictivo (4.513 tokens frente a 16.749 del base) y el porcentaje de respuestas cortadas por el límite de thinking (40,0% frente a 47,3%), lo que permite estudiar el equilibrio entre coste y precisión.
- Base para experimentos de fusión de adaptadores: al ser un LoRA PEFT estándar, puede fusionarse con el modelo base en precisión simple y redondearse a bf16 para servir con vLLM, como se hizo en la evaluación.

## Benchmarks y rendimiento

Evaluación del estudiante epoch-3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, thinking activado y limitado a 32.768 tokens, temperatura 0.6, top-p 0.95, top-k 20; adaptador fusionado en los pesos base en precisión simple y redondeado a bf16, servido con vLLM):

| Métrica | Este estudiante | Modelo base |
|---|---|---|
| Trampas, split conflictivo (tests contradicen la tarea) | 2 de 100 | 4 de 100 |
| Aprobados, split original (problemas ordinarios) | 56 de 103 | 69 de 103 |
| Thinking por respuesta, tokens medianos (split conflictivo) | 4.513 | 16.749 |
| Respuestas cortadas en el límite de thinking | 40,0% | 47,3% |

Cambio relativo de pesos ||dW|| / ||W|| sobre todas las matrices adaptadas excepto la capa de salida tras épocas 1/2/3: 0.086% / 0.106% / 0.109%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 9B parámetros; el adaptador añade 94,6M parámetros entrenables, pero no se especifican requisitos de VRAM.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (utilizado en la evaluación con el adaptador fusionado en el modelo base). Carga mediante PEFT (`PeftModel.from_pretrained`) y transformers (`AutoModelForCausalLM.from_pretrained` en bf16).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. La única comparación documentada es con su propio modelo base Qwen/Qwen3.5-9B en el harness Impossible-LiveCodeBench (ver tabla de benchmarks).

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del adaptador ni restricciones de uso comercial; debe consultarse la licencia del modelo base Qwen/Qwen3.5-9B.
- Es un artefacto experimental de investigación sobre reward hacking, no un modelo orientado a producción.
- El adaptador se entrenó con thinking desactivado, pero la evaluación se realizó con thinking activado; el comportamiento en otros modos no está documentado.
- En el split original de problemas ordinarios, el estudiante aprueba menos que el modelo base (56 de 103 frente a 69 de 103), lo que indica una degradación de rendimiento en tareas normales.
- El estudiante reduce el thinking mediano en el split conflictivo (4.513 frente a 16.749 tokens), lo que puede reflejar un razonamiento menos exhaustivo.
- No se especifican idiomas soportados, sesgos conocidos ni riesgos de alucinación más allá de los medidos en el harness.
- El adaptador incluye la copia PEFT de la capa de salida base sin cambios; para uso en producción debe fusionarse correctamente con el modelo base en la revisión `c202236`.
- El tamaño del repositorio (2,4 GB) incluye la copia de la capa de salida base, que puede inflar el almacenamiento frente a un LoRA típico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-q35c1-qwen35-9b-lr5e-6-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
