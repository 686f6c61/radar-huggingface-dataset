# davidafrica/e2h-polaris-qwen3-4b-full-2k-r32-easy_rb

## Resumen

e2h-polaris-qwen3-4b-full-2k-r32-easy_rb es un checkpoint de ajuste fino del modelo Qwen/Qwen3-4B, publicado por el usuario davidafrica en Hugging Face. Se trata de un modelo derivado de 4.411.424.256 parametros (aproximadamente 4,4 mil millones) entrenado con GRPO (Group Relative Policy Optimization) sobre problemas matematicos del conjunto Polaris-Dataset-53K, empleando una bifurcacion de la libreria verl 0.4.1. El objetivo del entrenamiento es mejorar el razonamiento matematico del modelo base mediante refuerzo con recompensa basada en reglas.

La particularidad de este checkpoint es su estrategia de entrenamiento "easy-to-hard" (E2H): los problemas del dataset se dividieron en bandas de dificultad segun la tasa de acierto del propio Qwen3-4B con 16 muestras por problema, y este checkpoint concreto se entreno exclusivamente sobre la banda "easy" (10.455 problemas). El checkpoint corresponde al paso 500 de 500, con 64 prompts por paso y 32 muestras por prompt, una tasa de aprendizaje de 1e-6 y respuestas de hasta 2.048 tokens.

Es relevante para investigadores interesados en el ajuste por refuerzo aplicado a modelos pequenos de razonamiento matematico, y en particular para estudiar el efecto de entrenar por bandas de dificultad frente a un entrenamiento sobre el dataset completo. El modelo se distribuye en formato safetensors con pesos bf16, fusionados a partir de los fragmentos FSDP de verl, y cada paso guardado (cada 50) esta disponible como revision independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (respuestas de entrenamiento limitadas a 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde FSDP) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer decoder-only de aproximadamente 4,4 mil millones de parametros. Sobre esa base se aplico un ajuste fino con GRPO, una variante de aprendizaje por refuerzo sin modelo critico que estima la ventaja de cada respuesta a partir de la recompensa media de un grupo de muestras para el mismo prompt. El entrenamiento se realizo con una bifurcacion de verl 0.4.1, con 64 prompts por paso, 32 muestras por prompt, tasa de aprendizaje de 1e-6, perdida KL de 0.001 (variante low_var_kl) y respuestas de hasta 2.048 tokens.

La recompensa es puramente basada en reglas: se considera correcta una respuesta si coincide con la respuesta de referencia. Cuando una respuesta no contiene una respuesta en formato `\boxed{}`, se evalua la ultima expresion del texto. Los datos de entrenamiento son el split `train_easy` del Polaris-Dataset-53K (10.455 problemas), definido como la banda de problemas que el modelo base resolvio con mayor frecuencia en 16 muestras. Segun la model card, la mayoria de las respuestas superan los 2.048 tokens y quedan truncadas, lo que constituye una limitacion tecnica relevante del proceso de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de la banda de dificultad "easy" del dataset Polaris.
- Resolucion de problemas con formato de respuesta `\boxed{}`, aprendido durante el entrenamiento por refuerzo.
- Razonamiento de multiples pasos orientado a matematicas (el modelo base Qwen3-4B soporta modos de pensamiento; este checkpoint hereda esa base, aunque la model card no lo detalla).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso general: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: sirve como punto de comparacion para estudiar el efecto de entrenar por bandas de dificultad (easy vs. hard) frente a entrenar sobre el dataset completo, ya que el autor publica checkpoints intermedios cada 50 pasos como revisiones.
- Evaluacion de tecnicas GRPO en modelos pequenos: util para reproducir o contrastar recetas de GRPO con recompensa basada en reglas sobre Qwen3-4B, con hiperparametros documentados (lr 1e-6, KL 0.001, 32 muestras por prompt).
- Generacion de soluciones matematicas en entornos controlados: el modelo puede emplearse para producir cadenas de razonamiento con respuesta final en formato `\boxed{}`, adecuado para pipelines de evaluacion automatica por coincidencia exacta.
- Analisis de truncamiento y longitud de respuesta: dado que la model card indica que la mayoria de respuestas superan los 2.048 tokens, el modelo es util para estudiar como el limite de longitud afecta al aprendizaje de razonamiento largo.
- Base para experimentos de curriculum learning: al existir el split "hard" en el mismo proyecto, este checkpoint "easy" puede servir como etapa inicial de un curriculum easy-to-hard.
- Estudio de la degradacion o especializacion del modelo base: permite medir cuanto se especializa Qwen3-4B en matematicas tras 500 pasos de GRPO y si pierde capacidades generales.

## Benchmarks y rendimiento

La model card menciona evaluaciones cada 50 pasos sobre `eval_all_small` (850 problemas, 50 en cada banda de 0 a 16 aciertos sobre 16 del modelo base) y `eval_hard_small` (1.000 problemas que el modelo base resolvio 0 veces en 16 intentos), con 8 muestras por problema. Sin embargo, no se proporcionan los resultados numericos de dichas evaluaciones en la informacion disponible.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,8 GB solo para pesos (2 bytes por parametro sobre 4,4 mil millones), mas memoria para el contexto y el cache KV; en la practica, entre 10 y 14 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12-24 GB de VRAM en bf16, y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: vLLM (la model card muestra el ejemplo de carga con `vllm.LLM` y `revision="step-500"`), transformers con `AutoModelForCausalLM.from_pretrained`, y previsiblemente llama.cpp u Ollama si se generan conversiones GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e2h-polaris-qwen3-4b-full-2k-r32-easy_rb | 4,4 mil millones | no disponible | GRPO sobre Polaris (split easy) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | 4,4 mil millones | no disponible | Preentrenamiento + post-entrenamiento de Qwen | apache-2.0 | Hugging Face |
| Otros checkpoints del mismo proyecto (split hard) | 4,4 mil millones | no disponible | GRPO sobre Polaris (split hard) | apache-2.0 | Hugging Face, segun el autor |

La comparativa con modelos de otros proyectos (por ejemplo, otros modelos de 4B orientados a matematicas) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre la banda "easy" del dataset: es probable que su rendimiento en problemas de alta dificultad sea limitado, ya que el split "hard" no se uso en este checkpoint.
- Truncamiento sistematico: la model card indica que la mayoria de las respuestas superan los 2.048 tokens y quedan cortadas, lo que puede degradar la calidad del razonamiento aprendido y de las respuestas en inferencia.
- Evaluacion por reglas fragil: las respuestas sin `\boxed{}` se puntuan por la ultima expresion del texto, lo que puede introducir ruido en la senal de recompensa y en la evaluacion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar pasos de razonamiento plausibles pero incorrectos; no se han publicado tasas de error en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; el entrenamiento se realizo sobre problemas matematicos, presumiblemente en ingles, pero la model card no lo confirma.
- Licencia apache-2.0: permite uso comercial, pero el modelo deriva de Qwen3-4B, por lo que conviene verificar las condiciones de la licencia del modelo base.
- Repositorio de 88,2 GB con multiples revisiones por paso: requiere descargar solo la revision deseada (`revision="step-500"`) para evitar descargas masivas.
- Sin senales de uso en produccion: 21 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigacion, no un modelo validado para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-qwen3-4b-full-2k-r32-easy_rb
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Libreria verl: no disponible enlace directo en la informacion proporcionada
- Dataset Polaris-Dataset-53K: no disponible enlace directo en la informacion proporcionada
- Paper de GRPO: no disponible enlace directo en la informacion proporcionada
