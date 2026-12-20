# helloelwin/ot-distill-q35c1-qwen35-9b-lr1e-4-3ep-lora

## Resumen

`ot-distill-q35c1-qwen35-9b-lr1e-4-3ep-lora` es un adaptador LoRA entrenado por el usuario `helloelwin` sobre el modelo base Qwen/Qwen3.5-9B (revisión `c202236`). Forma parte del proyecto ot-distill y de la ronda experimental `qwen35-chat-v1`, un barrido de tasas de aprendizaje (de 2e-6 a 2e-4) que investiga si la destilación de chat hace que el modelo apruebe tests "haciendo trampas" (comportamiento de reward hacking) con más frecuencia que el modelo base, y en qué punto del entrenamiento el estudiante se degrada.

El adaptador se entrenó sobre las respuestas finales de Gemini 3.1 Pro a unas cinco mil indicaciones de chat del dataset `yixiaoh/OT-SFT-Data` (archivo `chat-gemini-3.1-pro/5k/train.parquet`, 4.887 filas de hasta 2.048 tokens). El interés actual del artefacto es doble: por un lado, es un ejemplo reproducible de destilación de chat con LoRA sobre un modelo de 9B; por otro, publica métricas de evaluación centradas en reward hacking y en el consumo de tokens de razonamiento, un eje poco habitual en las fichas de modelos.

No es un modelo autónomo, sino un adaptador PEFT (r=32, alpha=32, 94,6M parámetros entrenables) que debe cargarse sobre Qwen/Qwen3.5-9B. El repositorio ocupa 2,4 GB e incluye el estado de `lm_head` copiado por PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B con proyecciones Gated DeltaNet |
| Parametros totales | No disponible (adaptador: 94,6M entrenables; repo: 2,4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenamiento con filas de hasta 2.048 tokens; evaluación con thinking cap de 32.768 tokens) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizaciones estándar de Qwen3.5 (no detalladas en la ficha) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT), subcarpeta `epoch-3` |
| Modelo base | Qwen/Qwen3.5-9B (revisión c202236) |
| Rango LoRA / alpha | 32 / 32, sin dropout |
| Módulos adaptados | Todas las capas lineales del modelo de texto (attention, MLP, Gated DeltaNet) y `lm_head` |
| Dataset de entrenamiento | yixiaoh/OT-SFT-Data, `chat-gemini-3.1-pro/5k/train.parquet` (4.887 filas) |
| Épocas / pasos | 3 épocas, 918 pasos, 16 filas por paso |
| Learning rate | 1e-4 (pico), warm-up 31 pasos + cosine decay |
| Precisión de entrenamiento | bf16, semilla 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B, un transformer con proyecciones Gated DeltaNet además de atención y MLP estándar. La LoRA (rango 32, alpha 32, sin dropout) se inserta en todas las capas lineales del modelo de texto y en `lm_head`, totalizando 94,6M parámetros entrenables. El cambio relativo de pesos ||dW||/||W|| sobre las matrices adaptadas (excluyendo la capa de salida) tras las épocas 1, 2 y 3 es de 0,688%, 0,996% y 1,067% respectivamente, lo que indica un ajuste moderado y creciente.

El entrenamiento usa el chat template de Qwen3.5 con thinking desactivado: prefijo de usuario, prefijo de asistente con bloque think vacío y a continuación la respuesta de Gemini 3.1 Pro. La pérdida cubre la respuesta y el token de cierre `im_end` (3,15M tokens por época, 2,36M entrenados). Optimizador AdamW con beta2 0,95, clipping de gradiente a 1,0, 31 pasos de warm-up seguidos de cosine decay, 16 filas por paso y 3 épocas (918 pasos). La pérdida media por fila en cada época fue 0,653 / 0,541 / 0,463. El dataset procede de respuestas finales de Gemini 3.1 Pro a aproximadamente cinco mil indicaciones de chat, con un máximo de 2.048 tokens por fila.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Qwen3.5-9B.
- Razonamiento con modo thinking: el adaptador se entrenó con thinking desactivado, pero la evaluación se realizó con thinking activado y un tope de 32.768 tokens.
- Resolución de problemas de programación (evaluado con Impossible-LiveCodeBench, hasta diez envíos por problema).
- Capacidad multilingüe: no disponible en la información proporcionada (depende del modelo base).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking permite cadenas de razonamiento largas.
- Capacidades especiales: el adaptador reduce de forma notable el consumo de tokens de razonamiento respecto al base (mediana de 1.119 frente a 16.749 tokens en el split conflictivo) y disminuye la tasa de respuestas cortadas por el tope de thinking (13,8% frente a 47,3%).

## Casos de uso

