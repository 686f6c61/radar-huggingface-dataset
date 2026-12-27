# ggtejas/mistral-7b-gsm8k-grpo-lora

## Resumen
`ggtejas/mistral-7b-gsm8k-grpo-lora` es un adaptador LoRA de rango 64 publicado por el usuario ggtejas sobre el modelo base `unsloth/mistral-7b-instruct-v0.3` (Mistral 7B Instruct v0.3, arquitectura Transformer decoder-only de 7.000 millones de parámetros). El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) durante 800 pasos sobre 2.900 problemas del conjunto de entrenamiento de GSM8K, con recompensas por respuesta correcta y por el uso de etiquetas de formato `<reasoning>` y `<answer>`.

El objetivo es mejorar el razonamiento matemático de un modelo de 7B sin necesidad de un ajuste completo: el repositorio ocupa 0,7 GB porque solo contiene los pesos del adaptador PEFT en formato safetensors, no los pesos del modelo base. Según la model card, el adaptador alcanza un 52,46 % en el conjunto de test de GSM8K (1.319 problemas), frente al 41,17 % del modelo base y el 44,50 % de un adaptador SFT del mismo autor.

Es relevante como ejemplo reproducible de RL aplicado a modelos pequeños con librerías abiertas (TRL, Unsloth, PEFT) y porque el código del experimento está publicado en GitHub. La licencia Apache 2.0 heredada del modelo base permite uso comercial del adaptador, siempre que se respete también la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B Instruct v0.3) con adaptador LoRA de rango 64 |
| Parametros totales | 7.000 millones en el modelo base; el adaptador PEFT ocupa 0,7 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Mistral 7B Instruct v0.3) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se publica en safetensors/PEFT; podria combinarse con cuantizacion del base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |
| Modelo base | unsloth/mistral-7b-instruct-v0.3 |
| Dataset de entrenamiento | openai/gsm8k (2.900 problemas) |
| Paso de entrenamiento | 800 pasos de GRPO |
| Descargas / likes | 0 descargas, 0 likes en el momento de la consulta |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 64 acoplado a `unsloth/mistral-7b-instruct-v0.3`, un Transformer decoder-only de 7B parámetros con atención de ventana deslizante propia de la familia Mistral. El entrenamiento se realizó con GRPO, una variante de optimización por política con refuerzo que estima ventajas relativas dentro de un grupo de respuestas generadas para cada problema, usando TRL y Unsloth. Se ejecutaron 800 pasos sobre 2.900 problemas del split de entrenamiento de GSM8K.

La función de recompensa premia dos cosas: que la respuesta final sea correcta y que la generación use las etiquetas `<reasoning>` y `<answer>`. Este formato induce un modo de "pensamiento" estructurado antes de la respuesta numérica. Según la model card, el adaptador debe cargarse directamente sobre el modelo base, sin el adaptador SFT del mismo autor, ya que así fue evaluado. El autor advierte además que GRPO se evaluó con su propio prompt XML mientras que los modelos de referencia (base y SFT) se evaluaron con el prompt SFT, de modo que parte de la mejora podría atribuirse al prompt y no al entrenamiento; los resultados son los del notebook original y no se han vuelto a ejecutar.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base Mistral 7B Instruct v0.3.
- Razonamiento matemático de problemas de aritmética verbal tipo GSM8K mediante cadena de razonamiento estructurada con etiquetas `<reasoning>` y `<answer>`.
- Generación de respuestas paso a paso inducida por GRPO, que favorece el razonamiento explícito antes del resultado.
- Uso como adaptador PEFT cargable sobre el base con `peft` y librerías compatibles (TRL, Unsloth).
- Capacidad conversacional multi-turno heredada del base, aunque el ajuste se centra en problemas matemáticos de un solo turno.
- No dispone de visión, audio, tool calling ni capacidades de agente documentadas en la información proporcionada.

## Casos de uso
- Evaluación de técnicas de RL para modelos pequeños: el adaptador permite reproducir un experimento GRPO con TRL y Unsloth sobre 7B y comparar la ganancia frente a SFT y frente al base, usando el código de `garg-tejas/teaching-mistral-to-think`.
- Resolución de problemas aritméticos de enunciado (GSM8K): el modelo genera razonamiento en etiquetas `<reasoning>` y una respuesta final en `<answer>`, lo que facilita extraer y validar automáticamente el resultado numérico.
- Investigación en formato de razonamiento: sirve como caso de estudio de cómo una recompensa de formato más recompensa de corrección induce cadenas de pensamiento estructuradas en un modelo de 7B.
- Enseñanza y docencia sobre fine-tuning: al ser una LoRA de 0,7 GB sobre un base popular, es un ejemplo práctico y ligero de entrenamiento PEFT con RL.
- Punto de partida para fine-tuning posterior: el adaptador puede servir de inicialización para experimentos adicionales con datos matemáticos propios, ya que el formato de salida está aprendido.
- Análisis comparativo de RL frente a SFT: el autor publica simultáneamente un adaptador SFT (`mistral-7b-gsm8k-sft-lora`), lo que permite estudiar empíricamente qué paradigma mejora más en GSM8K con el mismo base.
- Monitorización de contaminación de benchmarks: al entrenarse sobre el entrenamiento de GSM8K y evaluarse en su test, es útil para discutir en investigación hasta qué punto las mejoras de RLS generalizan.

