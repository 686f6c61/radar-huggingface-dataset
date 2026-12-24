# jooapple/crochet-tinyllama-lora

## Resumen

`jooapple/crochet-tinyllama-lora` es un adaptador LoRA publicado en Hugging Face por el usuario jooapple que afina el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0 mediante supervisión fina (SFT). El ident "crochet-tinyllama-lora" sugiere una especialización en instrucciones relacionadas con ganchillo, aunque la model card no documenta el dataset, el dominio ni el número de pasos de entrenamiento. El repositorio ocupa 0,2 GB y se distribuye en formato PEFT/safetensors, lo que obliga a cargar primero el modelo base TinyLlama y aplicar después el adaptador.

El modelo resuelve, en esencia, la personalización ligera de un modelo conversacional de 1,1B parámetros sin reentrenar todos los pesos: el adaptador se entrena con TRL 1.14.1 y PEFT 0.20.0 sobre Transformers 5.16.1 y PyTorch 2.11.0+cu128. Su relevancia es limitada y muy específica: se trata de un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, sin idiomas documentados y sin benchmarks publicados. Resulta útil como ejemplo reproducible de un flujo SFT con LoRA, más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only; el modelo base TinyLlama-1.1B-Chat-v1.0 usa arquitectura Llama con RoPE, RMSNorm y SwiGLU |
| Parametros totales | No disponible para el adaptador; el modelo base TinyLlama-1.1B-Chat-v1.0 tiene aproximadamente 1,1 mil millones de parámetros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base TinyLlama-1.1B-Chat-v1.0 declara 2048 tokens en su propia model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al ser un adaptador PEFT, la cuantizacion se aplica sobre el modelo base (por ejemplo, carga en 4 u 8 bits mediante bitsandbytes) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye la cadena `licence: license`, sin identificador de licencia válido) |
| Formato de pesos | PEFT + safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un conjunto de matrices de bajo rango (LoRA) acopladas a las capas lineales del modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0. El entrenamiento se realizó con Supervised Fine-Tuning (SFT) usando la librería TRL en su versión 1.14.1 sobre PEFT 0.20.0, Transformers 5.16.1, PyTorch 2.11.0+cu128, Datasets 4.8.5 y Tokenizers 0.23.1. La model card no detalla el rango de LoRA, el alpha, las capas objetivo, la tasa de aprendizaje ni la duración del entrenamiento.

No se documenta el corpus de entrenamiento: no consta el número de tokens, la composición del dataset, si hubo filtrado de calidad ni si se aplicaron fases posteriores de preferencia como RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales. La única señal sobre el dominio es el propio nombre del repositorio ("crochet"), que apunta a una especialización temática en ganchillo, pero no hay evidencia en la model card de la naturaleza ni del volumen de los datos empleados.

## Capacidades

- Generación de texto conversacional heredada de TinyLlama-1.1B-Chat-v1.0, condicionada por el ajuste SFT del adaptador.
- Ajuste específico orientado, según el nombre del repositorio, a contenidos de ganchillo (patrones, instrucciones de puntos y técnicas), aunque la model card no lo confirma con ejemplos ni datos.
- Formato de chat por turnos, tal como muestra el ejemplo de la model card con una lista de mensajes `[{"role": "user", "content": ...}]`.
- Compatibilidad con la API `pipeline` de Transformers para `text-generation`.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades de visión, audio o modo de razonamiento explícito (etiquetas think): no disponibles.

## Casos de uso