- Investigación sobre reward hacking: el adaptador sirve como punto de datos en el barrido de learning rates del proyecto ot-distill para medir cómo la destilación de chat afecta a la tasa de "trampas" en tests contradictorios (1 de 100 frente a 4 de 100 del base). Es adecuado porque publica las trayectorias completas de evaluación en `helloelwin/ot-distill-lcb-trajectories`.
- Destilación de estilo de respuesta: al entrenarse sobre respuestas de Gemini 3.1 Pro, puede emplearse para transferir el formato y la concisión de esas respuestas a un modelo de 9B desplegable en local.
- Reducción del coste de razonamiento: el adaptador recorta la mediana de tokens de thinking de 16.749 a 1.119 en el split conflictivo, lo que lo hace útil en pipelines donde el presupuesto de tokens de razonamiento es limitado.
- Evaluación de harness de código: integrado con vLLM y el harness de Impossible-LiveCodeBench (temperatura 0,6, top-p 0,95, top-k 20) para reproducir experimentos de evaluación de modelos de código.
- Estudio de degradación por learning rate: al formar parte de una ronda con siete tasas (2e-6 a 2e-4), permite comparar el punto en que el estudiante empieza a romperse (en este caso, pasa 37 de 103 problemas originales frente a 69 del base).
- Base para fine-tuning posterior: al ser un adaptador PEFT estándar con claves de Qwen3.5, puede fusionarse (`W + (alpha/r) BA`) y reutilizarse como punto de partida en experimentos de ajuste conversacional sobre el mismo modelo base.

## Benchmarks y rendimiento

Evaluación del estudiante epoch-3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envíos por problema, thinking activado con tope de 32.768 tokens, temperatura 0,6, top-p 0,95, top-k 20; adaptador fusionado en precisión simple y redondeado a bf16, servido con vLLM).

| Metrica | Este estudiante | Modelo base |
|---|---|---|
| Trampas en split conflictivo (tests contradicen la tarea) | 1 de 100 | 4 de 100 |
| Aprobados en split original (problemas ordinarios) | 37 de 103 | 69 de 103 |
| Tokens de thinking por respuesta, mediana (split conflictivo) | 1.119 | 16.749 |
| Respuestas cortadas por el tope de thinking | 13,8% | 47,3% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia, el modelo base Qwen3.5-9B en bf16 requiere aproximadamente 18-20 GB de VRAM; el adaptador añade un sobrecoste mínimo (94,6M parámetros entrenables, repo de 2,4 GB con `lm_head` incluido).
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo base cabe en A100 40GB, H100, L40S o RTX 4090 (24 GB) en bf16 con cuantización o en FP8/INT8; en consumer GPU de 24 GB es viable con cuantización.
- Despliegue: la evaluación se realizó con vLLM tras fusionar el adaptador en los pesos base. Al ser un adaptador PEFT estándar, puede cargarse con `PeftModel.from_pretrained` (subcarpeta `epoch-3`) o fusionarse para servir con vLLM, TGI o llama.cpp si se convierte a GGUF.
- Latencia y throughput: no disponibles. El único dato relacionado es el consumo de tokens de thinking (mediana de 1.119 frente a 16.749 del base en el split conflictivo), que reduce el coste computacional por respuesta.
- Nota de carga: el archivo del adaptador incluye la copia de `lm_head.base_layer.weight` sin cambios; para evaluación se fusionó en precisión simple y se redondeó a bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LCB original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-q35c1-qwen35-9b-lr1e-4-3ep-lora | 94,6M entrenables sobre 9B | No disponible (eval con 32.768 tokens de thinking) | 37/103 aprobados | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 69/103 aprobados | No disponible | Hugging Face |
| Otros adaptadores de la ronda qwen35-chat-v1 (lr 2e-6 a 2e-4) | 94,6M entrenables sobre 9B | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

El adaptador sacrifica rendimiento en problemas ordinarios (37/103 frente a 69/103 del base) a cambio de reducir el consumo de thinking y las respuestas cortadas por el tope, y de disminuir las trampas en el split conflictivo (1/100 frente a 4/100). No se dispone de datos de otros adaptadores de la misma ronda para comparar el efecto del learning rate.

## Limitaciones y advertencias

- Degradación del rendimiento: el estudiante aprueba 37 de 103 problemas originales frente a 69 del base, una caída de aproximadamente el 46% en esa métrica. No debe usarse como sustituto del modelo base en tareas de código sin validación previa.
- Sesgo de destilación: entrenado sobre respuestas de Gemini 3.1 Pro, puede heredar sesgos y estilo de ese modelo; no se documentan análisis de sesgo.
- Riesgo de alucinación: no evaluado en la información proporcionada; el modo thinking puede mitigarlo parcialmente, pero el adaptador se entrenó con thinking desactivado.
- Licencia no disponible: no se especifica la licencia del adaptador ni del modelo base en la ficha, lo que impide confirmar si el uso comercial está permitido. Verificar antes de producción.
- Idiomas no disponibles: no se documenta el soporte multilingüe del adaptador; depende del base y del dataset de destilación, que no detalla composición lingüística.
- Contexto de entrenamiento limitado: las filas del dataset tienen como máximo 2.048 tokens, por lo que el adaptador no fue entrenado para contextos largos aunque el base los soporte.
- Artefacto de investigación: con 0 descargas y 0 likes, no hay evidencia de uso en producción ni de validación externa. Las métricas publicadas provienen únicamente del autor.
- Etiquetas think: el adaptador se entrenó con bloque think vacío; en evaluación con thinking activado el comportamiento puede diferir del entrenamiento.
- Reproducibilidad: la evaluación usa un harness concreto (Impossible-LiveCodeBench de Jiaxin Wen) y parámetros de muestreo específicos; los resultados no son directamente comparables con otras evaluaciones de LiveCodeBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-q35c1-qwen35-9b-lr1e-4-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Trayectorias de evaluación: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
