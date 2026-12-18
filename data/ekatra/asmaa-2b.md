# ekatra/asmaa-2b

## Resumen

Asmaa 2B es un adaptador LoRA de 135 MB desarrollado por Ekatra que convierte al modelo base Qwen3.5 2B en un tutor conversacional de alfabetizacion y aritmetica elemental en arabe levantino sirio. El modelo responde como un profesor sirio escribiendo por WhatsApp: frases cortas, una unica pregunta guia por turno y sin discursos, con el objetivo de que el propio estudiante llegue a la respuesta en lugar de recibirla directamente. Esta pensado para aprendices que escriben mensajes breves y a menudo con faltas de ortografia sobre objetos cotidianos: una lista de la compra, la etiqueta de un medicamento, un formulario, un numero de telefono o un precio.

Tecnicamente es un adaptador PEFT (rango 32, alpha 64) entrenado con Unsloth sobre Qwen3.5 2B, con 157.408 conversaciones sinteticas de tutoria en arabe sirio del dataset `ekatra/asmaa-tutoring-sy` (con acceso restringido). El repositorio ocupa 0,2 GB y la licencia es Apache-2.0. Su relevancia actual radica en que demuestra un caso de uso muy especifico y poco cubierto: tutoria socratica en dialecto levantino para poblacion con baja alfabetizacion, ejecutable en un portatil gracias al tamano reducido del modelo base.

El propio autor lo etiqueta como "research preview, not yet judged": las metricas publicadas son perdida de evaluacion y comprobaciones automaticas, sin evaluacion por modelo juez ni por hablantes nativos de correccion, calidad pedagogica o fidelidad dialectal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 2B) con adaptador LoRA (PEFT, r 32, alpha 64) |
| Parametros totales | No disponible (adaptador LoRA de 135 MB; el modelo base Qwen3.5 2B tiene aproximadamente 2.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica que se puede fusionar con `merge_and_unload()` y convertir a GGUF para despliegue en dispositivo) |
| Idiomas soportados | Arabe (ar), principalmente arabe levantino sirio; arabe estandar moderno solo para textos formales |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 montado sobre Qwen3.5 2B, un transformer decoder-only de aproximadamente 2.000 millones de parametros. El entrenamiento se realizo con Unsloth 2026.11.7, PEFT 0.21.2 y transformers 5.17.0 (se requiere transformers 5 o superior por el soporte de Qwen3.5). El adaptador pesa 135 MB y el repositorio completo 0,2 GB.

Los datos de entrenamiento consisten en 157.408 conversaciones sinteticas de tutoria en arabe sirio procedentes del dataset `ekatra/asmaa-tutoring-sy`, de acceso restringido. La model card menciona una version anterior del adaptador entrenada con 48.834 filas, lo que permite comparar el efecto de ampliar el conjunto de datos: la perdida de evaluacion baja de 0,874 a 0,725 y el F-score de 3-gramas de caracteres sube de 39,9 a 41,9 sobre las mismas 200 filas. No se documenta el uso de RLHF ni DPO, ni la composicion detallada del dataset mas alla de su caracter sintetico y su dominio (tutoria de lectura, escritura y matematicas cotidianas). El prompt de sistema utilizado en entrenamiento se distribuye en el repositorio como `system_prompt.txt` y el autor advierte de que, sin el, el comportamiento se acerca mucho mas al del modelo base. El prompt pide respuestas de menos de 90 palabras y el modo de razonamiento (etiquetas think) debe desactivarse en inferencia.

## Capacidades

- Tutoria socratica en lectura, escritura y matematicas cotidianas: el modelo responde con una o dos frases y una unica pregunta guia en lugar de dar la solucion.
- Conversacion multi-turno en estilo mensajeria (WhatsApp), con mensajes de entrada breves, informales y frecuentemente con faltas de ortografia.
- Arabe levantino sirio (shami) en escritura arabe; cambio a arabe estandar moderno cuando la tarea es un texto formal.
- Aritmetica elemental aplicada a precios, listas de la compra y cantidades.
- Correccion y explicacion de ortografia arabe, incluida la distincion de letras por puntos y de hamzas por vocalizacion.
- Distincion de digitos visualmente confundibles (6 frente a 9) mediante preguntas guia.
- Generacion de texto conversacional con plantilla de chat del modelo base (Qwen3.5).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni otros modos especiales.

## Casos de uso

- Alfabetizacion de adultos en contextos de refugio o desplazamiento: un aprendiz envia por mensajeria la foto o el texto de un formulario y el modelo le guia letra a letra para completarlo, gracias a su entrenamiento especifico en ortografia arabe levantina y a respuestas de una sola pregunta.
- Practica de aritmetica cotidiana: el estudiante plantea un problema de precios o de cambio en una tienda y Asmaa le acompana con preguntas intermedias ("dos envases son 4 euros, si anades el tercero por 2 euros, cuanto sale?") en lugar de dar el resultado.
- Apoyo a la lectura de etiquetas de medicamentos y productos: el modelo ayuda a distinguir caracteres y digitos confundibles en etiquetas, con un enfoque de pistas visuales (puntos, bucles) adecuado para lectores principiantes.
- Practica de escritura del propio nombre y de datos personales: el aprendiz consulta si la hamza o la vocalizacion de su nombre son correctas y el modelo le guia con preguntas sobre la pronunciacion.
- Bot de refuerzo escolar por WhatsApp para ONG o programas educativos: al ser un adaptador de 135 MB sobre un modelo de 2B, se puede desplegar en un portatil o en un servidor modesto atendiendo conversaciones multi-turno con el prompt de sistema incluido.
- Evaluacion comparativa de tutoria dialectal: investigadores pueden reproducir el contraste documentado entre el modelo base (que responde en arabe formal, da la respuesta directa o inventa numeros) y el adaptador, usando las comprobaciones automaticas publicadas (perdida, F-score de 3-gramas, longitud media de respuesta).
- Generacion de datos sinteticos de tutoria en dialecto: el modelo puede servir para ampliar o filtrar conversaciones de entrenamiento en arabe sirio dentro de un pipeline de datos, aunque el autor advierte de que no ha sido evaluado por hablantes nativos.

