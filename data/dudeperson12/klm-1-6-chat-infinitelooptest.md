# DudePerson12/KLM-1.6-Chat-InfiniteLoopTest

## Resumen

KLM-1.6-Chat-InfiniteLoopTest es un adaptador experimental de profundidad recurrente sobre el modelo base MinimaLabs/KLM-1.6-Chat (aproximadamente 99 millones de parametros). Lo desarrolla el usuario independiente DudePerson12 como proyecto de investigacion y no constituye un modelo autonomo de la familia Transformers: el repositorio contiene pesos de adaptador y codigo de carga que descarga automaticamente los pesos oficiales del modelo base fijados a un commit concreto. El objetivo es explorar si la reutilizacion iterativa de un subconjunto de bloques del transformer puede mejorar la calidad de las respuestas sin reentrenar el modelo completo.

La innovacion principal es un esquema de profundidad recurrente sobre los bloques 9 a 12 (indexados desde uno) del transformer original, con reinyeccion de entrada y realimentacion latente con compuerta. El modelo conserva los 24 bloques originales, el tokenizador, la memoria de n-gramas y las capas hibridas DeltaNet/atencion. El adaptador anade 149.764 parametros de control sobre un total de 98.962.072 parametros (base congelada). El entrenamiento fue muy limitado: 80 actualizaciones en paralelismo de datos sobre dos GPU NVIDIA Tesla T4.

El interes de esta ficha es acotado: se trata de un experimento de investigacion con cero descargas y cero valoraciones en el momento de la consulta, sin benchmarks estandar de razonamiento ni generacion libre. Los resultados publicados por el autor se limitan a un conjunto sintetico de 25 ejemplos y a dos sondas sobre el problema de los tres cuerpos, y el propio autor declara explicitamente que no reclama ninguna mejora general de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet/atencion; adaptador de profundidad recurrente sobre bloques 9-12 con reinyeccion de entrada y realimentacion latente con compuerta |
| Parametros totales | 98.962.072 (base congelada + adaptador) |
| Parametros activos | No aplica (no es MoE); 149.764 parametros de adaptador/controlador |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el codigo de carga no documenta cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador) + descarga automatica de pesos base desde MinimaLabs/KLM-1.6-Chat en el commit 8fb7672abf4334913d92627c1bd2b568e0c7e5c1 |

## Arquitectura y entrenamiento

El adaptador reutiliza un unico conjunto de bloques compartidos (los bloques 9 a 12 del transformer base) aplicados de forma iterativa, con reinyeccion de la entrada original en cada pasada y una realimentacion latente controlada por compuerta. Se preservan intactos los 24 bloques originales, el tokenizador, la memoria de n-gramas y las capas hibridas DeltaNet/atencion del modelo base. La base permanece congelada durante todo el proceso; solo se entrenan los 149.764 parametros del adaptador y del controlador. El modo de una sola pasada reproduce las predicciones originales dentro del redondeo en coma flotante.

El entrenamiento consistio en 80 actualizaciones en paralelismo de datos sobre dos GPU Tesla T4, con dos muestras generadas por actualizacion, seguidas de un ajuste separado del controlador experimental. Las tareas de entrenamiento usan generadores deterministas escritos a mano para aritmetica, logica, Python corto y copia de instrucciones. Los conjuntos de entrenamiento, seleccion y test son disjuntos a nivel de prompt exacto pero comparten las mismas familias de tareas, lo que limita la generalizacion de los resultados. El codigo de entrenamiento esta en `dual_t4.py`, `pilot.py` e `infinite.py`, y se ejecuta con `torch.distributed.run` en un notebook de Kaggle con dos T4.

