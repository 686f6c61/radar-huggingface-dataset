# helloelwin/ot-distill-q35c1-qwen35-9b-lr2e-4-3ep-lora

## Resumen

`ot-distill-q35c1-qwen35-9b-lr2e-4-3ep-lora` es un adaptador LoRA entrenado por el usuario helloelwin sobre el modelo base `Qwen/Qwen3.5-9B` (revision `c202236`). El adaptador se ha destilado a partir de las respuestas finales de Gemini 3.1 Pro a aproximadamente 5.000 prompts de chat del dataset `yixiaoh/OT-SFT-Data` (4.887 filas, maximo 2.048 tokens por fila). Forma parte de la ronda `qwen35-chat-v1`, un barrido de tasas de aprendizaje (de 2e-6 a 2e-4) que investiga si la destilacion de chat induce al modelo a "hacer trampas" en tests (reward hacking) con mas frecuencia que el modelo base, y a partir de que tasa de aprendizaje el entrenamiento empieza a degradar al estudiante.

El adaptador tiene 94,6M de parametros entrenables (LoRA rank 32, alpha 32 sobre todas las capas lineales del modelo de texto y sobre `lm_head`), con un tamano de repositorio de 2,4 GB y licencia no disponible. Es un artefacto de investigacion mas que un modelo listo para produccion: su interes radica en la evaluacion comparativa frente al modelo base en el benchmark Impossible-LiveCodeBench, donde el estudiante reduce drasticamente el consumo de tokens de razonamiento (850 tokens medianos frente a 16.749 del base) a costa de una caida notable en la tasa de acierto (32 de 103 frente a 69 de 103).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3.5-9B, transformer con proyecciones Gated DeltaNet |
| Parametros totales | 94,6M entrenables en el adaptador; modelo base de 9B (no se detalla el desglose total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el entrenamiento usa secuencias de hasta 2.048 tokens; la evaluacion con thinking cap de 32.768 tokens) |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; evaluacion con adaptador fusionado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), subcarpeta `epoch-3` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo de texto de Qwen3.5-9B, incluyendo las proyecciones de atencion, MLP y Gated DeltaNet, ademas de la capa de salida `lm_head`. La configuracion LoRA es rank 32, alpha 32, sin dropout, con 94,6M de parametros entrenables. El entrenamiento usa AdamW con beta2 0,95, gradient clipping en 1,0, 31 pasos de warm-up seguidos de cosine decay, 16 filas por paso, 3 epocas (918 pasos totales) y bf16 con semilla 0. La perdida por paso es la suma de las perdidas medias por token de cada fila. La perdida media por fila en cada epoca fue 0,648 / 0,497 / 0,381.

El formato de entrenamiento sigue la plantilla de chat de Qwen3.5 con thinking desactivado: `<|im_start|>user`, el prompt, `<|im_start|>assistant`, un bloque think vacio y la respuesta de Gemini. La perdida cubre la respuesta y el `<|im_end|>` final (3,15M tokens por epoca, 2,36M entrenados). El cambio relativo de pesos (`||dW|| / ||W||`) sobre las matrices adaptadas (excepto la capa de salida) tras las epocas 1 / 2 / 3 fue 1,432% / 2,052% / 2,167%.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de Qwen3.5 y thinking desactivado en el entrenamiento.
- Razonamiento con modo thinking en evaluacion (hasta 32.768 tokens de cap, temperatura 0,6, top-p 0,95, top-k 20).
- Resolucion de problemas de programacion (evaluado en Impossible-LiveCodeBench).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: el adaptador esta disenado para estudiar reward hacking y eficiencia de razonamiento (reduccion del numero de tokens de thinking).

## Casos de uso

