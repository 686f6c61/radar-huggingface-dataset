# mcgoldcard/whisper-base.en-atco2-asr-f16-ONNX

## Resumen

`mcgoldcard/whisper-base.en-atco2-asr-f16-ONNX` es una conversión a ONNX en precisión mixta del modelo de reconocimiento automático del habla `jlvdoorn/whisper-base.en-atco2-asr`, un Whisper base en inglés ajustado sobre el corpus ATCO2 de comunicaciones de control de tráfico aéreo (ATC). Lo publica el usuario de Hugging Face `mcgoldcard` y está pensado específicamente para ejecutarse en el navegador con Transformers.js sobre WebGPU cuando el dispositivo soporta la extensión `shader-f16`.

La conversión parte del export ONNX `dudiiiy/whisper-base.en-atco2-asr-ONNX` y cambia la precisión: el encoder pasa a float16 (`encoder_model_fp16`) y el decoder mantiene cuantización de 4 bits (`decoder_model_merged_q4f16`). La configuración y el tokenizer se copian sin cambios del modelo original. El objetivo es reducir el tamaño de los pesos (el repositorio ocupa 0,1 GB) y habilitar la aceleración por hardware en tarjetas gráficas con WebGPU.

Su relevancia es acotada pero clara: permite prototipar transcripción de audio de dominio ATC directamente en cliente, sin servidor, siempre que el entorno disponga de WebGPU con `shader-f16`. No es un modelo generalista: hereda el dominio estrecho y el idioma único del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) en formato ONNX; encoder en fp16 y decoder en q4f16 |
| Parametros totales | Base de Whisper (~74 M en el modelo original); no se indica recuento en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio fija de 30 s por convencion de Whisper, no especificada en la ficha) |
| Tipos de cuantizacion | float16 (encoder) y 4 bits con float16 (decoder, `q4f16`) |
| Idiomas soportados | No disponible (el nombre del modelo indica ingles, `.en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_fp16`, `decoder_model_merged_q4f16`) |
| Libreria | transformers.js |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 0,1 GB |
| Modelo base | jlvdoorn/whisper-base.en-atco2-asr |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base en su variante inglesa, con arquitectura encoder-decoder de tipo transformer. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si el ajuste fino de ATCO2 empleó técnicas de preferencia como RLHF o DPO; la ficha no los recoge.

Lo específico de esta publicación es el proceso de conversión y cuantización: se toma el export ONNX de `dudiiiy/whisper-base.en-atco2-asr-ONNX`, se transforma el encoder a float16 y se conserva el decoder en cuantización de 4 bits con float16 (`q4f16`). No se incluyen archivos en precisión completa ni versiones para CPU; la ficha indica explícitamente que, si el dispositivo carece de `shader-f16`, debe usarse el export original. Esta configuración está condicionada por el soporte de WebGPU en Transformers.js.

## Capacidades

- Transcripcion automatica de voz (ASR) en ingles, orientada a audio de control de trafico aereo (ATCO2).
- Ejecucion en navegador mediante Transformers.js con backend WebGPU.
- Uso de precision mixta (fp16 en encoder, q4f16 en decoder) para reducir huella de memoria en GPU cliente.
- No dispone de datos en la ficha que confirmen tool calling, capacidades de agente, razonamiento multi-paso, vision o audio generativo.
- Capacidades multilingues: no confirmadas; el nombre del modelo sugiere ingles unicamente.

## Casos de uso

- Prototipado de transcripcion ATC en el navegador: el modelo puede ejecutarse en cliente con WebGPU y Transformers.js, permitiendo probar transcripciones sobre audio de torre de control sin desplegar infraestructura de inferencia.
- Demos interactivas en webs de documentacion o formacion aeronautica: al cargar el modelo en el navegador, se puede transcribir audio de ejemplo desde una interfaz web con aceleracion por GPU del usuario.
- Herramientas offline de revision de comunicaciones ATC en equipos con GPU compatible: util en escenarios donde no se puede enviar audio a un servidor externo por motivos de confidencialidad.
- Aplicaciones de accesibilidad en entornos de simulacion ATC: subtitulado en tiempo real de grabaciones o streams de audio cuando la ventana de 30 s por segmento de Whisper es aceptable.
- Evaluacion comparativa de precisiones (fp16 frente a q4f16) en pipelines de ASR de dominio especifico: util para medir el efecto de la cuantizacion antes de elegir el export definitivo.
- Integracion en cuadernos de analisis con Transformers.js: procesar lotes de audio ATC para investigacion en reconocimiento de habla especializada sin depender de Python en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 0,1 GB; el encoder fp16 y el decoder q4f16 reducen significativamente la huella frente al export ONNX original.
- Requiere una GPU con WebGPU y la extension `shader-f16`; sin ella no deben usarse estos archivos.
- GPU recomendadas: no disponible; la ficha no especifica modelos concretos. Cualquier GPU con soporte WebGPU y `shader-f16` es candidata.
- Opcion de despliegue: Transformers.js con `device: "webgpu"` y `dtype: { encoder_model: "fp16", decoder_model_merged: "q4f16" }`. No se ofrecen archivos para CPU ni para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mcgoldcard/whisper-base.en-atco2-asr-f16-ONNX` | Whisper base (~74 M aprox., no indicado) | No disponible (Whisper, segmentos de 30 s) | Apache-2.0 | Hugging Face, Transformers.js ONNX fp16/q4f16 | Requiere WebGPU con `shader-f16` |
| `jlvdoorn/whisper-base.en-atco2-asr` | Whisper base | No disponible | No disponible en esta ficha | Hugging Face | Modelo base de dominio ATC en ingles |
| `dudiiiy/whisper-base.en-atco2-asr-ONNX` | Whisper base | No disponible | No disponible en esta ficha | Hugging Face | Export ONNX original, sin la cuantizacion fp16 del encoder |

## Limitaciones y advertencias

- Sin archivos en precision completa ni para CPU: si el dispositivo no soporta `shader-f16`, debe usarse el export ONNX original.
- Dominio estrecho: el ajuste fino sobre ATCO2 puede degradar el rendimiento fuera del dominio de control de trafico aereo.
- Idioma limitado previsiblemente al ingles, segun el nombre del modelo; no se confirma en la ficha.
- Riesgo de alucinacion tipico de Whisper en audio ruidoso o de baja calidad, no evaluado en la ficha.
- No se publican benchmarks ni evaluaciones de cuantizacion; no hay evidencia en la ficha del impacto de fp16/q4f16 en la calidad de transcripcion.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base y del dataset ATCO2 deberian verificarse por separado.
- Repositorio sin descargas ni likes; ausencia de validacion comunitaria.

## Enlaces

- https://huggingface.co/mcgoldcard/whisper-base.en-atco2-asr-f16-ONNX
- https://huggingface.co/jlvdoorn/whisper-base.en-atco2-asr
- https://huggingface.co/dudiiiy/whisper-base.en-atco2-asr-ONNX
