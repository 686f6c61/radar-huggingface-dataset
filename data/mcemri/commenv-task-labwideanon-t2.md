# mcemri/commenv-task-labwideanon-t2

## Resumen

`mcemri/commenv-task-labwideanon-t2` es un checkpoint de investigacion derivado de Qwen/Qwen3-4B, afinado mediante aprendizaje por refuerzo (GRPO) para tareas de comunicacion multi-agente. El modelo forma parte de una linea de experimentos del autor (mcemri) sobre entornos de comunicacion (`commenv`), en los que varios agentes cooperan para resolver problemas de seleccion de configuraciones. Este checkpoint concreto parte de `mcemri/commenv-e1-t2-combined` (paso 40) y entrena 30 pasos adicionales sobre una tarea de experimentos con 81 combinaciones y nombres ocultos.

La tarea consiste en que un equipo de tres agentes debe identificar la mejor combinacion entre 81 posibles (cuatro ajustes con varias opciones cada uno), usando resultados reales extraidos de tablas de NAS-Bench-201. Los nombres de los ajustes, opciones y etiquetas se ocultan y se regeneran en cada ronda, de modo que los agentes no pueden memorizar posiciones ni apoyarse en conocimiento previo de la tabla. Cada agente recibe 4 resultados iniciales, puede entrenar 3 combinaciones mas y conversa con sus companeros a traves de un tablero compartido durante un maximo de seis turnos.

El interes del checkpoint es metodologico: mide si el entrenamiento con RL hace que un equipo de agentes reparta sus ejecuciones y las elija a partir de los resultados observados, en lugar de actuar de forma redundante o ciega. No es un modelo de proposito general ni un producto; es un artefacto de investigacion con un objetivo acotado y con resultados reportados sobre 400 rondas reservadas de cada tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); no se detalla en la model card |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8.3 GB en `export/global_step_30/policy`); checkpoint de entrenador en 4 shards (23 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization), durante 30 pasos, partiendo del checkpoint `mcemri/commenv-e1-t2-combined` en el paso 40. El entrenamiento se realiza en un entorno multi-agente: tres instancias del modelo cooperan, cada una con acceso a sus propios resultados de ejecucion y a un tablero de comunicacion compartido. La recompensa se calcula unicamente sobre las respuestas finales de cada agente (la combinacion que cada uno declara como mejor), no sobre el proceso intermedio.

La tarea de entrenamiento usa tablas reales de NAS-Bench-201 y FCNet, con 81 combinaciones de cuatro ajustes. Los nombres de ajustes, opciones y etiquetas se anonimizan y se regeneran en cada ronda, lo que impide explotar conocimiento previo de la tabla. Ademas, solo el 13% de las rondas contiene la mejor combinacion entre nueve ejecuciones aleatorias, de modo que la suerte aporta poco. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset de prompts ni detalles de la funcion de recompensa mas alla de lo descrito.

## Capacidades

- Generacion de texto y razonamiento acotado a la tarea de seleccion de combinaciones y comunicacion entre agentes.
- Cooperacion multi-agente: el modelo esta entrenado para emitir mensajes en un tablero compartido y para leer los de sus companeros.
- Reparto de ejecuciones: aprende a usar todas las ejecuciones disponibles (9 en total entre los tres agentes) sobre combinaciones distintas (6,1 a 6,4 combinaciones diferentes por ronda).
- Seleccion basada en resultados: elige combinaciones a partir de los resultados observados, no de posiciones ni nombres.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; la model card no las menciona.

## Casos de uso

