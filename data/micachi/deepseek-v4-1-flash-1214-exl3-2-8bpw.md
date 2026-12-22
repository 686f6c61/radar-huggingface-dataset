# micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion EXL3 de 2,8003 bits por peso (bpw) del checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario micachi. El modelo base es un transformer de arquitectura mixture-of-experts (MoE) de la familia DeepSeek-V4.1-Flash; esta version reduce el peso del checkpoint a 203,79 GB (189,80 GiB) mediante el cuantizador exllamav3 v1.5.4 con formato `dsq-1` y asignacion de bits por experto segun el plan `flash17` (47.900 tensores EXL3 y 906 tensores nativos).

Su relevancia practica es que hace viable servir el modelo base en un entorno de 2 x NVIDIA DGX Spark (GB10) con tensor parallelism TP = 2 sobre el motor Zig de TensorFold, algo imposible con el checkpoint original de 475,26 GiB. La receta de cuantizacion es reproducible y esta documentada paso a paso, incluyendo el conjunto de calibracion (1.279 secuencias, 1.219.780 tokens con mezcla de codigo, matematicas, tool calls, chat, prosa, web y multilingue).

La licencia declarada es MIT y el pipeline es text-generation. No se dispone de datos sobre numero de parametros, contexto, idiomas ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tags del modelo base; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,8003 bpw exactos (formato `dsq-1`), plan `flash17` por experto irregular: 47.900 tensores EXL3 + 906 tensores nativos; cuantizador exllamav3 v1.5.4 (`mul1`, `apply_out_scales=True`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria exllamav3); tamano final 203.793.765.028 bytes (203,79 GB / 189,80 GiB): capas 193,38 GB, `head-mtp` 7,59 GB, nativos 2,80 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 8108c1f477ea07125394e8be834696f6f9b13cfe) |
| Conjunto de calibracion | 1.279 secuencias / 1.219.780 tokens: 24% codigo, 24% matematicas/ciencia, 30% tool calls, 9% chat, 5% prosa, 4% web, 4% multilingue |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de la familia DeepSeek-V4.1-Flash. La informacion disponible no detalla el numero de capas, dimensiones, numero de expertos ni datos de entrenamiento del checkpoint original; solo se confirma la relacion de cuantizacion respecto a `deepseek-ai/DeepSeek-V4.1-Flash-1214`.

La cuantizacion se realiza con exllamav3 v1.5.4 mediante LDLQ y cuantizador trellis (`mul1`, `apply_out_scales=True`). La receta es de tipo layer-major: se ejecuta el forward de referencia (`engine/reference/model.py` de jayleaton/deepseek-v41-tensorfold-spark) capa por capa con `POSIX_FADV_DONTNEED` para mantenerse dentro de la memoria unificada de 128 GB de los DGX Spark, y se recolectan hessianas condicionadas en IEEE-FP32/FP64 para `head` y `mtp.0..2` (`DSpark`). El proceso soporta checkpoint/resume por capa, guardado de safetensors solapado con la cuantizacion de la capa siguiente y reparto dinamico de trabajo entre dos DGX Spark conectados por 200GbE y una tercera GPU auxiliar opcional (RTX 4070 Ti). El plan de bits por tensor se extrae del modelo jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw y se verifica contra el checkpoint 1214.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational), segun metadatos del modelo.
- Soporte de tool calling implicito: el conjunto de calibracion dedica un 30% a tool calls, lo que sugiere que el modelo base esta entrenado o ajustado para llamadas a herramientas.
- Razonamiento sobre codigo y matematicas: la calibracion incluye un 24% de codigo y un 24% de matematicas/ciencia, lo que indica que esas capacidades se han preservado prioritariamente durante la cuantizacion.
- Capacidades multilingues: el modelo base y la calibracion incluyen un 4% de datos multilingues; no se detallan los idiomas concretos.
- Cabecera MTP (`head-mtp`, `mtp.0..2`, `DSpark`) presente en el pack, lo que sugiere soporte de decodificacion especulativa o multi-token prediction en el formato EXL3.
- No hay informacion disponible sobre vision, audio, modo thinking ni agentes multi-paso explicitos.

## Casos de uso

