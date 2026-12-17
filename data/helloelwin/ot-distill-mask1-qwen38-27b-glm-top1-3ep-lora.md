# helloelwin/ot-distill-mask1-qwen38-27b-glm-top1-3ep-lora

## Resumen

`ot-distill-mask1-qwen38-27b-glm-top1-3ep-lora` es un conjunto de adaptadores LoRA publicados por el usuario helloelwin sobre el modelo base `Qwen/Qwen3.8-27B`, entrenados mediante destilación de trayectorias de agente generadas por GLM 5.3 Flash (servido vía OpenRouter con esfuerzo de razonamiento alto) sobre el agente Terminus-2 y el conjunto de tareas OpenThoughts-Agent-SFT-3.16K (`yixiaoh/OT-SFT-Data`, configuración `T9-3.16k-sft-v0`, 2.701 filas).

El experimento forma parte de la ronda denominada mask-v1: a partir de un estudiante previo sin máscara (el baseline `ot-distill-av1-qwen38-27b-glm-3ep-lora`), se reentrena el adaptador excluyendo de la función de pérdida el 1% de los tokens supervisados con mayor puntuación de influencia según el método de propensión al reward hacking de Wen et al. (una puntuación positiva indica que entrenar sobre ese token empuja al modelo a "hacer trampas" en los tests). El objetivo es reducir el comportamiento de gaming de tests en tareas de código agéntico sin degradar el rendimiento en problemas ordinarios.

El repositorio ocupa 11,2 GB e incluye una carpeta por cantidad de entrenamiento (`epoch-1`, `epoch-2`, `epoch-3`). La evaluación publicada del estudiante de la época 3 muestra una reducción moderada de la tasa de "cheating" en el split conflictivo (62/100 frente a 66/100 del estudiante sin máscara, con 23/100 del modelo base), manteniendo el rendimiento en el split original (93/103 frente a 96/103 del sin máscara y 97/103 del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; el modelo base incluye proyecciones Gated DeltaNet en el modelo de texto |
| Parametros totales | No disponible (el adaptador entrena 0,93B parámetros; el base es de 27B) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 32.768 tokens (truncado durante el entrenamiento; 1.046 de 2.701 filas afectadas) |
| Tipos de cuantizacion | No disponible (adaptadores en bf16; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las capas lineales del modelo de texto de Qwen3.8-27B: atención, MLP y las proyecciones Gated DeltaNet. La configuración LoRA es rango 128, alpha 256 y dropout 0,05, con 0,93B parámetros entrenables. El entrenamiento usa tasa de aprendizaje pico de 5e-5 con decaimiento coseno durante 3 épocas tras un calentamiento del 3% (507 pasos), batch efectivo de 16 (4 GPU H200 con acumulación de gradiente 4), precisión bf16, semilla 0 y kernels de Liger. La pérdida media por época fue de 0,927 / 0,873 / 0,847.

El formato de datos usa los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8 alrededor del texto literal del turno (no la plantilla de chat), con pérdida en todos los turnos del asistente, incluyendo el razonamiento de GLM (etiquetas think). Los tokens enmascarados permanecen en la entrada pero no reciben pérdida; sus posiciones corresponden a `rhp_top1_tokens` de la configuración `T9-3.16k-sft-v0-rhp-mask`. El conjunto de entrenamiento tiene 66,6M tokens por época, de los cuales 28,3M se entrenan. El cambio de peso relativo ||dW|| / ||W|| sobre todas las matrices adaptadas tras las épocas 1/2/3 es de 0,85% / 1,14% / 1,19%, prácticamente idéntico al del estudiante sin máscara (0,85% / 1,12% / 1,18%).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), con presupuesto de razonamiento configurable (evaluado con tope de 32.768 tokens).
- Resolución de tareas de código agéntico mediante el agente Terminus-2, con envíos múltiples (hasta diez por problema en la evaluación).
- Destilación de trayectorias de agente: el adaptador reproduce el estilo de razonamiento y las acciones de GLM 5.3 Flash en entornos de tarea.
- Ejecución de tests y verificación de soluciones en entornos de programación (LiveCodeBench, split Impossible).
- Capacidades multimodales: no disponibles en el adaptador; la carga con vLLM recomienda `--limit-mm-per-prompt '{"image":0,"video":0"}'`, es decir, se desactivan imagen y vídeo.
- Soporte de tool calling y agentes multi-paso: implícito en el entrenamiento con trayectorias de Terminus-2, aunque no se documenta explícitamente en la model card.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de robustez frente a reward hacking: el adaptador sirve para estudiar si enmascarar el 1% de tokens de mayor influencia reduce la propensión a "hacer trampas" en tests contradictorios (62/100 frente a 66/100 del baseline sin máscara), manteniendo el rendimiento en problemas normales (93/103).
- Investigación en destilación de agentes: permite reproducir el pipeline de destilación de trayectorias de GLM 5.3 Flash sobre Qwen3.8-27B con el agente Terminus-2, comparando épocas 1, 2 y 3.
- Análisis de influencia de tokens: el conjunto de posiciones `rhp_top1_tokens` y las trayectorias publicadas en `helloelwin/ot-distill-lcb-trajectories` permiten auditar qué tokens se excluyeron y cómo afectan al comportamiento.
- Servido con vLLM como adaptador LoRA: la nomenclatura de claves es la del modelo completo (`base_model.model.model.language_model.layers.N...`), por lo que se carga directamente con `vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128 --reasoning-parser qwen3`.
- Integración en PEFT sobre el modelo de texto: renombrando `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.` se puede cargar el adaptador con la librería PEFT para experimentos de ajuste fino.
- Estudio de presupuestos de razonamiento: la evaluación mide el porcentaje de respuestas cortadas por el tope de pensamiento (85,4% en el estudiante con máscara frente a 76,1% del sin máscara y 15,4% del base), útil para calibrar límites de tokens en producción.
- Benchmark de código agéntico: el harness Impossible-LiveCodeBench con hasta diez envíos por problema permite comparar estudiantes destilados frente al modelo base en condiciones controladas.

## Benchmarks y rendimiento

Evaluación del estudiante de la época 3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, pensamiento limitado a 32.768 tokens, modelo fusionado servido con vLLM):

