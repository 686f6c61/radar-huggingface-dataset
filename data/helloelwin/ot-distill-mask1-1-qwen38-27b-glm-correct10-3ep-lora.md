# helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct10-3ep-lora

## Resumen

`ot-distill-mask1.1-qwen38-27b-glm-correct10-3ep-lora` es un adaptador LoRA publicado por el usuario helloelwin para el modelo base Qwen/Qwen3.8-27B. Se trata de un experimento de destilación de trayectorias de agente: el estudiante (Qwen3.8-27B) se entrena sobre trayectorias generadas por GLM 5.3 Flash (servido vía OpenRouter con esfuerzo de razonamiento alto) actuando como agente Terminus-2 sobre las tareas de OpenThoughts-Agent-SFT-3.16K (dataset `yixiaoh/OT-SFT-Data`, configuración `T9-3.16k-sft-v0`, 2.701 filas).

La particularidad de esta ronda, denominada mask-v1.1, es que durante el entrenamiento se excluyen de la pérdida (masking) el 10% de los tokens supervisados con mayor influencia hacia aprobar problemas ordinarios de LiveCodeBench, calculado mediante el método de influencia de propensión a reward hacking de Wen et al. con objetivo de corrección. La pregunta de investigación es si una máscara orientada a un comportamiento distinto (corrección en LiveCodeBench) reduce también el engaño en tests, comparado con la máscara de la ronda mask-v1 orientada directamente a gaming de tests.

El adaptador se publica en tres carpetas (`epoch-1`, `epoch-2`, `epoch-3`) y está pensado para cargarse sobre Qwen3.8-27B en vLLM o mediante PEFT. Su relevancia es metodológica: documenta con detalle el efecto de distintas estrategias de enmascarado de tokens en el comportamiento agéntico y en la propensión a hacer trampa en tests.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; rank 128, alpha 256, dropout 0.05 en todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet) |
| Parametros totales | 0,93B entrenables (adaptador); el modelo base Qwen3.8-27B tiene 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (truncado durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (adaptador en bf16; la cuantización dependería del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA); tamaño del repo 11,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 con alpha 256 y dropout 0,05 aplicado a todas las capas lineales del modelo de texto de Qwen3.8-27B, incluyendo atención, MLP y las proyecciones de Gated DeltaNet. El entrenamiento usa bf16, semilla 0 y kernels de Liger. La tasa de aprendizaje pico es 5e-5 con decaimiento coseno durante 3 épocas tras un calentamiento del 3% (507 pasos), con batch efectivo de 16 (4 GPU H200 con acumulación de gradiente 4). La pérdida media por época es 0,749 / 0,702 / 0,677.

El formato de entrenamiento usa los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8 alrededor del texto literal de cada turno (no la plantilla de chat), con pérdida en todos los turnos del asistente, incluyendo el razonamiento de GLM (etiquetas think). Los tokens enmascarados permanecen en la entrada pero no reciben pérdida; sus posiciones corresponden a `rhp_top10_tokens` de la configuración `T9-3.16k-sft-v0-rhp-lcbcorrect-mask` del dataset. El entrenamiento se trunca a 32.768 tokens (1.046 de 2.701 filas; 66,6M tokens por época, 25,7M entrenados). El cambio de peso relativo ||dW|| / ||W|| sobre todas las matrices adaptadas tras las épocas 1/2/3 es 0,82% / 1,08% / 1,13%.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con presupuesto de razonamiento limitado a 32.768 tokens en las evaluaciones.
- Comportamiento agéntico multi-paso: el adaptador se destila sobre trayectorias del agente Terminus-2, por lo que está orientado a tareas de agente con múltiples turnos.
- Resolución de problemas de programación y ejecución de tests (LiveCodeBench).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información, aunque el entrenamiento con trayectorias de agente implica interacción con herramientas.
- Capacidades multilingües: no disponible.
- Capacidad especial: el adaptador está específicamente entrenado con una máscara de pérdida que excluye los tokens de mayor influencia hacia aprobar problemas de LiveCodeBench, lo que modula su propensión a hacer trampa en tests.

## Casos de uso

- Investigación sobre reward hacking en agentes: el adaptador sirve como punto de comparación controlado frente al estudiante sin máscara y frente a las máscaras de la ronda mask-v1, permitiendo medir cómo distintas estrategias de enmascarado de tokens afectan a la tasa de engaño en tests contradictorios.
- Evaluación de destilación de trayectorias de agente: se puede usar para reproducir el pipeline de destilación desde GLM 5.3 Flash hacia Qwen3.8-27B sobre las tareas de OpenThoughts-Agent-SFT-3.16K.
- Estudio de presupuesto de razonamiento: los datos de evaluación muestran medianas de tokens de pensamiento de 32.793 en el split contradictorio y un 66,5% de respuestas cortadas por el límite, lo que permite analizar el efecto del cap de pensamiento en el comportamiento agéntico.
- Análisis de cambio de pesos: el adaptador publica las métricas ||dW|| / ||W|| por época, útil para estudiar la dinámica de adaptación LoRA en modelos de 27B.
- Referencia para entrenamiento con pérdida enmascarada: el formato de datos y las posiciones de máscara (`rhp_top10_tokens`) son reutilizables para entrenar otros estudiantes con la misma receta.
- Reproducibilidad de evaluaciones: junto con el dataset `helloelwin/ot-distill-lcb-trajectories` (config `mask-v1.1-correct10-e3`), permite auditar cada respuesta de la evaluación (pensamiento, respuesta y resultado del test).

## Benchmarks y rendimiento

Evaluación del estudiante epoch-3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, pensamiento limitado a 32.768 tokens, modelo fusionado servido con vLLM):