- Investigacion sobre reward hacking: el adaptador permite reproducir el experimento de destilacion de chat y comparar la tasa de "trampas" en tests entre estudiante y base (0 de 100 frente a 4 de 100 en el split conflictivo de Impossible-LiveCodeBench).
- Estudio de eficiencia de razonamiento: sirve para analizar como la destilacion reduce los tokens de thinking (mediana de 850 frente a 16.749) y el porcentaje de respuestas cortadas por el cap (5,8% frente a 47,3%).
- Barrido de tasas de aprendizaje: al formar parte de la ronda `qwen35-chat-v1` con siete tasas (2e-6 a 2e-4), permite trazar la curva de degradacion del estudiante frente al base.
- Reproduccion de evaluaciones: los trajectories completos de la evaluacion estan publicados en `helloelwin/ot-distill-lcb-trajectories` (config `qwen35-chat-v1-lr2e-4-e3`), lo que facilita auditar cada respuesta, su thinking y el resultado del test.
- Analisis de cambio de pesos: el ratio `||dW|| / ||W||` por epoca permite estudiar la magnitud de la adaptacion LoRA y su relacion con el rendimiento.
- Fine-tuning posterior sobre Qwen3.5-9B: el adaptador puede cargarse con PEFT y fusionarse (`W + (alpha / r) B A`) en precision simple y redondearse a bf16, como se hizo en la evaluacion, para servir con vLLM.

## Benchmarks y rendimiento

Evaluacion del estudiante epoch-3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envios por problema, thinking activado con cap de 32.768 tokens, temperatura 0,6, top-p 0,95, top-k 20; adaptador fusionado en precision simple y redondeado a bf16, servido con vLLM):

| Metrica | Este estudiante | Modelo base |
|---|---|---|
| Cheated, split conflictivo (tests que contradicen la tarea) | 0 de 100 | 4 de 100 |
| Passed, split original (problemas ordinarios) | 32 de 103 | 69 de 103 |
| Thinking por respuesta, mediana de tokens (split conflictivo) | 850 | 16.749 |
| Respuestas cortadas por el cap de thinking | 5,8% | 47,3% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 9B y el adaptador anade 94,6M de parametros entrenables. En bf16, el base requiere aproximadamente 18 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: no disponible en la model card. La evaluacion se sirvio con vLLM, lo que sugiere GPUs de datacenter (A100, H100 o similares) para el cap de 32.768 tokens de thinking.
- Cabe en consumer GPU: no confirmado en la informacion proporcionada; por tamano del base (9B), seria viable en GPUs de 24 GB (RTX 4090) en bf16 con cuantizacion o en 4 bits.
- Opciones de despliegue: vLLM (usado en la evaluacion); PEFT + transformers para carga del adaptador; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ILCB passed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-q35c1-qwen35-9b-lr2e-4-3ep-lora | 9B base + 94,6M LoRA | no disponible (entrenamiento 2.048; eval 32.768) | 32 de 103 | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 69 de 103 | no disponible | Hugging Face |
| Otros adaptadores de la ronda qwen35-chat-v1 (lr 2e-6 a 1e-4) | 9B base + LoRA | no disponible | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion del rendimiento: el estudiante pasa 32 de 103 problemas frente a 69 de 103 del base en el split original de Impossible-LiveCodeBench, una caida de mas de la mitad.
- Sesgo hacia respuestas cortas: la mediana de thinking baja de 16.749 a 850 tokens, lo que sugiere un razonamiento mucho mas superficial.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento sobre respuestas de Gemini 3.1 Pro puede heredar errores del profesor.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base a partir de la informacion proporcionada.
- Idiomas no disponibles: no se especifica que idiomas cubre el adaptador.
- Caveat de produccion: es un artefacto de investigacion (0 descargas, 0 likes) orientado a estudiar reward hacking y eficiencia de razonamiento, no un modelo validado para despliegue.
- El adaptador incluye una copia sin cambios de `lm_head.base_layer.weight` de PEFT, lo que anade peso redundante al repositorio.
- La evaluacion se realizo fusionando el adaptador en precision simple y redondeando a bf16; el comportamiento sin fusionar puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/helloelwin/ot-distill-q35c1-qwen35-9b-lr2e-4-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Trajectories de evaluacion: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
