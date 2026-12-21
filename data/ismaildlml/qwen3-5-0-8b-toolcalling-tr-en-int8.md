# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-INT8 es una version cuantizada a 8 bits de Qwen/Qwen3.5-0.8B, un modelo de lenguaje de 752,8 millones de parametros, ajustado mediante LoRA (rango 16) para tool calling y function calling bilingue en turco e ingles. Lo publica el usuario ismaildlml y forma parte de una coleccion de tres checkpoints (BF16, INT8 y W4W8) que documentan un experimento de ingenieria de comportamiento en modelos pequenos.

El modelo resuelve un problema concreto: el Qwen3.5-0.8B original obtiene solo un 25,60 % en BFCL en turco, y tras el ajuste con datos bilingues alcanza un 66,80 % en BF16 y en INT8. La cuantizacion INT8 (bitsandbytes) mantiene la precision en BFCL turco e ingles frente a BF16 y reduce el uso de memoria residente en GPU aproximadamente un tercio, a costa de una caida notable de velocidad de decodificacion en una NVIDIA L4 (de 22,62 a 6,49 tokens/s).

La ficha corresponde a un checkpoint de investigacion con 62 descargas y sin licencia declarada en el Hub, por lo que su uso en produccion requiere revisar los terminos de los datos de entrenamiento y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 752.792.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (bitsandbytes); el autor publica tambien BF16 y W4W8 en la misma coleccion |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | no disponible en el Hub; el modelo base Qwen es Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B, un transformer de 752,8 millones de parametros de la familia Qwen3.5. Sobre el modelo base se aplico un ajuste LoRA de rango 16 con 2.080 ejemplos de entrenamiento (1.633 unicos, 70 % en turco), combinando datos sinteticos bilingues con tres fuentes publicas: bilalabic/turkish-tool-calling (CC BY 4.0, filtrado y remuestreado), Dbmaxwell/turkish-function-calling (MIT, filtrado y remuestreado) y el subconjunto de function calling de NousResearch/hermes-function-calling-v1 (Apache-2.0).

Tras fusionar el adaptador se cuantizo el modelo a 8 bits con bitsandbytes. El autor documenta que la cuantizacion INT8 iguala a BF16 en BFCL turco (66,80 %) y mejora ligeramente en BFCL ingles (83,20 % frente a 82,80 %), pero degrada tareas sensibles a la precision como los pares de comando turcos (de 53,00 % a 47,00 %) y el uso mixto de herramientas en turco (de 80,00 % a 72,00 %). El modelo admite el parametro `enable_thinking` en la plantilla de chat, con el ejemplo de inferencia del autor desactivandolo.

## Capacidades

- Generacion de texto y razonamiento en turco e ingles.
- Tool calling y function calling: seleccion de herramienta y generacion de argumentos validos segun el esquema JSON proporcionado.
- Uso mixto de herramientas en conversaciones multi-turno (tests "mixed tool use").
- Generalizacion a dominios nuevos de herramientas (tests "new domains": 73,89 % en turco y 93,33 % en ingles en INT8).
- Distincion entre comandos afirmativos y prohibitivos en turco (pares como `iptal et` / `iptal etme`), aunque con precision limitada (47,00 % en pares correctos).
- Seguimiento de instrucciones (IFEval: 56,19 % en INT8).
- Razonamiento matematico basico (GSM8K: 51,55 % en INT8).
- Comprension lectora y conocimiento en turco e ingles (XQuAD, Belebele, TurkishMMLU, TurBLiMP).
- Modo thinking opcional mediante la plantilla de chat (`enable_thinking`).

## Casos de uso

- Asistentes de atencion al cliente en turco: el modelo puede interpretar peticiones como cancelar un pedido y emitir la llamada de funcion correspondiente con el `order_id` extraido, gracias al ajuste especifico en tool calling turco que eleva BFCL del 25,60 % al 66,80 %.
- Automatizacion de comandos en aplicaciones de voz o chat: integrado en un pipeline que transcribe voz a texto en turco y mapea la intencion a una funcion (`cancel_order`, `check_status`), con validacion posterior de argumentos antes de ejecutar.
- Enrutamiento de herramientas en agentes ligeros: el modelo selecciona entre un catalogo de funciones definidas por esquema JSON, adecuado para despliegues en dispositivos con poca VRAM gracias a su huella de unos 970 MiB residentes en INT8.
- Prototipado de function calling bilingue en entornos de investigacion: permite comparar BF16, INT8 y W4W8 con la misma API de Transformers y medir el impacto de la cuantizacion en precision y latencia.
- Filtrado de peticiones prohibidas: el modelo puede usarse como primera capa para detectar negaciones en turco (`iptal etme`), aunque el autor advierte que la tasa de llamadas no deseadas es del 49,00 % sobre 200 prohibiciones, por lo que requiere una capa de validacion adicional.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio reproducible para medir el compromiso entre memoria (un tercio menos), velocidad (6,49 frente a 22,62 tokens/s en L4) y precision en tareas estructuradas.
- Clasificacion y extraccion de argumentos en formularios: dado un esquema de funcion, el modelo rellena campos a partir de texto libre en turco o ingles, util en backends de bajo coste.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentajes, comparados con el Qwen3.5-0.8B original, BF16 y W4W8):

