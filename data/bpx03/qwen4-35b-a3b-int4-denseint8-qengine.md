# bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bpx03 para su motor de inferencia QEngine. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, segun indica el nombre A3B. El checkpoint resultante, medido en safetensors, contiene 24.922.597.779 parametros almacenados, fruto de la cuantizacion a INT4 de los expertos y a INT8 de las capas densas.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de gran tamano en una sola GPU de 24 GB, o en dos tarjetas sin necesidad de interconexion P2P, mediante el motor QEngine 1.7.0 o superior. El autor documenta la perdida de calidad frente al modelo BF16 original mediante KL de siguiente token (0.088) y la velocidad medida en una RTX 3090, lo que facilita evaluar el compromiso entre fidelidad y rendimiento.

El checkpoint incluye los expertos, el experto compartido y los embeddings por capa en INT4 con tamano de grupo 128, redondeados con GPTQ; las capas densas (atencion y proyecciones Gated DeltaNet) en INT8; la cabeza MTP tal como la entrega el modelo original; y la torre de vision, que solo se activa con el flag `--vision 1`. El autor recomienda un checkpoint alternativo (A-KF) para QEngine 1.7.3 o posterior, por su mayor fidelidad con tamano y velocidad similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas densas de atencion y proyecciones Gated DeltaNet, cabeza MTP y torre de vision; motor QEngine |
| Parametros totales | 35B nominales en el modelo base; 24.922.597.779 parametros almacenados en safetensors (tras cuantizacion) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (la model card menciona prompts de hasta 90K tokens en las pruebas de prefill) |
| Tipos de cuantizacion | Expertos, experto compartido y embeddings por capa en INT4 (grupo 128, GPTQ); capas densas en INT8; MTP y torre de vision en el formato original |
| Idiomas soportados | no disponible (los datos de calibracion GPTQ incluyen codigo, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matematicas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint listo para QEngine) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Segun la model card del checkpoint, la arquitectura incorpora capas densas de atencion y proyecciones Gated DeltaNet, una cabeza MTP (multi-token prediction) que se conserva tal como la entrega el modelo original, y una torre de vision que se usa solo al activar la opcion `--vision 1` del motor.

Este checkpoint no ha sido reentrenado: es una cuantizacion post-entrenamiento. Los expertos, el experto compartido y los embeddings por capa se cuantizan a INT4 con tamano de grupo 128 y redondeo GPTQ, usando retroalimentacion de error contra las activaciones del propio modelo sobre texto publico (codigo, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matematicas resueltas). Las capas densas se cuantizan a INT8. El autor documenta la fidelidad resultante: KL de siguiente token de 0.088 frente al modelo BF16 y una coincidencia top-1 del 88,9 % (NLL 1.8314 frente a 1.8224 del BF16 en su conjunto de prueba). No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generacion de codigo, con velocidad de decodificacion especialmente alta en este dominio segun las pruebas del autor (452 tok/s en una tarjeta con el drafter DFlash2).
- Matematicas y respuestas con pasos intermedios, presentes en los datos de calibracion de la cuantizacion.
- Llamadas a herramientas (tool calling) y datos estructurados, tambien contemplados en la calibracion GPTQ.
- Capacidades de vision a traves de la torre incluida, activables con `--vision 1`.
- Prediccion multi-token mediante la cabeza MTP, aprovechada por el motor para decodificacion especulativa y borradores.
- Soporte opcional de un drafter externo (DFlash2) para acelerar la decodificacion de codigo hasta un 29 % adicional.
- Capacidades multilingues: no disponibles como lista cerrada; la calibracion incluye prosa en varios idiomas.

## Casos de uso

- Despliegue en una sola GPU de 24 GB: el checkpoint esta disenado para ejecutarse en una tarjeta de 24 GB con QEngine, lo que permite servir un MoE de 35B en hardware de gama alta de consumo o profesional sin multi-GPU.
- Servicio de codigo asistido en produccion: con 452 tok/s en una RTX 3090 y 593 tok/s en dos tarjetas (con drafter DFlash2), es adecuado para autocompletado y generacion de codigo interactiva con baja latencia percibida.
- Atencion al cliente multi-turno: el motor gestiona prompts largos con tiempos de primer token de 0.95 s para 10K tokens y 9.33 s para 90K en una tarjeta, lo que permite conversaciones con contexto extenso.
- Procesamiento de documentos largos: el prefill paralelo en dos tarjetas (0.54-0.62 s para 10K tokens, 4.71-5.20 s para 90K) habilita resumen y extraccion sobre entradas de decenas de miles de tokens.
- Agentes con llamadas a herramientas: la calibracion incluye tool calls y datos estructurados, y el modelo base soporta razonamiento multi-paso, lo que encaja en pipelines de agentes que encadenan acciones.
- Procesamiento por lotes de alto rendimiento: con 4 u 8 conversaciones concurrentes alcanza 547/783 tok/s en una tarjeta y 861/1.099 tok/s en dos, util para clasificacion, extraccion y generacion masiva.
- Analisis de imagenes con texto: activando la torre de vision se pueden construir flujos de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). El autor reporta metricas de fidelidad de la cuantizacion y de velocidad:

