# dennis-brutski/gin-rummy-mlp

## Resumen
Gin-rummy-mlp es una red neuronal multicapa (MLP) pequena disenada para jugar al gin rummy a dos jugadores. La desarrolla Dennis Brutski como parte de su proyecto Gin Rummy vs Local AI, y corresponde a la version E2 de una red que fue el punto de partida de modelos mas avanzados (gin-rummy-nets). El modelo resuelve el problema de seleccion de movimientos en un juego de cartas con informacion imperfecta, mapeando 640 caracteristicas del estado de la partida a 160 posibles acciones legales.

La red tiene aproximadamente 670.000 pesos y una arquitectura de tres capas densas (640 -> 512 -> 512 -> 160). Su relevancia actual radica en que ofrece un rendimiento competitivo con un coste computacional minimo: responde en torno a un milisegundo, frente a los segundos que necesita un modelo de lenguaje ajustado con prestaciones similares (70,1% de victorias frente al bot Greedy, comparable al 70,0% del modelo Qwen ajustado). Esta publicada con licencia MIT y solo incluye los pesos en formatos binario propio (GNN1) y JSON.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MLP densa de 3 capas (640 -> 512 -> 512 -> 160) |
| Parametros totales | ~670.000 pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | binario GNN1 (`gin-rummy-mlp.bin`) y JSON (`gin-rummy-mlp.json`) |

## Arquitectura y entrenamiento
La arquitectura es un perceptron multicapa totalmente conectado con 640 entradas, dos capas ocultas de 512 neuronas y 160 salidas. Las 640 entradas codifican la posicion desde el punto de vista del jugador: mano propia, pila de descartes, cartas tomadas, tiradas y pasadas por el rival, fase de la mano y el movimiento del bot Careful. Las 160 salidas representan movimientos legales (robar, tomar, pasar, descartar, knock y gin con cada carta). La codificacion se define en `netFeatures` y `netActionIndex` dentro del motor del repositorio (`engine/lib/src/bots/net_player.dart`).

El entrenamiento se realizo sobre 500.000 posiciones del dataset gin-rummy-teacher-positions. El objetivo es una softmax sobre el valor Teacher de cada movimiento menos dos veces su error estandar, con intercambio aleatorio de palos y 80 epocas. Los pasos exactos se documentan en `train/README.md` (seccion "Rebuilding the starting network (E2)") y los resultados en `docs/training/2026-12-small-net-spike.md`. No se emplearon tecnicas de RLHF ni DPO; el aprendizaje es supervisado a partir de las valoraciones del Teacher.

## Capacidades
- Seleccion de movimientos legales en gin rummy a dos jugadores (robar, tomar, pasar, descartar, knock y gin).
- Evaluacion de posiciones con informacion imperfecta a partir de 640 caracteristicas codificadas.
- Inferencia de aproximadamente un milisegundo por decision.
- Integracion con el motor del proyecto mediante las clases `NetPlayer` y `NetWeights`.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.

## Casos de uso
- Motor de IA local en una aplicacion de gin rummy: el modelo puede sustituir a un bot heuristico dentro de la app Gin Rummy vs Local AI, cargando `gin-rummy-mlp.bin` mediante `NetWeights` y respondiendo en un milisegundo por jugada.
- Benchmark de referencia para redes pequenas: sirve como linea base para comparar arquitecturas mas grandes (como gin-rummy-nets) o modelos de lenguaje ajustados en la misma tarea.
- Evaluacion de agentes en juegos de cartas con informacion imperfecta: permite medir tasas de victoria frente a bots Careful (57,7%) y Greedy (70,1%) sobre 10.000 partidas.
- Prototipado rapido de bots en entornos de investigacion: al ser un MLP de 670.000 pesos, se puede entrenar y desplegar en hardware muy limitado sin dependencias de frameworks pesados.
- Simulacion masiva de partidas: su baja latencia permite ejecutar miles de manos por minuto para generar datos de entrenamiento o validar estrategias.
- Distribucion en aplicaciones de escritorio o moviles: el formato binario GNN1 es compacto y facil de empaquetar, sin necesidad de runtime de deep learning.

## Benchmarks y rendimiento
| Oponente | Victorias | Partidas |
|---|---|---|
| Careful bot | 57,7% [56,7-58,7] | 10.000 |
| Greedy bot | 70,1% [69,2-71,0] | 10.000 |
| Teacher (160 deals) | 45,7% [40,1-51,3] (su predecesor E; E2 no tiene medida propia) | 300 |

El autor indica que el rendimiento frente a Greedy (70,1%) es practicamente identico al del modelo de lenguaje ajustado gin-rummy-qwen3.5-0.8b-gguf (70,0%), y que frente al Teacher la diferencia (45,7% frente a 41,3%) queda dentro del ruido estadistico. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 10 MB (670.000 pesos en float32, unos 2,7 MB mas el codigo del motor).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, tarjetas integradas) y en CPU de gama baja.
- Opciones de despliegue: motor propio del proyecto (`NetPlayer` / `NetWeights` en Dart); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: aproximadamente un milisegundo por decision, segun el autor.
- Throughput: no disponible de forma explicita, aunque la latencia de un milisegundo sugiere miles de decisiones por segundo en CPU.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento vs Greedy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gin-rummy-mlp (E2) | ~670.000 | no aplica | 70,1% | MIT | Hugging Face |
| gin-rummy-qwen3.5-0.8b-gguf | ~0,8B (modelo de lenguaje ajustado) | no disponible | 70,0% | no disponible | Hugging Face |
| gin-rummy-nets | no disponible | no aplica | no disponible (el autor lo describe como mas fuerte) | no disponible | Hugging Face |

Frente al modelo de lenguaje ajustado, gin-rummy-mlp iguala el rendimiento contra Greedy con una fraccion minima de los parametros y una latencia tres ordenes de magnitud menor. Frente a gin-rummy-nets, el autor lo presenta como el predecesor mas debil, sin cifras publicadas en la informacion disponible.

## Limitaciones y advertencias
- Es un modelo especifico de gin rummy: no generaliza a otras tareas ni a otros juegos.
- El rendimiento frente al Teacher (45,7%) sugiere que probablemente sigue por detras del profesor del que aprendio, aunque 300 partidas no son concluyentes.
- Los intervalos de confianza amplios en la comparacion con el Teacher (40,1-51,3) indican alta incertidumbre estadistica en ese dato.
- Depende de la codificacion exacta de entradas y salidas definida en el motor del proyecto; no es portable a otros entornos sin reimplementar `netFeatures` y `netActionIndex`.
- Licencia MIT permite uso comercial y modificacion, con obligacion de conservar el aviso de copyright.
- No se documentan sesgos conocidos ni riesgos de alucinacion, al no ser un modelo generativo de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/dennis-brutski/gin-rummy-mlp
- Repositorio del proyecto: https://github.com/dennis-brutski/gin-rummy-vs-llm
- Instrucciones de entrenamiento: https://github.com/dennis-brutski/gin-rummy-vs-llm/blob/master/train/README.md
- Resultados del entrenamiento: https://github.com/dennis-brutski/gin-rummy-vs-llm/blob/master/docs/training/2026-12-small-net-spike.md
- Dataset de posiciones: https://huggingface.co/datasets/dennis-brutski/gin-rummy-teacher-positions
- Modelo sucesor: https://huggingface.co/dennis-brutski/gin-rummy-nets
- Modelo de lenguaje ajustado: https://huggingface.co/dennis-brutski/gin-rummy-qwen3.5-0.8b-gguf
