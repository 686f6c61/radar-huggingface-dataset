# experimentalmachines/Qwen3-4B-Thinking-2507-q8kv-ExecuTorch

## Resumen

Qwen3-4B-Thinking-2507-q8kv-ExecuTorch es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, preparada por el usuario experimentalmachines para ejecutarse en CPU mediante ExecuTorch con el backend XNNPACK. La particularidad de esta release es que la cache KV se almacena en 8 bits en lugar de 32, lo que reduce el consumo de memoria durante la inferencia en dispositivos con recursos limitados, como telefonos Android.

El modelo base es un transformer de 4.000 millones de parametros con modo de razonamiento ("Thinking"), disenado para tareas de generacion de texto, matematicas y programacion. Esta distribuido en cinco archivos `.pte` con ventanas de contexto configurables de 2.048, 4.096, 8.192, 16.384 y 32.768 tokens, todos con pesos cuantizados a 4 bits (esquema 8da4w-gptq) y un tamano de entre 2,66 y 2,72 GB por archivo.

Su relevancia radica en que permite desplegar un modelo de 4.000 millones de parametros en moviles sin GPU, manteniendo una calidad cercana a la del modelo original en fp32 y acelerando la generacion entre 1,2 y 3,4 veces respecto a la variante con cache KV de 32 bits segun el estudio del autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (archivos de 2k, 4k, 8k, 16k y 32k) |
| Tipos de cuantizacion | Pesos 4 bits (8da4w-gptq), cache KV 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen, entrenado para incluir un modo de razonamiento explicito (thinking mode) antes de emitir la respuesta final. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO para el modelo base.

Esta release concreta no reentrena el modelo: es una derivacion cuantizada y empaquetada para ExecuTorch. Los pesos se cuantizan con GPTQ a 4 bits (formato 8da4w) y se ejecutan con los kernels cuantizados de XNNPACK en CPU. La innovacion principal es el almacenamiento de la cache KV en 8 bits, con el ancho de cache fijado dentro de cada archivo `.pte`. Los archivos fueron construidos con ExecuTorch 1.5.1 y requieren esa version o superior, junto con los custom ops de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. Segun el autor, cinco archivos de cache de 8 bits de cinco familias de modelos distintos tambien funcionaron en ExecuTorch 1.6.0 y 1.7.0 sobre x86.

## Capacidades

- Generacion de texto en modo de razonamiento ("Thinking"), con etiquetas think antes de la respuesta final.
- Resolucion de problemas matematicos y de razonamiento multi-paso.
- Generacion de codigo (capacidad heredada del modelo base Qwen3-4B-Thinking-2507).
- Conversaciones multi-turno con ventanas de hasta 32.768 tokens, seleccionables por archivo.
- Ejecucion totalmente en dispositivo (on-device) sobre CPU mediante XNNPACK, sin necesidad de GPU.
- Soporte en las apps openweights y ExecuServe para Android.
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Asistentes de razonamiento en movil: el modelo puede ejecutarse en Android con una ventana de 2k o 4k tokens para responder consultas de logica o matematicas sin conexion a la nube, gracias a que los archivos ocupan entre 2,66 y 2,72 GB.
- Tutoria educativa offline: con la ventana de 8k tokens el modelo puede mantener el contexto de un problema paso a paso y mostrar su razonamiento antes de la respuesta final.
- Generacion de codigo en editores moviles: integrado mediante ExecuServe u openweights, permite autocompletar y explicar fragmentos de codigo en dispositivos sin GPU.
- Chat multi-turno con contexto largo: la variante de 32k tokens sirve para conversaciones extensas o analisis de documentos largos en escritorio con CPU.
- Prototipado de aplicaciones on-device: desarrolladores que necesiten evaluar LLMs en Android pueden usar estos `.pte` como referencia con XNNPACK y la cache KV de 8 bits para reducir memoria.
- Inferencia en entornos sin GPU: servidores CPU o portatiles modestos pueden ejecutar el modelo con ExecuTorch sobre x86, donde el autor verifico el funcionamiento en versiones 1.5.1, 1.6.0 y 1.7.0.

## Benchmarks y rendimiento