| Metrica | Valor |
|---|---|
| KL de siguiente token frente a BF16 | 0.088 |
| Coincidencia top-1 frente a BF16 | 88,9 % |
| NLL del checkpoint / NLL BF16 | 1.8314 / 1.8224 |
| Single stream, narrativa / codigo, 1 tarjeta (RTX 3090) | 305 / 452 tok/s |
| Single stream, narrativa / codigo, 2 tarjetas | 400 / 593 tok/s |
| 4 / 8 conversaciones, 1 tarjeta | 547 / 783 tok/s |
| 4 / 8 conversaciones, 2 tarjetas | 861 / 1.099 tok/s |
| Prefill 10K / 90K tokens, primer token, 1 tarjeta | 0.95 s / 9.33 s |
| Prefill 10K / 90K tokens, primer token, 2 tarjetas | 0.54-0.62 s / 4.71-5.20 s |

Comparativa interna de checkpoints del mismo autor (KL frente a BF16 y velocidad relativa al checkpoint A):

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas | QEngine |
|---|---|---:|---|---|---|
| A-KF (recomendado) | 4-bit kf grid | 0.072 | similar | 1 o 2 | 1.7.3+ |
| A-INT6 | 6-bit | 0.041 | 2 tarjetas: -8 a -10 % (1 conversacion), -25 % (4 a la vez) | 2 | 1.7.3+ |
| A (este checkpoint) | INT4 | 0.088 | referencia | 1 o 2 | 1.7.0+ |
| B | INT4, densas INT4 | 0.131 | mas rapido que A | 1 o 2 | 1.7.0+ |

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 24 GB; el repositorio ocupa 45,9 GB, por lo que en una sola tarjeta parte de los pesos se gestiona fuera de la VRAM segun el motor, y en dos tarjetas se reparte la carga.
- GPU recomendadas: RTX 3090 (mediciones oficiales del autor), asi como tarjetas de 24 GB o mas (RTX 4090, A100, H100) y configuraciones de dos tarjetas.
- Configuracion multi-GPU: dos tarjetas funcionan sin necesidad de P2P; el prefill de prompts largos se reparte entre ambas y la decodificacion usa paralelismo tensorial.
- Cabe en GPU de consumo: si, en RTX 3090 y previsiblemente en RTX 4090 y otras tarjetas de 24 GB.
- Opciones de despliegue: exclusivamente QEngine 1.7.0 o superior (con `server/run.sh`), con soporte opcional del drafter DFlash2 y de la torre de vision mediante flags del motor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; en una RTX 3090, 305/452 tok/s en un solo flujo y primer token en 0.95 s para 10K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (A, INT4 + densas INT8) | 24,9B almacenados (35B nominales, ~3B activos) | no disponible | 0.088 | no disponible | Hugging Face, requiere QEngine 1.7.0+ |
| A-KF (mismo autor) | mismo tamano | no disponible | 0.072 | no disponible | Hugging Face, requiere QEngine 1.7.3+ |
| A-INT6 (mismo autor) | mayor (6-bit) | no disponible | 0.041 | no disponible | Hugging Face, requiere 2 tarjetas y QEngine 1.7.3+ |
| B (mismo autor, densas INT4) | mismo tamano | no disponible | 0.131 | no disponible | Hugging Face, requiere QEngine 1.7.0+ |

No se dispone de datos para comparar con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad respecto al modelo BF16: KL de 0.088 y coincidencia top-1 del 88,9 %, con impacto potencial en tareas sensibles a la precision numerica o al razonamiento largo.
- Checkpoint superado por A-KF para QEngine 1.7.3 o posterior: el propio autor recomienda migrar a ese checkpoint por su menor KL (0.072) con tamano y velocidad similares.
- Dependencia exclusiva de QEngine: no hay pesos en GGUF ni compatibilidad documentada con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: la cobertura multilingue real no esta documentada mas alla de la composicion de los datos de calibracion.
- Longitud de contexto no disponible: aunque se prueban prompts de 90K tokens, no se especifica el limite oficial del modelo.
- Riesgo de alucinacion y sesgos: no documentados por el autor; son los heredados del modelo base y de la cuantizacion.
- La torre de vision solo funciona con `--vision 1`; sin ese flag no hay capacidades multimodales.
- El rendimiento medido corresponde a una RTX 3090 con ajustes por defecto del servidor; en otro hardware las cifras pueden diferir.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint recomendado A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint B (densas INT4): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Documentacion del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
