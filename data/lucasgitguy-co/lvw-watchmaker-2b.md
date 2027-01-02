# Lucasgitguy-co/LvW-Watchmaker-2B

## Resumen

LvW-Watchmaker-2B es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-2B orientado especificamente a la diagnosis y reparacion de relojes mecanicos. Lo desarrolla Lucasgitguy-co y se distribuye con licencia Apache 2.0 en Hugging Face, en formato safetensors (bf16) y en dos cuantizaciones GGUF (Q8_0 y Q4_K_M). El modelo actua como un asesor paso a paso: ante la descripcion de una averia, formula preguntas, propone mediciones y sugiere la siguiente accion de reparacion, ademas de convertir guias tecnicas en procedimientos numerados que citan la seccion de origen.

Su relevancia practica radica en que demuestra que un modelo de 2B puede especializarse de forma muy marcada con un coste de entrenamiento minimo (menos de 8 dolares en GPU segun el autor, LoRA de rango 32 fusionado sobre el modelo base) y superar holgadamente a modelos generalistas del mismo tamano en una tarea de dominio. En la evaluacion del autor sobre 200 relojes simulados, repara 149 frente a 0 del modelo base Qwen3.5-2B, 1 de MiniCPM5-2B y 0 de Gemma 4 E2B.

La arquitectura subyacente es la del modelo base Qwen3.5-2B (tag `qwen3_5`, pipeline `image-text-to-text` en Hugging Face, aunque el ajuste y las pruebas se han hecho solo con texto). El contexto de trabajo recomendado en la documentacion es de 16 384 tokens y el modelo esta pensado para usarse con herramientas externas (el simulador `watchsim.py` del repositorio) y con las etiquetas think desactivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-2B ajustado con LoRA (rango 32, solo capas de lenguaje) y fusionado |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B; recuento sin verificar segun Hugging Face) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 16 384 tokens (valor usado en los comandos de ejemplo de la model card) |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4.5 GB, bf16) y GGUF (Q8_0 2.1 GB; Q4_K_M 1.3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y se entrena mediante un unico LoRA de rango 32 aplicado solo a las capas de lenguaje, que despues se fusiona en el modelo base. El entrenamiento se estructura en tres fases: (1) 3 000 reparaciones generadas por un programa experto en un simulador de relojes mecanicos, 458 preguntas redactadas por Qwen3.5-9B a partir de 25 libros de dominio publico y manuales del gobierno de EE. UU., y 494 ejemplos de localizacion de pasos en secciones de libros; (2) 1 500 reparaciones adicionales en las que el experto verbaliza explicitamente si el reloj es de cuerda manual o automatico, junto con las mismas preguntas y guias generadas por codigo; y (3) 941 guias y 400 reparaciones. El coste de GPU declarado es inferior a 8 dolares en Modal, incluyendo ejecuciones fallidas.

El autor experimento tambien con aprendizaje por refuerzo (GRPO sobre el simulador, 28 pasos): la tasa de exito subio hasta el paso 15 y luego colapso, con el mejor checkpoint reparando 29 de 60 relojes de practica y danando 12, frente a 52 y 0 antes del RL. Ese checkpoint no se incluye en la version publicada. La seleccion entre las versiones de la fase 2 y la fase 3 se hizo con relojes de practica y el test de guias, no con el test final.

## Capacidades

- Razonamiento paso a paso para diagnosticar averias en relojes mecanicos mediante preguntas al usuario y mediciones.
- Generacion de planes de reparacion que referencian la seccion concreta de una guia tecnica.
- Uso de herramientas (tool calling) con el simulador proporcionado en `watchsim.py`; requiere el prompt de sistema y las herramientas del repositorio.
- Deteccion de cobertura incompleta de una guia: en 14 de 15 casos en los que la guia no cubria el problema, el modelo lo indico.
- Formato conversacional multi-turno dentro del contexto de 16 384 tokens.
- Capacidad de distinguir relojes de cuerda manual de automaticos cuando se le pide verbalizar el razonamiento (mejora introducida en la fase 2 del entrenamiento).
- Modo de razonamiento (etiquetas think) heredado del modelo base; la model card recomienda desactivarlo (`--reasoning-budget 0`).
- Soporte unicamente de texto en el ajuste y en las pruebas; el tag `image-text-to-text` proviene del pipeline del modelo base, pero no se entreno ni probo con imagenes.

## Casos de uso

- Asistencia a relojeros aficionados en diagnostico paso a paso: el modelo pregunta que sintoma observa, pide mediciones concretas (amplitud, marcha, estado de la cuerda) y sugiere la siguiente accion en el simulador antes de tocar el reloj real.
- Formacion en escuelas de relojeria: los 200 relojes simulados y los ficheros `repair.py --demo` permiten practicar averias con casos controlados y reproducibles.
- Generacion de procedimientos de reparacion a partir de manuales: `guide.py` convierte capitulos en Markdown en secuencias de pasos numerados que citan la seccion de origen, reduciendo el tiempo de consulta en documentos largos.
- Integracion en herramientas de taller con tool calling: el modelo llama a las funciones de `watchsim.py` para simular el efecto de cada accion antes de ejecutarla, lo que permite probar un plan de reparacion sin riesgo.
- sistemas de preguntas y respuestas sobre relojeria mecanica historica: entrenado con 25 libros y manuales de dominio publico (1884-1973), puede responder preguntas tecnicas con atribucion a la obra.
- Prototipado en local en equipos modestos: con 1.3 GB en Q4_K_M el modelo corre en `llama-server` en una GPU de consumo, lo que facilita integrarlo en aplicaciones de escritorio o en un portatil sin conexion.
- Evaluacion y benchmarking de agentes especializados: los datos de reparacion por modelo y por intervalo de confianza permiten usarlo como referencia para investigar adaptacion de dominio en modelos de 2B.

## Benchmarks y rendimiento

Evaluacion sobre 200 relojes simulados no vistos en entrenamiento (104 con tipos de movimiento excluidos del entrenamiento). Todos los modelos corrieron en formato Q4_K_M con llama.cpp, los mismos relojes y las mismas herramientas. El modelo LvW-Watchmaker-2B recibio solo el manual; los demas modelos se probaron con manual mas ejemplo resuelto (200 relojes) y solo con manual (primeros 40).

| Modelo | En el prompt | Reparados | Danados | Cuestionario | Ventaja en reparaciones, intervalo 95% (puntos) |
|---|---|---|---|---|---|
| LvW-Watchmaker-2B | manual | 149 de 200 | 0 | 65 de 84 | — |
| MiniCPM5-2B | manual y ejemplo | 1 de 200 | 27 | 56 de 84 | +68 a +80 |
| MiniCPM5-2B | manual | 0 de 40 | 3 | 59 de 84 | +60 a +88 |
| Qwen3.5-2B (base) | manual y ejemplo | 0 de 200 | 87 | 61 de 84 | +68 a +80 |
| Qwen3.5-2B (base) | manual | 0 de 40 | 28 | 63 de 84 | +60 a +88 |
| Gemma 4 E2B | manual y ejemplo | 0 de 200 | 0 | 64 de 84 | +68 a +80 |
| Gemma 4 E2B | manual | 0 de 40 | 6 | 64 de 84 | +60 a +88 |

Datos adicionales declarados por el autor:

- En los tipos de movimiento excluidos del entrenamiento repara 77 de 104 relojes.
- Con solo el manual repara 30 de los 40 relojes del subconjunto de comparacion.
- El cuestionario (76 preguntas de capitulos excluidos y 8 casos reales de un foro de reparacion) apenas mejora: el entrenamiento mejora el procedimiento, no el conocimiento de relojeria.
- En el test de guias no vistas: 29 de 45 respuestas con todos los pasos en orden y nada mas; media del 95% de los pasos presentes; detecta correctamente la falta de cobertura en 14 de 15 casos.
- En el benchmark general del autor, `LvW-bench`, rinde por debajo del modelo base: decisiones 38.8% frente a 47.0%, respuestas 41.9% frente a 45.0% y seguimiento de instrucciones exactas de escritura 41.0% frente a 66.5%.
- LFM3-1.7B se excluyo de la comparativa porque piensa en voz alta antes de cada respuesta y el arnes del test lo cortaba.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4.5 GB en bf16 (peso del fichero `model.safetensors`), 2.1 GB en Q8_0 y 1.3 GB en Q4_K_M, mas el margen para la cache KV de 16 384 tokens.
- GPUs recomendadas: cualquier GPU con 6-8 GB de VRAM para bf16 o cuantizado; RTX 4090, A100 o H100 quedan muy sobradas y su uso tiene mas sentido para lotes grandes o entrenamiento.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB en adelante con Q4_K_M, y en 6-8 GB con Q8_0 o bf16. Tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: `llama-server` (ejemplo oficial con `--jinja --reasoning-budget 0 -c 16384 --port 8092`), llama.cpp, Ollama a partir de los GGUF, y transformers/vLLM para los pesos safetensors. La model card recomienda usar el prompt de sistema y las herramientas de `watchsim.py`.
- Latencia y throughput estimados: no disponible. No se publican cifras de latencia ni de tokens por segundo; la evaluacion se realizo en llama.cpp con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en reparacion (200 relojes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Watchmaker-2B | 2B | 16 384 (uso recomendado) | 149 reparados, 0 danados | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-2B (base) | 2B | no disponible en la informacion | 0 reparados, 87 danados con ejemplo | Apache 2.0 | Hugging Face |
| MiniCPM5-2B | 2B | no disponible en la informacion | 1 reparado, 27 danados con ejemplo | no disponible | Hugging Face |
| Gemma 4 E2B | 2B | no disponible en la informacion | 0 reparados, 0 danados con ejemplo | no disponible | Hugging Face |
| LFM3-1.7B | 1.7B | no disponible en la informacion | Excluido del test | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un asesor, no un relojero: el modelo aprendio en un simulador y ningun relojero profesional ha revisado sus respuestas. El propio autor recomienda probarlo solo con relojes cuyo riesgo se pueda asumir.
- La magnitud del efecto de cada averia en el simulador es una estimacion; los relojes reales presentan comportamientos que el simulador no modela.
- Cubre relojes mecanicos; para relojes de cuarzo depende de que se le proporcione una guia.
- El cuestionario, los datos de reparacion y las guias de practica no han sido verificados por un relojero, y las fuentes bibliograficas son de 1884 a 1973.
- Con una guia puede omitir pasos, incluidos pasos de seguridad; hay que leer tambien la guia original.
- Los ficheros GGUF y los tests son solo de texto: no hay entrenamiento ni prueba con imagenes. Tampoco hay soporte verificado para otros idiomas distintos del ingles.
- Requiere el prompt de sistema y las herramientas de `watchsim.py`: sin ellos su comportamiento se acerca al de un Qwen3.5-2B generico.
- Modo think: la model card recomienda desactivarlo; en caso de usarse, hay que tener en cuenta que el modelo consume tokens de razonamiento antes de responder.
- Regresion en capacidades generales: pierde 8.2 puntos en decisiones, 3.1 en respuestas y hasta 25.5 puntos en seguimiento de instrucciones de escritura frente al modelo base en `LvW-bench`.
- El test final se reviso una vez antes de entrenar la version definitiva, aunque sus relojes nunca se usaron para entrenamiento; existe, por tanto, un pequeño riesgo de ajuste metodologico.
- Licencia Apache 2.0, igual que el modelo base: uso comercial permitido con atribucion y manteniendo el fichero `NOTICE` con las fuentes.
- En el momento de redactar la ficha el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Watchmaker-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/LvW-Watchmaker-data
- Codigo, simulador y test: https://github.com/Gitguy268/LvW-Watchmaker
- Benchmark general del autor: https://github.com/Gitguy268/LvW-bench