Una limitacion tecnica relevante es que los modos con mas de una pasada reprocesan el contexto completo en cada token y no mantienen una cache de bucles creciente, por lo que el coste computacional escala de forma aproximadamente lineal con el numero de pasadas. El controlador aprendido de parada por convergencia no esta calibrado y no se activa por defecto.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el modelo base KLM-1.6-Chat.
- Razonamiento iterativo controlado por presupuesto de pasadas: presets Instant (1), Fast (4), Medium (16), High (64), Extreme (256), Ultra (1024) y Unlimited, ademas de un parametro `--loops` personalizado.
- Modo Unlimited con presupuesto de trabajo adaptativo que se duplica cuando es necesario y puede detenerse por convergencia latente o por limite de tiempo.
- Tareas aritmeticas, de logica y de generacion de Python corto, segun las familias de tareas usadas en el entrenamiento.
- Copia de instrucciones (instruction copying) como tarea de entrenamiento.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso mas alla del bucle recurrente interno.
- No se documenta capacidad de vision ni de audio.
- No se documenta modo de pensamiento explicito; los logs muestran recuentos de bucles, no una transcripcion legible de razonamiento.
- Multilingue: solo ingles declarado.

## Casos de uso

- Investigacion sobre profundidad recurrente: el modelo sirve como banco de pruebas para medir si la reutilizacion de bloques compartidos mejora la perplejidad de tokens de respuesta en tareas sinteticas, comparando contra el checkpoint original con el mismo conjunto de preguntas.
- Experimentos controlados de presupuesto computacional: los presets de 1 a 1024 pasadas permiten trazar curvas de calidad frente a latencia (de 274 ms a 3243 ms de mediana por forward en la tabla publicada) y decidir donde se satura la mejora.
- Validacion de esquemas de parada adaptativa: el modo Unlimited con doble presupuesto y criterio de convergencia latente es util para estudiar heuristicas de terminacion temprana en modelos recurrentes.
- Reproduccion de experimentos academicos: el codigo `dual_t4.py` y el notebook de Kaggle con dos T4 permiten reproducir el entrenamiento desde el modelo base fijado, util para cursos o trabajos de fin de master sobre eficiencia en transformers.
- Pruebas de aritmetica y logica de alcance corto: con los generadores deterministas del autor se pueden evaluar respuestas exactas en un conjunto controlado de 25 ejemplos, como referencia de comparacion entre configuraciones.
- Analisis de coste en hardware modesto: al ejecutarse en CPU (`--device cpu`) y en T4, sirve para medir el sobrecoste de las pasadas adicionales en entornos sin GPU de gama alta.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor corresponden a un conjunto sintetico retenido de 25 ejemplos con coincidencia exacta de la respuesta completa en modo teacher-forced, y a dos sondas estrechas sobre el problema de los tres cuerpos. No son benchmarks estandar de razonamiento ni de generacion libre.

| Pasadas | Respuestas exactas | PPL de tokens de respuesta | Forward mediano |
|---|---:|---:|---:|
| KLM original | 10/25 | 3,689 | 272 ms |
| 1 | 10/25 | 3,689 | 274 ms |
| 2 | 12/25 | 3,221 | 321 ms |
| 4 | 12/25 | 2,914 | 412 ms |
| 8 | 12/25 | 2,809 | 600 ms |
| 16 | 12/25 | 2,796 | 994 ms |
| 32 | 12/25 | 2,796 | 1728 ms |
| 64 | 12/25 | 2,796 | 3243 ms |

Sondas sobre el problema de los tres cuerpos:

| Prompt | Modo | Pasadas | Respuesta | Esperada | Segundos |
|---|---|---:|---|---|---:|
| general | fixed_1024 | 1024 | A | B | 126,0 |
| symmetry | fixed_1024 | 1024 | C | B | 136,8 |
| general | unlimited_adaptive | 30 | A | B | 14,8 |
| symmetry | unlimited_adaptive | 35 | C | B | 17,6 |

