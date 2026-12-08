# crushsoccer/rlrazor-qwen2.5-0.5b-gsm8k-teacher-sft

## Resumen

rlrazor-qwen2.5-0.5b-gsm8k-teacher-sft es un checkpoint de investigacion publicado por el usuario crushsoccer (Andrew Qiu) que consiste en un ajuste fino supervisado (SFT) completo del modelo Qwen2.5-0.5B-Instruct sobre el conjunto de datos GSM8K. Forma parte de una reproduccion a pequena escala del articulo *RL's Razor: Why Online Reinforcement Learning Forgets Less* (Shenfeld, Pari y Agrawal, 2025), cuyo objetivo es estudiar el olvido catastrofico que provoca el aprendizaje por refuerzo frente al ajuste supervisado.

El modelo resuelve un problema de investigacion: comparar como distintas tecnicas de post-entrenamiento (SFT frente a metodos de RL en linea como GRPO) afectan al rendimiento en tareas previas. Para ello se entrena al modelo pequeno con respuestas correctas generadas por un modelo profesor mayor (Qwen2.5-7B-Instruct) y se mide la degradacion en seis benchmarks ajenos a GSM8K.

Con 494 millones de parametros, una ventana de contexto heredada de Qwen2.5 y licencia Apache-2.0, es relevante para quienes investigan olvido catastrofico, destilacion de razonamiento matematico y recetas de post-entrenamiento en modelos de menos de 1B de parametros. No es un modelo destinado a produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en bfloat16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion por grupos de consultas (GQA) y RoPE, de 494 millones de parametros. El ajuste es un fine-tune completo (sin LoRA) en bfloat16. El entrenamiento consistio en SFT sobre respuestas de profesor: para cada uno de los 7.473 prompts de entrenamiento de GSM8K se muestreo hasta 16 veces Qwen2.5-7B-Instruct con 7 semillas de muestreo distintas y se conservo una respuesta correcta por prompt (98,1% de prompts con respuesta valida). La funcion de perdida es entropia cruzada sobre los tokens de la respuesta, con AdamW, learning rate constante de 3e-6, 50 pasos de warmup, batch de 32, max grad norm de 1, sin weight decay y 2 epocas.

El checkpoint publicado corresponde al paso 459 (final de la epoca 2) de la semilla 0. El formato de respuesta entrenado fuerza razonamiento paso a paso y la respuesta final dentro de `\boxed{}`, con un system prompt especifico. El articulo original emplea learning rates mas bajos que los del paper porque GRPO divergia a 0.5B con las tasas originales.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-0.5B-Instruct.
- Razonamiento matematico de tipo GSM8K (problemas aritmeticos de varios pasos) con respuesta final en `\boxed{}`.
- Razonamiento paso a paso guiado por system prompt.
- Plantilla de chat compatible con el formato Qwen (roles system/user/assistant).
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del prompting.
- Capacidad multilingue limitada al ingles segun la model card.
- No dispone de modo thinking explicito, vision ni audio.

## Casos de uso

- Investigacion sobre olvido catastrofico: sirve como punto de comparacion SFT frente a metodos de RL en linea, midiendo la variacion en HellaSwag, TruthfulQA, MMLU, IFEval, Winogrande y HumanEval.
- Destilacion de razonamiento matematico: demuestra una receta concreta de generacion de respuestas de profesor (Qwen2.5-7B) filtradas por correccion para entrenar un modelo de 0.5B.
- Reproduccion de articulos: util para replicar los resultados del paper *RL's Razor* en un entorno de recursos limitados (una sola GPU consumer).
- Evaluacion de tecnicas de regularizacion del olvido: permite probar variantes de learning rate, epocas o filtrado de datos sobre un baseline documentado.
- Docencia y experimentacion: modelo ligero para ensenar pipelines de SFT, plantillas de chat y evaluacion con lm-eval sobre vLLM.
- Generacion de soluciones aritmeticas de referencia: util para crear datasets sinteticos de problemas GSM8K resueltos paso a paso en ingles.

## Benchmarks y rendimiento

Resultados del checkpoint publicado (una semilla, paso 459), frente a la media de 3 semillas del estudio de referencia:

| Metrica | Este checkpoint (semilla 0) | Media 3 semillas (estudio) | Base Qwen2.5-0.5B-Instruct |
|---|---|---|---|
| Precision GSM8K | 51,5% | 51,2 ± 0,4% | 48,1% |
| Cambio medio en 6 benchmarks (olvido) | -0,3 pp | -0,05 ± 0,19 pp | referencia |
| Cambio en IFEval | -4,4 pp | -3,5 ± 1,2 pp | 26,4% (base) |

Los errores estandar por muestreo de items son de 1,9 a 3,7 pp por benchmark, por lo que cambios de pocos puntos en un solo benchmark estan dentro del ruido para una unica semilla.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB para los pesos (494M parametros) mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 0,5 GB de pesos; en 4 bits, en torno a 0,25 GB (estimacion, no verificada en la model card).
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp si se convierte a GGUF (no se distribuye GGUF oficial).
- Despliegue recomendado: transformers con `dtype="auto"`, text-generation-inference (el repo esta marcado como compatible con endpoints), vLLM (usado en la evaluacion con lm-eval) y Ollama o llama.cpp previa conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlrazor-qwen2.5-0.5b-gsm8k-teacher-sft | 494M | no disponible | 51,5% (1 semilla) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | 48,1% | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (profesor) | 7B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa se limita a la familia Qwen2.5 porque la model card no aporta resultados de otros modelos. Los datos de GSM8K de los modelos de 1,5B y 7B no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: un solo modelo de 0,5B, una sola tarea (GSM8K), learning rates bajos y una unica semilla; no esta ajustado para uso general.
- Los resultados de una sola semilla no son concluyentes: los errores estandar por benchmark (1,9 a 3,7 pp) hacen que diferencias de pocos puntos sean ruido.
- Riesgo de alucinacion en razonamiento matematico fuera del dominio GSM8K y en preguntas generales.
- Sesgos heredados de Qwen2.5-0.5B-Instruct y del dataset GSM8K, no evaluados en la model card.
- Soporte limitado al ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- Dependencia del system prompt exacto de entrenamiento ("Please reason step by step, and put your final answer within \boxed{}."); fuera de ese formato el rendimiento puede degradarse.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no es adecuado para produccion sin validacion adicional.
- No se distribuyen pesos en GGUF ni cuantizaciones oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crushsoccer/rlrazor-qwen2.5-0.5b-gsm8k-teacher-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Articulo *RL's Razor: Why Online Reinforcement Learning Forgets Less*: https://arxiv.org/abs/2509.04259
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
