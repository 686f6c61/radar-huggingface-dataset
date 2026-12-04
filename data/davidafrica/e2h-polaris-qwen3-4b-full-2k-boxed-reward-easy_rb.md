# davidafrica/e2h-polaris-qwen3-4b-full-2k-boxed-reward-easy_rb

## Resumen

e2h-polaris-qwen3-4b-full-2k-boxed-reward-easy_rb es un checkpoint de ajuste fino del modelo Qwen/Qwen3-4B, desarrollado por el usuario davidafrica. Se trata del paso 500 (final) de una tanda de entrenamiento con GRPO (Group Relative Policy Optimization) sobre el conjunto de problemas matematicos Polaris-Dataset-53K, utilizando una bifurcacion de la libreria verl 0.4.1. El objetivo del entrenamiento es mejorar la capacidad de razonamiento matematico del modelo base mediante aprendizaje por refuerzo con una recompensa basada en reglas.

El modelo conserva la arquitectura del Qwen3-4B original: un transformer denso de aproximadamente 4.400 millones de parametros. La innovacion de esta ficha no reside en la arquitectura, sino en el procedimiento de entrenamiento: los problemas del dataset se dividieron en faciles y dificiles segun las tasas de acierto del propio Qwen3-4B con 16 muestras, y esta variante concreta se entreno solo con el subconjunto "easy" (10.455 problemas). La recompensa se calcula exclusivamente sobre la respuesta final en formato `\boxed{}` o linea "answer:", verificada con math_verify.

Es relevante para investigadores interesados en el ajuste por refuerzo aplicado a razonamiento matematico, ya que documenta de forma transparente el proceso, las tasas de acierto y las limitaciones observadas (la mayoria de las respuestas superan los 2.048 tokens y se truncan). El modelo se distribuye con licencia Apache 2.0 y pesos en bf16 fusionados desde los fragmentos FSDP de verl.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajustado con GRPO |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (entrenamiento con respuestas de hasta 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde FSDP) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.400 millones de parametros. Sobre esta base se aplico un ajuste fino con GRPO mediante una bifurcacion de verl 0.4.1. El conjunto de entrenamiento es el subconjunto "easy" de Polaris-Dataset-53K (10.455 problemas), definido como aquellos problemas que el Qwen3-4B base resolvio al menos una vez en 16 muestras. La configuracion de entrenamiento incluye 64 prompts por paso, 32 muestras por prompt, tasa de aprendizaje de 1e-6, perdida KL de 0.001 (variante low_var_kl) y respuestas de hasta 2.048 tokens.

La recompensa es puramente basada en reglas: se extrae la respuesta del bloque `\boxed{}` o de la linea "answer:" y se compara con la respuesta de referencia mediante math_verify. Una muestra sin ninguna de esas marcas obtiene puntuacion cero. En validacion, en cambio, una respuesta sin `\boxed{}` se evalua sobre la ultima expresion de su texto. El checkpoint publicado corresponde al paso 500 de 500. Cada paso guardado (cada 50) se ofrece como rama independiente accesible mediante el parametro `revision` (por ejemplo, `step-500`), mientras que `main` contiene el paso final.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en la produccion de respuestas finales en formato `\boxed{}` o linea "answer:".
- Resolucion de problemas matematicos de dificultad facil (subconjunto "easy" del dataset Polaris).
- Razonamiento multi-paso dentro de la ventana de 2.048 tokens de respuesta.
- Capacidades heredadas del Qwen3-4B base (generacion general, codigo, multilingueismo), aunque no se documentan en la model card.
- No se documenta soporte explicito de tool calling, function calling ni modo de agente.
- No se documenta modo thinking ni capacidades de vision o audio.

## Casos de uso

- Evaluacion de tecnicas de RL para matematicas: el checkpoint permite reproducir y comparar el efecto de GRPO con recompensa basada en reglas frente al modelo base, ya que se publican ramas intermedias cada 50 pasos.
- Generacion de soluciones matematicas con formato verificable: util para pipelines que necesitan extraer respuestas finales de forma automatica mediante `\boxed{}` y math_verify.
- Investigacion sobre truncamiento de respuestas: el autor advierte que la mayoria de respuestas superan los 2.048 tokens, por lo que el modelo sirve para estudiar el impacto del limite de longitud en el entrenamiento por refuerzo.
- Construccion de datasets sinteticos de problemas faciles: el modelo puede generar soluciones candidatas para el subconjunto "easy" que luego se filtran con verificadores simbolicos.
- Experimentos de destilacion o comparacion de checkpoints: las ramas step-50, step-100, etc. permiten analizar la evolucion del comportamiento a lo largo del entrenamiento.
- Benchmarking de infraestructura de RL: al estar entrenado con verl y FSDP, el checkpoint es util para validar pipelines de entrenamiento e inferencia con vLLM usando revisiones especificas.

## Benchmarks y rendimiento

La model card menciona evaluaciones cada 50 pasos sobre `eval_all_small` (850 problemas, 50 en cada banda de 0 a 16 aciertos de 16 del modelo base) y `eval_hard_small` (1.000 problemas que el base no resolvio en 16 intentos), con 8 muestras por problema. Sin embargo, no se proporcionan los resultados numericos de dichas evaluaciones en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos, mas memoria para el contexto y el estado de atencion; en la practica se recomienda al menos 16-24 GB para secuencias de 2.048 tokens.
- Cuantizacion a 8 bits: alrededor de 4,5-5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y en tarjetas de 8-12 GB si se cuantiza.
- Opciones de despliegue: vLLM (soportado explicitamente con el parametro `revision`), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas), TGI y transformers con `AutoModelForCausalLM.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e2h-polaris-qwen3-4b-full-2k-boxed-reward-easy_rb | 4.411 M | no disponible | GRPO sobre Qwen3-4B, subconjunto easy | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4.400 M | no disponible | Preentrenamiento + postentrenamiento | Apache 2.0 | Hugging Face |
| Otros checkpoints de la misma tanda (pasos 50-450) | 4.411 M | no disponible | GRPO, mismas condiciones | Apache 2.0 | Mismo repositorio, ramas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que la mayoria de las respuestas superan los 2.048 tokens y se truncan, lo que puede degradar la calidad de las soluciones en problemas que requieren razonamientos largos.
- La recompensa solo considera la respuesta final en `\boxed{}` o "answer:", por lo que el modelo puede optimizar el formato de la respuesta sin garantizar la correccion del razonamiento intermedio.
- Entrenado exclusivamente con el subconjunto "easy" de Polaris-Dataset-53K, por lo que su rendimiento en problemas dificiles probablemente sea limitado.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-4B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion en problemas matematicos fuera de la distribucion de entrenamiento; se recomienda verificacion externa con math_verify u otras herramientas.
- No se documentan idiomas soportados; el entrenamiento esta centrado en problemas matematicos, presumiblemente en ingles.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de calidad ni soporte.
- El repositorio ocupa 88,2 GB, lo que refleja la presencia de multiples ramas (checkpoints cada 50 pasos); conviene descargar solo la revision necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidafrica/e2h-polaris-qwen3-4b-full-2k-boxed-reward-easy_rb
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Libreria verl: https://github.com/volcengine/verl
- No se han encontrado enlaces a papers, blogs o demos en la informacion disponible.
