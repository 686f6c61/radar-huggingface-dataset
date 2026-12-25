# EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4

## Resumen

Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 es una cuantizacion de 4 bits del checkpoint de 16 bits `meta-models/Muse-Glimmer-1.5-30B` (revision `4bc2b405`), realizada por EliovpAI mediante un proceso propio de GPTQ. El objetivo es ejecutar un modelo de 30.000 millones de parametros en una unica GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB) con el contenedor Paiton, que integra vLLM sobre ROCm. El repositorio ocupa 19,5 GB e incluye pesos en formato safetensors modificados, no compatibles con cargadores estandar.

La cuantizacion combina pesos INT4 en las capas lineales con activaciones en 8 bits (E4M3) transformadas a una base Hadamard-128 en bloque, de ahi la denominacion W4A8. Segun el autor, la perplexity medida como divergencia KL frente al modelo de 16 bits es de 0,032 en 127 textos de prueba y de 0,024 en 359 textos de razonamiento, con una coincidencia del 94,0 % en el token mas probable.

El modelo soporta hasta 262.144 tokens de contexto, razonamiento configurable mediante el parametro `reasoning_effort` (valores `low`, `medium`, `high` y `xhigh`) y decodificacion especulativa mediante un drafter alojado en un repositorio separado. La parte de vision esta presente en el repositorio en BF16 (`vision.safetensors`, 3,8 GB) pero el lanzador todavia no la utiliza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 bloques (según la model card del autor); detalles internos no disponibles |
| Parametros totales | 30.000 millones (indicado en el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | INT4 (niveles -8 a 7, una escala de 16 bits por cada 128 pesos de una fila) en capas lineales; int8 con escala de 32 bits por fila en matriz de salida y embedding; activaciones cuantizadas a 8 bits (E4M3) en base Hadamard-128 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso adicional en `USAGE_POLICY.md`) |
| Formato de pesos | safetensors modificados, cargables solo mediante el plugin Paiton para vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 bloques segun la documentacion del autor. La cuantizacion se aplica sobre las capas lineales de esos bloques en INT4 con una escala de 16 bits cada 128 pesos por fila. Las entradas de las proyecciones q, k, v y gate, asi como las de gate y up del MLP, se almacenan en una base Hadamard-128 en bloque; en tiempo de ejecucion el runtime transforma las activaciones a esa base, las cuantiza a 8 bits E4M3 por token y ejecuta la multiplicacion. La matriz de salida y el embedding de tokens se guardan en int8 con escala de 32 bits por fila, mientras que las normas y la parte de vision permanecen en BF16 sin cambios. El archivo `trunk/w3rot-manifest.json` contiene el tamano y el checksum de cada fichero del paquete.

La calibracion del proceso GPTQ utilizo 2 millones de tokens procedentes de FineWeb-Edu, OASST2, CodeFeedback, NuminaMath-CoT, Hermes function calling, Aya y Cosmopedia (los seis ultimos bajo Apache 2.0), ademas de trayectorias de SWE-Gym (MIT). El autor indica que la decodificacion especulativa se apoya en un drafter independiente que ve solo los ultimos 2.048 tokens, por lo que en respuestas que repiten texto mas lejano se aceptan menos borradores. No se detalla el metodo exacto de entrenamiento del modelo base (si hubo RLHF o DPO) ni el numero total de tokens de preentrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento configurable mediante `reasoning_effort` con cuatro niveles: `low`, `medium`, `high` y `xhigh` (por defecto).
- Resolucion de problemas matematicos (GSM8K) y generacion de codigo (HumanEval) segun los resultados publicados por el autor.
- Soporte de llamadas a funciones y herramientas, evidenciado por el uso de Hermes function calling en la calibracion y por la mencion a `response_format` en la seccion de limites.
- Contexto largo de hasta 262.144 tokens, adecuado para conversaciones extensas y procesamiento de documentos largos.
- Decodificacion especulativa mediante drafter externo, con aceptacion dependiente de los ultimos 2.048 tokens.
- Capacidad de vision en BF16 presente en el repositorio (`vision.safetensors`), pero no activada por el lanzador en esta version.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno de hasta 262.144 tokens, lo que permite conservar el historial completo de una sesion sin truncar, con un throughput total de hasta 649,9 tokens por segundo con 8 peticiones simultaneas en una unica R9700.
- Generacion de codigo asistida en IDE: con un 98,8 % en HumanEval (frente al 99,1 % del modelo de 16 bits) y soporte de tool calling, puede integrarse en asistentes de completado o revision de codigo con llamadas a herramientas externas.
- Razonamiento matematico en pipelines de evaluacion o tutoria: el modo `reasoning_effort` permite ajustar la profundidad de razonamiento; en GSM8K mantiene el 97,0 % del modelo original.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y una velocidad de lectura de prompt de 3.091 tokens/s a 47K tokens, es adecuado para resumir o extraer informacion de contratos, informes o expedientes extensos.
- Agentes multi-paso en entornos de desarrollo: las trayectorias SWE-Gym usadas en la calibracion y el soporte de function calling lo hacen apto para tareas encadenadas de edicion y ejecucion de codigo.
- Despliegue en infraestructura AMD sin GPUs NVIDIA: al ejecutarse sobre una unica Radeon AI PRO R9700 (32 GB) mediante el plugin Paiton y vLLM sobre ROCm, permite servir un modelo de 30B en entornos AMD.
- Extraccion estructurada con JSON: aunque el autor advierte de un mayor riesgo de respuestas incompletas con `response_format`, el uso con esquemas sencillos y `max_tokens` acotado puede servir para clasificacion o extraccion de campos.

## Benchmarks y rendimiento

