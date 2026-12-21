# Jadro-ML/Nejtron-100M-Instruct

## Resumen

Nejtron-100M-Instruct es un modelo de lenguaje conversacional de 105,4 millones de parametros desarrollado por Jadro ML. Se trata de un fine-tuning del modelo base Nejtron-1-100M-Base, que fue entrenado desde cero sobre historias infantiles sencillas (dataset de tipo TinyStories) y posteriormente ajustado sobre aproximadamente 20.000 conversaciones simples en ingles. El resultado es un modelo muy pequeno, orientado a respuestas breves y tareas sencillas de chat.

Su relevancia radica en su tamano reducido: con 105,4M de parametros y un repo de 0,4 GB, puede ejecutarse en CPU y en hardware muy modesto, lo que lo convierte en una opcion interesante para experimentacion educativa, prototipado rapido y despliegue en entornos sin GPU. La licencia Apache 2.0 facilita su uso comercial y su modificacion. No obstante, el propio autor advierte de que el modelo esta lejos de los modelos pequenos de referencia en tareas de chat y conocimiento general.

La arquitectura es de tipo transformer con nomenclatura Llama (tag `llama`), aunque la model card no detalla la configuracion interna completa (numero de capas, dimensiones, cabezas de atencion). El modelo esta disenado exclusivamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`; configuracion interna no detallada) |
| Parametros totales | 105.404.160 (105,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M mencionado en la model card); safetensors en el repo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Jadro-ML/Nejtron-1-100M-Base |
| Tamano del repo | 0,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con convenciones de nomenclatura Llama, segun los tags de Hugging Face. La model card no proporciona detalles sobre el numero de capas, dimension de embedding, numero de cabezas de atencion ni mecanismos de atencion especificos. Tampoco se documenta el numero exacto de tokens de entrenamiento del modelo base.

El entrenamiento se realizo en dos fases. Primero, el modelo base Nejtron-1-100M-Base se entreno desde cero sobre historias infantiles sencillas (estilo TinyStories), con una perdida de validacion de 1,004 en el conjunto de historias. Despues, se realizo un fine-tuning sobre aproximadamente 20.000 conversaciones simples en ingles, alcanzando una perdida de validacion de 1,483 en el conjunto de chats. El autor indica que estas dos perdidas miden cosas distintas y solo deben compararse dentro de la misma columna. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

La familia Nejtron 1 incluye tres tamanos (25M, 50M y 100M), con perdidas de validacion que mejoran al aumentar el tamano. El autor senala que, en generacion de historias, los modelos base de esta familia rinden de forma comparable a otros modelos entrenados sobre historias y mejor que GPT-2, pero que su conocimiento del mundo real es muy limitado y en la mayoria de benchmarks estandar puntuan cerca del azar.

## Capacidades

- Generacion de texto conversacional breve en ingles: saludos, preguntas simples, consejos sencillos y respuestas cortas.
- Generacion de historias cortas e infantiles (el modelo fue entrenado con historias de tipo TinyStories).
- Reconocimiento de sus propias limitaciones: el modelo puede indicar cuando una tarea es demasiado compleja para su tamano (por ejemplo, operaciones aritmeticas grandes).
- Formato de chat especifico con tokens `<|user|>`, `<|assistant|>` y `<|end|>`; no dispone de system prompt.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Prototipado y experimentacion educativa: por su tamano (105,4M de parametros) y licencia Apache 2.0, es adecuado para que estudiantes e investigadores comprendan el ciclo completo de entrenamiento y fine-tuning de un modelo conversacional sin necesidad de GPU.
- Despliegue en entornos con recursos muy limitados: puede ejecutarse en CPU (el autor reporta unos 2.900 tokens por segundo con Q4_K_M para el modelo de 25M en un procesador de escritorio), lo que permite integrarlo en aplicaciones locales, demos o dispositivos sin acelerador grafico.
- Generacion de cuentos infantiles cortos: el modelo base fue entrenado sobre historias sencillas y el fine-tuning conserva esa capacidad, por lo que puede generar microcuentos o historias breves para aplicaciones educativas o de entretenimiento.
- Chatbot de demostracion y evaluacion de formatos de chat: su formato de turnos con tokens especiales permite probar plantillas de conversacion y pipelines de inferencia en transformers o text-generation-inference.
- Generacion de respuestas controladas con rechazo explicito: el modelo puede declarar cuando no puede resolver una tarea, lo que resulta util en escenarios donde se quiere ensenar o evaluar comportamientos de honestidad en modelos pequenos.
- Evaluacion comparativa de modelos pequenos: sirve como punto de referencia en estudios sobre el efecto del tamano y de los datos de entrenamiento en modelos de menos de 200M de parametros.
- Integracion en pipelines de generacion de texto mediante la libreria transformers y endpoints compatibles con text-generation-inference, gracias a los tags `text-generation-inference` y `endpoints_compatible`.

## Benchmarks y rendimiento

La model card incluye graficas de resultados (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA para modelos base pequenos; calidad de historias; calidad de chat con 30 preguntas por modelo; velocidad de salida en RX 6800 e i5-12600K), pero no se proporcionan valores numericos concretos en el texto disponible, salvo las perdidas de validacion:

| Modelo | Parametros | Val loss base (historias) | Val loss instruct (chats) |
|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | 1,192 | 1,695 |
| Nejtron-1-50M-Instruct | 51,9M | 1,068 | 1,540 |
| Nejtron-1-100M-Instruct | 105,4M | 1,004 | 1,483 |

El autor indica que en la evaluacion ciega de chat (30 preguntas por modelo, correccion manual sin ver los nombres), Nejtron 1 queda por detras de SmolLM2-135M y TinyLlama-1.1B, con un margen de 12 a 16 puntos en ambos sentidos, y que los tres tamanos de Nejtron 1 estan aproximadamente al mismo nivel. No se han publicado resultados numericos detallados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 105,4M de parametros en FP16 el modelo ocupa aproximadamente 0,21 GB de pesos, y en Q4_K_M alrededor de 0,06-0,08 GB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta mediciones en una RX 6800 y en un i5-12600K.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (incluidas integradas) y en CPU.
- Opciones de despliegue: transformers (libreria principal), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama mediante los archivos GGUF incluidos en el repo, y endpoints compatibles.
- Latencia y throughput estimados: el autor reporta unos 2.900 tokens por segundo con Q4_K_M para el modelo de 25M en un procesador de escritorio (i5-12600K); no se proporcionan cifras concretas para el modelo de 100M en el texto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en chat | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-100M-Instruct | 105,4M | No disponible | Por detras de SmolLM2-135M y TinyLlama-1.1B (margen 12-16 puntos en evaluacion ciega de 30 preguntas) | Apache 2.0 | Hugging Face, chat web |
| SmolLM2-135M | 135M | No disponible en la informacion | Superior a Nejtron 1 en la evaluacion ciega del autor | No disponible en la informacion | Hugging Face |
| TinyLlama-1.1B | 1,1B | No disponible en la informacion | Superior a Nejtron 1 en la evaluacion ciega del autor | No disponible en la informacion | Hugging Face |
| Nejtron-1-50M-Instruct | 51,9M | No disponible | Aproximadamente al mismo nivel que el de 100M en chat | Apache 2.0 | Hugging Face |
| Nejtron-1-25M-Instruct | 24,6M | No disponible | Aproximadamente al mismo nivel que el de 100M en chat | Apache 2.0 | Hugging Face |

El autor senala que, en generacion de historias, los modelos base de la familia Nejtron 1 rinden de forma comparable a otros modelos entrenados sobre historias y mejor que GPT-2, aunque su conocimiento del mundo real es muy limitado.

## Limitaciones y advertencias

- Conocimiento del mundo real muy limitado: en la mayoria de benchmarks estandar el modelo puntua cerca del azar, segun el propio autor.
- Rendimiento conversacional inferior a modelos pequenos de referencia como SmolLM2-135M y TinyLlama-1.1B, con un margen de 12 a 16 puntos en la evaluacion ciega realizada por el autor.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No maneja instrucciones largas ni complejas; esta disenado para peticiones cortas y sencillas.
- No dispone de system prompt en su formato de chat.
- Riesgo de alucinacion alto en preguntas factuales o de conocimiento general, dado su entrenamiento sobre historias infantiles y chats simples.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- La longitud de contexto no esta especificada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no debe presentarse como capaz de tareas para las que no esta entrenado.
- El modelo tiene muy pocas descargas (32) y ningun like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-100M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Modelo hermano 25M: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Modelo hermano 50M: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Chat web: https://chat.jadroml.com
- Pagina de la familia Nejtron: https://jadroml.com/nejtron
- Paper TinyStories (referencia): https://arxiv.org/abs/2305.07759
- Paper LLaMA (referencia): https://arxiv.org/abs/2302.13971
