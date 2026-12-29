# Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix

## Resumen

Qwen4-35B-A3B-W4A16-Russian-Fix es una variante afinada del modelo Qwen4-35B-A3B en su version cuantizada a 4 bits (W4A16) con AutoRound, publicada por Globus-AI. El modelo hereda la arquitectura MoE de Qwen4 con 35.000 millones de parametros totales y unos 3.000 millones activos, y anade una correccion especifica para el ruso: la LoRA "Russian Fix" de Globus-AI se ha fusionado en el tensor `lm_head.weight`, de modo que el resto de pesos permanece identico al modelo base cuantizado.

El problema que aborda es la contaminacion linguistica del modelo base al generar texto en ruso: inserciones de palabras inglesas, caracteres chinos y terminos con mezcla de cirilico y latino. Segun las mediciones del autor sobre 55 preguntas rusas en una RTX 4090 con vLLM 0.36.0, la proporcion de respuestas con errores reales baja de 34 de 39 a 3 de 77 en dos ejecuciones, manteniendo la velocidad en 160 tokens/s. Es relevante para desarrolladores que quieran ejecutar un MoE de 35.000 millones en una unica GPU de 24 GB con salida en ruso limpia.

El modelo esta pensado para vLLM sobre una GPU consumer de 24 GB con la configuracion documentada (contexto maximo de 65.536 tokens, cuantizacion de KV cache en fp8) y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en la familia Qwen4 |
| Parametros totales | 35.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 65.536 tokens (configuracion verificada en vLLM; el modelo base podria soportar mas, no disponible) |
| Tipos de cuantizacion | W4A16 (pesos int4, activaciones fp16) generada con AutoRound; formato `compressed-tensors` para vLLM |
| Idiomas soportados | Ruso (ru) e ingles (en), segun los metadatos de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, repartidos en cuatro shards; cuantizacion W4A16 en formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion W4A16 se genero con AutoRound sobre el checkpoint de Qwen4-35B-A3B y se empaqueta en el formato `compressed-tensors` que consume vLLM. El repositorio conserva los scripts del autor de la cuantizacion, incluido `launch.sh` con soporte de MTP (decodificacion especulativa), aunque el autor indica que MTP no se ha probado con la correccion aplicada.

Sobre el checkpoint cuantizado (revision `4ffea364` de ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound), Globus-AI ha fusionado su LoRA "Russian Fix" en un unico tensor, `lm_head.weight` del shard `model-00004-of-00004.safetensors`. El resto de pesos, el tamano del repositorio y los requisitos de GPU son los del modelo base. Los detalles del entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada; la idea de aplicar la correccion sobre la capa de salida se atribuye a LPFchan.

## Capacidades

- Generacion de texto en ruso e ingles, con una tasa reducida de inserciones de palabras extranjeras, caracteres chinos y terminos de alfabeto mixto.
- Razonamiento y conocimiento general (pruebas informales en Global-MMLU y GSM8K sobre una compilacion UD-IQ4_XS, no sobre este checkpoint W4A16).
- Soporte de tool calling y function calling, verificado con el parser `qwen4` de vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Modo de razonamiento controlable mediante `enable_thinking`, con parser dedicado en vLLM (`--reasoning-parser qwen4`).
- Salida en JSON conforme a esquema, comprobada en pruebas del autor.
- Capacidad multimodal de entrada de imagen (limitada a 4 imagenes por prompt en la configuracion documentada; el video se desactiva con `"video":0`).
- Traduccion ruso-ingles y generacion de codigo en Python, segun las pruebas del autor.
- Recuperacion de informacion en contextos de hasta 24.000 tokens en las pruebas realizadas.
- Decodificacion especulativa MTP disponible en los scripts del repositorio, pero no verificada con la correccion aplicada.

## Casos de uso

- Atencion al cliente en ruso: el modelo gestiona conversaciones multi-turno con hasta 65.536 tokens de contexto, lo que permite mantener el historial completo de una sesion sin truncar. La correccion sobre `lm_head` reduce las inserciones de terminos en ingles o chino que el modelo base producia en respuestas rusas.
- Asistentes de programacion para desarrolladores rusoparlantes: con tool calling y salida JSON validada, el modelo puede invocarse desde pipelines que ejecuten herramientas y parseen respuestas estructuradas, manteniendo la terminologia tecnica en ingles cuando sea necesario.
- Procesamiento de documentacion tecnica en ruso: dado su soporte de contexto largo y su capacidad de recuperacion de informacion en textos de decenas de miles de tokens, es util para resumir o consultar manuales extensos.
- Traduccion ruso-ingles: las pruebas del autor confirman que la traduccion hacia ingles funciona; el modelo puede integrarse en flujos de localizacion de contenido.
- Clasificacion y extraccion estructurada con JSON: con `chat_template_kwargs` de thinking desactivado, se obtienen respuestas rapidas y parseables para tareas de extraccion de datos en lote.
- Despliegue en entornos con una unica GPU de 24 GB: la configuracion verificada con vLLM cabe en una RTX 4090 con ~1 GB libre, lo que permite servir el modelo con Docker sin infraestructura adicional.
- Analisis de imagenes con texto en ruso: el soporte multimodal (hasta 4 imagenes por prompt en la configuracion documentada) permite tareas de descripcion o extraccion de informacion de capturas y documentos escaneados.

