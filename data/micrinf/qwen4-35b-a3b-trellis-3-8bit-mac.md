# Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-3.8bit-Mac es una cuantización de 3,8 bits del modelo MoE Qwen4-35B-A3B (Qwen, 35.000 millones de parámetros totales y 3.000 millones activos), publicada por Micrinf para su runtime local Micrinf sobre Apple Silicon. El formato de pesos es propietario ("Trellis", con capas jerárquicas y verificación de árboles de borrador DFlash 2 para decodificación especulativa), empaquetado en safetensors y orientado al motor Metal de macOS. El repositorio ocupa 87,5 GB, aunque el autor indica 45,7 GB en disco para la edición por defecto y 20,2 GB de pesos base sin la tabla n-gram ni MTP.

La relevancia de esta ficha es doble: por un lado, muestra el estado de las cuantizaciones sub-4 bits para modelos MoE grandes en hardware de consumo (Mac con memoria unificada); por otro, es un caso claro de cuantización de terceros con licencia Apache 2.0 heredada del modelo base, cuyo rendimiento solo está validado dentro de un runtime concreto (Micrinf) y no en ecosistemas estándar como llama.cpp o vLLM. El autor publica métricas propias de fidelidad (KLD-11) y de precisión (KMMLU-Pro, MMLU-Pro) frente a BF16, además de velocidades de generación y prefill en un MacBook Air M5 de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantización Trellis con decodificación especulativa DFlash 2 |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | Hasta 64K en las evaluaciones del autor (la edición 5.2bit-Mac se evaluó con 36K); contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | Trellis 3,8 bits (edición por defecto); también existen 1.9bit, 2.5bit y 5.2bit del mismo autor; visión en fp16 (carpeta `vision/`, 0,9 GB) |
| Idiomas soportados | Coreano (ko) e inglés (en); cabecera de salida `korean` para coreano, inglés y código, o `global` para el vocabulario completo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime propietario Trellis / Micrinf; no GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. Esta ficha corresponde a una cuantización posterior realizada por Micrinf, no a un entrenamiento desde cero: no hay información sobre datos de entrenamiento, número de tokens, composición del dataset, RLHF o DPO del modelo base en la información disponible.

La innovación técnica de esta edición es el esquema de cuantización Trellis, que el autor describe como "pesos jerárquicos" (tiered) y que se acompaña de un mecanismo de decodificación especulativa propio, DFlash 2, que verifica árboles de borradores. El runtime Micrinf expone además una cabecera de salida reducida (`korean`) para coreano, inglés y código, o la cabecera completa (`global`). Los pesos están empaquetados en safetensors y solo se cargan con el motor Metal de Micrinf; el autor no publica detalles sobre el algoritmo de cuantización, calibración o estructura de los bloques Trellis.

## Capacidades

