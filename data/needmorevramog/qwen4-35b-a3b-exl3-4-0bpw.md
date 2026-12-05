# needmorevramog/Qwen4-35B-A3B-exl3-4.0bpw

## Resumen

Qwen4-35B-A3B-exl3-4.0bpw es una cuantizacion EXL3 en 4 bits del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen. La publica el usuario needmorevramog en Hugging Face y esta pensada para su uso con exllamav3, la libreria de inferencia de turboderp. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad image-text-to-text, es decir, acepta tanto imagenes como texto como entrada. Esta cuantizacion resuelve el problema de desplegar un modelo MoE multimodal en hardware de consumo: reduce el peso en disco a 30,95 GB y permite ejecutarlo en una unica GPU de 24 GB con contexto de 128K.

El checkpoint original esta en BF16 y esta cuantizado a 4.0 bits por peso (bpw) en las capas del decodificador, con la cabeza de salida a 8 bpw, la torre de vision a 6 bpw y los embeddings de tokens en BF16 sin cuantizar. Una particularidad importante es la tabla de embeddings de n-gramas, cuantizada a 4 bpw con trellis EXL3, que ocupa 10,56 GB y se mantiene en RAM del sistema o se lee de disco, nunca en VRAM.

La relevancia de esta ficha es practica: demuestra que un modelo MoE multimodal de gran tamano puede correr en una RTX 3090 con decodificacion especulativa MTP y una perdida de precision medida y acotada frente al BF16 de referencia. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), cuantizado en formato EXL3 |
| Parametros totales | 10.146.930.304 (10,15 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (el nombre del modelo base sugiere 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 131.072 tokens (128K, segun el ejemplo de ejecucion con `-cs 131072`) |
| Tipos de cuantizacion | EXL3 4.0 bpw (codebook `mul1`) en decodificador, 8 bpw en cabeza de salida, 6 bpw en torre de vision, 4 bpw en MTP draft head, 4 bpw trellis en tabla de n-gramas, BF16 en embeddings de tokens |
| Idiomas soportados | no disponible (la calibracion incluye datos multilingues, pero no se lista el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere exllamav3 1.7.0 o superior) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal: procesa texto e imagenes y genera texto. La cuantizacion conserva la estructura del modelo original pero comprime los pesos del decodificador a 4.0 bpw mediante el codebook `mul1` de EXL3. La torre de vision se mantiene a mayor precision (6 bpw) y la cabeza de salida a 8 bpw, lo que preserva la calidad en las partes mas sensibles del modelo. Los embeddings de tokens quedan en BF16.

El proceso de calibracion uso 801 filas de 2.048 tokens (1,29 millones de tokens) en formato chat de Qwen4. Las respuestas de calibracion las genero el propio modelo BF16 original (675K tokens de sus propias respuestas), cubriendo chat, codigo, llamadas a herramientas, tareas agenticas, razonamiento, multilingue, salida estructurada y contexto largo, con el modo de razonamiento activado y desactivado. El checkpoint fuente es el BF16 original. La cuantizacion incluye una cabeza de borrador MTP (multi-token prediction) a 4 bpw que habilita decodificacion especulativa, y una tabla de n-gramas que se mantiene fuera de VRAM para no consumir memoria de GPU.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo de hasta 128K tokens.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento (etiquetas think) activable y desactivable.
- Generacion de codigo y tareas de programacion, segun la composicion de los datos de calibracion.
- Llamadas a herramientas (tool calling) y function calling.
- Tareas agenticas y razonamiento multi-paso.
- Salida estructurada (JSON y formatos equivalentes).
- Capacidades multilingues (presentes en la calibracion, sin lista cerrada de idiomas).
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Uso de tabla de n-gramas para acelerar la generacion, opcionalmente en RAM o desde disco.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno de hasta 128K tokens de contexto, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, formularios escaneados o diagramas junto con instrucciones de texto para extraer informacion estructurada.
- Generacion de codigo en produccion: soporta tool calling y salida estructurada, de modo que se integra en pipelines que necesitan invocar funciones o devolver parches en formato fijo.
- Agentes autonomos multi-paso: la combinacion de llamadas a herramientas, razonamiento con etiquetas think y contexto largo permite encadenar pasos de planificacion y ejecucion en un mismo bucle.
- Despliegue en estaciones de trabajo con una sola GPU: con 21 GB de VRAM en una RTX 3090 y contexto de 128K, sirve para prototipos y entornos de desarrollo sin clúster.
- Procesamiento por lotes con throughput alto: la decodificacion especulativa MTP y la tabla de n-gramas en RAM reducen el coste por token en cargas de generacion masiva.
- Asistentes de documentacion tecnica: el contexto largo y el soporte multilingue permiten resumir y responder preguntas sobre manuales extensos.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye una evaluacion de fidelidad frente al BF16 original:

| Metrica | Este EXL3 4.0 bpw | BF16 a batch 2 (suelo de ruido) |
|---|---|---|
| Mismo token top-1 que BF16 | 95,64% | 98,19% |
| KLD media | 0,0343 | 0,0071 |
| KLD mediana | 0,00012 | 0,00002 |
| KLD percentil 99 | 0,552 | 0,119 |
| Perplejidad (BF16: 1,3158) | 1,3508 (+2,66%) | 1,3162 (+0,03%) |

El conjunto de prueba son 164 filas de 4.096 tokens (135.985 posiciones) generadas por el modelo original sobre prompts no usados en calibracion. La KLD se calcula sobre los 64 tokens mas probables del BF16 mas un bucket para el resto del vocabulario.

## Requisitos de hardware

- VRAM estimada: unos 21 GB en una RTX 3090 con contexto de 128K y cache KV de 8 bits (`-cs 131072 -cq 8`).
- GPU recomendadas: RTX 3090 (24 GB) como minimo verificado; GPUs con 24 GB o mas (RTX 4090, A100, H100) dan margen adicional.
- Cabe en GPU de consumo: si, en RTX 3090 con la configuracion indicada. La tabla de n-gramas (10,56 GB) debe residir en RAM del sistema o leerse de disco, nunca en VRAM.
- Opciones de despliegue: exllamav3 1.7.0 o superior (ejemplo `examples/chat.py` con `-mode qwen4 -ngr -mtp`) y tabbyAPI con `ngram_ram: true` y `draft_mode: mtp`.
- Latencia y throughput: no disponibles de forma numerica; la model card solo indica que la decodificacion MTP y la tabla de n-gramas en RAM mejoran el rendimiento frente a leer la tabla de disco en cada forward pass.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-exl3-4.0bpw (este) | 10,15 mil millones (safetensors) | 128K | EXL3 4.0 bpw | Apache 2.0 | Cuantizacion para exllamav3, incluye MTP y tabla de n-gramas |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 safetensors | Apache 2.0 | Modelo original sin cuantizar, referencia de precision |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | No se dispone de datos de otras cuantizaciones en la informacion |

## Limitaciones y advertencias

- Perdida de precision medible: el 4,36% de tokens top-1 no coincide con el BF16 y la perplejidad sube un 2,66%; para tareas muy sensibles a la precision conviene validar contra el modelo original.
- Requiere exllamav3 1.7.0 o superior; no es compatible con llama.cpp, Ollama, vLLM ni TGI en este formato.
- La tabla de n-gramas (10,56 GB) no cabe en VRAM en GPUs de 24 GB; sin `-ngr` o `ngram_ram` se lee de disco en cada forward pass y el rendimiento cae.
- La calibracion se hizo con respuestas del propio modelo, lo que puede favorecer el estilo del BF16 y no refleja necesariamente el rendimiento en dominios ajenos a los datos de calibracion.
- No se publica lista de idiomas soportados ni evaluacion de sesgos; el riesgo de alucinacion es el del modelo base y no se ha medido de forma independiente en esta cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales.
- Los parametros totales reportados (10,15 mil millones) no coinciden con la denominacion "35B" del nombre del modelo base; conviene verificar la configuracion real antes de dimensionar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/needmorevramog/Qwen4-35B-A3B-exl3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria exllamav3: https://github.com/turboderp-org/exllamav3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
