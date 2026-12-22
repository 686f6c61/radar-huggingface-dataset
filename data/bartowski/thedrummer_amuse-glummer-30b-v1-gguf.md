# bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF

## Resumen

Amuse-Glummer-30B-v1 es un modelo de chat con capacidades de vision, orientado a escritura creativa, prosa, narrativa y adhesion a personajes, con enfasis en tematicas oscuras. Lo desarrolla TheDrummer como fine-tuning del modelo base Muse Glimmer 30B 1.5. La ficha que nos ocupa corresponde a la cuantizacion GGUF realizada por bartowski mediante llama.cpp (release b13560), con calibracion imatrix.

El checkpoint original declara 30B de parametros; los metadatos del Hub registran 27.854.794.240 parametros en los pesos completos. El repositorio GGUF ocupa 426,5 GB e incluye multiples niveles de cuantizacion, desde bf16 (55,73 GB) hasta formatos de baja precision, lo que permite ejecutarlo en hardware muy distinto. El pipeline declarado es image-text-to-text y el modelo admite entrada de texto e imagen cuando se acompaña del fichero mmproj correspondiente.

Su relevancia actual radica en que ofrece un modelo de 30B con vision y un formato de prompt estructurado con soporte explicito de tool calling, pensado para despliegue local con llama.cpp y compatible con endpoints. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse Glimmer 30B 1.5; familia Muse Glimmer) |
| Parametros totales | 30B (checkpoint fuente); 27.854.794.240 segun metadatos del Hub |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L y otras variantes GGUF del repositorio (tabla de ficheros truncada en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con llama.cpp b13560, imatrix) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse Glimmer 30B 1.5 ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La informacion disponible indica unicamente que Amuse-Glummer-30B-v1 es un fine-tuning del modelo base Muse Glimmer 30B 1.5, orientado a escritura creativa, prosa, narracion, adhesion a personajes y tematicas oscuras, y que se trata de un modelo de chat con capacidad de vision.

La cuantizacion GGUF se ha realizado con llama.cpp release b13560 aplicando calibracion imatrix, lo que suele mejorar la calidad de los formatos de baja precision respecto a cuantizaciones sin calibracion. La model card indica que no se emplea decodificacion especulativa. El formato de prompt documentado utiliza etiquetas estructuradas con destinatarios ("self", "commentary", "user" y, en modo herramientas, el nombre de la funcion), un campo "Reasoning strength" fijado en 32 y un bloque de definicion e invocacion de funciones en formato XML con parametros JSON.

## Capacidades

- Generacion de texto y conversacion multi-turno en estilo chat.
- Escritura creativa: prosa, narrativa, ficcion y tematicas oscuras, con adhesion a personajes.
- Entrada multimodal de imagen cuando se carga el fichero mmproj correspondiente (pipeline image-text-to-text).
- Tool calling / function calling mediante un formato de prompt documentado con invocacion de funciones y parametros JSON.
- Planificacion de herramientas y razonamiento privado mediante el destinatario "self".
- Actualizaciones intermedias visibles al usuario mediante el destinatario "commentary".
- Llamadas a herramientas en paralelo emitiendo una llamada por mensaje en mensajes consecutivos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento configurable mediante el campo "Reasoning strength" del prompt (valor documentado: 32).

## Casos de uso

- Escritura creativa asistida: el modelo esta afinado especificamente para prosa, narrativa y adhesion a personajes, por lo que resulta adecuado para generar capitulos, dialogos y descripciones con coherencia de personaje en sesiones largas de chat.
- Desarrollo de personajes para ficcion interactiva: el formato de prompt con destinatarios permite separar el razonamiento interno ("self") de las respuestas visibles ("user"), util para mantener la voz del personaje sin exponer la planificacion.
- Asistentes conversacionales con herramientas: el soporte documentado de function calling con parametros JSON permite integrar el modelo en flujos donde debe consultar APIs (por ejemplo, obtener precios de acciones) antes de responder.
- Analisis de imagenes con descripcion textual: al admitir entrada de imagen mediante mmproj, puede utilizarse para generar descripciones, narrativas o comentarios sobre imagenes en aplicaciones creativas.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF permiten ejecutar el modelo con llama.cpp en equipos con GPU de consumo o incluso CPU, lo que facilita prototipado sin infraestructura cloud.
- Generacion de contenido narrativo por lotes: con la cuantizacion Q4_K_M (17,31 GB) se puede servir el modelo en un endpoint compatible y generar variantes de texto de forma automatizada.
- Agentes con actualizaciones intermedias: el destinatario "commentary" permite emitir mensajes de progreso al usuario entre llamadas a herramientas, util en asistentes de tareas multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: bf16 aproximadamente 55,73 GB de fichero; Q8_0 29,61 GB; Q6_K_L 24,07 GB; Q4_K_M 17,31 GB (recomendada por el autor de la cuantizacion como equilibrio entre tamano y rendimiento). Los requisitos reales de VRAM deben sumar el contexto en ejecucion y, en su caso, el fichero mmproj para vision.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de fichero, las cuantizaciones bajas (Q4_K_M, 17,31 GB) son las unicas plausibles en GPU de consumo de gama alta; las cuantizaciones altas requieren GPUs de mayor memoria.
- Cabe en GPU de consumo: si, con cuantizaciones bajas como Q4_K_M; el modelo concreto de GPU no esta indicado en la informacion disponible.
- Opciones de despliegue: llama.cpp (release b13560 usada para cuantizar); el repositorio esta marcado como endpoints_compatible. No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La unica referencia conocida es el modelo base Muse Glimmer 30B 1.5, del que este checkpoint es un fine-tuning, y el propio modelo original TheDrummer/Amuse-Glummer-30B-v1, del que esta ficha es la cuantizacion GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Amuse-Glummer-30B-v1 (original) | 30B | no disponible | no disponible | no disponible |
| TheDrummer_Amuse-Glummer-30B-v1-GGUF (esta ficha) | 30B (27,85B en metadatos) | no disponible | no disponible | GGUF |
| Muse Glimmer 30B 1.5 (base) | 30B | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo de chat orientado a ficcion, conviene validar afirmaciones factuales en usos no creativos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial sin consultar el modelo base TheDrummer/Amuse-Glummer-30B-v1.
- El modelo esta orientado a tematicas oscuras, lo que puede requerir filtrado o moderacion en aplicaciones de cara al publico.
- La cuantizacion degrada la precision respecto al bf16; para tareas sensibles a calidad conviene usar Q6_K_L o superior.
- El formato de prompt es especifico (destinatarios y bloque de funciones XML); usar plantillas distintas puede degradar el comportamiento, especialmente en tool calling.
- El soporte de vision requiere cargar el fichero mmproj; sin el, el modelo funciona solo con texto.
- No se emplea decodificacion especulativa, lo que limita las optimizaciones de latencia disponibles.
- La tabla de ficheros de cuantizacion estaba truncada en la informacion disponible; pueden existir otras variantes no listadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF
- Modelo original: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/TheDrummer_Amuse-Glummer-30B-v1-GGUF/blob/main/TheDrummer_Amuse-Glummer-30B-v1-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b13560