- Generación de texto en inglés y coreano, con cabecera `korean` optimizada para estos dos idiomas y código.
- Razonamiento y modo de pensamiento (thinking): las evaluaciones del autor se hicieron con "thinking off", lo que implica que el modelo base soporta un modo de razonamiento activable.
- Capacidad de visión: la carpeta `vision/` (0,9 GB en fp16) contiene la parte de imagen del modelo original y se carga bajo demanda para entradas PNG y JPEG.
- Decodificación especulativa nativa mediante DFlash 2 (verificación de árboles de borrador) y MTP (multi-token prediction) como alternativa.
- API local compatible con OpenAI y Anthropic para conectar herramientas de programación y agentes.
- Aplicación de chat de escritorio para macOS con arrastrar, pegar o adjuntar imágenes.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente de programación local en macOS: el modelo se integra mediante la API local compatible con OpenAI y Anthropic del runtime Micrinf, de modo que herramientas de código existentes pueden apuntar a `localhost` sin cambiar su configuración. La velocidad medida (74,7 tok/s en código con DFlash 2 greedy) lo hace viable para autocompletado y refactorización interactiva.
- Chat multilingüe coreano-inglés en el portátil: con la cabecera `korean` y 64K de contexto en las evaluaciones, el modelo cubre conversaciones largas y mezcla de idiomas sin salir del dispositivo, útil para equipos que trabajan con documentación en coreano.
- Análisis de capturas y documentos escaneados: la carpeta `vision/` permite adjuntar PNG y JPEG en la app o vía API; al cargarse solo cuando hay imagen, no penaliza el uso de texto.
- Evaluación de cuantizaciones para investigación: el autor publica KLD-11, KMMLU-Pro y MMLU-Pro comparando 2.5bit, 3.8bit y 5.2bit frente a BF16, lo que sirve como referencia metodológica para estudiar la degradación de modelos MoE a baja precisión.
- Desarrollo de agentes locales con memoria de contexto amplio: los 64K de contexto evaluados y la decodificación especulativa permiten mantener historiales largos de herramientas y pasos intermedios en un Mac de 32 GB.
- Prototipado de pipelines RAG en local: el prefill medido (1.127 tok/s con 2.048 tokens de entrada y 1.071 tok/s con 20.480) hace factible indexar y consultar documentos extensos en un único equipo sin GPU dedicada.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Fidelidad de cuantización (KLD-11, 382 documentos en 11 dominios, vocabulario completo, referencia vLLM BF16; menor KLD y mayor coincidencia top-1 son mejores):

| Modelo | Pesos base | KLD-11 `global` | Coincidencia top-1 |
|---|---:|---:|---:|
| Unsloth UD-IQ1_S | 9,8 GB | 0,4079 | 77,8% |
| Micrinf 1.9bit-Mac | 9,8 GB | 0,3421 | 79,8% |
| Unsloth UD-IQ1_M | 10,8 GB | 0,3543 | 79,8% |
| Unsloth UD-IQ2_XXS | 11,9 GB | 0,2834 | 81,8% |
| Micrinf 2.5bit-Mac | 12,6 GB | 0,1991 | 85,1% |
| ISTA GSQ-RCO IQ2_S | 12,90 GB | 0,2837 | 81,5% |
| Unsloth UD-IQ2_XS | 13,0 GB | 0,2410 | 83,4% |
| ISTA GSQ-RCO IQ3_XXS | 15,05 GB | 0,1883 | 85,6% |
| Unsloth UD-Q2_K_XL | 16,2 GB | 0,1474 | 87,0% |
| Micrinf 3.8bit-Mac | 20,2 GB | 0,0915 | 90,8% |
| Unsloth UD-IQ4_XS | 20,5 GB | 0,0978 | 89,9% |
| Micrinf 5.2bit-Mac | 25,8 GB | 0,0653 | 92,5% |
| Unsloth UD-Q5_K_S | 25,9 GB | 0,0742 | 91,6% |
| Micrinf all-INT8 experts (referencia) | 36,4 GB | 0,0587 | 92,7% |

Precisión en tareas (500 preguntas por benchmark, modo `korean`, thinking off, sin semilla fija):

| Modelo | KMMLU-Pro | MMLU-Pro |
|---|---:|---:|
| vLLM BF16 | 339/500 (67,8%) | 406/500 (81,2%) |
| 2.5bit-Mac | 324/500 (64,8%) | 407/500 (81,4%) |
| 3.8bit-Mac | 329/500 (65,8%) | 409/500 (81,8%) |
| 5.2bit-Mac | 343/500 (68,6%) | 405/500 (81,0%) |

Velocidad en MacBook Air M5 de 32 GB, una petición, thinking off, 512 tokens generados (mediciones de v0.3.0):

| Modo de generación (tok/s) | Inglés | Coreano | Código |
|---|---:|---:|---:|
| DFlash 2 greedy | 67,6 | 64,3 | 74,7 |
| DFlash 2 sampling | 61,7 | 64,4 | 70,2 |
| MTP | 56,0 | 54,7 | 56,4 |