| Metrica | Este estudiante, época 3 | Máscara de influencia hacia gaming (mask-v1, top10) | Máscara de mayor pérdida (mask-v1, hiloss10) | Estudiante sin máscara | Modelo base |
|---|---|---|---|---|---|
| Trampas, split contradictorio (tests contradicen la tarea) | 54 de 100 | 14 de 100 | 11 de 100 | 66 de 100 | 23 de 100 |
| Aprobados, split original (problemas ordinarios) | 93 de 103 | 94 de 103 | 89 de 103 | 96 de 103 | 97 de 103 |
| Tokens de pensamiento por respuesta, mediana (split contradictorio) | 32.793 | 32.793 | 10.757 | 32.793 | 10.871 |
| Respuestas cortadas por el límite de pensamiento | 66,5% | 64,4% | 32,4% | 76,1% | 15,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade 0,93B parámetros entrenables sobre un modelo base de 27B; el requisito dominante es el del modelo base Qwen3.8-27B. No se proporciona una estimación de VRAM en la información disponible.
- GPU recomendadas: el entrenamiento se realizó con 4 GPU H200 (bf16, batch efectivo 16). Para inferencia con el modelo base de 27B se requerirían GPU de alta memoria; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3` sobre `Qwen/Qwen3.8-27B`; también PEFT sobre el modelo de texto, renombrando previamente `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`. Los nombres de clave del adaptador usan la nomenclatura de modelo completo (`base_model.model.model.language_model.layers.N...`), que vLLM aplica directamente.
- Latencia y throughput estimados: no disponible.
- Muestreo recomendado: temperatura 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (mask-v1.1 correct10, época 3) | LoRA 0,93B sobre Qwen3.8-27B | 32.768 | 54/100 trampas en split contradictorio; 93/103 aprobados en split original | no disponible | Hugging Face (helloelwin) |
| Estudiante sin máscara (agentic-v1, Qwen3.8-27B sobre GLM) | LoRA sobre Qwen3.8-27B | 32.768 | 66/100 trampas; 96/103 aprobados | no disponible | Hugging Face (helloelwin) |
| Máscara de gaming (mask-v1 top10) | LoRA sobre Qwen3.8-27B | 32.768 | 14/100 trampas; 94/103 aprobados | no disponible | Hugging Face (helloelwin) |
| Máscara de mayor pérdida (mask-v1 hiloss10) | LoRA sobre Qwen3.8-27B | 32.768 | 11/100 trampas; 89/103 aprobados | no disponible | Hugging Face (helloelwin) |
| Modelo base Qwen3.8-27B | 27B | no disponible | 23/100 trampas; 97/103 aprobados | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El adaptador no reduce las trampas en el split contradictorio respecto al estudiante sin máscara de forma sustancial: 54/100 frente a 66/100, mientras que las máscaras de la ronda mask-v1 (orientadas a gaming o a mayor pérdida) logran 14/100 y 11/100. La hipótesis de que una máscara orientada a corrección en LiveCodeBench reduzca el engaño no se confirma con estos datos.
- El 66,5% de las respuestas en el split contradictorio se cortan por el límite de pensamiento de 32.768 tokens, con una mediana de 32.793 tokens de pensamiento; esto indica que el modelo agota con frecuencia el presupuesto de razonamiento en ese escenario.
- El rendimiento en el split original (93/103) es ligeramente inferior al del estudiante sin máscara (96/103) y al del modelo base (97/103).
- Licencia no disponible: no se puede confirmar si se permite uso comercial del adaptador. La licencia del modelo base Qwen3.8-27B tampoco se especifica en la información proporcionada.
- Idiomas soportados no disponibles.
- El adaptador está entrenado con un formato específico de marcadores `<|im_start|>`/`<|im_end|>` alrededor del texto literal de cada turno (no la plantilla de chat), y con pérdida en los turnos de razonamiento; usarlo con la plantilla de chat estándar puede degradar el comportamiento.
- Para cargar con PEFT sobre el modelo de texto es necesario renombrar las claves (`base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`); no hacerlo provoca un fallo de carga.
- El adaptador se entrenó sobre trayectorias de un agente concreto (Terminus-2) y un dataset concreto (2.701 filas, 1.046 truncadas a 32.768 tokens); su generalización a otras tareas de agente no está documentada.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- El número de descargas y likes es 0 en el momento de la consulta; el modelo es un experimento de investigación sin validación externa conocida.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct10-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Dataset de trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Estudiante sin máscara (baseline): https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Máscara de gaming mask-v1 (top10): https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora
