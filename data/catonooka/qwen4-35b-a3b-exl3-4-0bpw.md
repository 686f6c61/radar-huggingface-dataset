# catonooka/Qwen4-35B-A3B-EXL3-4.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.0bpw es una cuantizacion EXL3 del modelo Qwen4-35B-A3B desarrollada por el usuario catonooka, pensada para inferencia local eficiente con el motor exllamav3. El modelo base, creado por el equipo Qwen, es un transformer MoE multimodal (texto e imagen) con arquitectura hibrida de atencion lineal y atencion dispersa, disenado para aplicaciones agenticas de horizonte largo y despliegue autoalojado. Esta version comprime los expertos enrutados a 4.0 bits por peso manteniendo el tronco a 6 bits, lo que reduce el cuerpo del modelo a unos 21 GB de VRAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo: el cuerpo del modelo cabe en una unica GPU de 24 GB (RTX 3090) con contexto reducido, o se puede repartir en tensor-parallel entre varias GPUs. La cuantizacion incluye decodificacion especulativa mediante una cabeza MTP y una tabla de n-gramas hasheada de 10,56 GB que se puede mantener en RAM o transmitir desde disco.

El repositorio esta etiquetado como image-text-to-text, lo que confirma capacidades de vision, y hereda la licencia Apache 2.0 del modelo base. No obstante, el autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones de paridad KL frente al modelo BF16, por lo que las evaluaciones disponibles son funcionales y no comparativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal + dispersa), vision tower y cabeza MTP |
| Parametros totales | 10.427.451.888 (segun safetensors; el nombre del modelo indica 35B-A3B, discrepancia no aclarada en la informacion) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el autor prueba con 8k y 16k en exllamav3) |
| Tipos de cuantizacion | EXL3 4.08 bpw (expertos 4.0 bpw, tronco 6 bpw, cabeza de salida 6 bpw, MTP 4 bpw, vision tower y embeddings en BF16) |
| Idiomas soportados | no disponible (la calibracion incluye chat vietnamita y multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exl3/exllamav3), 3 shards + tabla n-grama separada |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa y 40 capas, combinando atencion lineal con atencion dispersa para eficiencia en secuencias largas. Incluye un tower de vision (mantenido sin cuantizar en BF16 en esta version), proyecciones PLE, mezcladores de hyper-connection y una cabeza MTP de una capa para decodificacion especulativa. La cuantizacion EXL3 aplica 4.0 bpw a los expertos enrutados y 6 bpw al tronco, con codebook `mul1` y escalas de salida automaticas.

El proceso de calibracion uso 250 filas de 2048 columnas (350k tokens) con plantilla de chat renderizada, combinando no_robots (100), Magicoder (35), chat vietnamita (30), GSM8K con thinking (20), multilingue (25), Wikipedia (25) y aleatorio (15). Se aplicaron Hessianos por experto con `-mae 0.01` sobre 262k tokens muestreados por capa, Hessiano escalado y regularizacion 0.025. La conversion se realizo en 3× RTX 3090 en 1 h 46 min. No se detalla el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto en prosa (ingles y vietnamita probados) sin bucles ni palabras corruptas.
- Razonamiento con modo thinking controlable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Matematicas y logica: problemas de bat-and-ball, comparacion 2^100 vs 100^20 y problemas aritmeticos resueltos correctamente en la bateria de pruebas.
- Vision: OCR de hojas sinteticas, listado de formas, matematicas sobre tablas y lectura-multiplicacion (7391 × 3 = 22173) con resultados exactos.
- Descripcion de imagenes (fotos de gatos, dibujos de fresas) coherente y con sujetos correctos.
- Decodificacion especulativa mediante cabeza MTP integrada.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades agenticas multi-paso: el modelo base esta disenado para aplicaciones agenticas de horizonte largo, aunque no se detallan pruebas especificas.
- Multilingue: la calibracion incluye vietnamita y datos multilingues, pero no se especifica la lista de idiomas soportados.

## Casos de uso

