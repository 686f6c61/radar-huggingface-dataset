# Hansda/VoxLock-SVD-7.49M

## Resumen

VoxLock SVD 7.49M es un modelo de separacion de voz orientado a un hablante concreto (target speaker extraction) desarrollado por el usuario Hansda, destilado a partir del modelo original VoxLock de arbazsiddiqui. Su funcion es aislar la voz de una persona previamente inscrita (enrollment) a partir de una muestra de referencia de tres segundos, procesando audio mono a 16 kHz en paquetes sucesivos sobre un flujo en tiempo real. El modelo cuenta con 7.485.554 parametros y tres bloques separadores recurrentes, lo que lo situa en la gama ultraligera para procesamiento de audio en el borde.

La relevancia de esta variante radica en su empaquetado para despliegue eficiente: se distribuye exclusivamente en formato ONNX con tres precisiones (FP32, FP16 e INT8) y un runtime probado sobre ONNX Runtime 1.23.2 con CPU. El grafo INT8 ocupa solo 9,34 MB, lo que permite ejecutarlo en hardware modesto con latencias compatibles con streaming en tiempo real (p95 de 9,0 ms por paquete de 20 ms en un solo hilo de Ryzen 5 7600).

Se trata de un modelo de audio-audio, no de lenguaje: no genera texto ni razona, sino que filtra senal de audio. Esta ficha lo documenta como componente de pipelines de voz (atencion al cliente, transcripcion selectiva, reuniones) mas que como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Separador recurrente con tres bloques separadores, encoder de marcos ECAPA (4 capas) y proyecciones de mascara/enrollment con SVD truncada |
| Parametros totales | 7.485.554 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en paquetes de 20-160 ms con estado recurrente persistente) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion dinamica de operadores recurrentes y pesos lineales/convolucionales a 8 bits) |
| Idiomas soportados | no especificado como lista; los ejemplos de la model card cubren ingles, hindi, bengali, gujarati, malayalam, telugu, espanol y frances |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos separados por precision en onnx/fp32, onnx/fp16, onnx/int8) |

## Arquitectura y entrenamiento

El modelo es un destilado (student) del teacher VoxLock de 27,24M de parametros. Conserva los bloques del teacher 1, 3 y 6, mantiene cuatro capas del encoder de marcos ECAPA y aplica SVD truncada sobre las proyecciones de mascara y de enrollment, lo que explica la reduccion de tamano manteniendo la estructura recurrente. La separacion se realiza mediante mascaras aplicadas sobre la representacion del audio de entrada, condicionadas por el embedding de enrollment del hablante objetivo.

El entrenamiento consistio en destilacion sobre mezclas de LibriSpeech, seguida de un ajuste fino con ruido y 1.000 actualizaciones adicionales (la model card se interrumpe en ese punto, por lo que el detalle completo del regimen final no esta disponible). El modelo opera con estado recurrente independiente por flujo, de modo que cada hablante inscrito requiere abrir un stream propio con su referencia. La red avanza internamente en pasos de 8 ms y aplica overlap-add, por lo que el numero de muestras devueltas por cada llamada puede diferir del numero recibido.

## Capacidades

- Extraccion de voz de un hablante inscrito a partir de una muestra de referencia de tres segundos.
- Procesamiento de audio mono a 16 kHz en streaming, con paquetes de entrada de 20, 32, 40, 80 o 160 ms.
- Soporte de multiples hablantes simultaneos abriendo un stream independiente por cada referencia de enrollment.
- Robustez ante ruido de fondo grabado (DEMAND) y pausas del hablante objetivo.
- Funcionamiento multilingue verificado en ingles, cinco lenguas indicas, espanol y frances.
- Ejecucion en CPU con ONNX Runtime, incluyendo el operador DynamicQuantizeLSTM para INT8.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso; es exclusivamente audio-a-audio.

## Casos de uso

- Atencion al cliente con grabacion de llamadas: aisla la voz del agente o del cliente de una mezcla con ruido de oficina para alimentar un ASR posterior, usando la referencia de enrollment del operador.
- Transcripcion selectiva de reuniones: en una sala con varios participantes, se abre un stream por hablante inscrito y se transcribe solo la voz objetivo, reduciendo errores de diarizacion.
- Subtitulado en directo de un ponente: con una muestra de tres segundos del orador, el modelo filtra su voz de aplausos y murmullos antes de enviarla al motor de reconocimiento.
- Asistentes de voz en dispositivos embebidos: el grafo INT8 de 9,34 MB cabe en hardware de bajo consumo y procesa paquetes de 20 ms en menos de 10 ms por hilo de CPU, lo que permite integracion en tiempo real sin GPU.
- Limpieza de archivos de audio para podcast o archivo historico: separacion de una voz concreta de una grabacion mixta usando una referencia previa del locutor.
- Pipelines de verificacion biomedica o legal: aislamiento de la voz de un interviniente concreto en grabaciones con multiples personas, como paso previo a peritaje o analisis.
- Filtrado de ruido en llamadas VoIP: integrado como etapa de preprocesado en el cliente, mantiene la voz del usuario y atenua interlocutores y ruido de fondo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de separacion (SDR, SI-SNR, WER) en la informacion disponible. La model card incluye mediciones de latencia de streaming en un solo hilo de Ryzen 5 7600 con ONNX Runtime 1.23.2 (p95 por llamada a `stream.push()`):

