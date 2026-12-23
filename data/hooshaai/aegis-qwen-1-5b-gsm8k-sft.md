# Hooshaai/aegis-qwen-1.5b-gsm8k-sft

## Resumen

`Hooshaai/aegis-qwen-1.5b-gsm8k-sft` es un adaptador LoRA (formato PEFT) publicado por Hoosha AI sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su objetivo declarado es el ajuste supervisado (SFT) para razonamiento matemático estructurado de varios pasos, evaluado junto al conjunto de datos `Hooshaai/aegis-gsm8k-bench`. El autor lo presenta como parte de la línea AEGIS, orientada a alineamiento y evaluación reproducible.

El adaptador se ha entrenado con QLoRA/PEFT y utiliza `lora_alpha: 16`, `lora_dropout: 0.05` e `inference_mode: true` según el `adapter_config.json` citado en la model card. Al ser un adaptador y no un modelo completo, requiere cargar primero el modelo base Qwen2.5-1.5B-Instruct y aplicar después los pesos LoRA mediante la librería `peft`.

Su relevancia es limitada pero concreta: sirve como ejemplo de adaptación ligera de un modelo pequeño (1,5B parámetros) a una tarea específica de razonamiento matemático, con licencia MIT y un espacio de evaluación asociado (`Hooshaai/RL_AEGIS`). La propia model card lo marca como "Experimental / Unbenchmarked", con puntuación formal en conjunto de retención pendiente de publicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea `torch.bfloat16`) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1,5B parámetros. El entrenamiento es de tipo SFT con QLoRA/PEFT, con `lora_alpha` de 16 y `lora_dropout` de 0,05. La model card indica que el adaptador está en modo de inferencia (`inference_mode: true`), por lo que no está pensado para continuar el entrenamiento directamente.

El conjunto de datos utilizado es `Hooshaai/aegis-gsm8k-bench`, orientado a problemas matemáticos de tipo GSM8K con razonamiento estructurado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. La model card menciona una "Architecture & Evaluation Space" en `Hooshaai/RL_AEGIS`, lo que sugiere un componente de evaluación o diseño de objetivo de recompensa, pero no se detallan sus características técnicas.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento matemático de varios pasos, objetivo principal del ajuste SFT.
- Razonamiento estructurado orientado a problemas tipo GSM8K.
- Soporte de conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidades de tool calling y function calling: no disponibles en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso general: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión o audio: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos de primaria y secundaria: el adaptador está ajustado específicamente sobre datos tipo GSM8K, por lo que puede emplearse para generar soluciones paso a paso en entornos educativos o de tutoría automatizada.
- Evaluación de técnicas de ajuste ligero: sirve como referencia reproducible para comparar LoRA/QLoRA sobre modelos de 1,5B en tareas de razonamiento, gracias a su configuración de adaptador documentada.
- Prototipado de asistentes de cálculo con recursos limitados: al partir de un modelo de 1,5B, puede desplegarse en GPUs de consumo para experimentos de razonamiento matemático sin infraestructura pesada.
- Generación de cadenas de razonamiento para datasets sintéticos: el modelo puede producir trazas de solución estructuradas que luego se filtren o revisen para ampliar conjuntos de entrenamiento matemático.
- Integración en pipelines de investigación sobre alineamiento: el adaptador forma parte de la línea AEGIS y del espacio `RL_AEGIS`, útil para estudiar objetivos de recompensa y evaluación en tareas de razonamiento.
- Base para comparativas de adaptadores sobre Qwen2.5-1.5B: permite medir el impacto de un SFT específico frente al modelo base Instruct en preguntas matemáticas.
- Experimentos de destilación o currículum en modelos pequeños: el adaptador puede servir como punto de partida para estudiar cómo el ajuste SFT afecta a capacidades generales de un modelo de 1,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente el estado "Experimental / Unbenchmarked" y que la puntuación formal en conjunto de retención está pendiente de publicación. La única métrica reportada es una tabla de control de calidad interna:

| Metric | Value |
|---|---|
| `model` | Hooshaai/aegis |
| `module` | qwen-1.5b-gsm8k-sft |
| `status` | PASS |
| `suite` | Hoosha AI NeuralOps Quality Gate |

Esta tabla no constituye un benchmark de rendimiento del modelo, sino una comprobación interna del proceso de publicación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el modelo base Qwen2.5-1.5B-Instruct en `bfloat16` ocupa aproximadamente 3 GB de pesos, más el overhead de activaciones y del adaptador LoRA (muy pequeño, del orden de decenas de MB).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base, cabría en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente, dado que el modelo base es de 1,5B parámetros; no se especifican requisitos oficiales.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoModelForCausalLM` y `peft.PeftModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/aegis-qwen-1.5b-gsm8k-sft | Adaptador LoRA sobre 1,5B | No disponible | Sin benchmark publicado | MIT | Hugging Face (44 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas de 1,5B ajustadas a matemáticas | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos suficientes para una comparativa cuantitativa con otros adaptadores o modelos de tamaño similar. La comparación más directa posible es con su propio modelo base, Qwen2.5-1.5B-Instruct, pero no se han publicado métricas que permitan medir la mejora.

## Limitaciones y advertencias

- Estado experimental: la model card califica el adaptador como "Experimental / Unbenchmarked", sin evaluación reproducible en conjunto de retención.
- Riesgo de alucinación: no se han publicado estudios de fiabilidad; en tareas matemáticas, un modelo de 1,5B puede producir pasos incorrectos con apariencia plausible.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Limitaciones de idioma: la model card declara únicamente inglés (`language: en`), por lo que el rendimiento en castellano no está garantizado.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada por el adaptador.
- Licencia: MIT, permisiva para uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Qwen2.5-1.5B-Instruct antes de producción.
- Uso en producción: al no existir benchmarks públicos ni evaluación independiente, no se recomienda su despliegue en producción sin una validación propia sobre datos representativos.
- Dependencia del modelo base: es un adaptador LoRA, por lo que no funciona de forma autónoma; requiere cargar Qwen2.5-1.5B-Instruct y la librería `peft`.
- Repositorio de tamaño 0.0 GB: coherente con un adaptador LoRA de pequeño tamaño; no contiene pesos completos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/aegis-qwen-1.5b-gsm8k-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/Hooshaai/aegis-gsm8k-bench
- Space de arquitectura y evaluación: https://huggingface.co/spaces/Hooshaai/RL_AEGIS
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Política de uso de IA citada: https://tahamajlesi.me/ai-policy/
