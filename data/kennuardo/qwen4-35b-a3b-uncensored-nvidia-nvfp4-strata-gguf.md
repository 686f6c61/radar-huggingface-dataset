# kennuardo/Qwen4-35B-A3B-Uncensored-NVIDIA-NVFP4-Strata-GGUF

## Resumen

`kennuardo/Qwen4-35B-A3B-Uncensored-NVIDIA-NVFP4-Strata-GGUF` es un repositorio de pesos cuantizados alojado en Hugging Face por el usuario kennuardo. El nombre indica que se trata de una variante del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token segun la nomenclatura "35B-A3B". El sufijo "Uncensored" sugiere que se ha aplicado un proceso de eliminacion o relajacion de los filtros de rechazo del modelo base, "NVIDIA-NVFP4" hace referencia a una cuantizacion en formato FP4 de NVIDIA, y "Strata-GGUF" indica que los pesos se distribuyen en formato GGUF, probablemente en capas o ficheros segmentados.

El repositorio no incluye model card tecnica (la unica informacion en el README es la declaracion de licencia `apache-2.0`), no tiene descargas ni likes registrados y no declara idiomas soportados ni pipeline. Esto lo convierte en una publicacion practicamente sin documentacion ni validacion comunitaria, por lo que cualquier dato tecnico detallado debe tratarse con cautela.

La relevancia de este tipo de repositorios radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo o en GPUs NVIDIA con soporte FP4 (como Blackwell), reduciendo el uso de memoria respecto a los pesos originales en BF16. Sin embargo, al tratarse de una cuantizacion agresiva combinada con un ajuste "uncensored", el rendimiento real y la fidelidad respecto al modelo base no estan verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre "35B-A3B"); detalles no disponibles |
| Parametros totales | 35.000 millones (inferido del nombre; no confirmado en la model card) |
| Parametros activos | 3.000 millones (inferido del nombre "A3B"; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato FP4 de NVIDIA) y GGUF (según el nombre del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (y presumiblemente NVFP4 en el proceso de cuantizacion) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la model card proporcionada. El nombre del repositorio sugiere una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos, pero no hay confirmacion documental. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

El proceso de cuantizacion a NVFP4 y GGUF es el unico elemento tecnico verificable a partir del nombre. NVFP4 es un formato de punto flotante de 4 bits introducido por NVIDIA para acelerar la inferencia en GPUs Blackwell, mientras que GGUF es el formato de llama.cpp para ejecucion en CPU y GPU con distintos niveles de cuantizacion. La combinacion de ambos sufijos sugiere que el autor ha publicado pesos en GGUF derivados o compatibles con un proceso de cuantizacion NVFP4, pero no se detalla el esquema exacto (por ejemplo, si es Q4_0, Q4_K_M u otro).

## Capacidades

- Generacion de texto: capacidad basica esperada de un modelo de lenguaje de esta familia, no verificada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking" o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Comportamiento "uncensored": el nombre indica que se ha reducido o eliminado el rechazo ante ciertas solicitudes, pero no hay documentacion sobre el metodo ni sobre el impacto en la calidad.

## Casos de uso

- Ejecucion local en GPU NVIDIA Blackwell: el formato NVFP4 esta disenado para aprovechar las unidades de punto flotante de 4 bits de estas GPUs, lo que permitiria desplegar un MoE de 35B en memoria reducida. No obstante, al no haber documentacion ni benchmarks, el caso de uso es hipotetico.
- Inferencia en CPU o GPU de consumo mediante GGUF: el formato GGUF permite ejecutar el modelo con llama.cpp u Ollama en equipos sin GPU de datacenter, aunque el rendimiento real no esta verificado.
- Experimentacion con modelos "uncensored": investigadores que estudian el impacto de eliminar filtros de seguridad podrian usar este repositorio como punto de partida, siempre que asuman la falta de documentacion y de evaluacion.
- Prototipado de aplicaciones de chat: un MoE de 35B con 3B activos podria ofrecer un equilibrio entre calidad y coste de inferencia en entornos de desarrollo, pero sin benchmarks no se puede confirmar.
- Fine-tuning posterior: los pesos GGUF no son adecuados para fine-tuning directo; seria necesario disponer de los pesos originales en safetensors, que no se incluyen en este repositorio.
- Evaluacion comparativa de cuantizaciones: el repositorio podria servir para comparar la calidad de NVFP4 frente a otras cuantizaciones del mismo modelo base, aunque no se aportan datos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Como referencia teorica, un MoE de 35B en FP4 ocuparia aproximadamente 17,5 GB solo en pesos (35.000 millones x 4 bits / 8), mas overhead de contexto y activaciones; en GGUF Q4 el orden de magnitud seria similar. Estas cifras son estimaciones basadas en el nombre y no estan confirmadas.
- GPU recomendadas: NVIDIA Blackwell (serie B100/B200/RTX 50) para aprovechar NVFP4; GPUs con >=24 GB de VRAM para GGUF Q4.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) o RTX 5090 con cuantizacion Q4, pero no verificado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; para NVFP4 se requeriria soporte especifico de NVIDIA (TensorRT-LLM o similar), no documentado en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kennuardo/Qwen4-35B-A3B-Uncensored-NVIDIA-NVFP4-Strata-GGUF | 35B totales / 3B activos (inferido) | no disponible | apache-2.0 | Hugging Face, sin descargas ni likes |
| Modelo base Qwen4-35B-A3B (si existe) | 35B / 3B (segun nomenclatura) | no disponible | no disponible | no disponible en la informacion proporcionada |
| Otras cuantizaciones GGUF del mismo modelo base | 35B / 3B | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas. La falta de model card, benchmarks y descargas impide establecer comparaciones fiables.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, entrenamiento, contexto ni idiomas.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- La cuantizacion NVFP4 es agresiva (4 bits) y puede degradar la calidad respecto a los pesos originales en BF16; no se aportan evaluaciones.
- El sufijo "Uncensored" implica que el modelo puede generar contenido que el modelo base rechazaria; esto conlleva riesgos de seguridad y de cumplimiento normativo en produccion.
- Licencia apache-2.0 declarada, pero al ser una modificacion de un modelo base, podrian aplicarse restricciones adicionales de la licencia original de Qwen que no se detallan.
- No se especifica si los pesos GGUF son compatibles con las versiones actuales de llama.cpp u Ollama.
- Riesgo de alucinacion y sesgos: no evaluado.
- El repositorio fue creado y actualizado en la misma fecha (2026-12-18), lo que sugiere una publicacion sin mantenimiento posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-Uncensored-NVIDIA-NVFP4-Strata-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
