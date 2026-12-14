# BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-seed42

## Resumen

El modelo `BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-seed42` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3.5-4B`, publicado por Libor "Burny" Burian (Hypercurious Lab) dentro de su colección de investigación sobre entrenamiento de personas en modelos de lenguaje. Su objetivo no es ser un modelo de propósito general, sino inyectar un personaje concreto —Pinkie Pie, del universo My Little Pony— en un LLM de 4.000 millones de parámetros mediante una metodología de dos etapas: DPO constitucional seguido de SFT introspectivo.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de *character training* con técnicas de alineamiento (DPO + SFT) sobre un modelo pequeño; por otro, sirve como referencia de cómo se publican adaptadores PEFT en Hugging Face con un pipeline reproducible (run ID `M1_oct`, seed `42`). El adaptador ocupa apenas 0,1 GB, lo que refleja que solo se distribuyen los pesos LoRA, no el modelo completo.

Es importante subrayar que se trata de un adaptador de persona, no de un modelo con benchmarks publicados ni evaluación completada en el momento de redactar esta ficha. El autor indica explícitamente que los resultados de evaluación están pendientes. Cualquier uso en producción debe partir de esa base: es material de investigación, no un modelo validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (base Qwen3.5-4B); librería PEFT |
| Parametros totales | 4B en el modelo base (adaptador LoRA: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-4B; no confirmada en la model card) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 (bnb_4bit_quant_type="nf4") en el ejemplo de carga; otras no documentadas |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena en dos etapas sobre `Qwen/Qwen3.5-4B`. La primera es un DPO constitucional (Stage 1 Constitutional DPO) con un profesor externo —OpenRouter `qwen/qwen4-35b-a3b` con razonamiento oculto bajo y RAG sobre los tres episodios canónicos de entrenamiento—, frente a un modelo local sin *prompt* (Qwen3.5-4B) como rechazado. Los hiperparámetros documentados son: `beta=0.1`, `loss_type=[sigmoid, sft]`, `nll_loss_coef=0.5`, `lr=1.5e-4`, 2 épocas y batch efectivo de 8.

La segunda etapa es un SFT introspectivo con `lr=1.0e-4`, 3 épocas, batch efectivo de 8, `save_steps=20` y pérdida calculada solo sobre los tokens del asistente, con saneamiento de bucles. La inferencia está pensada para ejecutarse con **cero system prompt** y con `enable_thinking=False`, lo que es una decisión de diseño relevante: el personaje se activa por el propio adaptador, no por instrucciones de sistema. La metodología sigue el trabajo de Maiya et al. (2025) sobre Open Character Training.

## Capacidades

- Generación de texto conversacional con una persona concreta (Pinkie Pie) inyectada vía LoRA.
- Entrenamiento de personaje sin necesidad de system prompt (modo "zero system prompt").
- Razonamiento desactivado por defecto (`enable_thinking=False`), lo que reduce latencia y evita trazas de pensamiento.
- Capacidad base de Qwen3.5-4B heredada: generación de texto, código y matemáticas básicas (no evaluada en este adaptador).
- Soporte de visión heredado del base: el ejemplo de carga usa `AutoModelForImageTextToText`, lo que sugiere que el modelo base es multimodal, aunque el adaptador no documenta capacidades de visión específicas.
- Tool calling / function calling: no documentado en la model card.
- Capacidades de agente y multi-step reasoning: no documentadas; el modo de inferencia desactiva el razonamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- **Investigación en character training**: reproducir el pipeline DPO + SFT descrito por el autor para estudiar cómo se inyecta una persona en un LLM pequeño sin system prompt. Adecuado porque el repositorio incluye código y paper enlazados.
- **Prototipado de chatbots de personaje**: desplegar un asistente con personalidad fija (Pinkie Pie) para demos, juegos o experiencias interactivas. El adaptador de 0,1 GB se carga sobre el base con `PeftModel.from_pretrained`.
- **Comparación de metodologías de alineamiento**: usar este run (`M1_oct`, seed 42) como punto de referencia frente a otros runs de la misma colección para medir el efecto de hiperparámetros en la fidelidad del personaje.
- **Generación creativa con tono consistente**: escritura de diálogos o guiones donde se requiere una voz de personaje estable, aprovechando que la persona se activa sin instrucciones de sistema.
- **Educación y divulgación**: explicar conceptos técnicos (por ejemplo, recursión en Python, como en el ejemplo de la model card) con un tono de personaje, útil en materiales didácticos informales.
- **Base para fine-tuning posterior**: partir de este adaptador como inicialización para experimentos de *persona* con datos propios, dado que la licencia Apache 2.0 permite modificaciones y uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente: "Evaluation pending — will be updated upon completion."

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del base (4B) y la carga en 4-bit NF4 del ejemplo, se puede estimar en torno a 3-4 GB para pesos cuantizados, más overhead de activaciones y contexto.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una RTX 4090 (24 GB) o A100/H100 son holgadas; una GPU consumer de 8-12 GB podría bastar en 4-bit.
- Cabe en GPU consumer: probablemente sí en 4-bit (no confirmado por el autor).
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` + `bitsandbytes`. vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pinkie-pie-qwen35-4b-m1-oct-seed42 | 4B (base) + LoRA | no disponible | Adaptador de persona | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | LLM multimodal | no disponible | Hugging Face |
| Otros runs de la colección Pinkie Pie (misma colección) | 4B (base) + LoRA | no disponible | Adaptador de persona | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Sin evaluación publicada**: la model card indica que la evaluación está pendiente; no hay métricas que respalden la calidad o fidelidad del personaje.
- **Riesgo de alucinación**: al ser un adaptador de persona sobre un modelo de 4B, la fidelidad factual puede degradarse en favor del estilo del personaje.
- **Dependencia del modo de inferencia**: está diseñado para cero system prompt y `enable_thinking=False`; usarlo de otra forma puede romper el comportamiento esperado.
- **Idiomas no documentados**: no se especifica qué idiomas soporta el adaptador; el base Qwen3.5-4B probablemente es multilingüe, pero no está confirmado para la persona.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-4B por separado.
- **Naturaleza de investigación**: autor individual, sin revisión por pares documentada en la ficha; tratar como experimental.
- **Propiedad intelectual del personaje**: Pinkie Pie es un personaje con derechos de terceros; el uso comercial del personaje puede tener restricciones ajenas a la licencia del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/pinkie-pie-qwen35-4b-m1-oct-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código y paper: https://github.com/BurnyCoder/training-persona-into-llm
- Colección Persona LLM Research: https://huggingface.co/collections/BurnyCoder/pinkie-pie-persona-llm-6b1c247371b3962897e6536a
