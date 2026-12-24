# mlx-community/Qwen4-35B-A3B-OptiQ-4bit-REAP-27B

## Resumen

Qwen4-35B-A3B-OptiQ-4bit-REAP-27B es una variante podada a nivel de expertos del modelo MoE multimodal Qwen4-35B-A3B-OptiQ-4bit, publicada por la comunidad mlx-community con el toolkit mlx-optiq. Se trata de un modelo vision-language (entrada imagen-texto, salida texto) de arquitectura Mixture-of-Experts con funcionamiento nativo en Apple Silicon mediante la libreria MLX, cuantizado a 4 bits.

La innovacion principal es la poda de expertos mediante el metodo REAP: se elimina un 25 % de los expertos enrutados (64 de 256 por capa, quedando 192), reduciendo el tamano en disco de 31,1 GB a 27,1 GB (−13 %) y los parametros de 35B a 27B (−23 %) mientras se mantienen intactos los 8 expertos activos por token. El resultado es un modelo mas ligero en memoria sin penalizacion en latencia de decodificacion, aunque con perdidas medibles en algunos benchmarks (HumanEval, HashHop, MMLU) y una mejora notable en tool calling (BFCL-V3).

Su relevancia radica en que permite ejecutar localmente en portatiles y equipos Apple Silicon un modelo MoE multimodal de 27B con contexto de aproximadamente 8,8k tokens verificado en HashHop, bajo licencia Apache 2.0, a cambio de asumir cierta degradacion de capacidad frente al modelo padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal vision-language; transformer con enrutamiento top-8 |
| Parametros totales | 27B (modelo padre: 35B) |
| Parametros activos | 8 expertos por token (sin cambios respecto al padre); numero exacto de parametros activos no disponible |
| Longitud de contexto | no disponible (HashHop evaluado con ~8,8k tokens de contexto) |
| Tipos de cuantizacion | 4-bit (pesos); torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `optiq_vision.safetensors` separado para la torre de vision |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-OptiQ-4bit, un Mixture-of-Experts de 35B con 8 expertos activos de un banco de 256 por capa, ya cuantizado a 4 bits. Sobre ese checkpoint se aplica una poda estructural mediante REAP (Cerebras Research, ICLR 2026): cada experto se puntua combinando el peso del router y la norma de salida del experto, ponderado por la frecuencia con que el experto es seleccionado durante la calibracion. El enrutador renormaliza sus pesos sobre los 8 expertos elegidos, por lo que la frecuencia de seleccion captura la preferencia real del router. En esta capa concreta el enrutamiento es uniforme: se retienen 192 de 256 expertos en todas las capas, eliminando los 64 de menor puntuacion.

La poda se realiza directamente en el dominio cuantizado, sin dequantizar ni recuantizar los expertos supervivientes, que se copian bit a bit desde el padre. La calibracion emplea una mezcla de seis dominios de optiq con 8 muestras. La torre de vision no se modifica y se mantiene en bf16. El modelo no se ha reentrenado ni fine-tuneado tras la poda.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagenes y texto, salida de texto).
- Modo de razonamiento ("thinking") activado por defecto; puede desactivarse con `enable_thinking=False` en `apply_chat_template` o mediante `"chat_template_kwargs": {"enable_thinking": false}` en `optiq serve`.
- Tool calling y function calling: BFCL-V3 simple alcanza 90,0 puntos, una mejora de +17,5 respecto al padre.
- Capacidad matematica y de razonamiento aritmetico preservada practicamente intacta (GSM8K: 93,0 frente a 92,9 del padre).
- Seguimiento de instrucciones (IFEval strict: 72,5).
- Generacion de codigo (HumanEval pass@1: 77,4), degradada respecto al padre.
- Manejo de contexto largo moderado (~8,8k tokens en HashHop, con perdida de 14 puntos frente al padre).
- Ejecucion nativa en Apple Silicon mediante MLX y la libreria mlx-optiq (>= 0.9.1).

## Casos de uso

- Atencion al cliente multimodal en local: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno con hasta ~8,8k tokens de contexto verificado, lo que cubre sesiones de soporte tipicas sin salir del dispositivo.
- Asistentes de escritorio para Apple Silicon: con 27,1 GB en disco y ejecucion via `optiq serve`, es viable desplegar un asistente personal con capacidades de vision y tool calling en un Mac con memoria unificada de 32 GB o superior.
- Automatizacion de tareas con herramientas: el buen rendimiento en BFCL-V3 simple (90,0) lo hace adecuado para pipelines de agentes que invocan APIs y funciones estructuradas con esquemas JSON.
- Extension de navegador o IDE con privacidad: al ejecutarse localmente via MLX, permite analisis de imagenes y generacion de codigo sin enviar datos a la nube, apropiado para entornos con requisitos de confidencialidad.
- Prototipado de investigacion en vision-language: util como modelo de referencia para estudiar los efectos de la poda de expertos (REAP) frente al modelo padre sin necesidad de infraestructura GPU.
- Clasificacion y extraccion de informacion documental: imagenes de tickets, facturas o formularios combinadas con instrucciones textuales para extraer campos estructurados, con tool calling para devolver JSON validado.
- Evaluacion y educacion: ejecucion de demos interactivas de un MoE multimodal de 27B en un portatil, sin coste de API y con licencia Apache 2.0 permisiva.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Apple Silicon con thinking desactivado y con el mismo harness OptiQ que el modelo padre:

