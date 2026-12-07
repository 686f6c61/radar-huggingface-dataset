# kizuna-intelligence/sarashina2.2-3b-onepass-judge-ja

## Resumen

Sarashina2.2-3B One-Pass Judge (ja) es un modelo especializado en toma de decisiones en japones desarrollado por kizuna-intelligence. No genera texto: dado un enunciado, una instruccion, una pregunta y un conjunto de opciones (seleccion multiple, si/no o escala graduada 0-9), devuelve en un unico forward pass la distribucion de probabilidad sobre los simbolos de las opciones. Resuelve el problema de la clasificacion y el juicio automatico con LLM sin el coste y la latencia de la generacion autoregresiva.

El modelo parte de Sarashina2.2-3B de SB Intuitions (3.355.609.600 parametros, licencia MIT) y se construye siguiendo la receta de Open d1 de Liquid AI: media de pesos entre la version base y la instruct, tres ejecuciones LoRA con semillas y mezclas de datos distintas, y un model soup final. El resultado es un modelo de 3B parametros que en una RTX 3090 en bf16 con batch 1 resuelve cada juicio en del orden de una decena de milisegundos, con una calibracion medida de ECE 0.017 sin correccion de temperatura.

Su relevancia practica esta en sustituir llamadas a LLM generativos en tareas de etiquetado, moderacion, ranking o evaluacion automatica (LLM-as-a-judge) por un clasificador determinista, barato y bien calibrado, manteniendo el conocimiento del modelo base en dominio japones. El entrenamiento completo cabe en una sola RTX 3090 en aproximadamente 3,3 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), base Sarashina2.2-3B con LoRA integrado y model soup |
| Parametros totales | 3.355.609.600 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, bf16) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3B parametros. La construccion sigue tres etapas. Primero, se promedia tensor a tensor la version base (`sarashina2.2-3b`) y la instruct (`sarashina2.2-3b-instruct-v0.1`) al 50:50 (WA50), conservando la plantilla de chat de la instruct. Segundo, sobre ese sustrato se entrenan tres LoRA independientes con r=16, alpha=32, dropout 0.05 aplicados a todas las capas lineales (q, k, v, o, gate, up, down), con funcion de perdida de entropia cruzada sobre el log_softmax de todo el vocabulario en la posicion de respuesta, una epoca, batch 16, learning rate 2e-4, scheduler cosine y bf16. Las tres ejecuciones difieren en semilla y mezcla de datos. Tercero, los tres adaptadores se convierten en diferencias de pesos (delta W = BA x alpha/r) y se promedian a tercios antes de integrarse en el sustrato (model soup).

Los datos de entrenamiento suman aproximadamente 30.000 problemas por cada LoRA, de dos origenes. Por un lado, datasets publicos japoneses con etiqueta (polaridad de resenas, implicacion entre dos frases, similitud semantica, sentido comun en opcion multiple, gramaticalidad, intencion y escena de enunciados a asistentes de voz, categoria de noticias) convertidos a 17 tareas en formato choice, noul (si/no) y score. Por otro, problemas sinteticos generados por LLM en formato de cuatro opciones, si/no y escala, con objetivos suavizados mezclando al 0,5 las probabilidades del generador. Se aplicaron controles de sesgo: reordenacion de opciones (el 75% de las respuestas sinteticas correctas caian en A), equilibrado de si/no por formulacion, cuatro parafrasis de instruccion elegidas al azar, y entre el 25% y el 50% de los problemas embebidos en historiales de conversacion JSON o en multiples documentos con referencias del tipo "sobre el ultimo turno del usuario" o "sobre el documento k".

## Capacidades

- Juicio de opcion multiple: devuelve la probabilidad de cada simbolo A, B, C... en un unico forward pass.
- Juicio binario si/no: probabilidad de los tokens iniciales de "はい" y "いいえ".
- Evaluacion graduada: probabilidad sobre los digitos 0 a 9 para escalas de intensidad o similitud.
- Calibracion nativa: ECE 0.017 en el conjunto de validacion sin ajuste de temperatura.
- Comparticion de cache KV: al tokenizar por separado el documento y la instruccion, multiples preguntas sobre el mismo texto reutilizan la cache del documento.
- Razonamiento sobre contexto largo embebido: entrenado con problemas dentro de historiales de conversacion y multiples documentos.
- Conocimiento en dominio japones conservado: JMMLU de historia de Japon 0.720, geografia 0.906, educacion civica 0.847, modismos 0.953.
- No soporta generacion de texto libre, tool calling, agentes ni vision. Es un clasificador, no un chatbot.

## Casos de uso

