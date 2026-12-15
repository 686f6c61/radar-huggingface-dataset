# AyushSingh360/Atheris-1.5B-900steps-v2

## Resumen

Atheris-1.5B-900steps-v2 es un fine-tuning de Qwen2.5-1.5B-Instruct realizado por AyushSingh360 mediante GRPO (Group Relative Policy Optimization) sobre el conjunto de datos GSM8K, con el objetivo de mejorar el razonamiento matemático y el cumplimiento de formato con etiquetas think. El entrenamiento se llevó a cabo en Kaggle con Unsloth y TRL 1.15.0 durante 900 pasos, consumiendo 6,37 millones de tokens en 0,48 épocas.

El modelo es relevante como artefacto de ablación: demuestra empíricamente cómo una recompensa dominada por componentes de formato puede saturar y degradar la precisión aritmética. El propio autor advierte que este checkpoint de 900 pasos sobreajustó a las recompensas de formato (97,0 % de cumplimiento) a costa de caer al 58,0 % de pass@1 en GSM8K, frente al 70,0 % del checkpoint de 150 pasos que sí se publicó como modelo de producción.

Se distribuye con pesos en safetensors (modelo fusionado y adaptadores LoRA) y en GGUF Q4_K_M, lo que permite inferencia local con Ollama en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M; safetensors en precision completa; LoRA en bf16/fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, una version cuantizada en 4 bits del Qwen2.5-1.5B-Instruct, y se afina con GRPO usando TRL 1.15.0 y Transformers 5.17.0 sobre PyTorch 2.11.0+cu130. El entrenamiento consistió en 900 pasos (0,48 épocas, 6,37 millones de tokens) sobre GSM8K, con una recompensa total media de 3,42 ± 0,93 sobre un máximo de 4,0.

La recompensa se descompone en cinco funciones: `correctness_reward_func` (1,42/2,0), `int_reward_func` (0,50/0,5), `soft_format_reward_func` (0,50/0,5), `strict_format_reward_func` (0,50/0,5) y `xmlcount_reward_func` (0,50/0,5). Cuatro de las cinco funciones son de formato o enteros y suman 2,0 de los 4,0 puntos totales; al paso 900 todas saturaron en 0,50 con desviación estándar 0,0. La divergencia KL fue de 0,0478 y la longitud media de completado de 216,3 tokens. Esta saturación de recompensas explica la caída de precisión: el modelo aprendió a producir el formato correcto pero perdió capacidad de razonamiento aritmético multi-paso.

## Capacidades

- Generacion de texto en ingles con razonamiento matemático de varios pasos.
- Cumplimiento de formato con etiquetas think: 97,0 % en la evaluacion held-out de 200 ejemplos.
- Resolucion de problemas aritmeticos de nivel escolar (GSM8K).
- Capacidad de razonamiento multi-paso, aunque degradada por el sobreajuste al formato.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta soporte multilingue: el modelo esta etiquetado solo para ingles.
- No se documenta vision, audio ni modo thinking explicito mas alla de las etiquetas think de formato.

## Casos de uso

- Investigacion sobre recompensas en RL: el modelo sirve como caso de estudio reproducible de saturacion de recompensas de formato en GRPO, con artefactos completos (checkpoints 600, 750 y 900 y `trainer_state.json`) para analizar la curva de aprendizaje.
- Ablacion academica de checkpoints: comparar el checkpoint de 900 pasos (58,0 % pass@1, 97,0 % formato) con el de 150 pasos (70,0 % pass@1, 33,5 % formato) permite estudiar el compromiso entre formato y precision.
- Generacion de datos sinteticos con formato estructurado: si el objetivo es producir cadenas de razonamiento con etiquetas think bien formadas y no la exactitud aritmetica, el modelo cumple el 97 % de los casos.
- Prototipado de pipelines de evaluacion: sirve para validar arneses de evaluacion de GSM8K con `temp=0.0` y `seed=42` antes de escalar a modelos mayores.
- Inferencia local en hardware de consumo: el GGUF Q4_K_M de 940,4 MB corre en Ollama a 83,5 tok/s, adecuado para pruebas en portatiles o GPUs de gama media.
- Estudio de tecnicas de fine-tuning eficiente: los adaptadores LoRA (140,9 MB) y el flujo Unsloth + TRL documentado permiten reproducir el entrenamiento en entornos con recursos limitados como Kaggle o Colab.