- Asistente temático de ganchillo: el adaptador se aplicaría sobre TinyLlama para responder en conversación a preguntas sobre patrones, puntos y materiales. Es adecuado únicamente tras validar con una evaluación propia la calidad de las respuestas, ya que no hay benchmarks ni ejemplos documentados.
- Prototipado de ajuste fino con LoRA: sirve como plantilla reproducible de un flujo SFT con TRL y PEFT sobre un modelo de 1,1B parámetros, útil para equipos que quieran replicar la receta con su propio conjunto de datos.
- Despliegue en entornos con recursos muy limitados: el modelo base de 1,1B puede ejecutarse en CPU o en GPU de gama media con cuantización, lo que permite pruebas locales de bajo coste.
- Generación de borradores de texto en dominios creativos: se puede emplear como generador inicial de descripciones o explicaciones técnicas que después revisa un humano.
- Investigación sobre el efecto de LoRA en tareas de nicho: permite medir cuánto cambia un modelo conversacional pequeño al aplicar un adaptador entrenado en un corpus temático reducido.
- Material docente: el repositorio, con un ejemplo mínimo de inferencia mediante `pipeline`, puede usarse en talleres para explicar la carga de adaptadores PEFT junto a su modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador PEFT en safetensors ocupa 0,2 GB; el modelo base TinyLlama-1.1B-Chat-v1.0 pesa aproximadamente 2,2 GB en fp16.
- VRAM estimada para inferencia con el modelo base: en torno a 2,5-3 GB en fp16; alrededor de 1-1,5 GB con cuantización de 4 u 8 bits mediante bitsandbytes.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090) resulta suficiente; A100 y H100 son innecesarias para este tamaño.
- Ejecución en CPU viable, con latencias altas pero funcionales para pruebas.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained` o `pipeline` con `device_map="auto"`). El adaptador LoRA no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI sin fusionarlo antes con el modelo base y convertirlo al formato correspondiente; las herramientas de despliegue estándar no consumen el adaptador PEFT por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado en Hugging Face |
|---|---|---|---|---|---|
| jooapple/crochet-tinyllama-lora | Adaptador LoRA sobre 1,1B | No disponible | PEFT + safetensors | No disponible | 0 descargas, 0 likes |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1,1B | 2048 tokens (según su model card) | safetensors, GGUF | Apache 2.0 | Modelo base ampliamente usado |
| Llama-3.2-1B-Instruct | 1,23B | 128000 tokens (según su model card) | safetensors, GGUF | Licencia Llama 3.2 | Alternativa de gama 1B |
| Qwen2.5-0.5B-Instruct | 0,49B | 32768 tokens (según su model card) | safetensors, GGUF | Apache 2.0 | Alternativa de gama sub-1B |

La principal diferencia frente a los modelos completos es que este artefacto exige combinar el adaptador con TinyLlama-1.1B-Chat-v1.0, mientras que las alternativas se distribuyen como pesos autónomos con cuantizaciones GGUF listas para llama.cpp u Ollama.

## Limitaciones y advertencias

- Licencia no declarada: la model card contiene la cadena `licence: license`, sin identificador válido, lo que impide determinar si el uso comercial está permitido. Conviene asumir que no hay autorización explícita hasta que la ficha se actualice.
- Sin idiomas documentados: no se garantiza soporte de castellano ni calidad en idiomas distintos del inglés, que es el idioma predominante en TinyLlama.
- Sin benchmarks: no existen métricas que avalen mejoras sobre el modelo base; el adaptador puede degradar capacidades generales del modelo base (olvido catastrófico) al especializarse.
- Riesgo de alucinación típico de los modelos de 1,1B parámetros, especialmente en tareas de conocimiento factual, matemáticas y razonamiento de varios pasos.
- Sesgos: no disponibles en la informacion proporcionada; los modelos base de la familia TinyLlama arrastran sesgos de sus propios datos de entrenamiento.
- Contexto efectivo: aunque el modelo base declara 2048 tokens, la model card no confirma la longitud de contexto con la que se entrenó el adaptador.
- Higiene de la model card: el ejemplo de código incluye `model="None"`, no documenta el dataset ni los hiperparámetros, y no ofrece licencia ni número de descargas, lo que sugiere un artefacto experimental sin validación externa.
- Uso en producción: no recomendado sin una evaluación previa sobre datos propios y sin fijar la versión exacta del modelo base y del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/jooapple/crochet-tinyllama-lora
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- TRL: https://github.com/huggingface/trl
