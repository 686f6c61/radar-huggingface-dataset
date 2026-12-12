# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editada por el usuario donedynamics para eliminar los rechazos (abliterated/uncensored) y optimizada para Apple Silicon. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales, 3B activos por token y una ventana de contexto de 1.048.576 tokens, con torre de vision integrada, lo que lo convierte en un modelo multimodal image-text-to-text.

La relevancia de esta ficha radica en dos factores. Primero, es una de las primeras compilaciones MLX del arquitectura qwen4_moe, que requiere una rama no fusionada de mlx-lm (pull request ml-explore/mlx-lm#2141) para funcionar. Segundo, el autor documenta de forma inusualmente detallada el proceso de cuantizacion, con recetas mixtas que preservan los mezcladores de hiperconexion en bf16 y las embeddings y lm_head en 8 bits, logrando una perplejidad de 9,173 frente a 9,069 del bf16 de referencia.

El modelo incorpora la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa, alcanzando 209,4 tok/s con MTP frente a 119,3 tok/s sin el en una M3 Ultra. Su publico objetivo son desarrolladores con hardware Apple Silicon que necesitan un modelo multimodal de gran contexto con comportamiento sin censura y rendimiento de inferencia medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion y torre de vision; 4 flujos residuales con mezcladores de hiperconexion |
| Parametros totales | 57.840.380.563 (segun safetensors); el autor declara 35B |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso): mezcladores de hiperconexion en bf16, embeddings y lm_head en 8 bits, resto grupo 32; torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano en disco 37,2 GB, repo 73,7 GB |
| Cabeza MTP | Si, 31 tensores, una capa MoE, para decodificacion especulativa |
| Libreria | mlx (mlx-lm 0.32.2 no soporta la arquitectura; requiere rama qwen4-moe-vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, disenado para equilibrar capacidad y coste de inferencia. La arquitectura qwen4_moe introduce cuatro flujos residuales combinados mediante mezcladores de hiperconexion, un componente que el autor identifica como el mas sensible a la cuantizacion: al mantenerlo en bf16 se reduce la perplejidad de 11,945 (4 bits uniforme, grupo 64) a 9,361. La torre de vision se conserva en bf16 porque la primera compilacion VL en 4 bits la cuantizaba y el modelo malinterpretaba formas geometricas.

El autor no documenta el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion corresponde a la model card original de Qwen, no incluida aqui. La edicion propia consiste en una ablacion de rechazos (refusal ablation): se leen las direcciones de rechazo del modelo original, se busca la intensidad de edicion contra un presupuesto de deriva medido y se verifica el resultado en cada precision con thinking activado y desactivado. En la prueba de 100 prompts de comportamientos daninos, el modelo editado rechaza 0 de 100 frente a aproximadamente 90 del modelo original. La innovacion tecnica destacable es la inclusion de la cabeza MTP de Qwen (subida el 2026-12-07) para decodificacion especulativa, aunque la rama de mlx-lm fijada la ignora en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable o desactivable mediante `enable_thinking`.
- Procesamiento de imagenes: pipeline image-text-to-text con torre de vision funcional; verificado 4/4 en una prueba sintetica de formas y texto.
- Codigo, matematicas e instrucciones en JSON: la prueba de sanidad de seis prompts (aritmetica, turco, ruso, codigo, JSON, instrucciones) pasa 6/6.
- Capacidades multilingues parciales: se verifican turco y ruso en la prueba de sanidad, aunque la lista oficial de idiomas no esta disponible.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante cabeza MTP: 209,4 tok/s con MTP frente a 119,3 tok/s sin el en M3 Ultra.
- Comportamiento sin censura: 0 rechazos en 100 prompts de comportamientos daninos.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, aprovechando la ventana completa en una sola pasada.
- Procesamiento de imagenes en local: la torre de vision en bf16 permite describir, clasificar y extraer texto de imagenes (OCR basico verificado en la prueba sintetica) en un Mac sin enviar datos a la nube.
- Asistencia de codigo en Apple Silicon: la prueba de sanidad confirma generacion de codigo correcta; con 61,3 tok/s de decodificacion en M3 Ultra es viable para autocompletado y generacion de funciones en un IDE local.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de ablacion de rechazos, con documentacion detallada del proceso y del presupuesto de deriva, util para estudiar como se comporta un modelo sin censura en pruebas de seguridad.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o material que los modelos alineados rechazan, con la advertencia de que el autor no documenta filtros de salida.
- Razonamiento multi-turno con contexto largo: conversaciones de atencion al cliente o tutoria que requieren recordar miles de tokens previos, con la opcion de desactivar thinking para respuestas directas y baja latencia.
- Despliegue en estaciones de trabajo Mac: con 39,2 GB de memoria pico a 16K de contexto, cabe en un Mac Studio de 64 GB o superior, lo que permite prototipado local de pipelines multimodales sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica mediciones propias de inferencia y perplejidad, no benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

Mediciones del autor en Mac Studio M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5, decodificacion greedy de 128 tokens:

| Compilacion | Tamano | Decodificacion | Decod. @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit (esta) | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

Perplejidad medida sobre 64 muestras fijas de 512 tokens; el bf16 de esta familia es 9,069 ± 0,154, por lo que diferencias inferiores a un error estandar son ruido. La decodificacion con MTP alcanza 209,4 tok/s en M3 Ultra con prompt de 4K y thinking desactivado. El autor advierte que son ejecuciones unicas en una sola maquina, no una suite de benchmarks.

## Requisitos de hardware

- Memoria pico: 39,2 GB a 16K de contexto; el modelo ocupa 36,6-37,2 GB en disco.
- Hardware verificado: Mac Studio con Apple M3 Ultra y 512 GB de RAM unificada. Para 16K de contexto se necesitan al menos 48 GB de memoria unificada; para contexto completo de 1M se requiere bastante mas.
- No cabe en GPU consumer tipo RTX 4090 (24 GB VRAM) ni en Mac con 32 GB de memoria unificada.
- Despliegue: exclusivamente MLX (mlx-lm) con la rama `qwen4-moe-vision` del repositorio jundot/mlx-lm, fijada al commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, mas `tiktoken` y `xgrammar`. No compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de publicacion.
- Requiere `trust_remote_code` por el tokenizer de codigo remoto.
- Rendimiento medido: 61,3 tok/s de decodificacion (119,3 tok/s segun el autor sin especificar contexto; 209,4 tok/s con MTP) y 2607,7 tok/s de prefill a 16K en M3 Ultra.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada. La comparativa interna entre compilaciones del propio modelo es la unica disponible:

| Compilacion | Tamano | Decodificacion | Perplejidad | Memoria pico |
|---|---|---|---|---|
| 4bit (esta) | 36,6 GB | 61,3 tok/s | 9,173 | 39,2 GB |
| 6bit | 46,1 GB | 53,3 tok/s | 9,042 | 48,7 GB |
| 8bit | 59,9 GB | 52,2 tok/s | 9,042 | 62,5 GB |
| bf16 | 112,0 GB | 47,0 tok/s | 9,069 | 114,4 GB |

La 4bit es la mas rapida y ligera, con una penalizacion de perplejidad de +0,104 frente a bf16; la 6bit iguala practicamente al bf16 en calidad con 46,1 GB.

## Limitaciones y advertencias

- Modelo sin censura: rechaza 0 de 100 prompts de comportamientos daninos, lo que implica riesgo de generar contenido danino, ilegal o inseguro sin filtros. No apto para produccion orientada al publico sin moderacion externa.
- La ablacion de rechazos puede degradar capacidades generales; el autor mide la deriva contra un presupuesto, pero no publica benchmarks estandar que confirmen la ausencia de regresion.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de veracidad en la informacion disponible.
- Soporte experimental: la arquitectura qwen4_moe no esta en mlx-lm estable (0.32.2); depende de una rama no fusionada y de un commit fijado, lo que puede romperse con actualizaciones.
- El tokenizer es codigo remoto, lo que exige `trust_remote_code` y supone un riesgo de seguridad en entornos no confiables.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta. Desactivar con `enable_thinking=False`.
- La lista de idiomas soportados no esta disponible; solo se verifican turco y ruso en la prueba de sanidad.
- Las mediciones de rendimiento son ejecuciones unicas en una sola maquina (M3 Ultra), no una suite reproducible; el autor lo advierte explicitamente.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal por el contenido generado sin censura recae en el desplegador.
- Exclusivo para Apple Silicon con MLX; no hay pesos GGUF ni soporte para ecosistemas CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Compilacion 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Compilacion 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Compilacion bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- Pull request de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama mlx-lm con soporte: https://github.com/jundot/mlx-lm (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030)
- Script de conversion: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de medicion: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados crudos: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