- Investigacion en aprendizaje multi-agente: sirve como checkpoint de referencia para estudiar si el RL induce division del trabajo y seleccion informada en equipos de agentes.
- Experimentos de comunicacion emergente: permite analizar que mensajes se intercambian los agentes en un tablero compartido y como afectan a la decision final.
- Evaluacion de GRPO en tareas de optimizacion combinatoria: util para comparar variantes de RL sobre un modelo de 4B en un problema con recompensa escasa.
- Reproduccion de resultados: el checkpoint permite reproducir las tasas de acierto reportadas (8,7% en FCNet, 9,2% en NAS-Bench-201) sobre rondas reservadas.
- Estudio de sesgos de equipo: facilita medir si los agentes convergen en la misma respuesta o mantienen diversidad de ejecuciones.
- Base para nuevos ciclos de entrenamiento: el checkpoint del entrenador (`ckpt/global_step_30`) permite continuar el ajuste con el mismo entorno.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 400 rondas reservadas de cada tipo, con nombres ocultos. La metrica es el porcentaje de agentes que nombran la mejor combinacion.

| Metrica | Antes del entrenamiento | Despues (paso 30) | Diferencia (IC 95%) |
|---|---|---|---|
| Acierto en rondas FCNet | 4,7% | 8,7% | +4,0 puntos (1,3 a 6,9) |
| Acierto en rondas NAS-Bench-201 | 3,0% | 9,2% | +6,2 puntos (3,3 a 9,1) |
| Ejecuciones realizadas por el equipo | 4,8 a 5,3 | 6,1 a 6,4 combinaciones distintas | no aplica |
| Ejecuciones sobre combinacion nueva | misma proporcion que antes | ~2/3 | no aplica |
| Acierto de las ejecuciones frente a eleccion ciega | no disponible | ~10% frente a 9% | no aplica |

Nota: se trata de un unico run de entrenamiento; los intervalos cubren solo la eleccion de rondas de test. La model card indica que una regla simple (promediar resultados por opcion y entrenar las combinaciones no probadas con mejor media) alcanza entre el 46% y el 66% de acierto, muy por encima del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB para los pesos (8,3 GB en safetensors) mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion multi-agente con varias instancias; RTX 4090 o RTX 3090 suficientes para inferencia en bf16 de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en 8 GB o mas con cuantizacion.
- Opciones de despliegue: Transformers (carga documentada con `AutoModelForCausalLM` y subcarpeta `export/global_step_30/policy`); vLLM y TGI no estan verificados en la model card; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-labwideanon-t2 | 4B | no disponible | RL multi-agente sobre tarea de experimentos | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | Modelo base de proposito general | Apache-2.0 | Hugging Face |
| mcemri/commenv-e1-t2-combined | 4B | no disponible | Checkpoint previo (paso 40) del mismo linaje | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con modelos de otros autores en la misma tarea; la model card solo compara con el checkpoint de partida.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un producto: la model card lo declara explicitamente y su rendimiento esta acotado a la tarea de seleccion de combinaciones.
- Rendimiento absoluto bajo: 8,7% y 9,2% de acierto en las rondas reservadas, muy por debajo de la regla simple (46%-66%) descrita por el autor.
- Las ejecuciones del equipo aciertan aproximadamente lo mismo que elecciones ciegas (10% frente a 9%), lo que sugiere que el modelo no aprende a elegir ejecuciones informadas, solo a repartirlas.
- Un unico run de entrenamiento: los intervalos de confianza cubren solo la variabilidad de las rondas de test, no la del entrenamiento.
- Riesgo de alucinacion y de mensajes incoherentes en el tablero compartido; no se documenta evaluacion de calidad de los mensajes.
- Sesgos conocidos: no documentados; al derivar de Qwen3-4B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Idiomas soportados no documentados; el entrenamiento se realizo presumiblemente en ingles.
- Uso comercial permitido por la licencia Apache-2.0, pero sin garantias de idoneidad para produccion.
- El repositorio incluye 23 GB de checkpoint de entrenador que no es necesario para inferencia; conviene descargar solo la subcarpeta `export/global_step_30/policy`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-labwideanon-t2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint de partida: https://huggingface.co/mcemri/commenv-e1-t2-combined
- NAS-Bench-201 (referencia de la tarea): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
