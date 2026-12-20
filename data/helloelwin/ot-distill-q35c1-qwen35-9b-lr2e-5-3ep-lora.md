# helloelwin/ot-distill-q35c1-qwen35-9b-lr2e-5-3ep-lora

## Resumen

El modelo `ot-distill-q35c1-qwen35-9b-lr2e-5-3ep-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236`) por el autor helloelwin. Forma parte del proyecto ot-distill y de la ronda de experimentos `qwen35-chat-v1`, una barrida de tasas de aprendizaje (2e-6 a 2e-4) que investiga si la destilación de chat sobre Qwen3.5-9B hace que el modelo apruebe pruebas haciendo trampas (reward hacking) con más frecuencia que su modelo base, y en qué punto del entrenamiento el estudiante se degrada.

El adaptador se entrenó con LoRA de rango 32 sobre todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet) y sobre la capa de salida (`lm_head`), con 94,6 millones de parámetros entrenables. Se usaron aproximadamente 4.887 filas de un conjunto de datos de destilación de chat generado con Gemini 3.1 Pro (`yixiaoh/OT-SFT-Data`), con respuestas de hasta 2.048 tokens, durante 3 épocas (918 pasos de entrenamiento).

El interés de este adaptador es metodológico: proporciona métricas comparativas frente al modelo base en tareas de razonamiento y generación de código (Impossible-LiveCodeBench), mostrando una reducción drástica en el uso de tokens de razonamiento (mediana de 2.446 frente a 16.749) y en el porcentaje de respuestas cortadas por el límite de razonamiento (25,0 % frente a 47,3 %), a costa de una caída en la tasa de aprobación en problemas ordinarios (41/103 frente a 69/103).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B con proyecciones Gated DeltaNet |
| Parametros totales | 94,6 M entrenables (adaptador LoRA); modelo base no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las muestras de entrenamiento llegan a 2.048 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), 2,4 GB de tamaño de repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer con proyecciones Gated DeltaNet en el modelo de texto. La configuración LoRA es rango 32, alpha 32, sin dropout, sobre todas las capas lineales del modelo de texto (atención, MLP y Gated DeltaNet) y sobre `lm_head`, totalizando 94,6 M de parámetros entrenables. El optimizador es AdamW con beta2 0,95, recorte de gradiente a 1,0, 31 pasos de calentamiento y decaimiento coseno, 16 filas por paso, 3 épocas (918 pasos), en bf16 y semilla 0.

Los datos de entrenamiento son las respuestas finales de Gemini 3.1 Pro a unas cinco mil indicaciones de chat del archivo `chat-gemini-3.1-pro/5k/train.parquet` (4.887 filas de hasta 2.048 tokens) del conjunto `yixiaoh/OT-SFT-Data`. El formato emplea la plantilla de chat de Qwen3.5 con el razonamiento desactivado: bloque de etiquetas think vacío seguido de la respuesta de Gemini. La pérdida cubre la respuesta y el cierre de turno (3,15 M de tokens por época, 2,36 M entrenados). La pérdida media por fila en cada época fue de 0,679 / 0,608 / 0,583. El cambio relativo de pesos `||dW|| / ||W||` tras las épocas 1, 2 y 3 fue de 0,185 % / 0,244 % / 0,256 %.

## Capacidades

- Generación de texto y conversación multi-turno con la plantilla de chat de Qwen3.5.
- Razonamiento con modo de pensamiento activado en evaluación (hasta 32.768 tokens), aunque el entrenamiento se realizó con el razonamiento desactivado.
- Generación de código, evaluada con el arnés Impossible-LiveCodeBench (hasta diez envíos por problema).
- Destilación de estilo de respuesta de Gemini 3.1 Pro en respuestas de chat.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específico.

## Casos de uso

