# chuurbz/Qwen4-35B-A3B-REAP128-IQ3_XXS

## Resumen

Qwen4-35B-A3B-REAP128-IQ3_XXS es una variante podada y cuantizada del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. El autor de esta ficha, chuurbz, ha aplicado una poda de expertos mediante la tecnica REAP (Retrieval Expert Pruning), reduciendo la arquitectura de 256 a 128 expertos por capa, y ha publicado el resultado en formato GGUF con cuantizacion IQ3_XXS para minimizar el uso de memoria.

El modelo conserva los 39.857.162.112 parametros totales del checkpoint original (el podado afecta a la seleccion de expertos, no al recuento de parametros declarado en safetensors), pero descarta la mitad de los expertos de cada una de las 41 capas del transformer. El resultado se distribuye en dos shards GGUF de aproximadamente 9,2 GB y 21,8 GB, lo que lo hace desplegable en hardware de consumo con suficiente memoria unificada o VRAM.

La relevancia de esta ficha radica en que combina tres tecnicas de compresion agresivas (poda de expertos, cuantizacion de muy bajo bit y empaquetado GGUF) sobre un modelo MoE de gran tamano, un enfoque que interesa a quienes necesitan ejecutar modelos de razonamiento y codigo en equipos locales. No obstante, la informacion publicada por el autor es escasa: no hay model card del modelo base, ni benchmarks, ni licencia declarada, lo que limita la evaluacion rigurosa del resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 41 capas, podado de 256 a 128 expertos por capa |
| Parametros totales | 39.857.162.112 (segun safetensors del modelo base) |
| Parametros activos | no disponible (el modelo base se denomina A3B, lo que sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (GGUF, muy bajo bit), dividido en 2 shards |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (2 shards: ~9,2 GB + ~21,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 41 capas y 256 expertos por capa, del que se han retenido los 128 expertos mas importantes segun una puntuacion de saliencia REAP. La poda se realizo directamente sobre el fichero GGUF a nivel de byte: los tensores de expertos cuantizados se reformaron, se cortaron a lo largo de la dimension de expertos y se reescribieron sin recuantizar, preservando la cuantizacion IQ3_XXS original. Tambien se podaron los pesos del router correspondientes a los expertos eliminados.

La puntuacion de saliencia se calculo con una aproximacion basada en frecuencia de tokens sobre un corpus de calibracion que cubre codigo, matematicas, razonamiento, herramientas y documentacion. En concreto, el autor calcula `router_entropy * token_frequency` en lugar de una pasada forward completa de REAP, porque el modelo GGUF de 14 GB no cabia en la memoria unificada de 16 GB de su M1 Mac. El autor afirma que este proxy correlaciona bien con las puntuaciones REAP reales, pero no aporta datos cuantitativos que lo respalden. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento y matematicas: el corpus de calibracion de la poda incluye dominios de razonamiento y matematicas, lo que sugiere que el modelo fue evaluado en esas areas, aunque no se publican resultados.
- Generacion de codigo: el corpus de calibracion incluye codigo, y el modelo base Qwen4 esta orientado a tareas de programacion.
- Uso de herramientas (tool calling / function calling): el corpus de calibracion incluye herramientas, lo que indica que el modelo base soporta este tipo de tareas.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local en equipos con memoria unificada: el modelo cabe en un Mac con 32 GB o mas de memoria unificada gracias a la cuantizacion IQ3_XXS y al podado de expertos, lo que permite ejecutar un MoE de ~40B parametros en hardware de consumo.
- Asistente de codigo en el editor: la cuantizacion de bajo bit y el soporte de llama-cpp-python permiten integrar el modelo en plugins de IDE o servidores locales de autocompletado sin depender de la nube.
- Prototipado de agentes con tool calling: el modelo base soporta function calling, y el formato GGUF es compatible con endpoints OpenAI a traves de llama-cpp-python, lo que facilita montar un servidor local de agentes.
- Razonamiento y matematicas en entornos con recursos limitados: el corpus de calibracion cubre estos dominios, por lo que el modelo puede usarse para resolver problemas paso a paso en estaciones de trabajo sin GPU dedicada.
- Investigacion sobre poda de expertos: el modelo sirve como caso de estudio reproducible de la tecnica REAP aplicada a GGUF, con las herramientas `log_reap_scores.py` y `prune_gguf_reap.py` publicadas por el autor.
- Despliegue en entornos air-gapped: al ser un fichero GGUF autocontenido y ejecutable con llama.cpp, puede desplegarse en sistemas sin acceso a internet para tareas de procesamiento de documentacion y generacion de texto.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de IQ3_XXS frente a cuantizaciones mayores del mismo modelo base en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 31,0 GB en total, con shards de ~9,2 GB y ~21,8 GB; se necesita al menos esa cantidad de memoria para cargar el modelo completo, mas overhead del runtime.
- El autor genero el modelo en un M1 Mac con 16 GB de memoria unificada, pero solo para el proceso de poda, no para inferencia completa.
- GPU recomendadas: no disponible en la informacion. Por tamano, cabria en GPUs con 32 GB o mas de VRAM (A100 40 GB, H100, RTX 5090 si dispone de 32 GB), aunque no hay confirmacion del autor.
- GPU de consumo: probablemente no cabe en RTX 4090 (24 GB) sin offloading parcial a RAM del sistema.
- Opciones de despliegue: llama-cpp-python (libreria declarada), llama.cpp, y servidores compatibles con endpoints OpenAI a traves de llama-cpp-python. Ollama y vLLM no estan confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP128-IQ3_XXS | 39,86B | 128/capa (podado) | no disponible | IQ3_XXS GGUF | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~40B | 256/capa | no disponible | safetensors | no disponible | Hugging Face (referenciado) |
| Otras variantes GGUF del mismo base | no disponible | 256/capa | no disponible | diversas | no disponible | no disponible |

No se dispone de datos de rendimiento ni de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La poda de expertos puede degradar la calidad en dominios poco representados en el corpus de calibracion; el autor no publica evaluaciones que cuantifiquen esa perdida.
- La puntuacion de saliencia es una aproximacion por frecuencia de tokens, no una pasada forward completa de REAP, lo que introduce incertidumbre sobre la seleccion optima de expertos.
- La cuantizacion IQ3_XXS es de muy bajo bit y puede producir perdida adicional de precision en tareas de razonamiento y matematicas.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen4-35B-A3B.
- No se especifican los idiomas soportados ni la longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en esta ficha.
- El proceso de poda se realizo en hardware limitado (M1 con 16 GB), lo que puede haber condicionado la calidad del resultado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chuurbz/Qwen4-35B-A3B-REAP128-IQ3_XXS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de puntuacion REAP: `log_reap_scores.py` (enlace no disponible en la informacion)
- Herramienta de poda GGUF: `prune_gguf_reap.py` (enlace no disponible en la informacion)
