# dennis-brutski/gin-rummy-qwen3.5-0.8b-gguf

## Resumen

Gin Rummy Qwen3.5 0.8B (GGUF) es un ajuste fino de Qwen3.5 0.8B, un modelo de lenguaje de 752 millones de parametros, especializado en la seleccion de movimientos en partidas de gin rummy a dos jugadores. Lo desarrolla Dennis Brutski y se publica el 30 de diciembre de 2026 en formato GGUF, cuantizado para ejecutarse en CPU de telefono movil mediante llama.cpp, dentro de la aplicacion "Gin Rummy vs Local AI".

El modelo no es un chatbot ni razona en texto: se emplea en modo de puntuacion (score mode), donde el prompt describe la posicion y enumera los movimientos legales con letras, y se juega la letra con mayor probabilidad en el siguiente token. El ajuste se realizo con LoRA sobre 200.000 posiciones generadas por un bot Teacher que evalua cada movimiento simulando 160 repartos.

Su relevancia es experimental: demuestra que un modelo de lenguaje de menos de mil millones de parametros puede aprender a jugar a un juego de cartas con informacion imperfecta, aunque su nivel es inferior al de una red neuronal pequena como gin-rummy-mlp y no supera al Teacher que lo genero. No hay datos publicados sobre arquitectura interna, contexto o idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5 0.8B; detalles no disponibles) |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (535 MB) y Q8_0 (812 MB) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo fusionado no publicado en este repo) |
| Tamano del repositorio | 1,3 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | no disponible |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5 0.8B, un transformer de 752 millones de parametros. Sobre ese modelo base se aplica un ajuste fino con LoRA mediante el script `train/train.py`, entrenado sobre las 200.000 posiciones del subconjunto `teacher-160` del dataset `gin-rummy-teacher-positions`. El objetivo de entrenamiento no es una respuesta textual unica, sino una distribucion sobre los movimientos legales calculada a partir del valor que asigna el Teacher a cada movimiento, de modo que el modelo aprende de la calidad relativa de todas las jugadas y no solo de la mejor.

El Teacher es un bot que evalua cada movimiento simulandolo sobre 160 repartos imaginados. Tras el entrenamiento, los pesos se fusionan, se convierten a GGUF y se cuantizan con llama.cpp en dos variantes (Q4_K_M y Q8_0). En inferencia no se genera texto: se evalua la probabilidad del siguiente token para las letras que identifican los movimientos legales y se elige la de mayor probabilidad, con el prompt corto `v2-short` del repositorio (sin texto de reglas). No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Seleccion de movimientos en gin rummy a dos jugadores en modo de puntuacion (score mode), eligiendo entre movimientos legales etiquetados como `A`, `B`, etc.
- Evaluacion de un prompt estructurado con la descripcion de la posicion y la lista de movimientos legales.
- Ejecucion local en CPU de dispositivos moviles mediante llama.cpp con cuantizaciones Q4_K_M y Q8_0.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Naturaleza conversacional declarada en las etiquetas del Hub, aunque no se documenta uso en chat.
- No genera razonamiento en texto ni explica por que elige un movimiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio y modo think: no disponibles o no documentados.

## Casos de uso

- Juego integrado en aplicacion movil: el modelo se ejecuta en la CPU del telefono a traves de llama.cpp con la cuantizacion Q4_K_M de 535 MB, seleccionando movimientos en partidas de gin rummy sin necesidad de conexion a internet ni GPU.
- Comparativa de bots en un mismo motor de juego: el repositorio permite enfrentar el modelo frente a bots Greedy o Teacher con `dart run bin/match.dart`, util para evaluar estrategias de seleccion de movimientos con un motor determinista y semillas fijas.
- Investigacion sobre aprendizaje de juegos de informacion imperfecta con modelos de lenguaje pequenos: sirve como linea base experimental para comparar un LLM de 0,8B con una red MLP especializada como gin-rummy-mlp.
- Estudio de destilacion de valor desde bots de busqueda: el modelo se entrena sobre distribuciones de valor calculadas por el Teacher, lo que permite analizar si un LLM pequeno aproxima la funcion de valor de un bot con busqueda.
- Evaluacion de cuantizacion en modelos pequenos: al publicarse dos variantes (Q4_K_M y Q8_0) se pueden comparar tasas de victoria y tamanos de fichero para medir el impacto de la cuantizacion en una tarea de decision discreta.
- Despliegue como endpoint compatible con la API del Hub para pruebas de integracion en aplicaciones cliente que resuelvan partidas de gin rummy mediante peticiones HTTP.
- Prototipo de juego de cartas con IA local en entornos sin GPU: el modelo cabe en 535 MB y funciona con llama.cpp en hardware modesto.

