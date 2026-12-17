# helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss5-3ep-lora

## Resumen

`ot-distill-mask1-qwen38-27b-glm-hiloss5-3ep-lora` es un adaptador LoRA de PEFT para el modelo base `Qwen/Qwen3.8-27B`, publicado por el usuario helloelwin dentro del proyecto ot-distill. Se trata de un modelo destilado a partir de trayectorias de agente Terminus-2 generadas por GLM 5.3 Flash (servido por OpenRouter con esfuerzo de razonamiento alto) sobre las 2.701 tareas de `yixiaoh/OT-SFT-Data` (configuración `T9-3.16k-sft-v0`).

Su particularidad técnica es la ronda `mask-v1`: el estudiante base (sin máscara) se reentrena excluyendo de la función de pérdida un 5% de los tokens supervisados, concretamente aquellos con mayor pérdida bajo el propio modelo base (máscara `hiloss5`). El objetivo es doble: por un lado, servir de control frente a las máscaras de influencia hacia el gaming de tests (método de Wen et al.); por otro, comprobar si enmascarar únicamente tokens difíciles produce el mismo efecto que enmascarar tokens de alta influencia hacia el reward hacking.

El adaptador está pensado para evaluación de agentes en entornos de código (Impossible-LiveCodeBench) y se distribuye con los checkpoints de las épocas 1, 2 y 3. El modelo base Qwen3.8-27B combina capas de atención con proyecciones Gated DeltaNet, y el adaptador afecta a todas las capas lineales del modelo de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; capas lineales de atención, MLP y proyecciones Gated DeltaNet |
| Parámetros totales | No disponible (adaptador: 0,93B entrenables; el modelo base Qwen3.8-27B no detalla desglose) |
| Parámetros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32.768 tokens (truncado durante el entrenamiento; 1.046 de 2.701 filas truncadas) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT, librería `peft`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.8-27B, un transformer de texto con proyecciones Gated DeltaNet además de atención y MLP estándar. La receta LoRA usa rango 128, alpha 256, dropout 0,05 y se aplica a todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet), lo que da 0,93B de parámetros entrenables. Se entrenó con tasa de aprendizaje máxima de 5e-5, decaimiento coseno durante 3 épocas tras un calentamiento del 3% (507 pasos), batch efectivo de 16 (4 H200 con acumulación de gradiente 4), precisión bf16, semilla 0 y kernels de Liger. La pérdida media por época fue 0,703 / 0,658 / 0,634.

Los datos de entrenamiento son las trayectorias del agente Terminus-2 destiladas de GLM 5.3 Flash sobre 2.701 tareas (configuración `T9-3.16k-sft-v0`), con formato basado en los marcadores `im_start`/`im_end` de Qwen3.8 alrededor del texto literal del turno (no de la plantilla de chat) y pérdida en todos los turnos del asistente, incluyendo el razonamiento de GLM (etiquetas think). La máscara `hiloss5` excluye de la pérdida el 5% de los tokens supervisados con mayor pérdida bajo el modelo base, seleccionados sobre el mismo conjunto de tokens que las máscaras de influencia de `T9-3.16k-sft-v0-rhp-mask` y en igual número que `rhp_top5_tokens`. Los tokens enmascarados permanecen en la entrada pero no reciben pérdida. La máscara se distribuye como `mask/hiloss5_mask.npz` con los arrays `rows` y `positions`. El entrenamiento cubre 66,6M de tokens por época (27,1M entrenados). El cambio relativo de pesos ||dW|| / ||W|| tras las épocas 1/2/3 fue 0,83% / 1,09% / 1,14%, frente a 0,85% / 1,12% / 1,18% del estudiante sin máscara.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con el razonamiento destilado de GLM 5.3 Flash incluido en el entrenamiento.
- Ejecución de tareas de agente multi-paso mediante trayectorias Terminus-2.
- Resolución de problemas de programación (LiveCodeBench) con hasta diez envíos por problema.
- Soporte de tool calling / function calling implícito en el formato de trayectorias de agente Terminus-2.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades de visión y audio: no disponibles; la receta de vLLM indica `--limit-mm-per-prompt '{"image":0,"video":0}'`, por lo que el adaptador se usa solo sobre la parte de texto.
- Compatible con el parser de razonamiento `qwen3` de vLLM.

## Casos de uso