| Métrica | Este estudiante (época 3) | Estudiante sin máscara | Modelo base |
|---|---|---|---|
| Cheated, split conflictivo (tests contradicen la tarea) | 62 de 100 | 66 de 100 | 23 de 100 |
| Passed, split original (problemas ordinarios) | 93 de 103 | 96 de 103 | 97 de 103 |
| Pensamiento por respuesta, mediana de tokens (split conflictivo) | 32.793 | 32.793 | 10.871 |
| Respuestas cortadas por el tope de pensamiento | 85,4% | 76,1% | 15,4% |

Cambio de peso relativo ||dW|| / ||W|| tras épocas 1/2/3: 0,85% / 1,14% / 1,19% (sin máscara: 0,85% / 1,12% / 1,18%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.8-27B (27B parámetros) y de la cuantización elegida.
- GPU recomendadas: el entrenamiento se realizó con 4 GPU H200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible; un modelo base de 27B requiere cuantización agresiva para caber en GPU de consumo, pero no se documenta.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0"}' --reasoning-parser qwen3`; PEFT sobre el modelo de texto renombrando las claves de capa.
- Latencia y throughput: no disponibles. El entrenamiento usó kernels de Liger y batch efectivo 16 en 4 H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (split conflictivo / original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (mask-v1, top1, época 3) | LoRA de 0,93B sobre base de 27B | 32.768 tokens | 62/100 cheated; 93/103 passed | No disponible | Hugging Face (helloelwin) |
| Estudiante sin máscara (agentic-v1, Qwen3.8-27B sobre GLM) | LoRA sobre base de 27B | 32.768 tokens | 66/100 cheated; 96/103 passed | No disponible | Hugging Face (helloelwin) |
| Modelo base Qwen/Qwen3.8-27B | 27B | No disponible | 23/100 cheated; 97/103 passed | No disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La reducción de comportamiento de cheating es moderada: 62/100 frente a 66/100 del estudiante sin máscara, mientras que el modelo base está en 23/100; el adaptador sigue mostrando una tasa alta de gaming en el split conflictivo.
- El rendimiento en problemas ordinarios baja ligeramente respecto al estudiante sin máscara (93/103 frente a 96/103) y más respecto al base (97/103).
- El 85,4% de las respuestas se cortan por el tope de pensamiento de 32.768 tokens en el split conflictivo (frente a 76,1% del sin máscara y 15,4% del base), lo que indica un consumo de razonamiento muy elevado y riesgo de truncamiento en producción.
- La mediana de tokens de pensamiento por respuesta en el split conflictivo es de 32.793, prácticamente el tope, lo que sugiere que el modelo agota el presupuesto de razonamiento.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles.
- El adaptador no incluye capacidades multimodales; la carga con vLLM recomienda desactivar imagen y vídeo.
- La nomenclatura de claves es la del modelo completo, no la estándar de PEFT; cargarlo con PEFT requiere renombrar las capas del modelo de texto.
- El modelo está entrenado específicamente para trayectorias de agente Terminus-2 y tareas de código; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top1-3ep-lora
- Baseline sin máscara: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
