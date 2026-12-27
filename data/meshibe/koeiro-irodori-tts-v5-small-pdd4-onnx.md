# Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-ONNX

## Resumen

KoeIro-Irodori-TTS-v5-Small-PDD4-ONNX es una conversion no oficial a ONNX de la parte de prediccion de latentes del modelo de texto a voz japones Irodori-TTS v5 Small PDD 4-step, publicado por DeNA (con contribuciones de Aratako y SB Intuitions). El autor de esta conversion es Meshibe, y el modelo esta pensado para ejecutarse en Windows x64 mediante ONNX Runtime con el proveedor DirectML, sin necesidad de CUDA ni de codigo remoto durante la carga.

Es relevante porque permite desplegar un TTS japones de 4 pasos de difusion o flow matching en GPUs orientadas a DirectML (por ejemplo, cualquier GPU de Windows), con un grafo de inferencia fijo y un coste de latencia bajo: el modelo predice 1 a 128 frames (40 ms por frame, hasta 5,12 segundos de audio) y soporta 8 emociones predefinidas. No obstante, **la salida no es una onda de audio**: son latentes de 32 dimensiones que requieren un decodificador compatible (por ejemplo, Semantic-DACVAE-Japanese-32dim-Distilled-Decoder) para convertirse en voz.

Este repositorio no incluye decodificador, ficheros de hablante ni cuantizacion adicional; los pesos se exportan en FP32, opset 18 y tamano de lote 1. Es una pieza concreta de una cadena TTS, no un sistema completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto a latentes de audio de tipo flow matching / difusion de 4 pasos (encoder + modulo velocity), exportado a grafos ONNX con tokens de texto y embedding de hablante opcional |
| Parametros totales | No disponible (el repositorio de 3,0 GB incluye varios grafos ONNX y archivos auxiliares; no se publica el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32 tokens de texto, incluido el token BOS; duracion de salida entre 1 y 128 frames (40 ms por frame, maximo 5,12 s) |
| Tipos de cuantizacion | FP32 (sin cuantizacion adicional; el nombre PDD4 alude al modelo base de 4 pasos, no a cuantizacion) |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18), sin cuantizar; tokenizer.json para tokenizacion |
| Entrada de hablante | Preset 0 (voz estandar) o 1 (caracteristicas de hablante externas, hasta 64 filas de 768 dimensiones) |
| Emociones soportadas | 8: normal, alegria, enfado, tristeza, sorpresa, verguenza, burla y susurro |
| Entorno de ejecucion verificado | Windows x64 con ONNX Runtime DirectML 1.24.4 (batch 1, FP32) |
| Salida | Latentes de audio de forma (1, frames, 32) que requieren decodificador externo |

## Arquitectura y entrenamiento

La arquitectura corresponde al Irodori-TTS v5 Small PDD de DeNA, una variante de texto a voz de 4 pasos (PDD: probablemente predice el campo de velocidad o desplazamiento mediante un modelo de flow matching o difusion destilada). Esta conversion preserva exactamente los parametros entrenados del modelo original y no ha aplicado fine-tuning ni cuantizacion adicional. La inferencia se articula en dos grafos: un `encoder` que procesa los tokens de texto (maximo 32, BOS incluido) junto con la mascara, el preset de hablante, la emocion y opcionalmente features de hablante; y un grafo `velocity` que, en 4 pasos con tiempos `t = cos(i*pi/8)`, predice el desplazamiento sobre un tensor de ruido inicial de forma (1, 128, 32).

El modelo usa un preset de hablante estandar o caracteristicas de hablante externas (hasta 64 filas de 768 dimensiones). El encoder devuelve el tensor de texto y la duracion estimada (numero de frames), y este se pasa junto con el hablante y la mascara de frames al grafo de velocidad. La generacion es completamente determinista salvo por el ruido inicial (sembrado con `numpy.random.default_rng(42)` en el ejemplo publicado). No se detalla el dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO, por lo que esos datos no estan disponibles.

## Capacidades

- Sintesis de voz japonesa a partir de frases cortas (maximo 32 tokens de texto), pensada para prediccion de latentes que luego se decodifican a audio.
- Control de 8 emociones predefinidas mediante una representacion one-hot (normal, alegria, enfado, tristeza, sorpresa, verguenza, burla, susurro).
- Dos modos de identidad vocal: voz estandar predefinida o features de hablante externas (hasta 64 filas de 768 dimensiones).
- Estimacion de duracion integrada (devuelve el numero de frames), con soporte de 1 a 128 frames.
- Ejecucion determinista en ONNX Runtime con proveedor DirectML (Windows x64), sin CUDA y sin codigo remoto.
- No dispone de soporte de tool calling, function calling, razonamiento multi-paso ni capacidades de vision o audio de entrada; no es un modelo de proposito general.
- No tiene funcionalidad para derivar features de hablante desde audio de referencia ni para encadenar locuciones previas.

## Casos de uso

