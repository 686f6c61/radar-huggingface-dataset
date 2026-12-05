# elrashid/Llama-3.1-8B-Instruct-HQQ-2bit

## Resumen

Llama-3.1-8B-Instruct-HQQ-2bit es una cuantizacion del modelo meta-llama/Llama-3.1-8B-Instruct realizada por el usuario elrashid mediante la herramienta HQQ (Half-Quadratic Quantization) en su version 0.2.8.post1, con un tamano de grupo de 64 y aritmetica en bfloat16. El repositorio contiene una copia guardada de los pesos ya cuantizados a 2 bits, lo que reduce el peso del modelo hasta aproximadamente 4,3 GB en disco frente a los cerca de 16 GB del modelo original en bfloat16.

El modelo base es el conocido Llama 3.1 8B Instruct de Meta, un transformer denso de 8.000 millones de parametros con una ventana de contexto de 128.000 tokens, entrenado con tecnicas de alineacion por preferencias y disenado para tareas de instruccion, razonamiento y generacion de codigo. Esta version cuantizada mantiene la licencia original Llama 3.1 y esta pensada para escenarios donde el espacio en disco o la VRAM son limitados, a costa de una perdida de calidad que el autor no documenta con metricas.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 8B en hardware de consumo modesto; por otro, el nivel de cuantizacion a 2 bits es agresivo y no hay benchmarks publicados que permitan estimar la degradacion real. El autor indica que los pesos se regeneran a partir del modelo fuente con la misma herramienta y configuracion, pero no detalla el proceso de calibracion ni los datos usados para la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), cuantizado con HQQ |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 2 bits, group size 64, aritmetica bfloat16 |
| Idiomas soportados | no disponible (el modelo base soporta principalmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.1 |
| Formato de pesos | no disponible (repo de 4,3 GB, presumiblemente safetensors o formato propio de HQQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8.000 millones de parametros con atencion causal, 32 capas y una ventana de contexto de 128.000 tokens. Meta lo entreno con un corpus de aproximadamente 15 billones de tokens y lo alineo mediante fine-tuning supervisado, rechazo de muestras y optimizacion por preferencias (DPO). Esta version concreta no ha sido reentrenada: es una copia del modelo original cuyos pesos han sido cuantizados a 2 bits con HQQ.

HQQ es un metodo de cuantizacion post-entrenamiento que minimiza una funcion de perdida cuadratica half-quadratic para aproximar los pesos originales sin necesidad de datos de calibracion. Segun la model card, la cuantizacion se realiza en memoria en cada carga y los archivos del repositorio son una copia guardada de los pesos resultantes. Se usa group size 64 y aritmetica bfloat16. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto e instrucciones en el estilo del modelo Llama 3.1 Instruct.
- Razonamiento multi-paso y respuesta a preguntas.
- Generacion de codigo en lenguajes populares (Python, JavaScript, etc.), heredada del modelo base.
- Matematicas basicas y de nivel medio.
- Soporte de tool calling y function calling segun el formato del modelo base.
- Capacidad para agentes y razonamiento multi-paso (dependiente de la calidad retenida tras la cuantizacion).
- Multilingue limitado a los idiomas del modelo base.
- No incluye vision ni audio.

## Casos de uso

- Prototipado en equipos con poca VRAM: permite cargar un modelo de 8B en GPUs de consumo con 6-8 GB de VRAM, aunque con perdida de calidad respecto al modelo original.
- Pruebas de integracion de pipelines de agentes: util para validar el flujo de tool calling antes de pasar a un modelo de mayor precision.
- Generacion de codigo en entornos de desarrollo con recursos limitados: adecuado para autocompletado o borradores, no para produccion critica.
- Despliegue en dispositivos edge o portatiles sin GPU dedicada, usando frameworks que soporten HQQ.
- Experimentacion academica sobre degradacion por cuantizacion extrema: sirve como punto de comparacion frente a cuantizaciones de 4 y 8 bits.
- Chatbot de bajo coste para demos internas donde la precision no es critica.
- Evaluacion de la calidad de HQQ a 2 bits frente a otros metodos (GPTQ, AWQ) en tareas de instruccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB para los pesos a 2 bits, mas overhead de activaciones y cache KV.
- Con contexto largo (128.000 tokens), la cache KV puede superar los 10 GB, por lo que se recomienda limitar la longitud de contexto en produccion.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB; A100 o H100 para mayor throughput.
- Cabe en GPUs de consumo con 6-8 GB de VRAM si se limita el contexto.
- Opciones de despliegue: el autor usa transformers 5.20.2 y hqq 0.2.8.post1; no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-HQQ-2bit | 8B | 128k | 2 bits HQQ | llama3.1 | Hugging Face (0 descargas) |
| Llama-3.1-8B-Instruct (original) | 8B | 128k | bfloat16 | llama3.1 | Hugging Face (oficial) |
| Llama-3.1-8B-Instruct GPTQ/AWQ 4 bits | 8B | 128k | 4 bits | llama3.1 | Multiples repos comunitarios |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | bfloat16 | Apache 2.0 | Hugging Face |

La comparativa se limita a caracteristicas estructurales; no hay datos de rendimiento para esta cuantizacion concreta.

## Limitaciones y advertencias

- La cuantizacion a 2 bits es agresiva y puede degradar notablemente la coherencia, el razonamiento y la fidelidad de las respuestas; no hay metricas publicadas que lo cuantifiquen.
- Riesgo elevado de alucinacion y de respuestas incoherentes en tareas complejas.
- El autor no documenta el dataset de calibracion ni el proceso de validacion.
- La licencia llama3.1 impone restricciones de uso comercial y requiere aceptar los terminos de Meta.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- No se confirma compatibilidad con frameworks de inferencia populares (vLLM, llama.cpp, Ollama, TGI).
- El contexto de 128.000 tokens es teorico; en la practica la cache KV puede exceder la VRAM disponible.
- Idiomas soportados no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/Llama-3.1-8B-Instruct-HQQ-2bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Herramienta HQQ: https://github.com/mobiusml/hqq
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