## Benchmarks y rendimiento

Las mediciones del autor corresponden a 55 preguntas en ruso (40 generales y 15 de informatica), en una RTX 4090 con vLLM 0.36.0, thinking desactivado, sobre dos ejecuciones. Los porcentajes se calculan sobre respuestas con texto y una revision manual asistida por modelo de lenguaje.

| Metrica | Modelo base | Esta version (dos ejecuciones) |
|---|---|---|
| Respuestas con texto | 39 | 77 |
| Con error real (revision manual) | 34 (87 %) | 3 (4 %) |
| Contador: palabras extranjeras | 33 (85 %) | 13 (17 %) |
| Contador: caracteres chinos | 17 (44 %) | 0 |
| Contador: palabras de alfabeto mixto | 19 (49 %) | 3 (4 %) |
| Velocidad | 160 tokens/s | 160 tokens/s |

Los tres errores restantes fueron "НастройHeap", "кHeap" y "эНPS". El autor advierte que el contador automatico marcaria incluso usos correctos de terminos como `cgroup`, `reflog` o `swap`, por lo que la cifra principal es la revision manual, realizada por un modelo de lenguaje y no a ciegas.

Pruebas de conocimiento general realizadas sobre una compilacion distinta, UD-IQ4_XS en llama.cpp, con la misma correccion:

| Benchmark | Sin correccion | Con correccion |
|---|---|---|
| Global-MMLU en ruso | 292 de 360 | 286 de 360 |
| GSM8K | 39 de 40 | 40 de 40 |

No se han publicado resultados de benchmarks en formato estandar (MMLU, HumanEval o similares) sobre este checkpoint W4A16.

## Requisitos de hardware

- VRAM: la configuracion verificada cabe en una GPU de 24 GB (RTX 4090) con aproximadamente 1 GB libre; el autor indica que no deben ejecutarse otros procesos en esa tarjeta. El repositorio pesa 47,5 GB, por lo que se necesita ese espacio en disco.
- GPU recomendadas: RTX 4090 (24 GB, configuracion documentada). Otras GPU con 24 GB o mas no se mencionan en la informacion disponible.
- Cabe en GPU consumer: si, en RTX 4090 con los parametros documentados.
- Opciones de despliegue: vLLM 0.36.0 en Docker (`vllm/vllm-openai:v0.36.0`) es la unica ruta verificada, con `--kv-cache-dtype fp8`, `--kv-cache-memory-bytes 1780000000`, `--max-model-len 65536`, `--max-num-seqs 1`, `--max-num-batched-tokens 4096`, `--enable-prefix-caching` y las variables `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. Otras rutas no estan documentadas para este formato.
- Latencia y throughput: 160 tokens/s en RTX 4090 con la configuracion anterior; no se indica la latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ruso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix | 35.000 M totales, 3.000 M activos | 65.536 tokens (configuracion W4A16) | 3/77 respuestas con error en prueba del autor | Apache 2.0 | Hugging Face, vLLM 0.36.0 |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | 35.000 M totales, 3.000 M activos | 65.536 tokens (configuracion W4A16) | 34/39 respuestas con error en la misma prueba | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (modelo original) | 35.000 M totales, 3.000 M activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos con modelos similares de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La correccion es un penalizador sobre la capa de salida, no una prohibicion: siguen siendo posibles inserciones de palabras extranjeras o de alfabeto mixto, aunque la tasa se reduzca.
- Efecto secundario documentado: se reducen tambien los terminos ingleses legitimos que no figuren en la lista de terminos de la correccion.
- No verificado con thinking activado, con MTP ni en otros idiomas con cirilico (ucraniano, bielorruso, etc.).
- Las pruebas de benchmarks generales se hicieron sobre otra compilacion (UD-IQ4_XS en llama.cpp), no sobre este checkpoint W4A16.
- El monitoreo automatico de errores linguisticos sobrecuenta problemas (marca terminos tecnicos correctos como `cgroup`, `reflog` o `swap`), y la revision manual fue asistida por un modelo de lenguaje, no a ciegas.
- La revision manual depende de evaluaciones reducidas (55 preguntas, dos ejecuciones) y no es un protocolo de evaluacion completo.
- Riesgo de alucinacion y sesgos: no documentados para este modelo; las limitaciones del modelo base subyacente no se detallan en la informacion disponible.
- En la configuracion documentada solo se recomienda `--max-num-seqs 1`, lo que limita el paralelismo de peticiones; otras configuraciones no se han probado.
- La licencia Apache 2.0 permite uso comercial, pero los pesos del modelo base Qwen4 imponen las condiciones de su propia licencia, no detallada en la informacion disponible.
- El formato `compressed-tensors` requiere vLLM con soporte especifico; otras herramientas de inferencia no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix
- Modelo base cuantizado: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Russian Fix: https://huggingface.co/Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA
- LoRA Multilingual Fix de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
