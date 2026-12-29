# lukeslp/chime-sms-2m

## Resumen

Chime-SMS-2M es un modelo de lenguaje a nivel de palabra en ingles, desarrollado por Luke Steuber, disenado especificamente para la prediccion de la siguiente palabra y la autocompletado de palabras parciales en teclados de movil. Cuenta con 2.025.114 parametros y una arquitectura CIFG-LSTM de una sola capa, pensada para ejecutarse en el dispositivo (on-device) en cada pulsacion de tecla sin necesidad de conexion a red.

El modelo se construyo para la aplicacion Android LocalType, y su version cuantizada en int8 ocupa 2,2 MB, lo que permite su despliegue en telefonos moviles con inferencia en torno a 3 ms por prediccion. Aunque su uso principal es el de un componente de sugerencia de teclado y no un modelo conversacional, su reducido tamano y su licencia abierta lo convierten en un caso de estudio relevante para quienes trabajan en modelos de lenguaje ultracompactos para entornos con recursos muy limitados.

La model card advierte de que existe una version mas reciente, Chime 2, disponible en el repositorio `lukeslp/chime`, que sustituye a esta version 1.1 en las distribuciones actuales de LocalType.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CIFG-LSTM de una capa (670 unidades proyectadas a 96 dimensiones) con embeddings de entrada y salida compartidos |
| Parametros totales | 2.025.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 63 tokens (la frase en curso) |
| Tipos de cuantizacion | Float32 (safetensors) e int8 con una escala por fila (fichero `.bin`) |
| Idiomas soportados | Ingles unicamente |
| Licencia | CC BY-SA 4.0 para pesos y vocabulario; Apache-2.0 para el codigo (`inference.py`, `localtype_tokenizer.py`) |
| Formato de pesos | `model.safetensors` (float32) y `cifg_int8.bin` (int8 con vocabulario) |

Datos adicionales: vocabulario de 16.384 tokens (16.054 palabras, 293 emoji, 31 signos de puntuacion y 6 tokens especiales); libreria de inferencia `numpy`.

## Arquitectura y entrenamiento

Chime emplea la arquitectura recurrente CIFG (Coupled Input-Forget Gate) publicada para el teclado Gboard en 2018 (Hard et al., 2018). Se trata de una unica capa CIFG-LSTM con 670 unidades ocultas proyectadas a 96 dimensiones y embeddings de entrada y salida compartidos, un diseno orientado a reducir el coste computacional en dispositivos moviles. Por tamano publicado, el modelo se situa entre el modelo de 1,4 M de parametros de Gboard (2018) y los modelos de prediccion de siguiente palabra de 2,4 a 4,4 M de 2023 (Xu et al., 2023).

El entrenamiento se realizo desde cero durante tres pasadas sobre aproximadamente 162 millones de palabras procedentes de cinco fuentes con licencia: NUS SMS Corpus (mensajes de texto, principalmente de Singapur entre 2003 y 2015), Taskmaster-1 (lado del usuario en dialogos de tareas escritas), Taskmaster-3 (lado del cliente en dialogos de entradas de cine), OpenAssistant 2 (prompts en ingles escritos por personas) y SODA (dialogo sintetico generado por GPT-3.5). Como SODA es sintetico y constituye la mayor parte del texto, las lineas de NUS SMS, Taskmaster-1 y OpenAssistant se repitieron ocho veces en cada pasada. Se filtraron numeros de telefono, URLs, direcciones de correo y cadenas similares a credenciales, y se deduplico el texto antes de dividirlo. Tras el entrenamiento se cuantizo a int8 con una escala por fila, lo que incremento la perplejidad un 0,1 %. No se emplearon mensajes privados ni registros de escritura.

## Capacidades