| Paquete de entrada | Teacher FP32 | Student FP32 | Student FP16 | Student INT8 |
|---|---:|---:|---:|---:|
| 20 ms | 23,1 ms | 10,9 ms | 11,0 ms | 9,0 ms |
| 32 ms | 26,7 ms | 13,1 ms | 13,4 ms | 9,7 ms |
| 40 ms | 31,2 ms | 15,2 ms | 15,6 ms | 10,5 ms |
| 80 ms | 52,1 ms | 27,7 ms | 25,8 ms | 14,9 ms |
| 160 ms | 92,9 ms | 47,8 ms | 48,2 ms | 26,6 ms |

A 20 ms, el student INT8 devolvio el primer PCM en 46,8 ms de mediana y perdio 1 de 960 plazos de paquete, frente a 513 de 960 del teacher. A 32 ms, el primer PCM llego en 38,7 ms de mediana. Estas cifras incluyen captura y buffering simulados; la carga del modelo y el procesamiento de la referencia se miden por separado.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU via ONNX Runtime.
- Memoria RAM: el grafo INT8 ocupa 9,34 MB, FP16 17,54 MB y FP32 34,78 MB (descarga de ambos ficheros por precision); el consumo en ejecucion es del orden de decenas de MB.
- GPU recomendadas: no aplica; el runtime probado es el execution provider de CPU de ONNX Runtime 1.23.2.
- Cabe en cualquier CPU consumer moderna; el benchmark de referencia usa un solo hilo de Ryzen 5 7600.
- Opciones de despliegue: ONNX Runtime (CPU), paquete Python `voxlock==1.3.1`, integracion en pipelines de audio propios; no se documentan vLLM, llama.cpp ni Ollama por no ser un modelo de lenguaje.
- Latencia y throughput: p95 de 9,0 ms por paquete de 20 ms en INT8; primer PCM en 46,8 ms de mediana a 20 ms y 38,7 ms a 32 ms. El modelo emite PCM en el segundo paquete de 20 ms y en el primero de 32 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / flujo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxLock SVD 7.49M (este) | 7,49 M | Streaming, estado recurrente por stream | ONNX FP32/FP16/INT8 | apache-2.0 | Hugging Face |
| VoxLock (teacher) | 27,24 M | Streaming, estado recurrente por stream | no disponible en la informacion | no disponible | Hugging Face (arbazsiddiqui/voxlock) |
| Alternativas de separacion de hablante objetivo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de separacion de voz en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta incompleta en la seccion de entrenamiento (se interrumpe en "1,000 additional updates o"), por lo que el regimen final de ajuste no esta documentado.
- No se han publicado metricas objetivas de calidad de separacion; la evaluacion disponible es cualitativa mediante ejemplos de audio.
- El modelo asume audio mono a 16 kHz; otras frecuencias o canales requieren remuestreo y downmix previos.
- Requiere una muestra de enrollment de tres segundos por hablante y un stream independiente por cada voz a extraer; no realiza diarizacion automatica.
- El estado recurrente es persistente por stream: reutilizar un stream entre hablantes distintos produce resultados incorrectos.
- Rendimiento verificado en ocho idiomas; el comportamiento en otras lenguas no esta documentado.
- Riesgo de sesgo en la calidad de separacion segun acento, genero o condiciones acusticas no evaluadas en la model card.
- Uso comercial permitido por licencia apache-2.0, pero el modelo base arbazsiddiqui/voxlock debe verificarse por separado.
- No apto para tareas de generacion de texto, razonamiento ni agentes; cualquier uso en esos ambitos carece de sentido tecnico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/VoxLock-SVD-7.49M
- Modelo base (teacher): https://huggingface.co/arbazsiddiqui/voxlock
- Ejemplos multilingues: https://huggingface.co/Hansda/VoxLock-SVD-7.49M/resolve/main/examples/multilingual.mp4
- Ejemplos con ruido de fondo: https://huggingface.co/Hansda/VoxLock-SVD-7.49M/resolve/main/examples/background-noise.mp4
- Benchmark completo de latencia: latency.md (en el repositorio del modelo)
- Tiempos por paquete en bruto: latency-packets.csv (en el repositorio del modelo)
- Documentacion de cuantizacion de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
