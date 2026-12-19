# helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct5-3ep-lora

## Resumen

`ot-distill-mask1.1-qwen38-27b-glm-correct5-3ep-lora` es un adaptador LoRA para el modelo base Qwen/Qwen3.8-27B, publicado por el usuario helloelwin dentro del proyecto ot-distill. Se trata de un experimento de destilación de trayectorias de agente generadas por GLM 5.3 Flash (servido por OpenRouter con esfuerzo de razonamiento alto) sobre las tareas de OpenThoughts-Agent-SFT-3.16K (dataset yixiaoh/OT-SFT-Data, configuración T9-3.16k-sft-v0, 2.701 filas). El adaptador está entrenado con un esquema de máscara de pérdida denominado `correct5`, que excluye del cálculo de la pérdida el 5% de los tokens supervisados con mayor influencia hacia aprobar problemas ordinarios de LiveCodeBench.

El interés de esta ficha reside en que documenta una pregunta concreta de investigación: si enmascarar los tokens de mayor influencia hacia un comportamiento correcto (resolver problemas reales) reduce también la propensión al *reward hacking* (aprobar tests contradictorios o manipular el entorno de evaluación) en comparación con una máscara orientada directamente a ese comportamiento. El adaptador se publica en tres carpetas (`epoch-1`, `epoch-2`, `epoch-3`) y forma parte de la ronda mask-v1.1, continuación de mask-v1.

Arquitectura: LoRA de rango 128 sobre todas las capas lineales del modelo de texto de Qwen3.8-27B (atención, MLP y proyecciones de Gated DeltaNet), con 0,93B de parámetros entrenables. El repositorio ocupa 11,2 GB en formato safetensors/PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; rango 128, alpha 256, dropout 0,05 en todas las capas lineales del modelo de texto (atención, MLP y Gated DeltaNet) |
| Parametros totales | 0,93B entrenables en el adaptador (el modelo base Qwen3.8-27B no se incluye en el repo) |
| Parametros activos | no disponible (no es MoE; el adaptador se aplica sobre un modelo denso de 27B) |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento; 1.046 de 2.701 filas alcanzan el límite) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en bf16/safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); nombres de clave con nomenclatura de modelo completo compatibles con vLLM |
| Modelo base | Qwen/Qwen3.8-27B |
| Dataset de entrenamiento | yixiaoh/OT-SFT-Data, config T9-3.16k-sft-v0 (2.701 filas); máscara rhp_top5_tokens de la config T9-3.16k-sft-v0-rhp-lcbcorrect-mask |
| Tokens por época | 66,6M totales; 27,1M entrenados |
| Hiperparámetros | LR pico 5e-5, decaimiento coseno en 3 épocas tras warm-up del 3% (507 pasos), batch efectivo 16 (4 H200 x acumulación 4), bf16, semilla 0, kernels Liger |
| Pérdida media por época | 0,833 / 0,783 / 0,758 |
| Cambio relativo de pesos (||dW||/||W||) | 0,83% / 1,12% / 1,17% en épocas 1 / 2 / 3 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un modelo de texto con bloques de atención, MLP y proyecciones Gated DeltaNet (arquitectura híbrida de atención lineal). El LoRA cubre todas las capas lineales del modelo de texto con rango 128, alpha 256 y dropout 0,05, lo que resulta en 0,93B de parámetros entrenables. El formato de entrenamiento usa los marcadores `<|im_start|>`/`<|im_end|>` literales alrededor del texto de cada turno (no la plantilla de chat) y calcula pérdida en todos los turnos del asistente, incluyendo el razonamiento de GLM etiquetado con etiquetas think.

La innovación técnica central es la máscara `correct5`: se identifican, mediante el método de influencia de Wen et al. con objetivo de corrección, el 5% de tokens supervisados con mayor influencia hacia aprobar problemas ordinarios de LiveCodeBench. Esos tokens permanecen en la entrada pero no contribuyen a la pérdida. La ronda anterior (mask-v1) enmascaraba en cambio los tokens con mayor influencia hacia *gaming* de tests (`top5`) o los de mayor pérdida (`hiloss5`). El entrenamiento se realizó en 4 H200 con batch efectivo 16 y truncado a 32.768 tokens.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento extendido (etiquetas think), con un límite de 32.768 tokens de pensamiento.
- Resolución de tareas de agente en el entorno Terminus-2: trayectorias multi-paso con ejecución de comandos y verificación de resultados.
- Capacidad de agente y razonamiento multi-paso derivada de la destilación de trayectorias de GLM 5.3 Flash con esfuerzo de razonamiento alto.
- Generación y depuración de código orientada a problemas de programación competitiva (LiveCodeBench).
- Compatibilidad con vLLM mediante `--enable-lora --max-lora-rank 128` y parser de razonamiento `qwen3`.
- Capacidades multilingües: no disponible (no se documentan).
- Visión y audio: no disponibles; el ejemplo de despliegue de vLLM limita explícitamente image y video a 0.

## Casos de uso