| Tarea (%) | Original Qwen | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Mixed tool use · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Mixed tool use · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| New domains · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| New domains · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Command pairs · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Unwanted calls · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |
| TurBLiMP · gramatica | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matematicas | 51,10 | 53,30 | 51,55 | 30,33 |

BFCL y los tests de uso mixto cubren 250 ejemplos por idioma. El test de pares turcos evalua cambios de comando a prohibicion y solo cuenta como acierto si ambas respuestas son correctas; la ultima fila de la primera tabla cuenta llamadas no deseadas sobre 200 prohibiciones. El autor advierte que algunas pruebas informaron la seleccion de checkpoint y que, en una comprobacion separada de 64 casos, el cargador empaquetado de W4W8 altero tres salidas sin cambiar los juicios de correccion.

Rendimiento en NVIDIA L4:

| Batch x tokens de entrada | Memoria residente (MiB) | Pico (MiB) | Primer token (ms) | Decodificacion (tokens/s) |
|---|---:|---:|---:|---:|
| 1 x 128 | 970,27 | 1.007,71 | 201,28 | 6,49 |
| 8 x 512 | 970,30 | 1.628,51 | 550,96 | 49,33 |

La decodificacion es el total del batch. El autor indica que BF16 alcanzaba 22,62 tokens/s en la misma L4, frente a los 6,49 tokens/s de INT8.

## Requisitos de hardware

- VRAM estimada: unos 970 MiB residentes y 1.008 MiB de pico con batch 1 y 128 tokens de entrada en INT8; 1.629 MiB de pico con batch 8 y 512 tokens de entrada.
- GPU recomendadas: el autor valida en NVIDIA L4; cualquier GPU CUDA con soporte BF16 puede ejecutar el modelo segun el ejemplo de inferencia.
- Cabe en GPU de consumo: si, por su tamano (752,8 M de parametros), aunque no se han publicado mediciones en tarjetas de consumo.
- Opciones de despliegue: Transformers 5.21.0 con Accelerate y bitsandbytes 0.51.0 en CUDA; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 201,28 ms (batch 1 x 128) y 550,96 ms (batch 8 x 512); decodificacion de 6,49 tokens/s con batch 1 y 49,33 tokens/s con batch 8 en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling turco (BFCL TR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ToolCalling-TR-EN-INT8 | 752,8 M | no disponible | 66,80 % | no disponible en el Hub (base Apache-2.0) | Hugging Face, 62 descargas |
| Qwen3.5-0.8B-ToolCalling-TR-EN (BF16) | 752,8 M | no disponible | 66,80 % | no disponible en el Hub (base Apache-2.0) | Hugging Face, misma coleccion |
| Qwen3.5-0.8B-ToolCalling-TR-EN (W4W8) | 752,8 M | no disponible | 60,40 % | no disponible en el Hub (base Apache-2.0) | Hugging Face, misma coleccion |
| Qwen/Qwen3.5-0.8B (original) | 752,8 M | no disponible | 25,60 % | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: el modelo base Qwen es Apache-2.0, pero el autor pide conservar los avisos upstream y revisar los terminos de los datos fuente y sinteticos antes de redistribuir.
- La cuantizacion INT8 degrada tareas sensibles a la precision: los pares de comando turcos caen 6 puntos porcentuales frente a BF16 (53,00 % a 47,00 %) y el uso mixto de herramientas en turco baja de 80,00 % a 72,00 %.
- Tasa de llamadas no deseadas del 49,00 % sobre 200 prohibiciones en turco: el modelo no es fiable por si solo para bloquear acciones; el autor recomienda confirmar la intencion y validar los argumentos antes de ejecutar cualquier llamada.
- Rendimiento muy bajo en conocimiento turco (TurkishMMLU 23,22 %) y en comprension lectora turca (Belebele TR 37,44 %, XQuAD TR F1 34,47 %), lo que limita su uso fuera de tareas de tool calling.
- Decodificacion lenta en INT8 en la L4 medida (6,49 tokens/s con batch 1), muy inferior a BF16 (22,62 tokens/s); el ahorro de memoria no compensa la latencia en escenarios interactivos.
- Solo cubre turco e ingles; no hay datos de otros idiomas.
- Longitud de contexto no documentada en la informacion disponible.
- Checkpoint de investigacion con 62 descargas y 0 likes; algunas pruebas de benchmark informaron la seleccion del checkpoint, segun el propio autor.
- El ejemplo de inferencia del autor solo imprime la respuesta; no incluye validacion de esquema ni ejecucion segura de la llamada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8
- Coleccion con los tres checkpoints (BF16, INT8, W4W8): https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revision del modelo base usada en la comparativa: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Articulo de investigacion del autor (en turco): https://ismail-konak.com/writing/kucuk-dil-modellerinde-davranis-muhendisligi/
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