- Prediccion de la siguiente palabra tras un espacio.
- Autocompletado de la palabra que se esta escribiendo (sin espacio final).
- Generacion de un ranking de hasta `k` candidatos (por defecto `k=6`) para la barra de sugerencias de un teclado.
- Manejo de un contexto de frase de hasta 63 tokens.
- Soporte de emoji y signos de puntuacion dentro del vocabulario.
- Inferencia offline unicamente con NumPy.
- Equivalencia de rankings entre la implementacion NumPy, el codigo Kotlin de LocalType y la demo en navegador.
- No es un modelo de chat ni de generacion de texto general; no corrige faltas de ortografia.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Teclados moviles on-device: integracion como motor de sugerencias en aplicaciones Android, ejecutando la prediccion en cada pulsacion con un coste de unos 3 ms en Pixel 9a o Pixel 10 y un fichero int8 de 2,2 MB.
- Autocompletado de SMS y mensajeria instantanea: el modelo esta entrenado en parte con mensajes reales de NUS SMS, por lo que sus sugerencias de siguiente palabra y completado encajan con el registro coloquial de mensajes cortos en ingles.
- Asistentes de escritura para dialogos de tareas: con entrenamiento en Taskmaster-1 y Taskmaster-3, puede sugerir continuaciones en intercambios de tipo peticion-respuesta (reservas, peticiones de servicio) dentro de un contexto de 63 tokens.
- Aplicaciones sin conectividad: al ejecutarse solo con NumPy y sin red, es adecuado para editores de texto o notas en entornos aislados o con conectividad intermitente.
- Demos educativas y de investigacion sobre modelos ultracompactos: sirve como referencia reproducible para estudiar el compromiso entre tamano, cuantizacion int8 y calidad de prediccion en un modelo de 2 M de parametros.
- Comparativas de teclados y evaluacion de UX: la model card reporta un ahorro potencial de pulsaciones del 48,7 % para LocalType con Chime frente al 46,3 % de Gboard sobre 150 frases escritas por personas, lo que permite usarlo como base en estudios de interaccion.
- Sistemas embebidos con memoria muy limitada: el peso int8 de 2,2 MB y la carga en unos 0,14 s lo hacen viable en dispositivos con restricciones severas de almacenamiento y RAM.
- Aprendizaje personalizado en capa superior: LocalType aprende elecciones de palabras del usuario por separado manteniendo fijos los pesos de Chime, un patron reutilizable para teclados con adaptacion local.

## Benchmarks y rendimiento

Resultados de calidad reportados en la model card (sin aprendizaje personal, sobre textos no vistos en entrenamiento):

| Metrica | NUS SMS (463 lineas) | Taskmaster-1 (567 peticiones) |
|---|---:|---:|
| Palabra correcta entre las 3 primeras sugerencias | 19,3 % | 42,3 % |
| Ahorro potencial de pulsaciones (techo teorico) | 41,4 % | 59,5 % |

Comparativa de teclados sobre 150 frases escritas por personas:

| Teclado | Ahorro potencial de pulsaciones |
|---|---:|
| LocalType con Chime | 48,7 % |
| Gboard | 46,3 % |

Latencia de inferencia (p95, modelo en caliente, fichero int8 publicado):

| Escenario | Pixel 9a | Pixel 10 |
|---|---:|---:|
| Siguiente palabra, contexto retenido | 3,088 ms | 3,235 ms |
| Completado, contexto retenido | 0,191 ms | 0,235 ms |
| Siguiente palabra, contexto nuevo | 6,675 ms | 7,578 ms |
| Subconjunto de reinicio de ventana de contexto largo | 14,134 ms | 17,638 ms |