- Doblaje o locucion corta de interfaz de usuario en japones: frases de hasta 32 tokens con emocion predefinida, suficiente para prompt de sistema, avisos y respuestas vocales de un asistente. Encaja por el limite de duracion (5,12 s) y por la exportacion a ONNX.
- Generacion de voces en aplicaciones de escritorio Windows: gracias a DirectML y ONNX Runtime, se puede integrar en una app nativa sin depender de CUDA ni de distribucion de PyTorch, reduciendo el peso del runtime.
- Prototipado de TTS japones con multiples emociones en entornos de investigacion: permite comparar 8 estados emocionales con un coste computacional bajo (4 pasos de inferencia) y latentes exportables.
- Produccion de audio por lotes en pipelines de sintetizacion: al estar dividido en grafos `encoder` y `velocity` y usar un batch fijo de 1, se puede encadenar con un decodificador externo (por ejemplo, Semantic-DACVAE-Japanese-32dim-Distilled-Decoder) para obtener finalmente muestras de audio.
- Docencia y experimentacion con modelos de difusion aplicados a voz: la arquitectura de 4 pasos y ONNX de opset 18 sirve para estudiar flow matching/difusion destilada en un caso real y reproducido en Windows.
- Integracion en herramientas de accesibilidad o lectura de texto corta en japones: frases cortas segmentadas y reproducidas con voz estandar o features de hablante especificas, aunque siempre con un decodificador adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 3,0 GB en FP32, por lo que el uso de memoria se aproxima a esa cifra mas las entradas intermedias (que incluyen tensores de hasta (1, 128, 4, 32) y features de hablante de hasta 64x768).
- GPU recomendadas: cualquier GPU compatible con DirectML en Windows x64; no se requiere CUDA.
- Cabe en GPU de consumo: si, al ejecutarse en DirectML; el autor lo valida en Windows x64 con ONNX Runtime DirectML 1.24.4 y batch 1.
- Opciones de despliegue: ONNX Runtime con proveedor DirectML; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (inviables para este tipo de modelo). Tampoco se incluye decodificador en el repositorio.
- Latencia y throughput: no disponibles; se conoce que el modelo realiza 4 pasos de velocidad por peticion y produce un maximo de 128 frames por invocacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Soporte | Licencia | Notas |
|---|---|---|---|---|---|
| KoeIro-Irodori-TTS-v5-Small-PDD4-ONNX (este) | No disponible (repo 3,0 GB FP32) | 32 tokens de texto; 1-128 frames (hasta 5,12 s) | ONNX Runtime DirectML, Windows x64 | MIT | Derivado no oficial de Irodori-TTS v5 Small PDD 4-step; requiere decodificador externo |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | No disponible | Igual arquitectura y limites | Implementacion original (PyTorch/CUDA) | No indicada en la ficha | Modelo base oficial del que procede la conversion |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder | No disponible | Decodificador de latentes a audio | Independiente | No indicada en la ficha | Necesario para convertir los latentes en onda de audio |
| Aratako/Irodori-TTS-v5-Small | No disponible | Version original referenciada | Implementacion original | No indicada en la ficha | Modelo referenciado en las restricciones de uso etico |

## Limitaciones y advertencias

- La salida son latentes, no audio: sin un decodificador compatible (por ejemplo, Semantic-DACVAE-Japanese-32dim-Distilled-Decoder) no se puede escuchar el resultado, y el uso de ese decodificador queda sujeto a sus propias condiciones.
- El texto de entrada esta limitado a 32 tokens (BOS incluido) y la salida a 1-128 frames; las frases mas largas deben segmentarse manualmente.
- Solo soporta japones; no se documenta soporte multilingue.
- Las marcas de puntuacion y nombres propios pueden producir lecturas o entonaciones no deseadas.
- La reproducibilidad exacta de la onda entre la implementacion original en PyTorch/CUDA y DirectML no esta garantizada.
- Conversion no oficial: DeNA, Aratako y SB Intuitions no la respaldan; se deben respetar las prohibiciones de uso del modelo base oficial y las restricciones eticas del proyecto Aratako (clonacion de voz sin consentimiento, suplantacion, desinformacion, usos ilegales y violaciones de derechos de terceros).
- El modelo puede parecerse casualmente a una voz real; debe indicarse explicitamente que el audio es sintetico y revisar la salida antes de su uso.
- No ofrece funcionalidad para generar features de hablante a partir de audio de referencia ni para concatenar locuciones previas.
- No se ha publicado cuantizacion adicional; el despliegue en FP32 implica un uso de memoria significativo (repo de 3,0 GB).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Meshibe/KoeIro-Irodori-TTS-v5-Small-PDD4-ONNX
- Modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Decodificador de referencia: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Proyecto original referenciado: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Restricciones eticas del proyecto original: https://huggingface.co/Aratako/Irodori-TTS-v5-Small#-license--ethical-restrictions
- Prohibiciones del modelo base: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step#prohibited-uses
- Ficheros auxiliares citados en la model card: NOTICE.md, LICENSE y manifest.json dentro del repositorio de Hugging Face
