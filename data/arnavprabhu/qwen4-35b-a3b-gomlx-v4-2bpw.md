# arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-2bpw

## Resumen

Qwen4-35B-A3B-GoMLX-V4-2bpw es una cuantizacion extrema a 2 bits por peso (2-bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con vision, desarrollado originalmente por Alibaba Qwen. La cuantizacion la firma el autor independiente arnavprabhu mediante su motor GoMLX V4, orientado especificamente a Apple Silicon con kernels Metal 4 NAX para chips M5 y M6.

El objetivo del checkpoint es comprimir un modelo de aproximadamente 25.800 millones de parametros reales hasta 27,49 GB en disco, preservando la torre de vision completa y manteniendo una divergencia KL baja frente al modelo profesor en BF16. Segun la model card, logra un prefill de 2.298 tok/s, un 2,34x mas rapido que la cuantizacion Unsloth UD-Q2_K_XL en GGUF (980 tok/s), y una divergencia KL media de 0,1013 frente a 2,8277 de la cuantizacion MLX Q2 estandar.

Es relevante porque demuestra que la cuantizacion por bloques con rotacion Hadamard y asignacion de tasa Fisher permite ejecutar un MoE multimodal de esta escala en un Mac de 36 GB o mas, algo impensable con cuantizaciones de 4 u 8 bits. El checkpoint esta pensado exclusivamente para el ecosistema GoMLX/oMLX sobre Apple Silicon, no para GPUs NVIDIA ni para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (VLM), 128 shards PLE, formato de pesos gomlx_sym_block_int |
| Parametros totales | 25.821.153.171 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base, no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bpw con esquema mixto W3V4 (Block-VQ 4D), W5N (Lloyd-Max no uniforme), W6S y W8S para capas sensibles y vision; grupo GS=128 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx, formato gomlx_sym_block_int) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad de vision (pipeline image-text-to-text). El checkpoint cuantizado conserva integramente la torre de vision, segun indica la model card, y aplica un esquema de cuantizacion por bloques simetricos de enteros con rotacion Hadamard rapida (FWHT-128) fusionada en registro, sin sobrecarga de cero-punto ni sesgo. Combina cuatro estrategias: Block-VQ de 4 dimensiones (W3V4), cuantizacion no uniforme Lloyd-Max (W5N), capas sensibles en W6S y W8S (incluida la parte de vision), y asignacion de tasa por distorsion de Fisher mediante YAQA junto con un GPTAQ de cuatro etapas.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La model card del checkpoint unicamente describe el proceso de cuantizacion, no el preentrenamiento. La innovacion tecnica destacable es el esquema de cuantizacion mixta con rotacion Hadamard y asignacion de tasa, que segun las mediciones del autor reduce drasticamente la divergencia KL frente a cuantizaciones MLX estandar a igualdad de bits.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text), con torre de vision preservada en la cuantizacion.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no detallados en la informacion disponible).
- Capacidades multilingues: ingles, chino y otros idiomas (tag multilingual).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Mac de gama alta: el checkpoint permite ejecutar un VLM MoE de 25.800 millones de parametros en un Apple Silicon con 36 GB o mas de RAM unificada, gracias a sus 27,49 GB en disco, algo inviable con cuantizaciones de 4 u 8 bits en equipos con memoria limitada.
- Asistentes conversacionales multimodales en local: al conservar la torre de vision, se puede usar para responder preguntas sobre imagenes en un flujo de chat multi-turno sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones VLM en Apple Silicon: el servidor oMLX expone APIs compatibles con OpenAI y Anthropic en localhost:8000, lo que permite integrar el modelo en aplicaciones existentes sin cambiar el codigo cliente.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, formularios o diagramas combinando entrada de imagen y texto, util para automatizacion de back-office en local.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden usar este checkpoint como referencia para comparar esquemas de cuantizacion extrema (Block-VQ, Lloyd-Max, Hadamard) frente a MLX Q2 o Unsloth GGUF, con las metricas KL y de velocidad ya publicadas.
- Despliegue de bajo consumo en portatiles: con 64,4 tok/s de decodificacion en un M5 Pro de 20 nucleos GPU, es viable para tareas interactivas de generacion de texto donde no se dispone de GPU dedicada.
- Chat multilingue en ingles y chino: util para equipos que trabajan con contenido en ambos idiomas y necesitan un modelo local sin dependencia de servicios externos.