El autor publica mediciones de calidad comparando la cache de 8 bits frente a la de 32 bits en el archivo de 2k, contra el modelo original en fp32, sobre x86 con ExecuTorch 1.5.1 (141 prompts retenidos y 2.256 tokens a lo largo de las respuestas del original):

| Metrica | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Primer token del original conservado (held-out) | 94,3% | 93,6% |
| KL media (held-out) | 0,124 | 0,094 |
| Token del original conservado en respuestas | 94,6% | 94,9% |
| KL media en respuestas | 0,044 | 0,038 |

El autor advierte de que se trata de un conjunto pequeno de mediciones de primera eleccion y distribucion, no de precision en tareas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

En cuanto a velocidad, los archivos no se han cronometrado en telefono. En el estudio del autor sobre otros cuatro modelos, la cache de 8 bits genero respuestas entre 1,2 y 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, con mayores ganancias en ventanas largas, y uso menos memoria; la lectura del prompt tardo aproximadamente lo mismo o algo menos.

## Requisitos de hardware

- VRAM/RAM estimada: cada archivo `.pte` ocupa entre 2,66 y 2,72 GB; el consumo total en ejecucion es algo mayor por el estado de la cache KV de 8 bits y los buffers de XNNPACK. No se proporcionan cifras exactas de pico de memoria.
- GPU recomendadas: no aplica; el backend es CPU (XNNPACK). No hay soporte GPU documentado en esta release.
- Cabe en consumer: si, el objetivo declarado es ejecucion on-device en telefonos Android y en CPU x86.
- Opciones de despliegue: ExecuTorch 1.5.1 o superior con los custom ops de LLM (`llama::custom_quantized_sdpa`) y kernels cuantizados; apps openweights y ExecuServe (Android), donde el nombre corto del modelo termina en `-q8kv`.
- Latencia y throughput: no disponibles en telefono; en el estudio del autor la cache de 8 bits fue 1,2 a 3,4 veces mas rapida que la de 32 bits con la ventana casi llena.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cache KV | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-q8kv-ExecuTorch (este) | 4B | hasta 32.768 | 8 bits | ExecuTorch `.pte` | Apache 2.0 | Hugging Face |
| experimentalmachines/Qwen3-4B-Thinking-2507-ExecuTorch | 4B | hasta 32.768 | 32 bits | ExecuTorch `.pte` | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (original) | 4B | no disponible | fp32 | safetensors (no confirmado en la informacion) | Apache 2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el formato de ejecucion y la precision de la cache KV: el original en fp32 ofrece la maxima fidelidad pero requiere un runtime de mayor nivel; la variante ExecuTorch con cache de 32 bits sirve de referencia en calidad, y esta version con cache de 8 bits reduce memoria y acelera la generacion a costa de una ligera perdida de fidelidad (KL media de 0,124 frente a 0,094 en held-out).

## Limitaciones y advertencias

- La cuantizacion a 4 bits de pesos y 8 bits de cache KV introduce perdida de calidad: la KL media frente al original en fp32 es de 0,044 a 0,124 segun el conjunto medido, y el autor subraya que no son mediciones de precision en tareas.
- Los archivos no se han cronometrado en telefono; las cifras de velocidad provienen de un estudio con otros cuatro modelos y pueden no trasladarse directamente.
- El ancho de la cache KV esta fijado dentro de cada archivo `.pte`: no se puede cambiar en tiempo de ejecucion sin generar uno nuevo.
- Requiere ExecuTorch 1.5.1 o superior con custom ops especificos (`llama::custom_quantized_sdpa`) y kernels cuantizados; versiones anteriores no funcionaran.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en modo de razonamiento y con ventanas largas donde la cache de 8 bits degrada mas la distribucion (KL 0,124 frente a 0,094).
- Licencia Apache 2.0: uso comercial permitido, con los terminos del modelo base Qwen3-4B-Thinking-2507 incluidos sin modificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo y actualizo el 28 de diciembre de 2026: se trata de una publicacion muy reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-4B-Thinking-2507-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Release con cache de 32 bits: https://huggingface.co/experimentalmachines/Qwen3-4B-Thinking-2507-ExecuTorch
- Estudio de caches KV del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- App openweights: https://github.com/alpharomercoma/openweights
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/main/LICENSE
