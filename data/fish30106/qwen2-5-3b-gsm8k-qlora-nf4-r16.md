# fish30106/qwen2.5-3b-gsm8k-qlora-nf4-r16

## Resumen

El modelo `fish30106/qwen2.5-3b-gsm8k-qlora-nf4-r16` es un adaptador LoRA entrenado con QLoRA sobre el modelo base Qwen2.5-3B de Alibaba Qwen. Lo desarrolla el usuario fish30106 y resuelve un problema muy concreto: hacer que un modelo de 3.000 millones de parámetros resuelva problemas matemáticos de enunciado tipo GSM8K paso a paso y termine con el formato `#### <número>`, sin ejemplos few-shot y sin plantilla de chat. El adaptador se sirve sobre el modelo base cuantizado a 4 bits NF4 con doble cuantización, lo que reduce los requisitos de memoria.

La relevancia del modelo es doble. Por un lado, demuestra que un ajuste fino de bajo rango sobre pesos cuantizados (QLoRA) puede recuperar y superar el rendimiento de un modelo mayor en una tarea específica con solo 29,9 millones de parámetros entrenables (alrededor del 1 % del total). Por otro, documenta con rigor una comparación controlada: entrenar contra los pesos de 4 bits supera en 4,85 puntos porcentuales a cuantizar el adaptador después de entrenarlo en BF16.

El adaptador tiene 29.933.568 parámetros almacenados en float32 (114 MiB), ocupa 0,1 GB en el repositorio y se publica bajo licencia qwen-research. Está pensado exclusivamente para inglés y para la tarea de razonamiento matemático de primaria. No es un modelo generalista: es un adaptador especializado que se apoya en las capacidades del Qwen2.5-3B subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B) con adaptador LoRA acoplado |
| Parámetros totales | 29.933.568 parámetros entrenables en el adaptador (504 tensores, float32); el modelo base Qwen2.5-3B completo no se distribuye aquí |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usa `max_seq_length=512`; el modelo base Qwen2.5-3B soporta hasta 32.768 tokens según su propia model card, no confirmado en esta ficha) |
| Tipos de cuantización | Base en 4 bits NF4 con doble cuantización (bitsandbytes), cómputo en bfloat16; el adaptador se guarda en float32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | qwen-research (licencia personalizada, enlazada desde el repositorio del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen2.5-3B para funcionar |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B, un transformer decoder-only de la familia Qwen2.5. El método es QLoRA: los pesos del modelo base permanecen congelados en 4 bits NF4 con doble cuantización mediante bitsandbytes, con `bnb_4bit_compute_dtype=bfloat16`, y solo se entrenan los módulos LoRA. El rango es 16, alpha 32 y dropout 0,05, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en los 36 bloques del transformer. El adaptador se guarda con PEFT 0.22.0 y `task_type: CAUSAL_LM`.

Los datos de entrenamiento son el split `main` de GSM8K: 7.473 problemas divididos en 6.973 de entrenamiento y 500 de validación, sin tocar nunca el split de test oficial (1.319 problemas). Cada ejemplo es el prompt `Question: {question}\nLet's solve this step by step.\nAnswer:` seguido de la solución trabajada del dataset, y la pérdida cubre solo los tokens de la solución. El entrenamiento usa `paged_adamw_8bit`, learning rate 2e-4 con schedule coseno, warmup del 3 %, batch efectivo de 16, longitud máxima de 512, una época (436 pasos) y semilla 42. Se ejecutó en una NVIDIA L4 con un pico de 11,35 GiB de memoria, 51,88 minutos de pared a 435,6 tokens/s, pérdida final de entrenamiento de 0,3248 y mejor pérdida de validación de 0,3138.

La innovación técnica destacable es la comparación controlada entre entrenar contra pesos cuantizados y cuantizar después del entrenamiento. El adaptador entrenado sobre NF4 alcanza 68,01 % de exact match, frente al 63,15 % del mismo adaptador LoRA entrenado en BF16 y cuantizado a NF4 a posteriori, una diferencia de 4,85 puntos con McNemar exacto p = 0,0002. El entrenamiento en 4 bits ahorra 2,30 GiB de pico de memoria pero baja de 648,0 a 435,6 tokens/s.

## Capacidades

- Generación de texto con razonamiento matemático paso a paso (chain-of-thought) para problemas de enunciado de nivel de primaria.
- Formato de respuesta consistente: termina con `#### <número>` en el 99,24 % de las salidas, lo que facilita el parseo automático.
- Resolución zero-shot: no requiere ejemplos few-shot ni plantilla de chat, solo el prompt de entrenamiento.
- Generación conversacional y text-generation según el pipeline declarado, heredada del modelo base.
- No se documenta soporte de tool calling ni function calling en la información proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del chain-of-thought de la tarea.
- Capacidades multilingües limitadas al inglés; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Evaluación de metodologías QLoRA: el adaptador sirve como referencia reproducible para comparar entrenamiento contra pesos cuantizados frente a cuantización posterior, con métricas y p-valor publicados.
- Corrección automática de problemas matemáticos en plataformas educativas: dado un enunciado de primaria, el modelo genera la solución paso a paso y un número final parseable gracias al formato `####`, lo que permite verificar respuestas de alumnos de forma automática.
- Generación de datasets sintéticos de razonamiento matemático: se pueden producir soluciones trabajadas con formato consistente para aumentar corpus de entrenamiento de otros modelos, filtrando por la compliance de formato del 99,24 %.
- Prototipado de tutores matemáticos en inglés: al ser un adaptador de 114 MiB sobre un base de 3B, se puede desplegar en una GPU de consumo para demos interactivas de resolución guiada de problemas.
- Investigación sobre ajuste eficiente: el adaptador permite estudiar el efecto del rango (r=8 frente a r=16), del tipo de cuantización (NF4 frente a FP4) y del momento de cuantizar, con los tres adaptadores de la misma ejecución publicados en paralelo.
- Filtrado y validación de pipelines de datos matemáticos: el modelo puede usarse como verificador de soluciones en un pipeline de curación de datasets, comparando su respuesta con la etiqueta dorada.
- Benchmarking de infraestructura de inferencia cuantizada: sirve para medir latencia y throughput de un adaptador PEFT servido sobre un base NF4 en distintas GPUs.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). GSM8K sobre el split de test oficial completo (1.319 problemas), zero-shot, decodificación greedy, `max_new_tokens=384`, adaptador sin fusionar sobre el base en la misma configuración de 4 bits del entrenamiento.