Tiempo de carga del fichero int8: aproximadamente 0,14 s. La cuantizacion a int8 incremento la perplejidad un 0,1 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos (float32 de 2,03 M de parametros, aproximadamente 8 MB; int8 de 2,2 MB), mas el overhead de la libreria NumPy.
- No requiere GPU: el modelo esta disenado para CPU de movil (Pixel 9a y Pixel 10 son las referencias medidas) y para CPU de escritorio.
- Cabe holgadamente en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU), aunque no se reportan mediciones en GPU.
- Opciones de despliegue: `inference.py` con NumPy (unica dependencia de inferencia), el fichero `cifg_int8.bin` que distribuye LocalType y la demo web en navegador. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,088 ms (siguiente palabra, Pixel 9a) y 0,191 ms (completado, Pixel 9a) en p95 con contexto retenido; 14,134 ms en el peor caso de reinicio de ventana de contexto largo. Carga del modelo en torno a 0,14 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Chime-SMS-2M (1.1) | 2,03 M | 63 tokens | Prediccion de siguiente palabra y completado de palabra en ingles | CC BY-SA 4.0 (pesos), Apache-2.0 (codigo) | Hugging Face, repo y demo web |
| Modelo de Gboard (Hard et al., 2018) | 1,4 M | no disponible | Prediccion de siguiente palabra en teclado | no disponible (publicacion de investigacion) | No distribuido publicamente |
| Modelos de siguiente palabra (Xu et al., 2023) | 2,4–4,4 M | no disponible | Prediccion de siguiente palabra en teclado | no disponible (publicacion de investigacion) | No distribuidos publicamente |
| Chime 2 (`lukeslp/chime`) | no disponible en esta ficha | no disponible | Prediccion de siguiente palabra y completado | no disponible en esta ficha | Hugging Face, demo web |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento de los modelos de Gboard ni de Xu et al. en las mismas metricas.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, incluido el castellano.
- Vocabulario fijo de 16.384 tokens: no aprende palabras nuevas ni nombres propios fuera de ese vocabulario.
- El modelo no corrige faltas de ortografia y no es un modelo de chat ni de generacion de texto libre.
- La distribucion de las sugerencias refleja mensajes de texto de Singapur entre 2003 y 2015, dialogos de tareas, prompts de asistente y dialogo sintetico, lo que sesga el registro y el vocabulario hacia esos dominios.
- La model card advierte de que el vocabulario incluye algunas palabras ofensivas; LocalType las elimina antes de mostrar sugerencias, pero otras aplicaciones deben aplicar su propio filtro.
- El contexto maximo es de 63 tokens (una frase), insuficiente para tareas que requieran contexto largo.
- La licencia CC BY-SA 4.0 de los pesos y el vocabulario es copyleft y exige compartir las obras derivadas bajo la misma licencia; el codigo de inferencia (`inference.py`, `localtype_tokenizer.py`) es Apache-2.0.
- Existe una version mas reciente (Chime 2) que sustituye a esta version 1.1 en las distribuciones actuales de LocalType; esta ficha describe la version 1.1 de octubre de 2026.
- Los resultados de calidad reportados (19,3 % y 42,3 % de acierto en las tres primeras sugerencias) corresponden a un modelo sin aprendizaje personal; con aprendizaje personal los datos no se han publicado.

## Enlaces

- Hugging Face: https://huggingface.co/lukeslp/chime-sms-2m
- Chime 2 (version mas reciente): https://huggingface.co/lukeslp/chime
- Demo en navegador: https://dr.eamer.dev/chime/
- Pagina de benchmarks: https://dr.eamer.dev/chime/benchmark.html
- Pipeline de entrenamiento: https://github.com/lukeslp/chime-pipeline
- LocalType (aplicacion Android): https://dr.eamer.dev/downloads/apps/localtype/
- Paper de Gboard (Hard et al., 2018): https://arxiv.org/abs/1811.03604
- Paper de modelos de siguiente palabra (Xu et al., 2023): https://arxiv.org/abs/2305.18465
- NUS SMS Corpus: https://doi.org/10.25540/WVM0-4RNX
- Taskmaster-1: https://github.com/google-research-datasets/Taskmaster
- Taskmaster-3: https://github.com/google-research-datasets/Taskmaster/tree/master/TM-3-2020
- OpenAssistant 2: https://huggingface.co/datasets/OpenAssistant/oasst2
- SODA: https://huggingface.co/datasets/allenai/soda