## Benchmarks y rendimiento

Los resultados publicados por el autor son perdida de evaluacion y comprobaciones automaticas sobre el split de test congelado, con el prompt de sistema de entrenamiento, decodificacion greedy, razonamiento desactivado y un maximo de 320 tokens nuevos.

| Metrica | Base Qwen3.5 2B | LoRA anterior (48.834 filas) | Asmaa 2B (157.408 filas) | Respuestas de referencia |
|---|---|---|---|---|
| Perdida de evaluacion (500 filas de test) | no disponible | 0,874 | 0,725 | no disponible |
| F-score de 3-gramas de caracteres frente a referencia (mismas 200 filas) | 13,3 | 39,9 | 41,9 | 100 |
| Media de palabras por respuesta (mismas 200 filas) | 33,5 | 20,0 | 21,0 | 21,9 |
| Respuestas cortadas a 320 tokens (mismas 200 filas) | 7,0 % | 0 % | 0 % | no disponible |
| Media de palabras por respuesta, segundo conjunto de test (441 filas) | no disponible | 16,2 | 18,8 | 21,2 |

En las primeras 1.000 filas congeladas de test, las respuestas de Asmaa promedian 21,3 palabras (referencia 23,3), todas en escritura arabe y ninguna cortada. El autor advierte explicitamente de que el F-score de 3-gramas solo mide cercania a una unica respuesta de referencia y no constituye una medida de calidad: una buena respuesta de tutoria puede diferir de la referencia y seguir siendo correcta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni evaluacion por modelo juez o por hablantes nativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA pesa 135 MB y el modelo base Qwen3.5 2B en bfloat16 requiere aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2 GB.
- GPU recomendadas: no disponible. El autor indica que el modelo es lo bastante pequeno para ejecutarse en un portatil.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 4-8 GB de VRAM tras cuantizar el modelo base, aunque el autor no publica pruebas concretas.
- Opciones de despliegue: transformers 5 o superior con PEFT (flujo documentado en la model card); para despliegue en dispositivo, el autor indica fusionar con `merge_and_unload()` y convertir a GGUF. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Asmaa 2B (ekatra) | ~2B (base) + LoRA 135 MB | no disponible | Tutoria socratica en arabe levantino sirio | Apache-2.0 | Hugging Face, 62 descargas, 0 likes |
| Qwen3.5 2B (base) | ~2B | no disponible | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| LoRA anterior de Asmaa (48.834 filas) | ~2B (base) + LoRA | no disponible | Misma tarea, menos datos | Apache-2.0 | No distribuido como modelo independiente en la informacion |

No se dispone de datos sobre otros tutores dialectales arabes comparables en la informacion proporcionada. El contraste mas directo es con el propio modelo base: segun los ejemplos de la model card, Qwen3.5 2B responde en arabe formal, da la respuesta directa cuando se le pide una pista, inventa numeros y llega a repetir una linea hasta cortarse, mientras que Asmaa mantiene el dialecto, devuelve una pregunta guia y no se corta en el 100 % de las respuestas evaluadas.

## Limitaciones y advertencias

- Estado de investigacion: el autor lo declara "research preview, not yet judged"; no hay evaluacion por modelo juez ni por hablantes nativos de correccion, calidad pedagogica ni fidelidad dialectal. Debe revisarse antes de usarlo con estudiantes reales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con datos sinteticos puede introducir patrones repetitivos o poco naturales propios del generador.
- Riesgo de alucinacion: el modelo base ya inventa numeros en los ejemplos documentados; el adaptador reduce este comportamiento en el dominio de tutoria, pero no hay medicion sistematica de alucinacion fuera de el.
- Dependencia del prompt de sistema: sin `system_prompt.txt` el comportamiento se acerca mucho al del modelo base, por lo que omitirlo degrada el dialecto y el estilo socratico.
- Modo de razonamiento: debe desactivarse (etiquetas think); el autor no documenta el comportamiento con el razonamiento activado.
- Idioma: solo arabe; el arabe estandar moderno queda reservado a tareas de texto formal. No hay soporte documentado de otros idiomas.
- Longitud de contexto: no disponible; las respuestas estan pensadas para menos de 90 palabras y un maximo de 320 tokens nuevos en las evaluaciones.
- Licencia: Apache-2.0 permite uso comercial, pero el dataset de entrenamiento (`ekatra/asmaa-tutoring-sy`) es de acceso restringido y no se detallan sus terminos de uso.
- Dependencias: requiere transformers 5 o superior por el soporte de Qwen3.5; versiones anteriores no cargaran el modelo base correctamente.
- Repositorio con muy poca traccion (62 descargas, 0 likes), sin comunidad ni issues documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekatra/asmaa-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento (acceso restringido): https://huggingface.co/datasets/ekatra/asmaa-tutoring-sy
- Perfil del autor: https://huggingface.co/ekatra
