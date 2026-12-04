# Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake

## Resumen

Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Morrowmake bajo el formato propietario FITQ 1.0. El modelo base es un MoE hibrido multimodal de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atencion completa, 256 expertos enrutados por capa con top-8 activos, un experto compartido, mezcladores de hiperconexion de 4 flujos y una torre de vision de 27 capas. El checkpoint resultante ocupa 44,19 GB en un unico fichero `.fitq` y esta disenado para ejecutarse en una GPU de 32-64 GB o en dos GPU de 24 GB con `--tp 2`.

La relevancia de esta publicacion es doble. Por un lado, demuestra que es posible comprimir un MoE multimodal de gran tamano manteniendo todas las proyecciones de atencion y DeltaNet en 6-8 bits y sin ningun experto por debajo de 3 bits. Por otro lado, introduce una tabla n-gram de 20,48 mil millones de parametros que reside en RAM del host en lugar de VRAM, lo que reduce la huella de pesos en GPU a 21,35 GiB para el tronco de texto. La licencia es Apache 2.0, heredada del modelo base.

El checkpoint no incluye las capas MTP integradas; en su lugar, el autor ofrece un drafter independiente DFlash2 de 455,7 MB para decodificacion especulativa. No se ha ejecutado ningun fine-tuning: la publicacion es exclusivamente una cuantizacion con calibracion Hessiana secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido multimodal: 40 capas (30 Gated DeltaNet + 10 full-attention), 256 expertos enrutados por capa con top-8 activo, experto compartido, mezcladores de hiperconexion de 4 flujos, torre de vision de 27 capas |
| Parametros totales | no disponible (el modelo base se denomina 35B-A3B; el checkpoint incluye una tabla n-gram de 20,48B en RAM) |
| Parametros activos | no disponible (top-8 de 256 expertos por capa segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis de precision mixta: expertos enrutados 3-8 bpw, atencion y DeltaNet 6-8 bpw, `lm_head` 8 bpw, embeddings y tabla n-gram en `int8row`; partes exactas en bf16/fp16/fp32 |
| Idiomas soportados | no disponible (la evaluacion externa cubre 10 idiomas equilibrados, sin listado explicito) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.fitq` (un unico fichero de 44.192.106.240 bytes, 32.196 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido con atencion lineal de tipo Gated DeltaNet en 30 de sus 40 capas y atencion completa en las 10 restantes. Cada capa contiene 256 expertos enrutados con activacion top-8 y un experto compartido. Los mezcladores de hiperconexion de 4 flujos y las proyecciones PLE completan el diseno. La torre de vision tiene 27 capas y procesa entradas de imagen junto al texto, lo que justifica la etiqueta `image-text-to-text`. El checkpoint cuantizado omite las capas MTP integradas del original.

La cuantizacion se realizo con FITQ 1.0, una codificacion trellis de precision mixta que decodifica directamente a INT8 para ejecucion nativa en tensor cores INT8 sin tablas de busqueda. La asignacion de bits por experto se baso en sensibilidad medida, con un suelo estricto de 3 bits (distribucion: `t3` 2.018, `t3p5` 1.942, `t4` 4.339, `t5` 4.733, `t6` 6.424, `plain8` 1.024). La calibracion Hessiana fue secuencial sobre un corpus limpio de 640 filas x 2.048 tokens con respuestas del propio modelo BF16 en chat, codigo, matematicas, multilingue, salida estructurada y uso de herramientas. No se aplico fine-tuning de pesos, escalas ni normas.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline `image-text-to-text` y la torre de vision de 27 capas permiten entrada conjunta de imagen y texto.
- Razonamiento multi-paso y uso de herramientas: el corpus de calibracion incluye uso de herramientas y salida estructurada, lo que sugiere soporte de tool calling en el modelo base.
- Codigo y matematicas: presentes en el corpus de calibracion junto a chat y multilingue.
- Capacidades multilingues: la evaluacion externa cubre 10 idiomas equilibrados, aunque no se detalla la lista.
- Decodificacion especulativa: compatible con el drafter DFlash2 independiente de 455,7 MB.
- Ejecucion en INT8 nativo: el formato FITQ decodifica a INT8 para tensor cores sin tablas de busqueda.
- Particionado de tensor: compatible con `TP=1` y `TP=2` (`--tp-safe 2`).

## Casos de uso

- Inferencia multimodal en dos GPU de 24 GB: el checkpoint cabe con `--tp 2` dejando la tabla n-gram de 20,48B en RAM del host, lo que permite desplegar un MoE multimodal en hardware de consumo profesional sin renunciar a la torre de vision.
- Servicio de chat con imagenes en produccion: la combinacion de atencion Gated DeltaNet (30 capas) y atencion completa (10 capas) reduce el coste de contexto largo, adecuado para conversaciones multi-turno con capturas o documentos escaneados.
- Generacion de codigo asistida: el corpus de calibracion incluye codigo y salida estructurada, y el soporte de tool calling del modelo base permite integrarlo en pipelines de CI/CD o asistentes de IDE.
- Razonamiento matematico con verborrea controlada: el checkpoint mantiene `lm_head` a 8 bpw y todas las proyecciones de atencion a 6-8 bpw, lo que preserva la fidelidad en tareas de cadena de pensamiento donde los errores de cuantizacion se acumulan.
- Procesamiento de documentos multilingues: la evaluacion externa sobre 10 idiomas y 6 dominios sugiere uso en extraccion de informacion y resumen de documentos en varios idiomas.
- Despliegue con decodificacion especulativa: emparejado con el drafter DFlash2 de 455,7 MB, adecuado para entornos interactivos donde la latencia por token es critica.
- Fine-tuning ligero sobre el checkpoint cuantizado: al mantener normas, routers, expertos compartidos y proyecciones PLE en bf16/fp16/fp32, es posible aplicar LoRA o adaptadores sobre las partes exactas sin descuantizar el tronco.

## Benchmarks y rendimiento

La model card no reporta benchmarks de tareas (MMLU, HumanEval, GSM8K). Reporta fidelidad de distribucion frente a los logits BF16 de referencia con `fitq eval`, mascara solo en tokens del asistente, ruta INT8 `a8` y `batch_size=16`.

| Conjunto de evaluacion | Tokens puntuados | KL directa | Suelo de ruido BF16 | Cociente quant/suelo | Top-1 | Top-5 | Cambios de alta confianza (p >= 0,90) | PPL (delta) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Respuestas propias disjuntas (48 filas) | 41.389 | 0,042308 | 0,022903 | 1,85x (1,62x en subconjunto de 12) | 94,31% | 99,81% | 0,108% (28/25.945) | 1,578 (+1,63%) |
| Corpus externo v2 (48 filas) | 32.102 | 0,028416 | 0,015654 | 1,82x (1,57x en subconjunto de 12) | 94,34% | 99,86% | 0,054% (9/16.606) | 3,755 (+0,23%) |

Cola de KL (`p95`/`p99`): 0,1949/0,6527 en respuestas propias y 0,1145/0,3438 en corpus externo. El suelo de ruido BF16 es aproximadamente 10 veces superior al de un modelo denso BF16 debido a las 30 capas Gated DeltaNet con hiperconexiones de 4 flujos.

## Requisitos de hardware

- VRAM estimada: 21,353 GiB de pesos de texto en GPU (unos 10,9 GiB por tarjeta con `--tp 2`); la tabla n-gram de 20,48B permanece en RAM del host en `int8row`.
- GPU recomendadas: una GPU de 32-64 GB (A100 40/80 GB, H100, RTX 6000 Ada) o dos GPU de 24 GB (RTX 4090, RTX 3090) con `--tp 2`.
- Cabe en GPU de consumo: si, en dos RTX 4090 o RTX 3090 de 24 GB con particionado de tensor; no cabe en una sola GPU de 24 GB.
- Opciones de despliegue: el formato `.fitq` requiere el decodificador de referencia C99 y el conversor del repositorio github.com/Morrowmake/fitq; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con el drafter DFlash2 de 455,7 MB puede reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-5.00bpw (este) | no disponible (base 35B-A3B) | no disponible | FITQ 5,00 bpw, 44,19 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ-2.90bpw | no disponible (base 35B-A3B) | no disponible | FITQ 2,90 bpw, 34,96 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible (base 35B-A3B) | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a modelos de la misma categoria. La comparativa se limita a las variantes FITQ del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- El formato `.fitq` es propietario y requiere el decodificador C99 del repositorio del autor; no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI.
- El checkpoint omite las capas MTP integradas; sin el drafter DFlash2 independiente no se dispone de decodificacion especulativa.
- La tabla n-gram de 20,48B reside en RAM del host, lo que exige memoria del sistema adicional no cuantificada en la model card.
- La fidelidad medida muestra un cociente quant/suelo de 1,82-1,85x, es decir, la cuantizacion anade aproximadamente el doble del ruido que el propio BF16 en batch; en produccion esto puede traducirse en degradacion en tareas de razonamiento largo.
- Los cambios de alta confianza (p >= 0,90) alcanzan el 0,108% en respuestas propias, lo que implica riesgo de alucinacion en contextos donde el modelo base ya era sensible.
- No se detalla la lista de idiomas soportados ni el contexto maximo, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el formato de cuantizacion y el decodificador de referencia deben verificarse para cumplir con los terminos del repositorio del autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-5.00bpw-Morrowmake
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante compacta 2,90 bpw: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ-2.90bpw-Morrowmake
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw-Morrowmake
- Repositorio FITQ (especificacion, conversor y decodificador C99): https://github.com/Morrowmake/fitq