## Benchmarks y rendimiento

Resultados de partidas publicados en la model card:

| Oponente | Victorias del modelo | Partidas |
|---|---|---|
| Bot Greedy | 70,0 % [65,3–74,3] | 400 |
| Teacher (160 repartos) | 41,3 % [35,9–47,0] | 300 |
| Bot Greedy contra Qwen3.5 0.8B sin entrenar | 0 % | 100 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no hay datos publicados. El almacenamiento de los pesos cuantizados es de 535 MB (Q4_K_M) y 812 MB (Q8_0), por lo que en CPU la memoria necesaria sera del orden de esos tamanos mas el estado de ejecucion de llama.cpp.
- GPU recomendadas: no disponible. El caso de uso declarado es la CPU del telefono movil.
- Cabe en GPU de consumo: si, cualquier GPU con mas de aproximadamente 1 GB de VRAM libre; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (escritorio y movil) y la libreria Dart `llm_llamadart` del repositorio; el repo indica ejecucion en CPU movil. Otros runners (vLLM, Ollama, TGI) no estan documentados.
- Latencia y throughput: no disponibles. El propio autor senala que la red gin-rummy-mlp equivalente responde en un milisegundo, sin dar cifras para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gin Rummy Qwen3.5 0.8B (GGUF) | 752 M | no disponible | 70,0 % vs Greedy; 41,3 % vs Teacher | Apache-2.0 | Hugging Face, GGUF Q4_K_M y Q8_0 |
| dennis-brutski/gin-rummy-mlp | no disponible (red MLP pequena) | no disponible | Aproximadamente igual contra Greedy y algo mejor contra el Teacher, dentro del ruido; responde en un milisegundo | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base sin entrenar) | 752 M | no disponible | 0 % vs Greedy en 100 partidas | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros modelos especializados en gin rummy en la informacion proporcionada.

## Limitaciones y advertencias

- No es un chat y no razona: no puede explicar por que elige un movimiento, y solo funciona dentro del protocolo de prompt en modo de puntuacion con movimientos etiquetados por letras.
- Nivel de juego limitado: pierde con claridad frente al Teacher (41,3 % de victorias) y la red gin-rummy-mlp juega igual o algo mejor con un coste de inferencia mucho menor.
- Dependencia del prompt: el resultado depende del prompt corto `v2-short` generado por `llm/` en el repositorio; no se documenta su comportamiento con otros formatos de prompt.
- Riesgo de alucinacion: no aplica en el sentido habitual porque no se genera texto libre, pero el modelo puede asignar masa de probabilidad inconsistente a movimientos si el prompt se construye fuera del formato esperado.
- Sesgos conocidos y limitaciones de idioma o contexto: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo base, por lo que permite uso comercial con cumplimiento de atribucion; el codigo del repositorio es MIT.
- En produccion conviene fijar la version del prompt y la cuantizacion: no hay resultados publicados sobre la varianza de la tasa de victoria entre Q4_K_M y Q8_0.
- Proyecto experimental con 0 descargas y 1 like en el momento de la consulta, sin garantia de mantenimiento continuo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dennis-brutski/gin-rummy-qwen3.5-0.8b-gguf
- Modelo base Qwen3.5 0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Red MLP comparable: https://huggingface.co/dennis-brutski/gin-rummy-mlp
- Dataset de posiciones: https://huggingface.co/datasets/dennis-brutski/gin-rummy-teacher-positions
- Repositorio de la aplicacion: https://github.com/dennis-brutski/gin-rummy-vs-llm
- Instrucciones de entrenamiento: https://github.com/dennis-brutski/gin-rummy-vs-llm/blob/master/train/README.md
- Documentacion de entrenamiento: https://github.com/dennis-brutski/gin-rummy-vs-llm/tree/master/docs/training
