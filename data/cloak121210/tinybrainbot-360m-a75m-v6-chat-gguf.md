# Cloak121210/TinyBrainBot-360M-A75M-v6-Chat-GGUF

## Resumen

TinyBrainBot-360M-A75M-v6-Chat-GGUF es la version cuantizada a GGUF del modelo conversacional TinyBrainBot-360M-A75M-v6-Chat, desarrollado por el usuario Cloak121210 sobre el modelo base nkthebass/tinybrainbot-360m-a75m-v6-chat. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con arquitectura de estilo Mixtral, 383,4 millones de parametros totales y aproximadamente 75 millones activos, pensado para generacion de texto conversacional en ingles.

El problema que resuelve es el de disponer de un modelo MoE muy pequeno, ejecutable en CPU o en GPUs de gama muy baja, con una ventana de contexto reducida pero suficiente para tareas de chat ligero. Su relevancia practica radica en que el autor publica, junto con los pesos GGUF, una comparativa de cuantizacion con mediciones objetivas de perplejidad y divergencia KL frente a la linea base F16, lo que permite elegir entre Q8_0 (389 MiB, calidad casi identica al original) y Q4_K_M (227 MiB, mas rapido pero con mayor deriva).

La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF, compatible con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (estilo Mixtral), 24 expertos |
| Parametros totales | 383.429.376 (383,4 M) |
| Parametros activos | ~75 M |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks se evaluaron con n_ctx=512) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (en el repositorio GGUF); referencia F16 del modelo base |
| Idiomas soportados | Ingles (segun la model card y los metadatos del Hub; la ficha del Hub marca "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dirigido a llama.cpp y Ollama); el modelo base en otro formato |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 24 expertos, siguiendo el patron de diseno de Mixtral, con 383,4 millones de parametros totales y aproximadamente 75 millones activos por token. El identificador del repositorio ("360M-A75M") refleja esa configuracion de parametros totales y activos.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si el modelo base recibio etapas de RLHF, DPO o ajuste supervisado. Lo unico documentado en la ficha es la comparativa de cuantizacion realizada por el autor de la version GGUF con la herramienta `llama-perplexity` sobre 8 fragmentos (n_ctx=512, 4096 tokens), que se recoge en la seccion de benchmarks. Esta version GGUF no introduce cambios de arquitectura: es una conversion de pesos del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Uso en modo chat mediante llama.cpp (`llama-cli -cnv`) o Ollama.
- Ajuste del muestreo mediante parametros recomendados por el autor (temperatura 0.4, top-p 0.9, repeat penalty 1.15).
- Bloqueo de determinados bytes de emojis mediante `--logit-bias` en llama.cpp, indicado como recomendacion para evitar salida no deseada.
- No consta soporte documentado de tool calling, function calling, agentes, vision, audio, razonamiento multi-paso (planificacion) ni un modo de pensamiento con etiquetas think.
- Capacidad multilingue limitada al ingles segun la informacion disponible.

## Casos de uso

- Prototipado de chatbots locales en CPU: el modelo cabe en pocos cientos de MiB en Q8_0 o Q4_K_M, por lo que se puede lanzar en portatiles sin GPU para pruebas de integracion con llama.cpp u Ollama antes de pasar a un modelo mayor.
- Aplicaciones de chat de baja latencia en dispositivos edge: al tener un contexto evaluado de 512 tokens y ~75M de parametros activos, es adecuado para respuestas cortas embebidas en Raspberry Pi o mini-PCs con RAM limitada.
- Desarrollo y validacion de pipelines de cuantizacion: la comparativa detallada de PPL y KL-divergence para Q8_0 frente a Q4_K_M sirve como caso de estudio reproducible para evaluar el impacto de la cuantizacion en MoEs pequenos.
- Estudio academico de modelos MoE minimos: el diseno de 24 expertos y ~75M activos permite analizar el comportamiento de ruteo y especializacion sin infraestructura de gran escala.
- Generacion de texto de relleno o reformulacion de prompts cortos en herramientas offline, donde no se requiere precisión factual ni conocimiento extenso.
- Base para fine-tuning ligero con LoRA en entornos con recursos reducidos, ya que el modelo base completo es manejable en una sola GPU de gama media.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la comparativa de cuantizacion del autor de esta version GGUF, medida con `llama-perplexity` sobre 8 fragmentos (n_ctx=512, 4096 tokens) frente a la linea base F16 del modelo original:

| Cuantizacion | Tamano tensores | BPW | PPL media | KLD media | Top-1 match | Greedy match | Recomendacion |
|---|---:|---:|---:|---:|---:|---:|---|
| F16 (base) | 731,79 MiB | 16,01 | 13,44 | 0,00000 | 100,00 % | 6/6 | Referencia |
| Q8_0 | 389,19 MiB | 8,51 | 13,88 (+3,24 %) | 0,01923 | 94,90 % | 5/6 | Primera opcion (mejor calidad/tamano) |
| Q4_K_M | 226,73 MiB | 4,96 | 14,38 (+6,99 %) | 0,16079 | 83,87 % | 3/6 | Alternativa (mas pequeno y rapido) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamanos de fichero: Q8_0 ocupa 389,19 MiB de tensores; Q4_K_M ocupa 226,73 MiB; la referencia F16 del modelo base ocupa 731,79 MiB. El repositorio completo suma aproximadamente 0,6 GB.
- VRAM estimada para inferencia: el autor no publica cifras; por el tamano de tensores, el modelo se puede ejecutar con varios cientos de MiB de memoria disponible, tanto en GPU como en CPU.
- GPU recomendadas: no disponibles datos especificos del autor; dado el tamano, cabe holgadamente en cualquier GPU consumer (RTX 3060 12 GB, RTX 4090 24 GB, entre otras) que soporte llama.cpp. La ejecucion en CPU es viable.
- Opciones de despliegue: llama.cpp (`llama-cli -m ... -cnv`) y Ollama (`ollama create tinybrainbot-q8 -f Modelfile.Q8_0`). El repo indica compatibilidad con endpoints en los metadatos del Hub (`endpoints_compatible`).
- Parametros de muestreo recomendados: temperatura 0.4 (0.6 para prompts creativos largos), top-p 0.9, repeat penalty 1.15 con repeat_last_n 256 y, en llama.cpp, `--logit-bias 241-inf --logit-bias 255-inf` para bloquear bytes de emojis.
- Latencia y throughput: no publicados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---:|---:|---|---|---|
| TinyBrainBot-360M-A75M-v6-Chat (GGUF, este repo) | 383,4 M | ~75 M | no disponible (evaluado a 512) | Apache 2.0 | GGUF (Q8_0, Q4_K_M) |
| Modelo base | 383,4 M | ~75 M | no disponible | Apache 2.0 (segun metadatos del Hub) | no disponible |
| Drishi_v0.9_50M (mismo autor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros llama models pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos con modelos de la misma categoria distintos de los recogidos en la tabla de cuantizacion anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; con 383 M de parametros totales el modelo no tiene cobertura fiable de conocimiento factual.
- Riesgo de alucinacion: al no haber benchmarks publicados, no se puede medir; en modelos de este tamano es esperable alta tasa de contenido inventado fuera de patrones conversacionales basicos.
- Limitacion de contexto: no se documenta ventana de contexto oficial; las pruebas del autor se hicieron con n_ctx=512, por lo que no se recomienda su uso en tareas de contexto largo.
- Idioma: solo ingles segun la model card; el Hub marca idiomas como no disponibles.
- Salida de emojis no controlada: el autor recomienda usar `--logit-bias` en llama.cpp para bloquear bytes concretos, lo que sugiere comportamiento inestable en esa direccion.
- Riesgo de bucles en generacion: el autor recomienda repeat penalty 1.15 con repeat_last_n 256 "para evitar bucles de parrafo".
- Licencia: Apache 2.0 permite uso comercial y modificaciones, siempre con atribucion y sin garantia.
- Uso en produccion: los resultados de cuantizacion muestran que Q4_K_M presenta 0,16079 de KLD y un 16 % de desviacion en el token top-1 frente a F16; el autor desaconseja 4 bits para este MoE de 75 M activos frente a Q8_0.
- Creado en diciembre de 2026, solo 283 descargas y 1 like en el momento de esta ficha; no se han publicado evaluaciones externas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Cloak121210/TinyBrainBot-360M-A75M-v6-Chat-GGUF
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-chat
- Otro modelo del mismo autor mencionado en la ficha: https://huggingface.co/Cloak121210/Drishi_v0.9_50M
