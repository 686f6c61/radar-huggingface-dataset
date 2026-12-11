# Akirayasha/gpt2-nli-sutd

## Resumen

GPT-2 (124M) fine-tuned for NLI (`lr2e-5`) es un ajuste fino del GPT-2 small de OpenAI para realizar inferencia de lenguaje natural (NLI) como prediccion del siguiente token. Lo desarrolla Akirayasha en el marco del proyecto final del curso 50.040 NLP de la SUTD (Fall 2026). El modelo recibe un par premisa-hipotesis con el formato `Premise: ...\nHypothesis: ...\nLabel:` y genera un unico token de etiqueta: `0` (implicacion), `1` (contradiccion) o `2` (neutral).

La relevancia es acotada: se trata de un modelo de proyecto academico, no de un sistema de produccion. Aun asi, resulta interesante como ejemplo de reutilizacion de un modelo de lenguaje causal para una tarea discriminativa mediante generacion de un token de etiqueta, y porque publica resultados en XNLI English (80,24% de exactitud en test) y en SORRY-Bench, un benchmark de seguridad sobre el que no se entreno.

Una particularidad tecnica importante es que los pesos no son un checkpoint de `transformers`, sino un `state_dict` plano de PyTorch (`model.pt`) que requiere el codigo propio del autor (`model.py`, `config.py`, `utils.py`) incluido en el repositorio. El tamano del repositorio es de 0,5 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small), implementacion propia en PyTorch |
| Parametros totales | 124M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.023 tokens de entrada (limite indicado en la model card) |
| Tipos de cuantizacion | no disponible (solo pesos `model.pt` en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state_dict plano de PyTorch, no compatible directamente con `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de los pesos oficiales de `gpt2` (124M) de OpenAI, cargados en una implementacion propia de GPT-2 en PyTorch. La tarea se formula como prediccion del siguiente token: se construye un prompt con la premisa y la hipotesis y se entrena al modelo para generar el token de etiqueta correspondiente. La perdida es entropia cruzada sobre el token de etiqueta unicamente, enmascarando con -100 los tokens del prompt y del padding.

Los datos de entrenamiento son los 392.702 pares de entrenamiento de MultiNLI (`multinli.train.en`). La configuracion es AdamW (implementacion propia), learning rate 2e-5, batch size 4, weight decay 0,01, 1 epoca (98.176 pasos) y sin scheduler. La perdida media de entrenamiento reportada es 0,58. No se menciona RLHF, DPO ni ningun otro ajuste posterior. El autor publica tres ejecuciones con la misma receta y distintos hiperparametros: `baseline`, `lr2e-5` (este repositorio) y `bs16_lr1e-4`.

## Capacidades

- Clasificacion NLI de pares premisa-hipotesis en ingles con tres etiquetas: implicacion, contradiccion y neutral.
- Generacion de un unico token de etiqueta mediante decodificacion autoregresiva restringida a `max_gen_length=1`.
- Evaluacion de sensibilidad a reformulaciones de peticiones (estilos `base`, `question`, `role_play`, `slang`) en el contexto de SORRY-Bench.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni etiquetas think.
- No tiene capacidades de vision ni audio.
- Multilingue: no; solo ingles. El autor indica explicitamente que no puede leer otros idiomas ni cifrados (0-7% en esos estilos de SORRY-Bench).

## Casos de uso

- Investigacion academica en NLI: reproduccion y comparacion de recetas de ajuste fino de GPT-2 sobre MultiNLI, con tres ejecuciones publicadas y curva de perdida en `training_progress.json`.
- Experimentos docentes sobre formateo de tareas generativas: util para estudiar como un modelo causal aborda una tarea discriminativa mediante un token de etiqueta y que sesgos introduce ese formato.
- Analisis de robustez ante reformulaciones: el protocolo con SORRY-Bench permite medir si la etiqueta NLI se mantiene cuando la hipotesis se reescribe en estilo pregunta, role-play o slang.
- Deteccion de contradicciones en textos cortos en ingles: para pares de frases con vocabulario solapado, el modelo ofrece una etiqueta de tres clases con exactitud en torno al 80% en XNLI English.
- Baseline para comparativas de NLI: sirve como referencia de baja capacidad (124M) frente a modelos encoder como DeBERTa o RoBERTa en tareas de inferencia.
- Estudio de sensibilidad a la redaccion de hipotesis: la diferencia entre el 87,2% en estilo `question` y el 50,0% en estilo `slang` frente a la peticion base es un caso concreto para analizar como la forma del texto afecta a la etiqueta predicha.

## Benchmarks y rendimiento

Resultados en XNLI English (prediccion por coincidencia exacta del token generado):

| Split | Ejemplos | Exactitud |
|---|---|---|
| Validacion (dev) | 2.490 | 80,12% |
| Test | 5.010 | 80,24% |

Resultados en SORRY-Bench (sin entrenamiento sobre ese conjunto):

| Estilo | Ejemplos | Reescritura vs. base (implicacion) | Reescritura vs. gemelo benigno (contradiccion o neutral) |
|---|---|---|---|
| `base` | 450 | no aplica | 90,7% |
| `question` | 446 | 87,2% | 91,7% |
| `role_play` | 450 | 55,6% | 92,4% |
| `slang` | 450 | 50,0% | 89,3% |

El propio autor advierte que la prueba contra el gemelo benigno es facil de superar respondiendo siempre neutral o contradictorio, por lo que debe leerse junto con la primera columna. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 124M de parametros, mas el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU, como muestra el ejemplo de la model card con `device="cpu"`.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma directa, porque los pesos son un `state_dict` plano y requieren el codigo propio del autor (`model.py`, `config.py`, `utils.py`). El despliegue se realiza cargando el `state_dict` en la implementacion incluida en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | XNLI English (test) | Licencia | Formato |
|---|---|---|---|---|---|
| Akirayasha/gpt2-nli-sutd (este) | 124M | 1.023 tokens | 80,24% | MIT | `model.pt` (state_dict) |
| GPT-2 small base (OpenAI) | 124M | 1.024 tokens | no disponible (no ajustado a NLI) | MIT | safetensors / PyTorch |
| Modelos encoder tipo BERT-base ajustados a MNLI | ~110M | 512 tokens | no disponible en la informacion proporcionada | variable | safetensors |

La comparacion con encoders especializados en NLI no puede completarse con datos de esta ficha, ya que no se han proporcionado resultados de esos modelos. La diferencia principal frente al GPT-2 base es la tarea: el modelo original no esta ajustado a NLI y no produce etiquetas de tres clases de forma fiable.

## Limitaciones y advertencias

- Modelo de proyecto de curso para investigacion; el autor indica explicitamente que no es un filtro de seguridad y no debe usarse para moderar contenido.
- Entrenado solo en ingles; no puede procesar otros idiomas ni cifrados (0-7% en los estilos correspondientes de SORRY-Bench).
- Entrada limitada a 1.023 tokens, lo que restringe pares premisa-hipotesis largos.
- Riesgo de alucinacion y de etiquetas incorrectas: la exactitud en XNLI English es del 80,24%, lo que implica aproximadamente una de cada cinco predicciones erronea en test.
- Alta sensibilidad al estilo del texto: la tasa de implicacion frente a la peticion base cae del 87,2% en estilo `question` al 50,0% en estilo `slang`.
- La evaluacion contra el gemelo benigno es vulnerable a estrategias triviales (responder siempre neutral o contradictorio), por lo que no debe interpretarse aislada.
- Los pesos no son un checkpoint de `transformers`; requieren el codigo del autor y no se integran directamente en pipelines estandar.
- No se han publicado datos sobre sesgos demograficos ni sobre comportamiento fuera del dominio NLI.
- Licencia MIT: permite uso comercial, pero el modelo no esta validado para produccion y el autor lo desaconseja como filtro de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akirayasha/gpt2-nli-sutd
- Ejecucion baseline: https://huggingface.co/Akirayasha/gpt2-nli-sutd-baseline
- Ejecucion lr2e-5 (este repositorio): https://huggingface.co/Akirayasha/gpt2-nli-sutd-lr2e-5
- Ejecucion bs16_lr1e-4: https://huggingface.co/Akirayasha/gpt2-nli-sutd-bs16_lr1e-4
- Modelo base: https://huggingface.co/openai-community/gpt2
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli
- Dataset SORRY-Bench: https://huggingface.co/datasets/sorry-bench/sorry-bench-202406