## Benchmarks y rendimiento

Mediciones del autor sobre 2.040 tokens estrictamente reservados, comparadas contra el profesor BF16, en un Apple M5 Pro de 64 GB (20 nucleos GPU, Metal 4 NAX). Se incluyen las filas del propio checkpoint y las alternativas de la misma categoria de 2-bpw.

| Modelo | Tamano | KL media | KL P99 | Top-1% | Prefill | Decode |
|---|---:|---:|---:|---:|---:|---:|
| GoMLX V4-2bpw (este modelo, VLM) | 27,49 GB | 0,1013 (A16: 0,0997) | 0,747 | 87,0% (A16: 87,2%) | 2.298 tok/s | 64,4 tok/s |
| Unsloth UD-Q2_K_XL (GGUF, solo texto) | 27,68 GB | 0,0886 | 0,709 | 88,8% | 980 tok/s | 62,9 tok/s |
| MLX Q2 (gs=64) | 22,55 GB | 2,8277 | 9,960 | 34,9% | 1.821 tok/s | 74,1 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM recomendada: 36 GB o mas en Mac (segun la model card); el checkpoint ocupa 27,49 GB en disco.
- Hardware objetivo: Apple Silicon M1 a M6, con kernels Metal 4 NAX optimizados para M5 y M6. Las mediciones se realizaron en un M5 Pro de 64 GB con GPU de 20 nucleos.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no soportadas; el formato gomlx_sym_block_int y la libreria mlx estan atados a Apple Silicon y Metal.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 36 GB o superior; no aplica a GPUs discretas de consumo.
- Opciones de despliegue: GoMLX (motor de cuantizacion y kernels) y oMLX (servidor compatible con APIs OpenAI y Anthropic, UI web en /admin). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: prefill de 2.298 tok/s y decodificacion de 64,4 tok/s en M5 Pro de 20 nucleos GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL media | Prefill | Decode | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| GoMLX V4-2bpw (este) | 25,8B reales (MoE) | no disponible | 0,1013 | 2.298 tok/s | 64,4 tok/s | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Unsloth UD-Q2_K_XL | mismo base | no disponible | 0,0886 | 980 tok/s | 62,9 tok/s | Apache 2.0 | Hugging Face, GGUF (solo texto) |
| MLX Q2 (gs=64) | mismo base | no disponible | 2,8277 | 1.821 tok/s | 74,1 tok/s | Apache 2.0 | Hugging Face, MLX |

El checkpoint de Unsloth ofrece mejor KL media (0,0886 frente a 0,1013) pero pierde la torre de vision y es 2,34x mas lento en prefill. MLX Q2 es mas pequeno (22,55 GB) y algo mas rapido en decodificacion, pero su divergencia KL es 28 veces mayor, lo que degrada gravemente la calidad (Top-1% de 34,9% frente a 87,0%).

## Limitaciones y advertencias

- Cuantizacion a 2 bits: aunque la KL es baja para ese regimen, sigue siendo superior a la de Unsloth UD-Q2_K_XL (0,1013 frente a 0,0886) y muy lejos de las variantes de 4 y 8 bits del mismo autor (0,0333 y 0,0238).
- Dependencia total de Apple Silicon y del ecosistema GoMLX/oMLX: no es desplegable en GPUs NVIDIA, AMD ni en llama.cpp, vLLM u Ollama. Requiere compilar GoMLX con kernels Metal 4 NAX.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base; se recomienda consultar la ficha de Qwen/Qwen4-35B-A3B.
- Idiomas: solo se declaran en, zh y multilingual generico; el rendimiento en castellano no esta verificado.
- Soporte de tool calling, agentes y modo thinking no confirmado en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy reciente y sin validacion independiente de las metricas publicadas.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su propia ficha.
- Las metricas de rendimiento proceden del propio autor y de un unico equipo (M5 Pro de 64 GB); no hay replicaciones independientes.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificacion de cuantizacion SYM_BLOCK_INT: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Servidor upstream oMLX: https://github.com/jundot/omlx
- Variante de 4 bits: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-4bpw
- Variante de 8 bits: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-8bpw