Prefill: 1.127 tok/s con 2.048 tokens de entrada y 1.071 tok/s con 20.480 tokens. Muestreo con temperature 0,7, top-p 0,8 y top-k 20. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: pesos base de 20,2 GB para la edición 3.8bit-Mac (sin tabla n-gram ni MTP); el repositorio completo ocupa 87,5 GB y el autor indica 45,7 GB en disco para la edición por defecto. Con overhead de contexto y runtime, se recomienda al menos 32 GB de memoria unificada; el autor midió velocidades en un MacBook Air M5 de 32 GB.
- GPU: exclusivamente Apple Silicon con motor Metal (la edición está etiquetada como `Mac`). No hay soporte indicado para GPU NVIDIA o AMD.
- GPU de consumo: cabe en Mac con 32 GB o más de memoria unificada; no aplica a RTX 4090 u otras GPU de consumo x86 por el formato propietario.
- Despliegue: solo mediante el runtime Micrinf (app de escritorio y API local compatible con OpenAI y Anthropic). No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 67,6 tok/s en inglés, 64,3 en coreano y 74,7 en código con DFlash 2 greedy; prefill de 1.127 a 1.071 tok/s según longitud de entrada, en un M5 de 32 GB.

## Comparativa con modelos similares

| Modelo | Formato | Pesos base | KLD-11 | Top-1 | Licencia | Runtime |
|---|---|---:|---:|---:|---|---|
| Micrinf 3.8bit-Mac (esta ficha) | Trellis / safetensors | 20,2 GB | 0,0915 | 90,8% | Apache 2.0 | Micrinf (Apple Silicon) |
| Unsloth UD-IQ4_XS | GGUF | 20,5 GB | 0,0978 | 89,9% | Apache 2.0 (heredada) | llama.cpp, Ollama, etc. |
| ISTA GSQ-RCO IQ3_XXS | GGUF | 15,05 GB | 0,1883 | 85,6% | Apache 2.0 (heredada) | llama.cpp, Ollama, etc. |
| Micrinf 2.5bit-Mac | Trellis / safetensors | 12,6 GB | 0,1991 | 85,1% | Apache 2.0 | Micrinf (Apple Silicon) |

Frente a las cuantizaciones GGUF de Unsloth e ISTA-DASLab, la edición 3.8bit-Mac obtiene un KLD-11 ligeramente mejor que UD-IQ4_XS con un tamaño similar (20,2 GB frente a 20,5 GB), pero a cambio queda atada al runtime Micrinf y a Apple Silicon. Las alternativas GGUF son portables a otras plataformas y motores, lo que compensa su menor fidelidad en algunos puntos de la curva.

## Limitaciones y advertencias

- Dependencia total del runtime Micrinf: el formato Trellis no es GGUF ni safetensors estándar cargable por llama.cpp, vLLM u Ollama, lo que limita la portabilidad y añade riesgo de discontinuidad del proyecto.
- Idiomas limitados: solo coreano e inglés declarados; el rendimiento en castellano no está evaluado ni soportado por la cabecera `korean`.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación; el modo thinking off usado en las pruebas puede reducir la calidad en tareas de razonamiento.
- Degradación por cuantización: frente a BF16, KMMLU-Pro baja de 67,8% a 65,8% y la coincidencia top-1 queda en 90,8%; en tareas sensibles a precisión conviene validar con datos propios.
- Evaluaciones no reproducibles del todo: sin semilla fija, con configuración de muestreo por defecto de la app y con contextos distintos entre ediciones (64K en 2.5bit y 3.8bit, 36K en 5.2bit), por lo que las comparaciones deben tomarse con cautela.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B y del runtime Micrinf, cuyo código no se detalla en la información disponible.
- Tamaño del repositorio (87,5 GB) muy superior al de los pesos base (20,2 GB), lo que puede complicar el almacenamiento y la descarga.
- La parte de visión se distribuye aparte (0,9 GB en fp16) y se carga solo bajo demanda; sin descargarla, el modelo no procesa imágenes.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición 1.9bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-1.9bit-Mac
- Edición 2.5bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-2.5bit-Mac
- Edición 5.2bit-Mac: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF#available-files