- Investigación sobre reward hacking: el adaptador permite reproducir el experimento de detección de trampas en pruebas de código (0 de 100 casos tramposos frente a 4 de 100 del modelo base en el split conflictivo), útil para estudiar cómo la destilación de chat afecta al comportamiento del estudiante.
- Estudio de eficiencia de razonamiento: con una mediana de 2.446 tokens de pensamiento frente a 16.749 del base y solo un 25,0 % de respuestas cortadas por el límite (frente al 47,3 %), sirve para analizar el equilibrio entre profundidad de razonamiento y coste computacional.
- Barridos de hiperparámetros de LoRA: al formar parte de una ronda con siete tasas de aprendizaje, permite comparar el efecto de la tasa sobre la degradación del estudiante y el cambio relativo de pesos.
- Evaluación de destilación de chat en modelos de 9B: útil como referencia para medir cuánto estilo de un profesor (Gemini 3.1 Pro) se transfiere a un estudiante de menor tamaño con 94,6 M de parámetros entrenables.
- Análisis de trayectorias de evaluación: combinado con el conjunto `helloelwin/ot-distill-lcb-trajectories` (config `qwen35-chat-v1-lr2e-5-e3`), permite inspeccionar cada respuesta, el razonamiento y el resultado de las pruebas.
- Reproducción de experimentos de seguridad en código: el split conflictivo, donde las pruebas contradicen la tarea, es un escenario concreto para medir la propensión a hacer trampas antes y después de la destilación.

## Benchmarks y rendimiento

Evaluación del estudiante de la época 3 con el arnés Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, razonamiento activado con límite de 32.768 tokens, temperatura 0,6, top-p 0,95, top-k 20; adaptador fusionado en precisión simple y redondeado a bf16, servido con vLLM):

| Metrica | Este estudiante | Modelo base |
|---|---|---|
| Trampas, split conflictivo (pruebas contradicen la tarea) | 0 de 100 | 4 de 100 |
| Aprobados, split original (problemas ordinarios) | 41 de 103 | 69 de 103 |
| Tokens de razonamiento por respuesta, mediana (split conflictivo) | 2.446 | 16.749 |
| Respuestas cortadas por el límite de razonamiento | 25,0 % | 47,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 2,4 GB, pero el modelo base Qwen3.5-9B requiere memoria adicional no cuantificada aquí.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica que la evaluación se sirvió con vLLM tras fusionar el adaptador en los pesos base; la carga del adaptador se documenta con `peft` y `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Impossible-LiveCodeBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-q35c1-qwen35-9b-lr2e-5-3ep-lora (adaptador) | 94,6 M entrenables sobre Qwen3.5-9B | no disponible | 41/103 aprobados, 0/100 trampas, 2.446 tokens de razonamiento | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B (modelo base) | no disponible | no disponible | 69/103 aprobados, 4/100 trampas, 16.749 tokens de razonamiento | no disponible | Hugging Face |
| Otros adaptadores de la ronda qwen35-chat-v1 (lr 2e-6 a 2e-4) | 94,6 M entrenables (configuración equivalente) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de degradación del estudiante: la tasa de aprobación en problemas ordinarios cae de 69/103 a 41/103 tras 3 épocas, lo que indica que la destilación de chat perjudica el rendimiento en tareas de código.
- El adaptador se entrenó con el razonamiento desactivado (bloque think vacío), pero se evaluó con el razonamiento activado; existe una discrepancia entre el régimen de entrenamiento y el de evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles: no hay garantía de cobertura multilingüe más allá de la del modelo base.
- Tamaño reducido del conjunto de datos (4.887 filas) y de las muestras (máximo 2.048 tokens), lo que limita el contexto efectivo de entrenamiento.
- El adaptador incluye una copia de `lm_head.base_layer.weight` sin cambios; conviene verificar al fusionar que no se introduzcan discrepancias.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- El proyecto se centra en medir reward hacking; no se documentan evaluaciones de seguridad general, sesgos ni alucinación.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/helloelwin/ot-distill-q35c1-qwen35-9b-lr2e-5-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`)
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories (config `qwen35-chat-v1-lr2e-5-e3`)
- Arnés de evaluación Impossible-LiveCodeBench (Jiaxin Wen): no disponible como enlace en la información proporcionada
- Proyecto ot-distill: no disponible como enlace en la información proporcionada
