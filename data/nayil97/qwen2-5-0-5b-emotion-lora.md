# Nayil97/qwen2.5-0.5b-emotion-lora

## Resumen

El modelo `Nayil97/qwen2.5-0.5b-emotion-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nayil97. Su proposito es clasificar mensajes cortos en ingles en una de seis emociones: sadness, joy, love, anger, fear o surprise. Se trata de un ejercicio de practica de ajuste supervisado (SFT) con TRL, no de un modelo de produccion.

El adaptador anade una capa de especializacion sobre un modelo causal de 0,5 mil millones de parametros, lo que lo hace muy ligero y apto para entornos con recursos limitados. El entrenamiento se realizo con 2.000 ejemplos del dataset `dair-ai/emotion` durante una sola epoca, con un rango LoRA de 16 y alpha de 32 aplicado a todas las capas lineales.

Su relevancia actual es limitada: se publica como practica y con cero descargas en el momento de la ficha. Resulta util como ejemplo reproducible de como adaptar un modelo pequeno de instrucciones a una tarea de clasificacion cerrada mediante PEFT, y como referencia para comparar el rendimiento antes y despues del ajuste en un conjunto de validacion de 500 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-0.5B-Instruct, transformer causal decoder-only |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base tiene 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros disenado para generacion de texto conversacional. La adaptacion se realiza con LoRA de rango 16 y alpha 32, aplicada a todas las capas lineales, mediante `SFTTrainer` de TRL. El entrenamiento consistio en una epoca, batch size de 16 y learning rate de 2e-4, con semilla 42, ejecutado en una RTX 3090 y con `USE_HUB_KERNELS=NO`.

El conjunto de datos es `dair-ai/emotion`, del que se usaron 2.000 ejemplos de entrenamiento. El autor indica que la licencia del dataset figura como "other" y recomienda verificarla antes de cualquier uso mas alla de la practica. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion tecnica es minima: se trata de un ajuste supervisado estandar para convertir un modelo generativo en un clasificador de una sola palabra.

## Capacidades

- Clasificacion de emociones en ingles: etiqueta un mensaje corto como sadness, joy, love, anger, fear o surprise.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Respuesta restringida a una sola palabra cuando se le indica mediante el prompt adecuado.
- Soporte de plantilla de chat (`apply_chat_template`) para formatear la entrada como conversacion usuario-asistente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Clasificacion de resenas o comentarios cortos: el adaptador puede etiquetar la emocion predominante de un mensaje en ingles, util para enrutar feedback de usuarios hacia colas de atencion al cliente.
- Analisis de sentimiento a nivel de emocion en redes sociales: permite distinguir entre tristeza, alegria, amor, enfado, miedo y sorpresa en publicaciones breves, con la ventaja de un modelo de 0,5B que cabe en GPU de consumo.
- Etiquetado de datos para entrenamiento: se puede usar como pre-etiquetador de un corpus en ingles para acelerar el trabajo de anotacion humana, revisando despues las clases minoritarias.
- Moderacion de contenido asistida: combinado con otras senales, la deteccion de enfado o miedo puede priorizar mensajes que requieran revision.
- Prototipado rapido de pipelines de NLP: sirve como ejemplo reproducible de adaptacion LoRA con TRL y PEFT para equipos que quieran replicar el flujo en sus propios dominios.
- Investigacion educativa: permite comparar el rendimiento antes (24,6%) y despues (82,2%) del ajuste en un conjunto de validacion fijo, como demostracion de lo que aporta el SFT con pocos datos.
- Clasificacion en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,5B, puede desplegarse en una sola GPU de consumo o incluso en CPU con cuantizacion, aunque esta ultima no se documenta.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 500 ejemplos de validacion del dataset `dair-ai/emotion`:

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Precision global | 24,6% | 82,2% |
| sadness (134 ejemplos) | 3% | 83% |
| joy (176 ejemplos) | 20% | 94% |
| love (50 ejemplos) | 24% | 52% |
| anger (71 ejemplos) | 89% | 86% |
| fear (50 ejemplos) | 14% | 72% |
| surprise (19 ejemplos) | 11% | 58% |

El autor senala que responder siempre "joy" obtendria un 35% en esos 500 ejemplos, y que las etiquetas minoritarias tienen pocos ejemplos, por lo que sus puntuaciones son aproximadas. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 0,5B en precision de 16 bits requiere aproximadamente 1 GB de pesos, mas overhead de activaciones y contexto.
- GPU de entrenamiento documentada: RTX 3090 (24 GB), suficiente para LoRA rango 16 con batch 16 durante una epoca.
- Cabe en GPU de consumo: si, el modelo base de 0,5B es apto para GPUs con 4-8 GB de VRAM en cuantizacion de 8 o 4 bits, aunque el autor no documenta cuantizaciones.
- Opciones de despliegue: la model card solo muestra el uso con `transformers` y `peft`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nayil97/qwen2.5-0.5b-emotion-lora | Adaptador sobre 0,5B | No disponible | Clasificacion de emociones (6 clases) | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en esta ficha | Generacion de texto general | No disponible en esta ficha | Hugging Face, ampliamente usado |
| Adaptadores de clasificacion de emociones sobre BERT/RoBERTa | ~110-125M | 512 tokens tipicamente | Clasificacion de emociones | Variable (MIT, Apache-2.0 en muchos casos) | Hugging Face, comunidad amplia |

La comparacion con clasificadores encoder-only tipo BERT o RoBERTa es la mas directa para esta tarea: suelen ser mas ligeros y rapidos para clasificacion pura, mientras que este adaptador reutiliza un modelo generativo de 0,5B, lo que aporta flexibilidad conversacional pero mayor coste de inferencia. No se dispone de datos de benchmarks comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con 2.000 ejemplos y una epoca: riesgo alto de sobreajuste y de baja generalizacion fuera del dominio de `dair-ai/emotion`.
- Rendimiento bajo en clases minoritarias: love (52%) y surprise (58%) quedan muy por debajo de joy (94%), lo que refleja el desbalance del dataset.
- Solo ingles: no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion: al ser un modelo generativo, puede responder con palabras fuera de la lista permitida o con texto adicional si el prompt no se controla estrictamente.
- Licencia no disponible: no se puede confirmar si permite uso comercial; el autor advierte ademas que la licencia del dataset figura como "other" y debe verificarse.
- Es un ejercicio de practica segun el propio autor: no esta pensado para produccion sin una evaluacion adicional en el dominio objetivo.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita su despliegue en herramientas de inferencia ligera.
- Sin descargas ni likes en el momento de la ficha: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nayil97/qwen2.5-0.5b-emotion-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset utilizado: https://huggingface.co/datasets/dair-ai/emotion
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria TRL: https://huggingface.co/docs/trl