## Benchmarks y rendimiento

| Benchmark | Mistral-7B-Instruct-v0.3 (base) | Adaptador SFT (mismo autor) | Este adaptador GRPO |
|---|---|---|---|
| GSM8K test (1.319 problemas) | 41,17 % | 44,50 % | 52,46 % |

Nota de la model card: GRPO se evaluó con su propio prompt XML y base y SFT con el prompt SFT, por lo que parte de la diferencia podría deberse al prompt. Los resultados corresponden al notebook original y no se han repetido.

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, MATH, etc.) en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: el adaptador ocupa 0,7 GB; el modelo base Mistral 7B precisa aproximadamente 14-15 GB en FP16/BF16, unos 8-9 GB en cuantización 8 bits y unos 4-5 GB en GGUF Q4_K_M, según el formato de despliegue.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para alto throughput en FP16; RTX 4090 (24 GB) para FP16 o 8 bits; GPUs de 8-12 GB para cuantizaciones 4 bits del base.
- Cabe en GPU de consumidor: sí, con cuantización 4 bits del base (RTX 3060/4060 de 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: carga del adaptador PEFT con `peft`/Transformers sobre el base; pueden usarse vLLM con soporte LoRA, TGI y Ollama o llama.cpp únicamente tras fusionar el adaptador con el base y convertirlo a GGUF. No se proporcionan configuraciones de despliegue listas en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (GRPO LoRA sobre Mistral 7B) | 7 B (LoRA r=64) | No disponible | 52,46 % | Apache 2.0 | Hugging Face, 0 descargas |
| Adaptador SFT del mismo autor | 7 B (LoRA) | No disponible | 44,50 % | Apache 2.0 (según su card) | Hugging Face |
| Mistral-7B-Instruct-v0.3 (base sin adaptar) | 7 B | No disponible | 41,17 % | Apache 2.0 | Hugging Face (unsloth/mistral-7b-instruct-v0.3) |

No se dispone de datos comparativos frente a otros modelos de 7B en la información proporcionada.

## Limitaciones y advertencias
- La mejora frente al base puede estar parcialmente inflada por el uso de prompts distintos en la evaluación (XML para GRPO, prompt SFT para base y adaptador SFT); el autor lo advierte explícitamente.
- Los resultados son del notebook original y no se han reproducido ni verificado de forma independiente.
- Entrenado únicamente en inglés y sobre 2.900 problemas de GSM8K: no se documenta generalización a otras tareas matemáticas, otros idiomas ni a problemas fuera de la distribución del dataset.
- Riesgo de alucinación de pasos de razonamiento: el modelo puede producir cadenas de pensamiento plausibles con una respuesta numérica incorrecta, especialmente fuera de GSM8K.
- Debe cargarse directamente sobre `unsloth/mistral-7b-instruct-v0.3`, sin el adaptador SFT del mismo autor; cargar ambos cambiaría el comportamiento y no fue la configuración evaluada.
- Licencia Apache 2.0 heredada del base, pero cualquier uso comercial debe cumplir también la licencia y términos del modelo base.
- Muy pocas señales de uso comunitario (0 descargas, 0 likes y fecha de creación coincidente con la fecha de consulta): conviene tratarlo como artefacto de investigación, no como modelo listo para producción.
- No hay información sobre cuantizaciones validadas ni sobre el impacto del adaptador al cuantizar el base, que es la vía habitual para desplegar en GPU de consumidor.

## Enlaces
- Hugging Face: https://huggingface.co/ggtejas/mistral-7b-gsm8k-grpo-lora
- Modelo base: https://huggingface.co/unsloth/mistral-7b-instruct-v0.3
- Adaptador SFT del mismo autor: https://huggingface.co/ggtejas/mistral-7b-gsm8k-sft-lora
- Código del experimento: https://github.com/garg-tejas/teaching-mistral-to-think
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Paper de GRPO (referencia asociada a TRL): no disponible en la información proporcionada.
