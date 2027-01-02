# nabshah/Gemma-4-26B-A4B-it-GGUF-7.5G

## Resumen

Gemma-4-26B-A4B-it-GGUF-7.5G es una cuantizacion GGUF ultrac compacta (7,51 GiB, 2,35 bits por peso) del modelo instructivo google/gemma-4-26B-A4B-it, publicada por el usuario nabshah. El modelo base es una arquitectura MoE (mixture of experts) con aproximadamente 27.357.983.006 parametros totales segun los metadatos del Hub, de los que A4B indica unos 4.000 millones activos por token. El objetivo de esta publicacion es permitir la inferencia del modelo en llama.cpp estandar, sin kernels personalizados ni forks, en equipos con 12-16 GB de memoria unificada (Macs Apple Silicon) o GPUs de 12 GB.

La relevancia de esta ficha reside en el perfil de compresion agresivo: el autor declara una reduccion de 1,47 GiB y un 16 % menos de divergencia KL que la cuantizacion IQ2_XXS estandar, manteniendo el formato GGUF compatible con llama.cpp. Se distribuye bajo licencia Gemma del modelo base, por lo que su uso comercial queda sujeto a los terminos de dicha licencia.

Nota: la mayor parte de los detalles del modelo base (contexto, idiomas, datos de entrenamiento) no estan disponibles en la informacion proporcionada, ya que la model card de esta publicacion de cuantizacion no los incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun etiqueta moe y nomenclatura A4B del modelo base; detalles no disponibles |
| Parametros totales | 27.357.983.006 (metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; la nomenclatura A4B sugiere ~4.000 millones activos por token |
| Longitud de contexto | No disponible en la model card; el ejemplo usa -c 8192 |
| Tipos de cuantizacion | GGUF de 2,35 bpw (7,51 GiB); cuantizacion con imatrix |
| Idiomas soportados | No disponibles |
| Licencia | gemma (licencia del modelo base google/gemma-4-26B-A4B-it) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es una arquitectura de mezcla de expertos (MoE), tal como indican la etiqueta `moe` y la denominacion A4B (activacion de aproximadamente 4.000 millones de parametros). Esta cuantizacion GGUF-7.5G realiza una compresion a 2,35 bits por peso mediante cuantizacion con matriz de importancia (imatrix), orientada a preservar las capacidades del modelo al reducir drasticamente el tamano.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo base, numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas especificas. La unica informacion de entrenamiento o calibracion disponible es la relativa a la cuantizacion: el autor reporta mediante QuantMark (dominio `fast_core`, 72.877 tokens) una divergencia KL macro de 0,3150, una fidelidad del 72,98 % y un Top-1 del 79,09 %.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y tareas agenticas: el autor reporta un 84,67 % en el dominio `reasoning` (con 90,0 % Top-1) y un 87,83 % en el dominio `agentic` segun QuantMark.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible de forma explicita; la denominacion "agentic" y el modelo base instructivo sugieren soporte de agentes, pero no se confirma en la model card.
- Modo de pensamiento / vision / audio: no disponible.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` del Hub.

## Casos de uso

- Inferencia local en Macs Apple Silicon de 12-16 GB: el modelo de 7,51 GiB cabe en memoria unificada y se ejecuta en llama.cpp estandar, lo que permite disponer de un MoE de ~27B en portatiles sin depender de la nube.
- Despliegue con llama-server como API compatible con OpenAI: el ejemplo de la model card (`llama-server -hf ... -ngl 99 -c 8192 --port 8080`) arranca un servidor HTTP local para prototipos de chatbots y pruebas de integracion.
- Prototipado de agentes y razonamiento multi-paso en entornos con recursos limitados: los resultados agenticos (87,83 %) y de razonamiento (84,67 %) declarados por el autor lo hacen adecuado para validar flujos agenticos antes de escalar a modelos mayores en produccion.
- Evaluacion comparativa de calidad de cuantizaciones: el modelo sirve como referencia para estudiar el compromiso entre tamano (7,51 GiB) y fidelidad (KL 0,3150) frente a IQ2_XXS y otras cuantizaciones.
- Servidores de desarrollo en GPU de 12 GB: permite cargar un MoE de 27B en GPUs consumer de 12 GB, util para entornos de CI o sandbox sin hardware de datacenter.
- Experimentacion educativa e investigacion sobre cuantizacion: publicaciones como esta facilitan reproducir mediciones de fidelidad con QuantMark e imatrix en entornos accesibles.

## Benchmarks y rendimiento

Los unicos datos de benchmarks publicados en la informacion proporcionada corresponden a QuantMark (dominio `fast_core`, 72.877 tokens), que mide fidelidad de la cuantizacion frente al modelo original:

| Modelo | Formato | Tamano | Macro KL (menor mejor) | Fidelidad | Top-1 |
|---|---|---:|---:|---:|---:|
| **Ours (7.5G)** | GGUF estandar | 7,51 GiB | 0,3150 | 72,98 % | 79,09 % |
| Ours (8.2G) | GGUF estandar | 8,23 GiB | 0,2548 | 77,50 % | 81,17 % |
| Ours (8.8G) | GGUF estandar | 8,81 GiB | 0,2392 | 78,73 % | no disponible |
| Bartowski IQ2_XXS | GGUF estandar | 8,98 GiB | 0,3731 | 68,86 % | no disponible |
| Unsloth UD-IQ2_XXS | GGUF estandar | 9,23 GiB | 0,2028 | 81,65 % | no disponible |

Segun el autor, esta version es 1,47 GiB mas pequena y con un 16 % menos de KL que IQ2_XXS estandar. Destacan los dominios `agentic` (87,83 %) y `reasoning` (84,67 %, con 90,0 % Top-1). El rendimiento declarado es de 252,9 tok/s en H100 con llama-server.

No se han publicado en la informacion disponible resultados de benchmarks estandar del modelo base (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: 7,51 GiB de pesos en GGUF a 2,35 bpw; cabe en 8 GB de VRAM con margen reducido y en 12 GB con holgura; con contexto de 8192 se recomienda al menos 12 GB.
- GPU recomendadas: H100 para alto throughput (el autor declara 252,9 tok/s con llama-server); GPU de 12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070) para uso local; Macs Apple Silicon de 12-16 GB de memoria unificada segun el autor.
- Cabe en GPU consumer: si, en GPU de 12 GB; en 8 GB segun el tamano de pesos pero con poca holgura para el contexto.
- Opciones de despliegue: llama.cpp y llama-server (compatibilidad declarada con llama.cpp estandar, sin kernels personalizados ni forks). No se mencionan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: 252,9 tok/s en H100 con llama-server (dato del autor). No hay datos de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Tamano | Macro KL | Fidelidad | Formato | Licencia |
|---|---:|---:|---:|---|---|
| Gemma-4-26B-A4B-it 7.5G (este) | 7,51 GiB | 0,3150 | 72,98 % | GGUF | gemma |
| Gemma-4-26B-A4B-it 8.2G | 8,23 GiB | 0,2548 | 77,50 % | GGUF | gemma |
| Bartowski IQ2_XXS | 8,98 GiB | 0,3731 | 68,86 % | GGUF | gemma (base) |
| Unsloth UD-IQ2_XXS | 9,23 GiB | 0,2028 | 81,65 % | GGUF | gemma (base) |

La comparativa se limita a cuantizaciones del mismo modelo base, por lo que comparten arquitectura (~27.358 millones de parametros totales, MoE). En tamano, la version 7.5G es la mas pequena de la tabla; en fidelidad queda por debajo de Unsloth UD-IQ2_XXS (81,65 % y KL 0,2028) y de la propia 8.2G, pero por encima de Bartowski IQ2_XXS en fidelidad y en tamano. No se dispone de datos de contexto, idiomas ni rendimiento en benchmarks de tarea para ninguna de ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion amplificado por la cuantizacion: a 2,35 bpw la fidelidad es del 72,98 %, lo que implica perdida de calidad respecto al modelo original y a cuantizaciones mayores (8.2G, 8.8G, Unsloth).
- Degradacion desigual por dominios: aunque el autor reporta buenos resultados en agentic y reasoning, no se detallan los diez dominios de QuantMark ni su dispersion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; probablemente heredados del modelo base, pero no verificable aqui.
- Limitaciones de contexto: la model card no especifica la ventana de contexto del modelo; el ejemplo usa 8192 tokens y no se garantiza mas.
- Idiomas: no disponibles.
- Licencia: licencia Gemma, con restricciones y obligaciones especificas; revisar los terminos antes de uso comercial. La cuantizacion es una obra derivada y queda sujeta a la misma licencia.
- Repositorio muy reciente y sin adopcion (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de usuarios en produccion.
- Despliegue declarado solo para llama.cpp estandar; no se garantiza compatibilidad con otros motores (vLLM, TGI, Ollama).
- Los resultados de QuantMark son proporcionados por el autor y no se indica validacion externa independiente.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-7.5G
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion 8.2G del mismo autor: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.2G
- Cuantizacion 8.8G del mismo autor: https://huggingface.co/nabshah/Gemma-4-26B-A4B-it-GGUF-8.8G-MCKP-QAD