- Servicio de inferencia en 2 x DGX Spark (GB10) con TP = 2: el pack de 189,80 GiB cabe en la memoria unificada de dos Spark y se sirve con el motor Zig de TensorFold, permitiendo ejecutar un modelo DeepSeek-V4.1-Flash en hardware de escritorio de gama alta sin GPU de datacenter.
- Generacion de codigo asistida en local: el 24% de codigo en la calibracion indica que la cuantizacion prioriza esta capacidad; el modelo puede integrarse en editores o pipelines de revision de codigo en infraestructura propia.
- Agentes con tool calling: el 30% de tool calls en la calibracion hace de este pack un candidato para asistentes que invocan funciones, APIs o herramientas en flujos de automatizacion.
- Razonamiento matematico y cientifico: el 24% de matematicas/ciencia sugiere uso en resolucion de problemas y analisis tecnico en entornos con requisitos de privacidad.
- Chat conversacional multi-turno en local: el pipeline conversational y el 9% de chat en la calibracion permiten desplegar un asistente conversacional sin salida a la nube.
- Reproduccion de cuantizaciones: el repositorio incluye scripts, Dockerfile y plan de bits para que otros equipos reproduzcan o adapten la receta a otros checkpoints de la familia DeepSeek-V4.1.
- Evaluacion comparativa de cuantizacion extrema: sirve como referencia para estudiar la perdida de calidad a 2,8 bpw en un MoE de gran tamano frente al checkpoint BF16/FP8/MXFP4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el pack EXL3 ocupa 203,79 GB (189,80 GiB) en disco; para servirlo se necesita al menos esa cantidad de memoria unificada o VRAM distribuida. El autor lo disena para 2 x NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) con TP = 2.
- GPU recomendadas: 2 x NVIDIA DGX Spark (GB10) con enlace 200GbE; opcionalmente una tercera GPU auxiliar (RTX 4070 Ti) para acelerar la cuantizacion, no necesariamente la inferencia.
- No cabe en una GPU de consumo individual (RTX 4090, 24 GB) ni en una unica GPU de datacenter de 80 GB sin offload masivo.
- Opciones de despliegue: motor Zig de TensorFold (jayleaton/deepseek-v41-tensorfold-spark) sobre 2 x DGX Spark; la libreria exllamav3 v1.5.4 es el formato de pesos. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Para servir solo el pack sin re-cuantizar, basta con descargar los ~204 GB del pack EXL3 y los dos shards de tablas Engram 1214 (~95 GiB cada uno) del checkpoint base, mas `config.json` y `model.safetensors.index.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible | no disponible | EXL3 2,8003 bpw, 203,79 GB | MIT | Hugging Face, 1.102 descargas, 4 likes |
| jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw | no disponible | no disponible | EXL3 2,8003 bpw (plan `flash17` original) | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | BF16 / FP8 (`F8_E4M3`) / MXFP4 (`I8` + `F8_E8M0`), 475,26 GiB | no disponible | Hugging Face, revision 8108c1f |

La comparativa con otros modelos de la misma categoria (por ejemplo, otras familias MoE de gran tamano) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,8003 bpw es extremadamente agresiva; no se han publicado evaluaciones de calidad frente al checkpoint base, por lo que la perdida de precision en tareas fuera de la mezcla de calibracion (codigo, matematicas, tool calls, chat, prosa, web, multilingue) es desconocida.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la documentacion disponible.
- La licencia MIT se declara en el pack cuantizado; no se especifica la licencia del checkpoint base deepseek-ai/DeepSeek-V4.1-Flash-1214, que conviene verificar antes de uso comercial.
- El despliegue esta orientado a 2 x DGX Spark con el motor Zig de TensorFold; no se documenta compatibilidad con stacks de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita la portabilidad.
- La receta requiere descargar el checkpoint base completo (475,26 GiB) para reproducir la cuantizacion, aunque para solo servir el pack basta con los dos shards Engram (~95 GiB cada uno).
- El autor advierte de que los scripts no descargan los pesos base automaticamente; solo el script de calibracion obtiene datasets de Hugging Face Datasets.
- El modelo se publico en diciembre de 2026 y cuenta con 1.102 descargas y 4 likes, por lo que la validacion comunitaria es todavia limitada.

## Enlaces

- Pack cuantizado en Hugging Face: https://huggingface.co/micachi/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta y plan de bits de referencia (jayleaton): https://huggingface.co/jayleaton/DeepSeek-V4.1-Flash-1017-EXL3-2.8bpw
- Repositorio de serving TensorFold para 2 x DGX Spark: https://github.com/jayleaton/deepseek-v41-tensorfold-spark
- Cuantizador exllamav3: https://github.com/turboderp-org/exllamav3
- README en japones del pack: README.ja.md (en el mismo repositorio de Hugging Face)