- Moderacion y clasificacion de contenido en japones: enviar el texto como documento y una pregunta binaria o graduada sobre toxicidad, spam o adecuacion, leyendo la probabilidad directamente y aplicando umbrales calibrados sin post-procesado.
- Analisis de opinion a escala: clasificar resenas de productos o servicios en polaridad y intensidad con la escala 0-9; el modelo fue evaluado en 16 tareas de sentimiento no vistas durante el entrenamiento con 0.609 de exactitud macro.
- Evaluacion automatica de respuestas (LLM-as-a-judge): puntuar salidas de otros modelos o respuestas de candidatos con una rubrica graduada, aprovechando la calibracion para comparar puntuaciones entre lotes.
- Enrutado y triaje de tickets de soporte: decidir la categoria o la intencion de un mensaje dentro de un historial de conversacion JSON, con latencia de decenas de milisegundos por decision en una RTX 3090.
- Clasificacion de noticias y documentos: asignar categoria tematica o relevancia a articulos, con la opcion de procesar varios documentos en el mismo prompt y preguntar por cada uno con la referencia "documento k".
- Deteccion de implicacion y similitud semantica: comparar pares de frases para deduplicacion, busqueda o verificacion de consistencia, usando el modo score para grados de similitud.
- Filtrado previo en pipelines RAG: decidir si un fragmento recuperado responde a la consulta antes de pasarlo a un modelo generativo, reduciendo coste y alucinacion en la etapa final.

## Benchmarks y rendimiento

Resultados publicados por el autor, exactitud media macro por tarea:

| Modelo | Validacion (1.518) | Sentimiento no visto (2.400) | Sinteticos de tipo no visto (2.583) | Sinteticos reordenados | Validacion en texto largo |
|---|---:|---:|---:|---:|---:|
| sarashina2.2-3b-instruct-v0.1 (sin entrenar) | 0.679 | 0.508 | 0.755 | 0.746 | 0.581 |
| LoRA individuales (rango de 3) | 0.886-0.901 | 0.593-0.608 | 0.782-0.791 | 0.779-0.799 | 0.888-0.901 |
| Este modelo (soup) | 0.907 | 0.609 | 0.796 | 0.797 | 0.914 |

Datos adicionales: la tasa de cambio de respuesta al reordenar opciones baja del 12,2% (sin entrenar) al 6,0%. En JMMLU con el mismo juicio de un solo paso: historia de Japon 0.653 a 0.720, geografia 0.856 a 0.906, educacion civica 0.813 a 0.847, modismos 0.940 a 0.953. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,7 GB en bf16 (el repositorio pesa 6,7 GB), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits cabria en torno a 3,5-4 GB y en 4 bits en torno a 2 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: RTX 3090 (referencia declarada por el autor, decenas de milisegundos por juicio en bf16 con batch 1), RTX 4090, A100 y H100 para mayor throughput en lote.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 y tarjetas con 8 GB o mas en bf16; con cuantizacion, en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (codigo de ejemplo del autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repositorio), y servidores compatibles con la API de transformers. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: del orden de una decena de milisegundos por decision en RTX 3090, bf16, batch 1. El entrenamiento completo (tres LoRA) requirio aproximadamente 3,3 horas en una sola RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarashina2.2-3B One-Pass Judge (este) | 3,36B | no disponible | Juicio por probabilidad de opciones, un forward pass | MIT | Hugging Face |
| sbintuitions/sarashina2.2-3b-instruct-v0.1 | 3,36B | no disponible | Generacion instructiva general en japones | MIT | Hugging Face |
| sbintuitions/sarashina2.2-3b | 3,36B | no disponible | Modelo base japones | MIT | Hugging Face |

Frente a la version instructiva del mismo modelo base, el judge mejora la exactitud de validacion de 0.679 a 0.907 y reduce la sensibilidad al orden de las opciones de 12,2% a 6,0%, a costa de perder la capacidad de generar texto. No se dispone de datos publicados para comparar con otros clasificadores japoneses especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de juicio: la generacion libre de texto degenera en repeticiones del tipo "はい, はい, ...". Para conversacion o redaccion debe usarse el Sarashina2.2 original.
- Dependencia del formato de entrenamiento: instrucciones en ingles (por ejemplo, "Reply with yes or no only.") reducen la masa de probabilidad sobre las opciones a aproximadamente 0.93 y comprimen las probabilidades hacia 0.5. Debe usarse la plantilla y los idiomas de entrenamiento.
- Escalas graduadas debiles: similitud semantica entre frases 0.62 y intensidad de sentimiento 0.38, muy por debajo del rendimiento en opcion multiple y si/no.
- Generalizacion limitada a tipos de juicio no vistos: por ejemplo, determinar si un enunciado va dirigido al asistente mostro un sesgo fuerte hacia la clase afirmativa por ausencia de ejemplos en el entrenamiento. Se recomienda validar con ejemplos propios antes de produccion.
- Riesgo de alucinacion de probabilidad: la salida es una distribucion sobre simbolos, no una explicacion; un uso fuera de formato puede producir probabilidades poco informativas sin aviso, por lo que conviene monitorizar la masa de opciones (recomendado superior a 0.99 en formato correcto).
- Sesgos de los datos de origen: los datasets publicos japoneses y los problemas sinteticos pueden arrastrar sesgos de dominio y de generador; los controles aplicados mitigan el sesgo posicional pero no eliminan otros.
- Licencia MIT sin restricciones adicionales para uso comercial, heredada del modelo base, que tambien es MIT.
- Cobertura unicamente en japones: no se documenta rendimiento fiable en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kizuna-intelligence/sarashina2.2-3b-onepass-judge-ja
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-3b
- Modelo instruct de referencia: https://huggingface.co/sbintuitions/sarashina2.2-3b-instruct-v0.1
