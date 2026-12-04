# alibayram/luciole-1b-compare-gguf

## Resumen

Luciole 1B compare GGUF es un repositorio de pesos cuantizados en formato GGUF Q8_0 derivados del modelo base OpenLLM-France/Luciole-1B-Instruct-1.1, un transformer decoder-only de aproximadamente 1.580 millones de parametros (1.581.453.312 exactos) entrenado principalmente para frances e ingles. El autor, alibayram, publica tres variantes que comparten arquitectura y solo difieren en si llevan fusionado un adaptador LoRA orientado a planificacion de rutas a pie con uso de herramientas (tool use): el modelo sin adaptador, uno con el adaptador `r16-v1` (tres epocas) y otro con `r16-v3-notes-lr25e6` (una epoca).

El interes del repositorio no es tanto el modelo en si como el ejercicio de reproducibilidad y evaluacion comparativa: los tres ficheros se construyeron con el mismo pipeline (decuantizacion a bf16, fusion opcional del adaptador, conversion a Q8_0 con llama.cpp en el commit `9c003a97`), de modo que el adaptador es la unica variable. El autor documenta ademas una limitacion relevante del proceso: llama.cpp no puede convertir el tokenizer de Luciole, por lo que el tokenizer y los metadatos de arquitectura se copiaron del GGUF oficial de OpenLLM-France, lo que aproxima el tokenizer original.

La relevancia actual es doble: por un lado, ofrece una version ejecutable en Ollama estandar (runner de llama.cpp) de un modelo pequeno y multilingue con licencia Apache 2.0; por otro, documenta con honestidad que la recuantizacion y el tokenizer aproximado alteran las salidas greedy y, por tanto, los resultados de evaluacion, algo que cualquier equipo que convierta modelos a GGUF deberia tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura de Luciole 1B; metadatos copiados del GGUF oficial de OpenLLM-France) |
| Parametros totales | 1.581.453.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico formato publicado en el repo) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros Q8_0); el modelo base en safetensors y pesos MLX 8-bit |

## Arquitectura y entrenamiento

El modelo subyacente es Luciole-1B-Instruct-1.1 de OpenLLM-France, un transformer decoder-only denso de unos 1.580 millones de parametros. Los ficheros de este repositorio no reentrenan el modelo: parten de los pesos MLX 8-bit de `alibayram/Luciole-1B-Instruct-1.1-mlx-8bit` (sha256 de `model.safetensors` `a71e2ca4…`), fusionan opcionalmente un adaptador LoRA y decuantizan a bf16 para convertir a Q8_0 con llama.cpp. Los adaptadores proceden de `alibayram/luciole-1b-distill-v2`: `r16-v1/adapters.safetensors` (sha256 `0e744641…`, tres epocas) y `r16-v3-notes-lr25e6/0002197_adapters.safetensors` (sha256 `312443ef…`, una epoca), ambos entrenados sobre los pesos MLX 8-bit para la tarea de planificar rutas a pie con herramientas.

La innovacion tecnica destacable no esta en la arquitectura sino en el proceso de conversion y en su documentacion: el tokenizer de Luciole no es convertible por llama.cpp, de modo que se copiaron tokenizer y metadatos de arquitectura del GGUF oficial `Luciole-1B-Instruct-1.1-Q8_0.gguf` de OpenLLM-France, y `output.weight` es una copia exacta de la tabla de embeddings, igual que en ese fichero. El autor indica que dos construcciones independientes del fichero v1 en dos Mac distintos produjeron el mismo sha256 (`8ed1c8f8…`), lo que respalda la reproducibilidad del pipeline. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en frances e ingles, con plantilla de chat propia (debe usarse la del `luciole-1b.Modelfile` del Space).
- Uso de herramientas (tool calling): los adaptadores v1 y v3 estan entrenados para emitir llamadas a herramientas en el escenario de planificacion de rutas a pie; el modelo sin adaptador tambien intenta emitir llamadas, aunque con JSON incompleto en la mayoria de los casos.
- Razonamiento multi-paso orientado a planificacion: seleccion de herramientas y argumentos para tareas de itinerario.
- Capacidades multilingues limitadas a frances e ingles segun los metadatos de la model card.
- No se documentan capacidades de vision, audio, modo thinking explicito ni function calling generico fuera del dominio de entrenamiento de los adaptadores.

## Casos de uso