| Benchmark | Parent (35B) | This model (27B) | Delta |
|---|---|---|---|
| MMLU (5-shot) | 79,8 | 74,2 | −5,6 |
| GSM8K | 92,9 | 93,0 | +0,1 |
| IFEval (strict) | 74,3 | 72,5 | −1,8 |
| BFCL-V3 simple (tool calls) | 72,5 | 90,0 | +17,5 |
| HumanEval (pass@1) | 93,9 | 77,4 | −16,5 |
| HashHop (~8,8k-token context) | 77,0 | 63,0 | −14,0 |
| Capability Score | 81,73 | 78,35 | −3,38 |

Tabla resumen de la poda:

| Metric | Parent | This model | Delta |
|---|---|---|---|
| Tamano en disco | 31,1 GB | 27,1 GB | −13 % |
| Parametros | 35B | 27B | −23 % |
| Capability Score | 81,73 | 78,35 | −3,38 |

No hay comparaciones con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 29,1 GB y el propio autor indica 27,1 GB en disco para los pesos; ademas debe sumarse el espacio de contexto (KV cache) y overhead del runtime. Conviene disponer de al menos 32 GB de memoria unificada, y 36-40 GB para mayor holgura con contexto largo.
- GPU recomendadas: exclusivamente Apple Silicon (series M1/M2/M3/M4 con memoria unificada), dado que el modelo depende de MLX. No hay soporte documentado para GPU NVIDIA, AMD ni CPU x86.
- Cabe en equipos consumer equivalentes a MacBook Pro y Mac Studio con >= 32 GB de memoria unificada; no se indica compatibilidad con GPUs de escritorio convencionales.
- Opciones de despliegue: `optiq serve` (servidor) y `optiq lab` (interfaz interactiva) de mlx-optiq >= 0.9.1. Stock mlx-lm no soporta Qwen4 todavia; la clase Qwen4 esta en revision en mlx-lm PR #2140.
- Latencia y throughput: no se han publicado cifras concretas. El autor indica que los parametros activos por token no cambian, por lo que la velocidad de decodificacion se mantiene igual que el padre; el beneficio es menor uso de memoria, no mayor rapidez.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-OptiQ-4bit-REAP-27B | Qwen4-35B-A3B-OptiQ-4bit (padre) | Qwen4-35B-A3B (supuesto original, no disponible) |
|---|---|---|---|
| Parametros | 27B | 35B | 35B (segun nombre) |
| Activos por token | 8 (sin cambios) | 8 | 8 (segun nombre) |
| Tamano en disco | 27,1 GB | 31,1 GB | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Capability Score | 78,35 | 81,73 | no disponible |
| Licencia | apache-2.0 | apache-2.0 | no disponible |
| Disponibilidad | MLX / Apple Silicon via mlx-optiq | MLX / Apple Silicon via mlx-optiq | no disponible |

No hay en la informacion disponible comparaciones con modelos de otros autores (Llama, Mistral, Gemma, etc.); no se dispone de datos verificados para construir dicha comparativa.

## Limitaciones y advertencias

- La poda de expertos introduce perdidas significativas en generacion de codigo (HumanEval −16,5 puntos), manejo de contexto largo (HashHop −14,0) y conocimiento (MMLU −5,6). No es recomendable como sustituto del padre para tareas que dependan de estas capacidades.
- El modelo no ha sido reentrenado ni fine-tuneado tras la poda: los expertos eliminados no se compensan, por lo que algunos dominios pueden degradarse de forma irregular.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero al derivar de un modelo base no auditado debe asumirse riesgo de sesgos de genero, culturales y de idioma.
- Riesgo de alucinacion: inherente a modelos MoE de este tamano; deberia validarse en dominios facticos antes de usar en produccion.
- La torre de vision se mantiene en bf16 y en un fichero separado (`optiq_vision.safetensors`); el despliegue debe incluir ambos archivos y no es compatible con conversiones a GGUF u otros formatos.
- Compatibilidad restringida: no funciona con mlx-lm stock (la clase Qwen4 esta en PR abierta) ni con otros runtimes (llama.cpp, vLLM, TGI). Solo Apple Silicon con mlx-optiq >= 0.9.1.
- Modo thinking activado por defecto: en flujos de produccion conviene desactivarlo explicitamente para controlar latencia y coste.
- Idiomas soportados no documentados: el multilingue no esta verificado en la ficha, por lo que cualquier uso fuera del ingles o chino deberia evaluarse manualmente.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; aun asi debe verificarse la licencia del modelo origen Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit-REAP-27B
- Modelo padre: https://huggingface.co/mlx-community/Qwen4-35B-A3B-OptiQ-4bit
- Toolkit mlx-optiq: https://mlx-optiq.com
- Documentacion de poda: https://mlx-optiq.com/docs/prune
- Catalogo de modelos OptiQ: https://mlx-optiq.com/models
- Articulo REAP: "REAP the Experts: Why Pruning Prevails for One-Shot MoE Compression", ICLR 2026: https://arxiv.org/abs/2510.13999
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