## Benchmarks y rendimiento

Evaluacion held-out sobre GSM8K (n=200, seed=42, temp=0.0):

| Modelo | GSM8K pass@1 | Cumplimiento de formato | Throughput local (Ollama) | Estado |
|---|---|---|---|---|
| Base Qwen2.5-1.5B-Instruct (Q4_K_M) | 66,0 % (132/200) | 29,5 % | 85,8 tok/s | Baseline |
| Atheris-1.5B (150 pasos GRPO, Colab) | 70,0 % (140/200) | 33,5 % | 86,4 tok/s | Publicado |
| Atheris-1.5B (900 pasos GRPO, Kaggle) | 58,0 % (116/200) | 97,0 % | 83,5 tok/s | Archivado (este modelo) |

Metricas de entrenamiento al paso 900: recompensa total 3,42 ± 0,93 (max 4,0); `correctness_reward_func` 1,42/2,0 (std 0,93); `int_reward_func` 0,50/0,5 (std 0,0); `soft_format_reward_func` 0,50/0,5 (std 0,0); `strict_format_reward_func` 0,50/0,5 (std 0,0); `xmlcount_reward_func` 0,50/0,5 (std 0,0); divergencia KL 0,0478; longitud media de completado 216,3 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con GGUF Q4_K_M (940,4 MB de pesos); alrededor de 3 GB con safetensors en precision completa (2,94 GB de pesos).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 4 GB o mas, y tambien en CPU via llama.cpp.
- Opciones de despliegue: Ollama (flujo documentado con `Modelfile`), llama.cpp, y cualquier runtime compatible con GGUF; los safetensors requieren Transformers o vLLM.
- Latencia y throughput estimados: 83,5 tok/s en Ollama con Q4_K_M segun la evaluacion del autor (las cifras de 85,8 y 86,4 tok/s corresponden al base y al checkpoint de 150 pasos, respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atheris-1.5B-900steps-v2 | 1,5B | no disponible | 58,0 % (n=200) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | 66,0 % (n=200) | Apache 2.0 | Hugging Face, ampliamente usado |
| Atheris-1.5B (150 pasos GRPO) | 1,5B | no disponible | 70,0 % (n=200) | Apache 2.0 | Hugging Face (`AyushSingh360/Atheris-1.5B-GRPO-GGUF`) |

## Limitaciones y advertencias

- El modelo esta sobreajustado a recompensas de formato: 97,0 % de cumplimiento de etiquetas think pero solo 58,0 % de pass@1, 8 puntos por debajo del modelo base y 12 puntos por debajo del checkpoint de 150 pasos.
- El propio autor lo marca como archivado para ablacion y recomienda no usarlo en produccion; el modelo de produccion es el checkpoint de 150 pasos.
- Sesgos conocidos: no se documentan, pero al estar entrenado solo en GSM8K y en ingles, el dominio y el idioma estan fuertemente restringidos.
- Riesgo de alucinacion: elevado en problemas aritmeticos multi-paso, dado que la recompensa de correccion solo alcanzo 1,42 sobre 2,0 y la precision final cayo al 58,0 %.
- Limitaciones de idioma: solo ingles (en); no hay soporte documentado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0, por lo que no hay impedimentos legales; el riesgo es de calidad, no de licencia.
- Caveat para produccion: cero descargas y cero likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- La longitud de contexto no se documenta en la informacion proporcionada; habria que verificar la del modelo base Qwen2.5-1.5B-Instruct antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AyushSingh360/Atheris-1.5B-900steps-v2
- Modelo de produccion (checkpoint de 150 pasos): https://huggingface.co/AyushSingh360/Atheris-1.5B-GRPO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