- Prototipado de agentes de planificacion de rutas: el fichero v1, con el adaptador fusionado, esta entrenado especificamente para emitir llamadas a herramientas de mapas y planificacion de caminatas; sirve para validar un bucle agente-motor en local antes de invertir en un modelo mayor.
- Evaluacion de pipelines de cuantizacion: al publicar tres variantes construidas de forma identica salvo el adaptador, el repositorio permite medir cuanto afecta la fusion de LoRA y la recuantizacion Q8_0 a las salidas greedy en un runner de llama.cpp.
- Despliegue ligero en Ollama: los ficheros se instalan en un Ollama estandar (probado con la version 0.40.18), lo que facilita probar un asistente conversacional frances/ingles en maquinas sin GPU dedicada.
- Asistente conversacional en frances para entornos con recursos limitados: con 1.580 millones de parametros y cuantizacion Q8_0, el modelo cabe en equipos de gama consumer y puede servir de base para demos internas en francais.
- Comparacion de adaptadores en investigacion: los ficheros v1 y v3 permiten estudiar el efecto del numero de epocas de un LoRA (tres frente a una) sobre la tasa de exito y la tasa de falsos positivos en tareas con herramientas.
- Docencia y reproducibilidad: el script `build_gguf.py` del Space y los hashes documentados permiten reproducir la conversion paso a paso como ejercicio de ingenieria de modelos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las evaluaciones del propio autor sobre las 106 tareas de entrenamiento del Space (semilla 0, datos de mapa congelados, una ejecucion por tarea, Ollama 0.40.18 estandar, 26 de noviembre de 2026) y sobre las 40 tareas de desarrollo con pesos MLX. No son benchmarks estandar (MMLU, HumanEval, GSM8K) y no se han publicado resultados de esos benchmarks en la informacion disponible.

| Variante | Tareas superadas (106, Ollama estandar) | Falsos SUCCESS declarados | Tareas superadas (40 dev, pesos MLX) |
|---|---|---|---|
| Sin adaptador (Q8_0) | 0 | 0 | 0 |
| v1 (r16-v1, 3 epocas) | 35 | 43 | 14 |
| v3-notes (r16-v3-notes-lr25e6, 1 epoca) | 5 | 84 | 24 |

El autor advierte que, con los pesos MLX, el tokenizer propio y un Ollama parcheado, los resultados cambian (9, 0 y 0 tareas superadas respectivamente en las 106 tareas), y que una sola semilla no permite ordenar modelos separados por pocas tareas. Ademas, en 69 de sus 106 ejecuciones el fichero sin adaptador escribio llamadas a herramientas con argumentos JSON incompletos que Ollama rechaza con HTTP 500.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0 y 1.580 millones de parametros, el peso ocupa aproximadamente 1,6 GB; sumando overhead de contexto y runtime, el consumo tipico se situa en torno a 2-3 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente toda la gama actual, y en Apple Silicon mediante los pesos MLX del modelo base.
- Opciones de despliegue: Ollama estandar (probado con 0.40.18), llama.cpp (commit de referencia `9c003a97`) y cualquier runtime compatible con GGUF; el modelo base tambien esta disponible en MLX 8-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Luciole 1B compare GGUF (este repo) | 1.581 M | no disponible | fr, en | Apache 2.0 | GGUF Q8_0 | Variantes con y sin LoRA de planificacion con herramientas |
| OpenLLM-France/Luciole-1B-Instruct-1.1 | 1.581 M | no disponible | fr, en | Apache 2.0 | safetensors, GGUF oficial | Modelo base sin adaptadores; tokenizer original |
| alibayram/Luciole-1B-Instruct-1.1-mlx-8bit | 1.581 M | no disponible | fr, en | Apache 2.0 | MLX 8-bit | Pesos de partida para los adaptadores; orientado a Apple Silicon |

No se dispone en la informacion proporcionada de datos de benchmarks estandar que permitan comparar el rendimiento con modelos de otros autores del mismo tamano.

## Limitaciones y advertencias

- El tokenizer y los metadatos de arquitectura son aproximados: se copiaron del GGUF oficial de OpenLLM-France porque llama.cpp no puede convertir el tokenizer de Luciole, lo que altera las salidas greedy tras unos pocos tokens.
- La recuantizacion a Q8_0 modifica los resultados respecto a los pesos MLX originales; el autor lo documenta explicitamente y desaconseja tratar estos ficheros como equivalentes a los evaluados con MLX.
- Tasa elevada de falsos positivos: el fichero v1 declaro SUCCESS en 43 de 106 tareas no superadas y el v3-notes en 84, lo que lo hace poco fiable como sistema autonomo sin verificacion externa.
- El modelo sin adaptador genera JSON incompleto en la mayoria de las llamadas a herramientas (69 de 106 ejecuciones), rechazadas por Ollama con HTTP 500.
- Los adaptadores estan entrenados para un dominio muy concreto (planificacion de rutas a pie con herramientas); no hay evidencia de buen rendimiento en tool calling generico.
- Idiomas limitados a frances e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones de sesgo ni de factualidad; al ser un modelo de 1B, la tasa de alucinacion en conocimiento factual es previsiblemente alta.
- Evaluacion con una sola semilla: el autor advierte que no permite ordenar modelos separados por pocas tareas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento de los adaptadores antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alibayram/luciole-1b-compare-gguf
- Space de comparacion: https://huggingface.co/spaces/alibayram/luciole-1b-compare
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- GGUF oficial del modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1-Q8_0.gguf
- Pesos MLX 8-bit: https://huggingface.co/alibayram/Luciole-1B-Instruct-1.1-mlx-8bit
- Adaptadores LoRA: https://huggingface.co/alibayram/luciole-1b-distill-v2