- Inferencia local en GPU de consumo: el cuerpo del modelo ocupa unos 21 GB y cabe en una RTX 3090 de 24 GB con contexto de 8k, manteniendo la tabla n-grama en RAM, lo que permite desplegar un MoE multimodal en estaciones de trabajo sin servidores dedicados.
- Procesamiento de documentos con vision: OCR de hojas, extraccion de tablas y calculos aritmeticos sobre imagenes, adecuado para digitalizacion de facturas o formularios gracias al tower de vision sin cuantizar.
- Razonamiento asistido con modo thinking: problemas matematicos y logicos donde el control de `reasoning_effort` permite ajustar el coste computacional segun la dificultad de la tarea.
- Despliegue en tensor-parallel multi-GPU: con 4× RTX 3090 y `-tp` se alcanzan 30-127 t/s, util para servir el modelo a varios usuarios en un entorno de laboratorio o investigacion.
- Generacion de codigo y datos sinteticos: la calibracion incluye Magicoder y el modelo base soporta pipelines de Transformers, vLLM y SGLang, lo que facilita integrarlo en flujos de generacion de codigo y evaluacion automatizada.
- Prototipado de agentes multimodales: la combinacion de vision, thinking y decodificacion especulativa permite construir agentes que interpretan capturas de pantalla o imagenes y razonan en varios pasos, aunque la latencia debe validarse por caso.
- Investigacion en cuantizacion: el repositorio documenta la receta completa (calibracion, Hessianos, codebook) y sirve como referencia reproducible para estudiar el impacto de EXL3 a 4 bpw en modelos MoE.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar. La informacion disponible incluye una bateria funcional ejecutada en 4× RTX 3090 con tensor-parallel y MTP activo:

| Prueba | Resultado |
|---|---|
| Prosa (historia EN 342 tok, 3 frases sensoriales EN, 120 palabras vietnamita, analogia EN) | 4/4 limpias, sin bucles ni palabras rotas |
| Thinking (bat-and-ball, 3 cajas de manzanas en high y low, 2^100 vs 100^20, 17 ovejas) | 5/5 correctas, 24-301 tokens de pensamiento |
| Vision: OCR sintetico, listado de formas, matematicas de tabla (12.6), lectura-multiplicacion (7391 × 3 = 22173) | 4/4 exactas |
| Vision: descripcion de foto de gato y dibujo de fresa | coherentes, sujetos correctos |
| Velocidad en 4× RTX 3090 | 30-127 t/s segun prompt; 102 s para toda la bateria con carga |
| Velocidad en 1× RTX 3090 (8k contexto, MTP, tabla en RAM) | 72 t/s media en prosa (75 / 68 / 61 / 84) |

No se ejecuto paridad KL ni top-1 frente al modelo BF16, ni deltas de MMLU, ni medicion de tasa de rechazo. Estos datos no estan disponibles.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 21 GB para el cuerpo del modelo en EXL3 4.08 bpw; la tabla n-grama de 10,56 GB se puede mantener en RAM (`-ngr`) o transmitir desde disco.
- GPU recomendadas: RTX 3090 (24 GB) para contexto corto en una sola tarjeta; 4× RTX 3090 en tensor-parallel para contexto mayor y mayor throughput; A100/H100 no probadas en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB con contexto de 8k y MTP activo, segun las mediciones del autor.
- Opciones de despliegue: exllamav3 (motor nativo del formato EXL3); el modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta requiere exllamav3.
- Latencia y throughput: 30-127 t/s en 4× RTX 3090 segun longitud de prompt (los prompts cortos estan limitados por prefill); 72 t/s de media en 1× RTX 3090 con 8k de contexto.
- Comando de carga de referencia: `python examples/chat.py -m <modelo> -tp -gs 18,18,18,18 -mtp -ngr -cs 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.0bpw (este) | 10.427.451.888 segun safetensors; 35B-A3B nominal | no disponible | EXL3 4.08 bpw | Apache 2.0 | Hugging Face, 69 descargas |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B-A3B nominal | no disponible | BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Servicio Qwen Cloud / blog |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparacion con otros modelos de la misma categoria (por ejemplo, otros MoE multimodales de 30-40B) no esta disponible.

## Limitaciones y advertencias

- No se ha medido la paridad KL ni top-1 frente al modelo BF16, por lo que se desconoce la degradacion exacta introducida por la cuantizacion a 4 bpw en los expertos.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni medicion de tasa de rechazo; el comportamiento es el del modelo base sin modificar.
- La tabla n-grama de 10,56 GB anade requisitos de RAM o E/S de disco que pueden afectar a la latencia si no se mantiene en memoria.
- El contexto maximo no esta documentado; las pruebas se limitan a 8k y 16k, y el rendimiento en contextos muy largos no esta validado.
- Los idiomas soportados no estan listados; solo se probo prosa en ingles y vietnamita.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- Requiere exllamav3 con soporte para `Qwen4MoeForConditionalGeneration` (rama `dev` con el merge de la arquitectura Qwen4); no es compatible directamente con vLLM o SGLang en este formato.
- El repositorio tiene 69 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/catonooka/Qwen4-35B-A3B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- Perfil del autor en X: https://x.com/catonooka