El autor senala que solo aparecieron dos respuestas exactas adicionales con dos pasadas y que ninguna respuesta adicional paso a correcta en configuraciones mas profundas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 98,96 millones de parametros, en precision completa (fp32) el modelo ronda los 0,4 GB de pesos, y en fp16/bf16 aproximadamente 0,2 GB, sin contar activaciones ni cache.
- GPU recomendadas: el autor entreno en dos NVIDIA Tesla T4; el modelo base es lo bastante pequeno para ejecutarse en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y en CPU.
- Cabe en GPU consumer: si, por tamano; el cuello de botella es el numero de pasadas, no la memoria.
- Opciones de despliegue: el repositorio proporciona `run_infinite.py` con PyTorch y `requirements.txt`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI. El modelo no es un AutoModel estandar de Transformers.
- Latencia y throughput: en la tabla publicada, forward mediano de 274 ms con una pasada hasta 3243 ms con 64 pasadas sobre el hardware de prueba; las sondas con 1024 pasadas fijas tardaron entre 126 y 136,8 segundos. El modo Unlimited adaptativo resolvio en 14,8 a 17,6 segundos con 30 a 35 pasadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KLM-1.6-Chat-InfiniteLoopTest | 98,96 M (149.764 adaptador) | No disponible | Profundidad recurrente sobre KLM 1.6 Chat | Apache 2.0 | Hugging Face, 0 descargas |
| MinimaLabs/KLM-1.6-Chat (base) | Aproximadamente 99 M | No disponible | Transformer hibrido DeltaNet/atencion | Apache 2.0 (segun el adaptador) | Hugging Face |
| Modelos de razonamiento con bucle recurrente de gran escala | No disponible | No disponible | Recurrencia latente | No disponible | No disponible |

No se dispone de datos publicados para comparar con alternativas de la misma categoria en parametros, contexto o rendimiento. La comparacion mas directa posible es contra el propio modelo base, sobre el que el adaptador mejora la perplejidad de tokens de respuesta (de 3,689 a 2,796) y anade dos respuestas exactas en el conjunto sintetico de 25 ejemplos, a costa de multiplicar la latencia.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar los pesos base de MinimaLabs/KLM-1.6-Chat y ejecutar el codigo del repositorio; no funciona como AutoModel estandar de Transformers.
- Entrenamiento muy limitado: 80 actualizaciones en dos T4, insuficiente para extraer conclusiones generales sobre razonamiento.
- Los conjuntos de entrenamiento, seleccion y test comparten familias de tareas, aunque sean disjuntos a nivel de prompt exacto; el riesgo de sobreajuste a las tareas sinteticas es alto.
- El conjunto de evaluacion tiene solo 25 ejemplos y mide coincidencia exacta en modo teacher-forced, no generacion libre.
- Las sondas sobre el problema de los tres cuerpos fallan en las cuatro configuraciones probadas (respuesta A o C frente a la esperada B); no constituyen evidencia de capacidad de razonamiento cientifico.
- El controlador aprendido de parada por convergencia no esta calibrado y no se activa por defecto; el modo Unlimited puede consumir presupuesto de forma impredecible.
- Los modos con multiples pasadas reprocesan el contexto completo por token y no usan cache de bucles creciente, con latencias que crecen de forma aproximadamente lineal (hasta 3243 ms por forward con 64 pasadas).
- Solo ingles declarado; sin soporte multilingue documentado.
- Riesgo de alucinacion: el autor advierte que la salida libre adaptativa puede ser incorrecta o truncada, y publica un ejemplo de texto cortado.
- Sin datos de sesgos conocidos ni de evaluacion de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador son experimentos de investigacion sin garantias de calidad en produccion.
- Cero descargas y cero valoraciones en el momento de la consulta: no hay validacion independiente por parte de la comunidad.
- El autor declara explicitamente que no reclama ningun avance ni mejora general de razonamiento; "Infinite" se refiere a la ausencia de tope arquitectonico de bucles, no a inteligencia ilimitada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/DudePerson12/KLM-1.6-Chat-InfiniteLoopTest
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Commit del modelo base fijado: 8fb7672abf4334913d92627c1bd2b568e0c7e5c1
- Codigo de entrenamiento en el repositorio: `dual_t4.py`, `pilot.py`, `infinite.py`
- Script de inferencia: `run_infinite.py`
- Datos crudos de benchmark: `report.json`
- Datos de sondas tres cuerpos: `three-body-dual-t4.json`
- Paper, blog o demo adicionales: no disponible
