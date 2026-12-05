# Jundot/Qwen3.8-Flash-Next-oQ2h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ2h-mtp es una cuantizacion mixta de precision del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Jundot mediante la herramienta oQ (oMLX). El modelo base es un avance experimental de la arquitectura que Qwen prepara para su futura generacion Qwen4: un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 125B parametros en el backbone y 6B activados, acompanado de un embedding n-gram de 51B, un codificador visual de 0,45B y un modulo de prediccion multi-token (MTP) de 2,6B.

La relevancia de esta ficha reside en que demuestra una tecnica de cuantizacion agresiva (2,738 bits por peso en el backbone, 3,442 bits en el checkpoint completo) que mantiene la fidelidad respecto al modelo original en FP8 mediante rotacion Hadamard de los pesos de los expertos y asignacion adaptativa de bits. El checkpoint ocupa 77,5 GB y esta disenado para ejecutarse en oMLX 0.8.0 o superior, lo que lo hace apto para equipos Apple Silicon con memoria unificada amplia.

El modelo conserva las capacidades multimodales del original (image-text-to-text), el modulo MTP para decodificacion especulativa y la atencion dispersa QSA combinada con Gated DeltaNet. Su licencia es la Qwen Community License 1.0, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual; incluye embedding n-gram y modulo MTP |
| Parametros totales | 180.000B logicos (125,744B backbone + 51,200B n-gram + 0,449B vision + 2,607B MTP); 68.683.429.779 en safetensors del repo |
| Parametros activos | 6B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh 2-bit y 3-bit con escala por fila; affine 4-bit grupo 64; affine 8-bit grupos 64 y 128; BF16; n-gram affine 4-bit grupo 32; media efectiva 2,738 bits/peso (backbone) y 3,442 bits/peso (total) |
| Idiomas soportados | no disponible (la model card menciona prompts en 7 idiomas para evaluacion, sin listarlos) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors en formato MLX (oQh), libreria mlx |

## Arquitectura y entrenamiento

El modelo base combina una mezcla de expertos con 125B parametros totales y 6B activos por token, sobre la que se anaden tres componentes: un embedding n-gram de 51B parametros que actua como memoria asociativa de secuencias, un codificador visual de 0,45B para entrada de imagenes y una cabeza MTP de 2,6B para prediccion multi-token. La atencion combina Gated DeltaNet (estado recurrente con compuertas) con Qwen Sparse Attention (QSA), y el flujo residual usa Gated Residual streams. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion mixta con oQ en formato oQh. La innovacion tecnica es la rotacion Hadamard de los pesos de los expertos antes de cuantizar, lo que reduce el numero de escalas necesarias y permite gastar el ahorro en mas bits para los tensores mas sensibles. La atencion, los expertos compartidos, el embedding de tokens, la cabeza de salida y la cabeza MTP se mantienen en grupos affine; el embedding n-gram se fija a 4 bits. El resultado son 72,131 GiB de almacenamiento total con una media de 3,442 bits/peso.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): descripcion de imagenes, VQA y dialogos con soporte visual.
- Prediccion multi-token (MTP) para decodificacion especulativa, que acelera la generacion al proponer varios tokens por paso.
- Capacidades multilingues parcialmente documentadas: la evaluacion usa FLORES+ y Aya con prompts en 7 idiomas, aunque no se detalla la lista.
- Generacion de codigo: la model card reporta divergencia KL sobre codigo Python como metrica de calidad de cuantizacion.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico en la informacion disponible.
- No se documenta modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Inferencia local multimodal en Apple Silicon: el checkpoint esta en formato MLX y pensado para oMLX, por lo que permite ejecutar un modelo vision-lenguaje de 125B en equipos con memoria unificada de 96 GB o mas, sin GPU dedicada.
- Prototipado de asistentes con vision: analisis de capturas, documentos escaneados o interfaces graficas combinando el codificador visual con el backbone de lenguaje en conversaciones multi-turno.
- Generacion asistida de codigo en local: el modelo mantiene buena fidelidad al original en Python (KL de 0,24 en el nivel oQ2), lo que lo hace util para autocompletado y refactorizacion en entornos sin conexion.
- Evaluacion de arquitecturas experimentales: al ser un avance de la arquitectura Qwen4, sirve para que investigadores estudien el comportamiento de Gated DeltaNet + QSA + embedding n-gram antes de que la generacion este disponible de forma estable.
- Traduccion y procesamiento multilingue: los prompts de evaluacion en FLORES+ y Aya indican uso previsto en tareas de traduccion y generacion multilingue, con calidad medida frente al modelo FP8.
- Decodificacion acelerada con MTP: integrable en pipelines que aprovechen la cabeza de prediccion multi-token para reducir la latencia por token en generacion larga.
- Despliegue con restricciones de memoria: la cuantizacion a 2-3 bits permite servir el modelo en hardware donde el checkpoint FP8 original no cabria, a costa de una perdida de fidelidad medible y acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta divergencia KL frente al modelo original en FP8 como metrica de calidad de la cuantizacion:

