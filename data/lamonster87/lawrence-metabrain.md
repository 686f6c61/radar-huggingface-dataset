# lamonster87/lawrence-metabrain

## Resumen

Lawrence Meta-Brain (`lawrence_brain.pt`) es una red neuronal de valor y ganancia de 5.825 parametros, implementada como un perceptron multicapa de tres capas en PyTorch. No es un modelo de lenguaje generativo: actua como coordinador de aprendizaje por refuerzo dentro del cluster de investigacion autonoma SideQuestAI Lawrence 4-Brain, donde puntua directivas de investigacion candidatas, resuelve tensiones entre dominios y enruta tareas entre ScienceBot (8B), MathWhiz (probador de teoremas) y CodeBot (8B).

El problema que aborda es el enrutamiento y la priorizacion de tareas de investigacion cientifica en un sistema multi-agente local. El modelo consume vectores de 24 dimensiones que representan el estado de una directiva de investigacion y devuelve un escalar de valor o ganancia estimada, que se usa para ordenar y seleccionar acciones. Se entrena de forma online con experiencia replay sobre episodios de investigacion resueltos (mas de 2.386 decisiones y 931 actualizaciones de gradiente segun la model card).

Su relevancia ahora es acotada pero especifica: el repositorio pesa 0.0 GB y los pesos ocupan 30 KB, lo que permite ejecutarlo en CPU sin dependencias de aceleracion. El modelo forma parte de un ecosistema de cuatro repositorios del mismo autor, todos publicados bajo licencia Apache 2.0, y su utilidad real depende de disponer de ese cluster completo y de un entorno de inferencia que genere las representaciones de entrada de 24 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de tres capas en PyTorch (24 -> 64 -> 64 -> 1), red de valor de aprendizaje por refuerzo |
| Parametros totales | 5.825 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el checkpoint original es `state_dict` de PyTorch en FP32 |
| Idiomas soportados | no disponible; el modelo no procesa texto directamente |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`, 30 KB) |

## Arquitectura y entrenamiento

La red es un perceptron multicapa con tres tensores de pesos: `fc1` (`nn.Linear(24, 64)`), `fc2` (`nn.Linear(64, 64)`) y `head` (`nn.Linear(64, 1)`), con activaciones ReLU en las dos primeras capas. El numero total de parametros declarado, 5.825, coincide con el computo exacto de estas dimensiones. Se carga mediante `torch.load` con `weights_only=True` y `map_location="cpu"`, lo que indica un modelo pensado para ejecutarse en CPU y sin componentes exotimos en el checkpoint.

El regimen de entrenamiento es aprendizaje por refuerzo con experiencia replay (online experience-replay) sobre episodios de investigacion ya resueltos. Segun la model card, se han acumulado mas de 2.386 decisiones y mas de 931 actualizaciones de gradiente. El modelo coordinado mantiene un modelo del mundo en forma de datos, no de pesos: 7.554 principios cientificos, 1.014 ecuaciones del sistema Rosetta y 274 lecciones de libro de texto, mas 279 visualizaciones verificadas. No se detalla en la informacion disponible si se uso RLHF, DPO, PPO u otra variante de optimizacion, ni la composicion exacta del dataset de episodios.

## Capacidades

- Prediccion de valor o ganancia a partir de un vector de estado de 24 dimensiones.
- Puntuacion de directivas de investigacion candidatas para priorizar su ejecucion.
- Resolucion de tensiones entre dominios al comparar candidatos incompatibles o en conflicto.
- Enrutamiento de tareas entre los agentes especializados del cluster (ScienceBot, MathWhiz, CodeBot).
- Actualizacion incremental en bucle online con experiencia replay.
- Ejecucion en CPU sin GPU, por su tamano de 5.825 parametros.
- No genera texto, no soporta tool calling ni function calling directo, no tiene modo de razonamiento extendido ni capacidades de vision o audio.

## Casos de uso

- Priorizacion de hipotesis en un pipeline de descubrimiento cientifico: el modelo recibe un vector de 24 features por cada directiva candidata generada por ScienceBot y devuelve una puntuacion de ganancia que ordena la cola de experimentacion. Es adecuado porque la red fue entrenada precisamente sobre decisiones de investigacion resueltas.
- Enrutamiento multi-agente en un cluster local: a partir del estado de la tarea, el modelo decide si conviene enviarla a ScienceBot (8B), MathWhiz (probador de teoremas) o CodeBot (8B), reduciendo el coste de invocar un modelo grande de forma innecesaria.
- Resolucion de conflictos entre dominios: cuando dos ramas de investigacion proponen objetivos contradictorios, el modelo compara sus puntuaciones de valor y resuelve la tension antes de lanzar la siguiente iteracion.
- Agente de refuerzo en entornos de simulacion cientifica: la red encaja como funcion de valor aproximada en un bucle de RL con estado de 24 dimensiones, entrenada con replay para acelerar la convergencia de un planificador de experimentos.
- Filtrado previo de directivas en un coste de latencia casi nulo: al ejecutarse en CPU y con 5.825 parametros, sirve como primer filtro barato antes de invocar los modelos 8B, reduciendo el numero de llamadas a modelos generativos.
- Prototipado y evaluacion de arquitecturas de coordinacion: el codigo de carga y la arquitectura son explicitos (tres capas, ReLU), lo que lo hace util como pieza base reproducible para comparar estrategias de enrutamiento en investigacion.
- Monitorizacion de telemetria en `sidequestai.org`: el modelo participa en la generacion de las directivas que alimentan el panel de telemetria publico, de modo que sus predicciones se pueden contrastar con el estado real del cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K ni equivalentes) y, al tratarse de una red de valor de 5.825 parametros, no aplica la comparacion estandar de benchmarks de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (5.825 parametros), por lo que no requiere GPU.
- GPU recomendadas: ninguna; ejecucion en CPU con PyTorch estandar. Cualquier GPU con CUDA es soportada por `map_location`, pero aporta ventaja despreciable.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores o entornos sin aceleracion.
- Opciones de despliegue: carga nativa con PyTorch (`torch.load` con `weights_only=True`); no hay pesos GGUF, ONNX ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamano de la red, la inferencia por vector es del orden de microsegundos en CPU, con el cuello de botella en la generacion de las 24 features de entrada y en las llamadas a los modelos especializados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lawrence Meta-Brain (`lamonster87/lawrence-metabrain`) | 5.825 (MLP de valor RL) | no aplica | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| ScienceBot 8B (`lamonster87/sciencebot-8b-gguf`) | 8.000 millones | no disponible | no disponible | no disponible en la informacion | GGUF Q4_K_M, 5.03 GB |
| CodeBot 8B (`lamonster87/codebot-8b-gguf`) | 8.000 millones | no disponible | no disponible | no disponible en la informacion | GGUF Q4_K_M, 4.68 GB |
| MathWhiz / MathBot (`lamonster87/mathwhiz-prover`) | 1.500 millones (prover destilado) + FourMindBrain | no disponible | no disponible | no disponible en la informacion | PyTorch `.pt` + GGUF 1.5B |

La comparacion con alternativas de la misma categoria (redes de valor ligeras para enrutamiento multi-agente) no esta disponible en la informacion proporcionada. Los tres modelos de la tabla son los agentes especializados con los que el Meta-Brain se coordina, no sustitutos directos.

## Limitaciones y advertencias

- El modelo no genera texto: carece de tokenizador y de interfaz de prompt. Solo se puede usar si el integrador construye externamente el vector de 24 dimensiones que espera la red.
- El repositorio pesa 0.0 GB y el checkpoint 30 KB; el modelo no es autosuficiente y su funcion depende de los otros tres repositorios del cluster y de la telemetria de `sidequestai.org`.
- Riesgo de alucinacion: no aplica en el sentido clasico, pero si existe riesgo de sobrevalorar directivas cuando las 24 features de entrada estan fuera de la distribucion de entrenamiento (solo 2.386 decisiones registradas).
- Sesgos conocidos: el entrenamiento se basa en los episodios resueltos del propio cluster, por lo que hereda la distribucion de temas del dataset interno del autor; no se ha documentado ningun analisis de sesgo.
- No hay informacion sobre soporte multilingue ni sobre el tratamiento de entradas en idiomas distintos del usado durante el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y aviso de licencia; no se declaran restricciones adicionales, pero el autor no publica terminos especificos para el ecosistema completo.
- Caveat para produccion: no hay resultados de benchmarks ni evaluaciones independientes, y el numero de descargas y likes es 0; conviene tratar el modelo como prototipo experimental y no como componente validado.
- El uso de `weights_only=True` en `torch.load` es recomendable para evitar ejecucion de codigo arbitrario al cargar checkpoints de terceros.

## Enlaces

- Repositorio del modelo: https://huggingface.co/lamonster87/lawrence-metabrain
- Pesos (`lawrence_brain.pt`): https://huggingface.co/lamonster87/lawrence-metabrain/resolve/main/lawrence_brain.pt
- Telemetria y despachos del cluster: https://sidequestai.org
- Estadisticas en vivo: https://sidequestai.org/stats.json
- ScienceBot 8B (GGUF): https://huggingface.co/lamonster87/sciencebot-8b-gguf
- CodeBot 8B (GGUF): https://huggingface.co/lamonster87/codebot-8b-gguf
- MathWhiz Prover: https://huggingface.co/lamonster87/mathwhiz-prover
- ScienceBot 4B (GGUF): https://huggingface.co/lamonster87/sciencebot-4b-gguf