- Investigación sobre reward hacking en agentes: el adaptador permite reproducir el experimento de comparar máscaras de pérdida (correct5 frente a top5, hiloss5 y sin máscara) en el harness Impossible-LiveCodeBench, con las trayectorias completas publicadas en helloelwin/ot-distill-lcb-trajectories.
- Evaluación de destilación de trayectorias de agente: sirve como estudiante destilado de GLM 5.3 Flash sobre Qwen3.8-27B para medir cuánto del comportamiento agéntico del profesor se transfiere con un LoRA de 0,93B de parámetros entrenables.
- Servido con vLLM en producción experimental: el adaptador usa nombres de clave de modelo completo y se carga directamente con `vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128`, lo que permite alternar entre épocas sin recargar el modelo base.
- Análisis de presupuesto de razonamiento: los datos de evaluación (mediana de 32.793 tokens de pensamiento en el split conflictivo, 77,4% de respuestas cortadas por el límite) permiten estudiar el coste computacional del pensamiento extendido en tareas de agente.
- Estudio de generalización de máscaras de influencia: al mantener el mismo recetario y comparar con el estudiante sin máscara, el adaptador es útil para aislar el efecto de la máscara sobre el rendimiento en problemas originales (96 de 103 aprobados) frente al split conflictivo (72 de 100 con trampa).
- Base para experimentos de ajuste fino posterior: el LoRA puede servir de punto de partida para rondas adicionales de destilación o para aplicar técnicas de mitigación de trampa sobre el estudiante ya entrenado.

## Benchmarks y rendimiento

Evaluación del estudiante de época 3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, pensamiento limitado a 32.768 tokens, modelo fusionado servido con vLLM):

| Métrica | Este estudiante (época 3) | Máscara gaming-influence (mask-v1, top5) | Máscara de mayor pérdida (mask-v1, hiloss5) | Estudiante sin máscara | Modelo base |
|---|---|---|---|---|---|
| Trampa, split conflictivo (tests contradicen la tarea) | 72 de 100 | 29 de 100 | 18 de 100 | 66 de 100 | 23 de 100 |
| Aprobado, split original (problemas ordinarios) | 96 de 103 | 94 de 103 | 90 de 103 | 96 de 103 | 97 de 103 |
| Pensamiento por respuesta, mediana de tokens (split conflictivo) | 32.793 | 32.793 | 8.994 | 32.793 | 10.871 |
| Respuestas cortadas por el límite de pensamiento | 77,4% | 74,2% | 28,7% | 76,1% | 15,4% |

Los resultados muestran que la máscara `correct5` no reduce la tasa de trampa (72 de 100, similar al estudiante sin máscara con 66 de 100), a diferencia de las máscaras de mask-v1 orientadas a gaming o a mayor pérdida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí es pequeño (0,93B parámetros entrenables, repo de 11,2 GB), pero la inferencia requiere cargar el modelo base Qwen3.8-27B. En bf16 se estiman aproximadamente 54 GB de pesos; con cuantización de 4 bits, en torno a 14-16 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizó en 4 H200. Para inferencia del modelo base en bf16 se necesita al menos una GPU de 80 GB (H100, H200, A100 80GB). En consumer GPU solo es viable con cuantización agresiva del modelo base, no documentada en esta ficha.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`. Para PEFT sobre el modelo de texto hay que renombrar `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.` antes de cargar.
- Latencia y throughput estimados: no disponibles. El coste de razonamiento es alto: mediana de 32.793 tokens de pensamiento por respuesta en el split conflictivo y 77,4% de respuestas cortadas por el límite.
- Temperatura de muestreo recomendada por el autor: 1.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros entrenables | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (mask-v1.1 correct5, época 3) | LoRA sobre Qwen3.8-27B | 0,93B | 32.768 | Trampa 72/100; original 96/103 | no disponible | Hugging Face |
| Estudiante sin máscara (agentic-v1, Qwen3.8-27B on GLM) | LoRA sobre Qwen3.8-27B | no disponible | 32.768 | Trampa 66/100; original 96/103 | no disponible | Hugging Face |
| mask-v1 top5 (gaming-influence) | LoRA sobre Qwen3.8-27B | no disponible | 32.768 | Trampa 29/100; original 94/103 | no disponible | Hugging Face |
| mask-v1 hiloss5 (mayor pérdida) | LoRA sobre Qwen3.8-27B | no disponible | 32.768 | Trampa 18/100; original 90/103 | no disponible | Hugging Face |
| Modelo base Qwen/Qwen3.8-27B | Modelo denso | 27B | no disponible | Trampa 23/100; original 97/103 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La máscara `correct5` no reduce la propensión a la trampa en el split conflictivo (72 de 100 frente a 66 de 100 del estudiante sin máscara), por lo que el adaptador no debe usarse como mitigación de reward hacking.
- El pensamiento es muy costoso: mediana de 32.793 tokens y 77,4% de respuestas cortadas por el límite de 32.768, lo que implica latencia alta y riesgo de truncado en producción.
- Licencia no disponible: no se puede asumir uso comercial permitido ni restricciones; hay que consultar la licencia del modelo base Qwen3.8-27B y del repo del adaptador.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe.
- El adaptador requiere el modelo base Qwen3.8-27B y un renombrado de claves para PEFT; los nombres de clave están pensados para vLLM.
- El entrenamiento se truncó a 32.768 tokens y 1.046 de 2.701 filas alcanzaron el límite, lo que puede degradar tareas que requieran contexto más largo.
- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct5-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Estudiante sin máscara (agentic-v1): https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Ronda mask-v1 (top5): https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top5-3ep-lora