| Nivel | Tamano | FLORES+ KL (oQe -> oQh) | Aya KL (oQe -> oQh) | Code KL (oQe -> oQh) |
|---|---|---|---|---|
| oQ2 | 70,8 GiB | 0,27 -> 0,17 (-38%) | 0,36 -> 0,14 (-62%) | 0,32 -> 0,24 (-24%) |
| oQ3 | 84,9 GiB | 0,082 -> 0,060 (-27%) | 0,055 -> 0,042 (-23%) | 0,14 -> 0,11 (-18%) |
| oQ4 | 98,8 GiB | 0,034 -> 0,029 (-15%) | 0,018 -> 0,018 (+3%) | 0,065 -> 0,058 (-12%) |

Menor KL es mejor. En oQ4 la diferencia en Aya se concentra en un unico documento de 1.768 tokens; sin el, oQh esta un 20% por debajo de oQe en los otros 303 documentos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 72,131 GiB de pesos en disco, mas overhead de ejecucion y cache KV; se recomienda un minimo de 96 GB de memoria unificada para margen operativo.
- GPU recomendadas: equipos Apple Silicon con memoria unificada de 96 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 128 GB). No es un checkpoint pensado para GPU NVIDIA; el formato oQh requiere oMLX.
- Cabe en consumer GPU: no en el sentido habitual (RTX 4090 con 24 GB no es suficiente). Si cabe en configuraciones Apple Silicon de gama alta.
- Opciones de despliegue: exclusivamente oMLX 0.8.0 o superior con soporte oQh. Versiones anteriores de oMLX no pueden cargarlo. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no interpretan el formato oQh.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2h-mtp (este) | 180B logicos, 6B activos | no disponible | MLX oQh, solo oMLX | Qwen Community 1.0 | Hugging Face, 864 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 125B backbone, 6B activos | no disponible | safetensors original | Qwen Community 1.0 | Hugging Face |
| Variantes oQe del mismo modelo | 125B backbone | no disponible | MLX estandar, cualquier motor MLX | Qwen Community 1.0 | Hugging Face (via oMLX) |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Frente al checkpoint base, esta version reduce el tamano a 77,5 GB con una perdida de fidelidad medida por KL, y frente a oQe ofrece mejor calidad al mismo tamano pero pierde portabilidad al requerir oMLX.

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.0 o superior: no se puede cargar en otras herramientas MLX ni en motores de inferencia convencionales.
- La cuantizacion a 2-3 bits introduce divergencia respecto al modelo FP8 original, especialmente en generacion de codigo y en algunos documentos multilingues; conviene validar la calidad en el dominio concreto antes de produccion.
- El modelo base es una "vista previa experimental" de la arquitectura Qwen4, sin garantias de estabilidad ni de soporte a largo plazo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva en tareas de razonamiento largo.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados no listados oficialmente; la evaluacion cubre 7 idiomas sin especificar cuales.
- Longitud de contexto no disponible, lo que impide planificar cargas con ventanas largas.
- Licencia Qwen Community License 1.0 con condiciones adicionales para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producto.
- El repo incluye 51,2B parametros de embedding n-gram que dominan el almacenamiento (29,8 GiB) y limitan la reduccion de tamano adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh: https://github.com/jundot/omlx/pull/5317
