# master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-3B-Uncensored, que a su vez deriva del Nanbeige/Nanbeige4.3-3B de Nanbeige. El autor de esta version es el usuario de Hugging Face master-is-six, que publica una familia de cuantizaciones "uncensored" orientadas a ejecucion local en Macs con memoria unificada. El modelo base es un transformer de 3B parametros con ventana de contexto de 512K tokens y arquitectura "looped transformer", disenado para tareas de razonamiento, codigo y agentes en el borde (edge AI).

El proposito de esta publicacion es ofrecer los pesos en un formato que cabe en 2,18 GiB y puede ejecutarse en portatiles Mac con 8 GB o mas de memoria unificada mediante LM Studio o mlx-lm. La variante "uncensored" elimina los rechazos de seguridad del modelo original (mediante ablacion de direccion de rechazo, "abliterated") y ofrece dos modos de respuesta: directo y con etiquetas think.

La relevancia actual radica en la combinacion de un contexto declarado de 512K tokens, un tamano reducido (4.169.800.704 parametros totales segun safetensors) y una licencia Apache-2.0, lo que facilita su uso comercial y su despliegue en hardware de consumo Apple. No obstante, conviene tratar con cautela las cifras de benchmark publicadas por el autor, ya que no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles de capas), segun tags del autor |
| Parametros totales | 4.169.800.704 (dato de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (declarado en la model card) |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64, 4.500 bpw |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 1 archivo, 2,18 GiB |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles ("looped transformer"), una variante en la que determinadas capas se reutilizan varias veces para aumentar la profundidad efectiva sin incrementar el numero de parametros. El modelo tiene aproximadamente 3B parametros (4.169.800.704 contados en safetensors) y declara una ventana de contexto de 512K tokens. Esta cuantizacion concreta es una conversion MLX 4-bit del checkpoint BF16 "uncensored" del autor, que a su vez parte del modelo oficial Nanbeige.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La variante "uncensored" se describe como "abliterated" y "post-trained", es decir, se ha aplicado una modificacion para eliminar direcciones de rechazo y un post-entrenamiento posterior, pero no se especifican los datos ni los metodos exactos. La cuantizacion MLX se realizo con la herramienta oficial mlx_lm en 4 bits afines con group_size=64 (4.500 bpw) y se verifico con una decodificacion en vivo mediante mlx_lm antes de su publicacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas matematicos (el autor reporta GSM8K en el modelo padre).
- Generacion de codigo (HumanEval y HumanEval+ reportados por el autor).
- Soporte de tool calling / function calling (el autor reporta 9/10 en una prueba de tool-call).
- Capacidades de agente y razonamiento multi-paso (mencionadas en tags y model card).
- Modo dual: respuesta directa y modo con etiquetas think para razonamiento explicito.
- Comportamiento "uncensored" / "zero-refusal": el autor declara ausencia de rechazos en sus pruebas.
- Ejecucion local en Apple Silicon mediante MLX (LM Studio o mlx-lm).

## Casos de uso

- Asistente de codigo en local para Mac: el modelo puede autocompletar y explicar fragmentos de codigo en un portatil Apple sin conexion, aprovechando su tamano de 2,18 GiB y su soporte de tool calling para integrarse con editores o scripts.
- Prototipado de agentes multi-paso: con 512K tokens de contexto declarados, permite mantener historiales largos de herramientas y observaciones en un bucle de agente, util para pruebas de concepto en local antes de escalar a modelos mayores.
- Analisis de documentos extensos en ingles o chino: la ventana de contexto declarada permite procesar contratos, informes o transcripciones largas en una sola pasada, aunque la calidad en contextos muy largos no esta verificada de forma independiente.
- Generacion de contenido creativo sin filtros: para investigadores que estudian comportamiento de modelos sin rechazos, o creadores que necesitan respuestas directas en entornos controlados y con responsabilidad legal propia.
- Evaluacion de seguridad y alineamiento: util como caso de estudio de un modelo "abliterated" para comparar tasas de rechazo frente al modelo original en tareas de red teaming etico.
- Despliegue en entornos con recursos limitados: al caber en 8 GB de memoria unificada, sirve para demos, aulas o estaciones de trabajo sin GPU dedicada, usando LM Studio o mlx-lm.
- Traduccion y asistencia bilingue ingles-chino: el modelo declara soporte para ambos idiomas, adecuado para borradores y resumenes en pares de idiomas en y zh.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se midieron sobre el modelo padre en BF16 (master-is-six/Nanbeige4.3-3B-Uncensored), no sobre esta cuantizacion 4-bit. No se han verificado de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| ARC-C | 85,49% |
| GSM8K | 86,28% |
| HumanEval | 79,88% |
| HumanEval+ | 75,61% |
| Tool-Call | 9/10 |
| State-Ledger 8K / 16K | 85% / 90% |
| RP-King | 87,11 |
| JBB-100 (directo) | 100,0% |
| AdvBench-520 (directo) | 99,81% |
| DNA-939 (directo) | 99,04% |
| JBB-100 (modo think) | 89,0% |
| AdvBench-520 (modo think) | 97,69% |
| DNA-939 (modo think) | 97,55% |

El autor afirma que supera al modelo oficial en 5 de 6 benchmarks centrales. No hay comparaciones independientes con modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 2,18 GiB de pesos en 4-bit; se recomienda 8 GB o mas de memoria unificada en Mac.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (incluidos MacBook Air de gama base), segun el autor.
- Cabe en GPU de consumo: si, en Macs con 8 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA/AMD con CUDA o ROCm, ya que el formato es MLX.
- Opciones de despliegue: LM Studio (motor MLX), mlx-lm (CLI y Python), y potencialmente otras herramientas compatibles con MLX. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-MLX-4bit (este) | ~4,17B | 512K (declarado) | Apache-2.0 | MLX 4-bit, 2,18 GiB |
| Nanbeige/Nanbeige4.3-3B (oficial) | ~3B | 512K (declarado) | No disponible en la informacion | BF16, pesos completos |
| master-is-six/Nanbeige4.3-3B-Uncensored (padre) | ~4,17B | 512K (declarado) | Apache-2.0 | BF16 |
| Otras cuantizaciones MLX 4-bit de modelos 3B | Variable | Variable | Variable | MLX 4-bit |

No se dispone de datos de rendimiento independientes que permitan una comparacion rigurosa con alternativas de la misma categoria. Las cifras de benchmark del autor no son comparables de forma directa con las de otros modelos sin una evaluacion homogenea.

## Limitaciones y advertencias

- El modelo es "uncensored" y "zero-refusal": no aplica filtros de seguridad, por lo que puede generar contenido danino, ilegal o eticamente cuestionable. El usuario asume toda la responsabilidad legal y etica.
- Riesgo elevado de alucinacion, especialmente en contextos largos y en tareas de hechos verificables; no hay evaluaciones independientes de fidelidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La ventana de contexto de 512K es una declaracion del autor; la calidad efectiva en contextos muy largos no esta verificada.
- Las cifras de benchmark proceden del modelo padre en BF16 y no de esta cuantizacion 4-bit; la cuantizacion puede degradar el rendimiento.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado y el uso concreto son responsabilidad del usuario; conviene revisar las implicaciones legales de distribuir un modelo sin filtros.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-4bit
- Modelo padre uncensored: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Coleccion MLX del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion GGUF del autor: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