| Modelo | GSM8K EM | Strict `####` EM | Compliance de formato | WikiText-2 PPL |
|---|---|---|---|---|
| Qwen2.5-3B, 4-shot | 79,00 | 77,86 | 97,42 | 7,66 |
| Qwen2.5-3B, 0-shot | 69,83 | 18,50 | 47,38 | 7,66 |
| Este adaptador sobre base NF4 4-bit, sin fusionar | 68,01 (897/1.319) | 68,01 | 99,24 | 8,06 |
| `qwen2.5-3b-gsm8k-lora-r16`, fusionado en BF16 y luego cuantizado a NF4 | 63,15 | – | – | 8,13 |
| `qwen2.5-3b-gsm8k-lora-r16`, fusionado en BF16 y luego cuantizado a FP4 | 55,72 | – | – | 9,54 |

El guion (–) indica que no se midió. El adaptador queda 1,82 puntos por debajo del base BF16 zero-shot (69,83) y 10,99 puntos por debajo del base con cuatro ejemplos resueltos (79,00), pero mejora en más de 50 puntos la compliance de formato del base zero-shot (99,24 frente a 47,38).

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-3B en 4 bits NF4 ocupa aproximadamente 2 GB de pesos; con el adaptador y el contexto de generación, el consumo realista se sitúa en torno a 4-6 GB, aunque no se publica una medición de inferencia en la información disponible.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento con 11,35 GiB de pico), A100, H100 para despliegues de mayor concurrencia; RTX 4090, RTX 3090 y GPUs con 8 GB o más para inferencia en consumo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y RTX 4090, dado el tamaño reducido del base cuantizado y del adaptador (114 MiB).
- Opciones de despliegue: PEFT con Transformers y bitsandbytes para cargar el adaptador sobre el base NF4; vLLM y TGI para servir el modelo fusionado o con soporte de adaptadores; llama.cpp y Ollama si se convierte el modelo fusionado a GGUF (no documentado en la información proporcionada).
- Latencia y throughput: no se publican mediciones de inferencia. Como referencia, el entrenamiento corrió a 435,6 tokens/s en una L4 con el base en 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-3B NF4) | 29,9 M entrenables + base 3B | No disponible | 68,01 EM zero-shot | qwen-research | Hugging Face, 0 descargas |
| Qwen2.5-3B base, 0-shot | 3B | No disponible | 69,83 EM | qwen-research | Hugging Face, ampliamente usado |
| Qwen2.5-3B base, 4-shot | 3B | No disponible | 79,00 EM | qwen-research | Hugging Face |
| `qwen2.5-3b-gsm8k-lora-r16` (BF16) | 29,9 M entrenables + base 3B | No disponible | 69,75 fusionado / 70,51 sin fusionar | qwen-research | Hugging Face, mismo autor |

La comparativa relevante es interna a la familia de adaptadores del mismo autor: el LoRA en BF16 con r=16 supera ligeramente al QLoRA NF4 en exact match (70,51 frente a 68,01 sin fusionar), pero el QLoRA reduce el pico de memoria de entrenamiento en 2,30 GiB. No se dispone de datos de benchmarks de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado solo para problemas de enunciado GSM8K en inglés; su rendimiento en matemáticas de mayor nivel, otros dominios o conversación general no está medido y probablemente sea inferior al del base.
- Dependencia del prompt: el formato de entrenamiento (`Question: ... Let's solve this step by step. Answer:`) es el que produce los resultados publicados; otros prompts pueden degradar el exact match y la compliance de formato.
- Riesgo de alucinación: como todo modelo generativo, puede producir pasos de razonamiento plausibles pero incorrectos; el 68,01 % de exact match implica que casi un tercio de las respuestas falla.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o robustez en la información proporcionada.
- Idioma: solo inglés; no se declaran capacidades en castellano ni en otros idiomas.
- Licencia: qwen-research, una licencia personalizada del modelo base que puede imponer restricciones al uso comercial; debe revisarse el enlace de licencia antes de desplegar en producción.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false` y proceden del propio autor.
- Contexto: el entrenamiento usa 512 tokens de longitud máxima; no se documenta el comportamiento con contextos más largos.
- Madurez: el repositorio tiene 0 descargas y 0 likes, sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fish30106/qwen2.5-3b-gsm8k-qlora-nf4-r16
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Paper de referencia Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
- Paper de referencia QLoRA (arXiv:2110.14168): https://arxiv.org/abs/2110.14168
- Librería PEFT: https://github.com/huggingface/peft