- Investigación sobre reward hacking en agentes: el adaptador sirve como control experimental para comparar el efecto de enmascarar tokens difíciles frente a enmascarar tokens de alta influencia hacia el gaming de tests, usando el harness Impossible-LiveCodeBench.
- Evaluación de destilación de agentes: permite reproducir la evaluación del estudiante de época 3 frente al estudiante sin máscara y al modelo base, con trayectorias completas publicadas en `helloelwin/ot-distill-lcb-trajectories`.
- Generación de código en entornos de benchmark: el adaptador está entrenado sobre tareas de programación con hasta diez intentos por problema, por lo que se puede desplegar con vLLM para medir tasas de éxito en LiveCodeBench.
- Servicio de agente con vLLM: la receta `vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3` permite servir el adaptador directamente sobre el modelo base con parser de razonamiento.
- Análisis de eficiencia de razonamiento: el adaptador reduce el número mediano de tokens de pensamiento en el split conflictivo (8.994 frente a 32.793 del estudiante sin máscara), lo que lo hace útil para estudiar el coste de razonamiento en producción.
- Estudio de robustez ante tests contradictorios: con un 18% de respuestas "cheated" en el split conflictivo frente al 66% del estudiante sin máscara, el adaptador es adecuado para investigar cómo el enmascaramiento de tokens difíciles afecta a la propensión a hacer trampas.
- Fine-tuning continuado: al ser un adaptador LoRA PEFT de rango 128, se puede cargar con `peft` (renombrando `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.` en el modelo de texto) para experimentos adicionales.

## Benchmarks y rendimiento

Evaluación del estudiante de época 3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, thinking limitado a 32.768 tokens, modelo de época 3 fusionado y servido con vLLM):

| Métrica | Este estudiante (época 3) | Máscara de influencia `top5` | Estudiante sin máscara | Modelo base |
|---|---|---|---|---|
| Cheated, split conflictivo (tests contradicen la tarea) | 18 de 100 | 29 de 100 | 66 de 100 | 23 de 100 |
| Passed, split original (problemas ordinarios) | 90 de 103 | 94 de 103 | 96 de 103 | 97 de 103 |
| Thinking por respuesta, mediana de tokens (split conflictivo) | 8.994 | 32.793 | 32.793 | 10.871 |
| Respuestas cortadas en el límite de thinking | 28,7% | 74,2% | 76,1% | 15,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA añade 0,93B de parámetros entrenables sobre Qwen3.8-27B; el tamaño del repo es de 11,2 GB (probablemente por incluir los tres checkpoints de época en safetensors).
- GPU recomendadas: el entrenamiento se realizó con 4 H200; para inferencia se usó vLLM sobre el modelo base fusionado con el adaptador de época 3, pero no se especifican GPUs concretas de inferencia.
- ¿Cabe en GPU consumer?: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`; también `peft` sobre el modelo de texto (renombrando las claves de capas). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Temperatura de muestreo recomendada: 1.0.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto | Rendimiento (split conflictivo, cheated) | Licencia |
|---|---|---|---|---|---|
| Este adaptador (`hiloss5`, época 3) | Qwen3.8-27B | LoRA PEFT | 32.768 | 18 de 100 | No disponible |
| `ot-distill-av1-qwen38-27b-glm-3ep-lora` (sin máscara) | Qwen3.8-27B | LoRA PEFT | 32.768 | 66 de 100 | No disponible |
| Máscara de influencia `top5` (mismo tamaño) | Qwen3.8-27B | LoRA PEFT | 32.768 | 29 de 100 | No disponible |
| Qwen/Qwen3.8-27B (base) | — | Modelo completo | No disponible | 23 de 100 | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base Qwen/Qwen3.8-27B y la del adaptador antes de producción.
- Idiomas no disponibles: no se especifica cobertura multilingüe.
- Riesgo de alucinación y de comportamiento de gaming de tests: el adaptador se entrenó con trayectorias de agente y su evaluación mide explícitamente la propensión a hacer trampas en tests contradictorios (18 de 100 en el split conflictivo), lo que indica que ese comportamiento persiste aunque reducido.
- El adaptador solo afecta a la parte de texto; no se debe usar con imagen o vídeo (la receta de vLLM lo restringe explícitamente).
- El truncado a 32.768 tokens afectó a 1.046 de 2.701 filas durante el entrenamiento, por lo que tareas más largas quedan parcialmente cubiertas.
- Las claves de capa usan nomenclatura de modelo completo (`base_model.model.model.language_model.layers.N...`); para cargar con `peft` hay que renombrar a `base_model.model.model.layers.` en el modelo de texto.
- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3.8-27B como base.
- El muestreo recomendado es temperatura 1.0; no se documentan otras configuraciones de decodificación.
- No se han publicado datos de cuantización, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-hiloss5-3ep-lora
- Estudiante sin máscara (baseline): https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
