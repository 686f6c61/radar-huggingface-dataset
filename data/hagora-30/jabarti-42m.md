# hagora-30/jabarti-42m

## Resumen

Jabarti-42M es un modelo de lenguaje de 42,1 millones de parametros entrenado desde cero por el usuario hagora-30 para arabe e ingles, con especial enfasis en contenidos sobre Egipto. Se distribuye en cuatro variantes: una base preentrenada, una ajustada para chat y dos orientadas a preguntas y respuestas (una cerrada y otra aumentada con recuperacion). El problema que aborda es el de servir como banco de pruebas reproducible para modelos pequeños bilingues y para estudiar el efecto de la recuperacion (RAG) sobre un modelo de baja capacidad.

Arquitectura de decodificador estilo GPT con 8 capas, 8 cabezas de atencion, anchura 512 y una ventana de contexto de 1.024 tokens, con un tokenizador BPE de 32.000 entradas que incluye tokens especiales para roles de conversacion. El modelo esta implementado en PyTorch con codigo propio (`jabarti_llm`) y no es cargable con `transformers`, por lo que los checkpoints son ficheros `.pt` con claves `model`, `model_config` y `step`.

Su relevancia ahora es limitada en terminos de rendimiento frente a modelos de decenas de miles de millones de parametros, pero aporta trazas completas de entrenamiento, evaluacion y despliegue (codigo, dataset y demo web) que lo hacen util para experimentacion e investigacion en modelos pequenos y en sistemas de recuperacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo GPT, 8 capas, 8 cabezas, anchura 512 |
| Parametros totales | 42,1M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (los checkpoints se publican en punto flotante; se ejecuta en bf16/fp32) |
| Idiomas soportados | Arabe, ingles |
| Licencia | other (pendiente de confirmar licencia del dataset; el codigo es MIT) |
| Formato de pesos | Checkpoints `.pt` de PyTorch (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer de solo decodificador con 8 capas, 8 cabezas y dimension oculta de 512, sin capas de mezcla de expertos. El tokenizador es un BPE de 32.000 tokens bilingue con tokens especiales `[PAD]`, `[UNK]`, `[BOS]`, `[EOS]`, `[SEP]`, `[AR]`, `[EN]`, `[SYS]`, `[USER]` y `[ASST]`, lo que permite marcar el idioma del turno y los roles de conversacion. No se describe ninguna innovacion adicional como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

El preentrenamiento se realizo sobre 729,6 millones de tokens procedentes de 7,05 millones de documentos del dataset `bakrianoo/jabarti-llm-dataset`, durante 4 epocas, con lote efectivo de 224 secuencias de 1.024 tokens, tasa de aprendizaje 6e-4 con recocido coseno y 500 pasos de calentamiento, en bf16 sobre una unica A100 de 40 GB. El ajuste de instrucciones se hizo con LoRA (rango 256, alpha 512) sobre las cuatro proyecciones de atencion de cada bloque, tasa 2e-4 y perdida calculada unicamente sobre los tokens de respuesta: 15 epocas para `chat.pt` sobre 57.488 pares pregunta-respuesta, y 8 epocas para `closedbook.pt` (52.648 pares, con 1.500 articulos apartados) y `rag.pt`, donde el prompt incluye adicionalmente los tres fragmentos recuperados con mayor puntuacion. Los pesos LoRA se fusionan en los checkpoints finales.

## Capacidades

- Generacion de texto en arabe e ingles con contexto de hasta 1.024 tokens.
- Dialogo conversacional mediante los checkpoints ajustados (`chat.pt`) y control de turnos con tokens de rol `[SYS]`, `[USER]` y `[ASST]`.
- Resolucion de preguntas y respuestas sobre contenidos enciclopedicos y centrados en Egipto, tanto en modo cerrado (`closedbook.pt`) como aumentado con recuperacion (`rag.pt`).
- Soporte funcional de un flujo RAG completo, aunque la recuperacion y la construccion del prompt dependen de codigo externo del repositorio (tres pasajes de hasta 180 tokens, cabecera segun idioma y pregunta del usuario).
- Generacion autoregresiva con configuracion de muestreo o greedy y control de longitud maxima.
- No se documentan capacidades de uso de herramientas, llamada a funciones, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Investigacion y docencia sobre modelos de lenguaje pequenos: el repositorio incluye scripts de entrenamiento y evaluacion reproducibles, lo que permite analizar el efecto de la escala en un modelo de 42 M de parametros con trazas completas.
- Estudio comparativo de RAG frente a conocimiento parametrico: las variantes `closedbook.pt` y `rag.pt` se entrenaron con la misma receta salvo la presencia de pasajes, y la demo ofrece un modo comparativo que muestra ambas respuestas en paralelo.
- Generacion de respuestas en modo offline o en entornos con recursos muy limitados: el modelo cabe en CPU y en cualquier GPU moderna, con 42,1 M de parametros, lo que facilita desplegarlo en portatiles o en contenedores sin acelerador.
- Procesamiento de texto arabigo con marcas de idioma explicitas: los tokens `[AR]` y `[EN]` permiten construir prompts que fijen el idioma de la respuesta en aplicaciones de normalizacion o generacion bilingue.
- Prototipado de interfaces conversacionales con preprocesado ligero: el modelo es util para validar pipelines de tokenizacion, formateo de turnos y control de repeticion antes de escalar a modelos mayores.
- Experimentos de mitigacion de bucles en generacion greedy: se documenta que el 7,0 % de 200 respuestas de prueba entraban en bucles y que la prohibicion de secuencias de 3 tokens repetidos los elimino, lo que sirve como caso de estudio de decodificacion controlada.
- Evaluacion de sistemas de recuperacion con articulos sobre Egipto: la particion de 1.500 articulos apartados y 4.840 preguntas permite medir bits/byte por tipo de pregunta (factual, temporal, analitica y de sintesis).

## Benchmarks y rendimiento

Se han publicado resultados de evaluacion en la model card:

| Evaluacion | Modelo | Loss | Perplexity | Bits/byte |
|---|---|---:|---:|---:|
| Preentrenamiento (11,7 M tokens no vistos) | `base.pt` | 3,5497 | 34,8 | No disponible |
| Instrucciones (6.379 pares retenidos) | `base.pt` | 3,5023 | 33,19 | 0,768 |
| Instrucciones (6.379 pares retenidos) | `chat.pt` | 2,3672 | 10,67 | 0,519 |
| Instrucciones, filas sin solapamiento con entrenamiento (6.066) | `chat.pt` | 2,3930 | 10,95 | 0,526 |
| Referencia zero-shot (mismas filas) | Qwen2.5-0.5B-Instruct | No disponible | No disponible | 0,811 |

Evaluacion de recuperacion (4.840 preguntas de 1.500 articulos apartados; bits/byte, menor es mejor):

| Tipo de pregunta | `closedbook.pt` | `rag.pt` |
|---|---:|---:|
| Todas | 0,520 | 0,434 |
| Factual | 0,474 | 0,325 |
| Temporal | 0,416 | 0,301 |
| Analitica | 0,573 | 0,527 |
| Sintesis | 0,668 | 0,594 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una unica GPU A100 de 40 GB en bf16 para el preentrenamiento.
- Inferencia: con 42,1 M de parametros, el modelo ocupa decenas de megabytes en punto flotante completo y aproximadamente la mitad en fp16/bf16; la modelo card indica que la demo se ejecuta en CPU, por lo que no requiere VRAM dedicada.
- GPU consumer: cabe en cualquier GPU consumer con memoria libre suficiente para decenas de megabytes, incluidas RTX 3060, RTX 4090 y similares, aunque no se dan cifras exactas de VRAM en la documentacion.
- Despliegue: PyTorch con el paquete `jabarti_llm` instalado desde el repositorio de GitHub; no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI (no se publican pesos en GGUF ni en safetensors).
- Demo publica: desplegada en Modal sobre CPU; la primera visita tras inactividad puede tardar hasta un minuto y las respuestas se limitan a 140 tokens con tasa de peticiones restringida.
- Latencia y throughput: no disponibles como cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jabarti-42M | 42,1 M | 1.024 tokens | Loss, perplexity y bits/byte en tareas de instrucciones y recuperacion | other (pendiente) | Hugging Face (`.pt`) |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | 0,811 bits/byte en el mismo conjunto de filas | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables de 42 M de parametros bilingues arabe-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- No es una fuente fiable de hechos: con 42 M de parametros produce texto fluido pero con frecuencia incorrecto en terminos factuales; se recomienda verificar los pasajes mostrados por la demo.
- La recuperacion mejora sobre todo las preguntas cuyo dato aparece de forma explicita y breve en el pasaje; en preguntas analiticas y de sintesis la ganancia es mucho menor y los fallos de recuperacion pueden empeorar la respuesta.
- El 4,9 % de las filas de la evaluacion oficial repiten una pregunta o respuesta de entrenamiento, por lo que las cifras principales incluyen un subconjunto limpio.
- Las respuestas de referencia del experimento de recuperacion se redactaron a partir del mismo texto que devuelve el recuperador, lo que hace que el contexto resulte inusualmente informativo.
- El texto de entrenamiento es mayoritariamente enciclopedico y centrado en Egipto, y hereda los errores y sesgos de ese material; parte del texto arabe tiene formas de hamza y diacriticos eliminados.
- Sesgos adicionales: no documentados de forma especifica en la informacion disponible.
- El modelo no ha sido ajustado en materia de seguridad; no debe usarse para decisiones medicas, legales ni de alto impacto.
- Restricciones de licencia: la licencia figura como `other` y la model card indica explicitamente que hay que comprobar los terminos del dataset `bakrianoo/jabarti-llm-dataset` antes de reutilizar los pesos; el codigo del repositorio es MIT.
- Los checkpoints se cargan con `pickle` (`weights_only=False`), por lo que solo deben abrirse ficheros de confianza.
- Decodificacion: con decoding greedy se documentaron bucles en el 7,0 % de 200 respuestas de prueba; la prohibicion de secuencias de 3 tokens repetidos los elimino.
- Limitacion de contexto: 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.

## Enlaces

- Hugging Face: https://huggingface.co/hagora-30/jabarti-42m
- Repositorio GitHub: https://github.com/hagora30/JabartiLLM
- Demo web: https://hagoraelamora0--jabarti.modal.run
- Dataset: https://huggingface.co/datasets/bakrianoo/jabarti-llm-dataset