Los datos siguientes provienen del autor y se midieron en una unica Radeon AI PRO R9700 a 300 W con la imagen `muse-glimmer-1.5-30b-rocm10-vllm033-20261224-r1`:

| Metrica | Resultado |
|---|---|
| Decodificacion ponderada, 1 peticion, con / sin razonamiento (BetterBench, prompts cortos) | 183,6 / 217,6 tok/s |
| Throughput total, 1 / 2 / 4 / 8 peticiones simultaneas, prompts cortos | 161,7 / 292,8 / 459,7 / 649,9 tok/s |
| Lectura de prompt, 47K tokens | 3.091 tok/s |
| Divergencia KL frente al modelo de 16 bits, 127 textos de prueba | 0,032 (94,0 % de coincidencia en el token mas probable) |
| Divergencia KL en 359 textos de razonamiento | 0,024 |

| Benchmark | Modelo de 16 bits | Esta cuantizacion |
|---|---|---|
| GSM8K | 97,0 % | 97,0 % |
| HumanEval | 99,1 % | 98,8 % |
| MMLU-Pro | 83,8 % | 81,8 % |

El autor indica que en QualityBench (siete pruebas, 3.977 preguntas) no hay diferencia significativa frente al modelo de 16 bits con `reasoning_effort` en `low`, y que con `xhigh` se pierde 0,6 puntos en el conjunto total (1,4 con GSM8K segun la escala de QualityBench). Estas pruebas de calidad se ejecutaron en una MI355X con kernels estandar, no en la R9700.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 19,5 GB; el autor confirma la ejecucion en una unica GPU de 32 GB (Radeon AI PRO R9700) con espacio para pruebas de memoria adicionales.
- GPU objetivo: AMD Radeon AI PRO R9700 (`gfx1201`, arquitectura RDNA4, 32 GB, 300 W de consumo).
- GPUs de referencia para pruebas de calidad: AMD MI355X (indicado por el autor como plataforma de las pruebas de QualityBench).
- Compatibilidad con GPUs de consumo: no se documenta; no hay datos sobre ejecucion en modelos como RTX 4090 u otras RDNA4 de menor memoria.
- Opciones de despliegue: unicamente el plugin Paiton para vLLM sobre ROCm (`https://github.com/Eliovp-BV/paiton-vllm-plugin`). El autor advierte explicitamente de que otros programas no pueden cargar este formato; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla de benchmarks, 183,6 a 217,6 tok/s por peticion en prompts cortos y hasta 649,9 tok/s agregados con 8 peticiones concurrentes; la lectura de prompt a 47K tokens alcanza 3.091 tok/s.
- Advertencia de hardware: el drafter reside en un repositorio separado y su biblioteca es mas reciente que la usada en las pruebas de respuesta, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4 (este) | 30B (no verificado) | 262.144 | GSM8K 97,0 %; HumanEval 98,8 %; MMLU-Pro 81,8 % | Apache 2.0 | HF, solo plugin Paiton |
| Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4 | 30B (no verificado) | No disponible | No disponible; KL 0,055 frente a 0,032 de esta version | Apache 2.0 | HF, solo plugin Paiton |
| Muse-Glimmer-1.5-30B (16 bits, base) | 30B | No disponible | GSM8K 97,0 %; HumanEval 99,1 %; MMLU-Pro 83,8 % | Apache 2.0 | HF |
| Otras cuantizaciones del modelo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada sobre modelos de la competencia (por ejemplo, Llama 3 o Qwen de tamano comparable) para establecer una comparacion directa.

## Limitaciones y advertencias

- No se han ejecutado pruebas de seguridad sobre este modelo modificado; los resultados de seguridad y benchmarks de Meta corresponden a los pesos originales y no son extrapolables.
- Mayor riesgo de respuestas incompletas con `response_format` (JSON schema): el modelo puede rellenar la salida con espacios o saltos de linea hasta alcanzar el limite de tokens, dejando el JSON incompleto. El autor recomienda nombrar los campos en el prompt, fijar `max_tokens` y tratar `finish_reason` igual a `length` como error. El modelo de 16 bits muestra el mismo comportamiento, pero esta cuantizacion lo hace con mayor frecuencia.
- Conocimiento del modelo acotado al 28 de febrero de 2026 (segun la model card de Meta).
- Perdida de calidad con el modo `xhigh` (por defecto): 0,6 puntos en QualityBench respecto al modelo de 16 bits, y 1,4 puntos con GSM8K en la escala de esa prueba.
- Rendimiento dependiente de la longitud del prompt: con prompts largos la generacion es mas lenta porque cada paso tarda mas, y la aceptacion del drafter especulativo disminuye cuando la respuesta repite texto mas alla de los ultimos 2.048 tokens.
- Formato propietario del plugin Paiton: no es cargable por vLLM estandar, llama.cpp, Ollama, TGI ni otros runtimes.
- Licencia: Apache 2.0, pero se debe consultar `USAGE_POLICY.md` antes de usar los pesos; entre otras restricciones, excluye el uso por personas menores de 18 anos.
- No se dispone de informacion sobre idiomas soportados; la calibracion incluyo datasets en ingles principalmente.
- El modelo base es de Meta; el autor declara no tener afiliacion ni respaldo por parte de Meta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W4A8-Paiton-RDNA4
- Modelo base de 16 bits: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion alternativa de 3 bits: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-W3A8-Paiton-RDNA4
- Drafter para decodificacion especulativa: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Plugin Paiton para vLLM: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo (opciones, QualityBench, esquemas JSON): https://github.com/Eliovp-BV/paiton-vllm-plugin/tree/main/models/Muse-Glimmer-1.5-30B
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
