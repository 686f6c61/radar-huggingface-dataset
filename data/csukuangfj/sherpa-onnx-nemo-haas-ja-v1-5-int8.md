# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int8

## Resumen

`csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int8` es un paquete de reconocimiento automático del habla (ASR) en japones exportado a ONNX para su uso con sherpa-onnx. Deriva del checkpoint `third-intelligence/Haas-ja-v1.5` de Third Intelligence, un modelo NeMo de tipo transducer TDT (Token-and-Duration Transducer) que el autor, csukuangfj (mantenedor de sherpa-onnx), convierte a grafos ONNX listos para inferencia offline.

La relevancia de este paquete reside en que permite ejecutar ASR japones completamente en local, sin conexion y sin depender de frameworks de Python pesados: los grafos se cargan con sherpa-onnx en C++, Python, Android, iOS, etc. Incluye una innovacion interesante en el decoder ONNX, que acepta un `mode` por paso de prediccion: `0` para transcripcion literal (`verbatim`) y `1` para transcripcion intencionada (`intended`), seleccionable por stream.

El repositorio ocupa 1,3 GB e incluye el paquete INT8 (encoder, decoder y joiner cuantizados) junto con los ficheros auxiliares (`tokens.txt`, `bpe.vocab`) y WAVs de prueba en japones. La arquitectura es un transducer NeMo con 24 capas en el encoder, segun los detalles de cuantizacion del propio model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo TDT (Token-and-Duration Transducer), encoder de 24 capas + decoder + joiner |
| Parametros totales | no disponible (el model card no publica el numero; segun la descripcion de capas del encoder y el tamano del repo, es un modelo de decenas/cientos de millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de chunks de audio; sherpa-onnx lo procesa de forma offline por fichero) |
| Tipos de cuantizacion | INT8 (este paquete); el proyecto exporta tambien FP32 e INT4/Q4 (encoder) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con datos externos para el encoder: `encoder.int8.weights`) |

## Arquitectura y entrenamiento

El modelo es un transducer NeMo de tipo TDT. El paquete INT8 incluye tres grafos ONNX: `encoder.int8.onnx` (con pesos externos en `encoder.int8.weights`), `decoder.int8.onnx` y `joiner.int8.onnx`. Segun el model card, el encoder tiene 24 capas; la cuantizacion Q4 (aplica al paquete INT4 del mismo proyecto) selecciona 264 matrices (cuatro feed-forward, cinco de atencion y dos convoluciones pointwise por capa) con grupos de 64 pesos y codigos en `[-8, 7]`. En el paquete INT8 aqui descrito, el decoder y el joiner se cuantizan a INT8 por completo, junto con la proyeccion de salida de subsampling del encoder (`encoder.pre_encode.out.weight`); el resto de pesos del encoder y las activaciones permanecen en FP32.

El decoder ONNX acepta un identificador de modo en cada paso de prediccion: `0` para `verbatim` (transcripcion literal) y `1` para `intended` (transcripcion intencionada). El modo se selecciona por stream (`stream.SetOption("mode", "intended")`); por defecto aplica `verbatim`. Los grafos antiguos sin entrada `mode` ignoran la opcion. La conversion ONNX es propia de este exportador; la aritmetica de cuantizacion Q4 e INT8 adapta expresiones y empaquetado del repositorio Apache-2.0 `StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit` (`packing.py`), aunque el origen de pesos es el checkpoint original de Third Intelligence, no el modelo ternario de referencia. No se detalla en la informacion proporcionada el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla offline en japones a partir de audio WAV.
- Transduccion TDT con soporte de dos modos de transcripcion por stream: `verbatim` (literal) e `intended` (intencionada), seleccionables mediante opcion de stream.
- Ejecucion sin conexion mediante sherpa-onnx (libreria C++, bindings Python, Android, iOS y otros).
- Carga de pesos con datos externos para el encoder (gestion automatica por ONNX Runtime).
- Soporte de API C++ (`recognizer.Decode(&stream)`) y API C/bindings con opciones de stream offline.
- No exporta: enrollment de hablante ni streaming con buffer (segun el model card).
- Tool calling / function calling: no disponible (no aplica, es un modelo de ASR).
- Capacidades multilingues: solo japones.

## Casos de uso

- Reconocimiento de voz en aplicaciones moviles sin conexion: empaquetar el grafo INT8 en una app Android o iOS con sherpa-onnx para dictado en japones sin enviar audio a la nube.
- Subtitulado de grabaciones y archivos de audio en japones: procesar WAV offline con el modo `intended` para obtener transcripciones orientadas a la intencion del hablante.
- Asistentes de voz embebidos en dispositivos (Raspberry Pi, mini-PC): la variante INT8 reduce el uso de memoria y permite ejecucion en CPU sin GPU.
- Transcripcion de reuniones y notas de voz en japonés: procesamiento batch en un servidor local con la API C++ de sherpa-onnx.
- Pipelines de video/audio en produccion: integrar el modelo en un flujo CI/CD de procesado de medios via bindings de Python de sherpa-onnx.
- Evaluacion comparativa de sistemas ASR japoneses: usar los WAVs de prueba incluidos (`test_wavs/`) para validar la calidad de transcripcion en modo `verbatim` e `intended`.
- Accesibilidad: generacion de subtitulos en tiempo real o semirreal para contenidos en japonés en entornos con restricciones de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria para inferencia: el repositorio ocupa 1,3 GB; la variante INT8 reduce el peso del encoder, decoder y joiner. Estimacion del peso de los grafos INT8 no detallada en la informacion (el model card menciona que CI imprime los tamanos reales, pero no se incluyen aqui).
- GPU recomendadas: no disponible en la informacion; el modelo esta orientado a ejecucion offline en CPU y GPU con ONNX Runtime.
- Cabe en GPU consumer: si, es un modelo de ASR de tamano moderado que deberia ejecutarse en GPUs consumer (p. ej. RTX 3090/4090) y en CPU modernas; no se concretan requisitos exactos.
- Opciones de despliegue: sherpa-onnx (C++, Python, Android, iOS), ONNX Runtime (via el script `scripts/nemo/haas-ja-v1.5/test_onnx.py`), herramienta de linea de comandos `sherpa-onnx-offline` con `--model-type=nemo_transducer`. No se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no aplican a ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int8` | no disponible | no disponible | no disponible | apache-2.0 | ONNX / sherpa-onnx |
| `third-intelligence/Haas-ja-v1.5` (modelo base) | no disponible | no disponible | no disponible | no disponible en esta ficha | checkpoint original NeMo |
| `StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit` | no disponible | no disponible | no disponible | apache-2.0 | cuantizacion ternaria 4-bit de referencia |

No se dispone de datos de rendimiento ni de otros modelos ASR japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones (ja); no es multilingue.
- No exporta enrollment de hablante ni streaming con buffer.
- El decoder nuevo toma un `mode` por paso de prediccion; valores distintos de `0`/`1` generan aviso y recaen a `verbatim`. Los grafos antiguos sin entrada `mode` ignoran la opcion.
- El encoder ONNX usa datos externos (`encoder.int8.weights`); es obligatorio mantener ese fichero junto al grafo.
- La cuantizacion es de almacenamiento de pesos, no una garantia de que todos los calculos sean enteros; el model card indica que la proyeccion INT8 del encoder se reescala para computo en coma flotante.
- El manifiesto `quantization.json` no se incluye en el paquete de ejecucion; solo es necesario para exportar.
- Riesgo de alucinacion en ASR: no hay datos cuantitativos de WER en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; revisar las condiciones del modelo base original de Third Intelligence si la licencia de este difiere.
- El paquete esta recien publicado (creado 2026-12-29, 0 descargas, 1 like), por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5-int8
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Referencia de cuantizacion ternaria 4-bit: https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit/blob/main/packing.py
- Release de ASR models (WAVs de prueba): https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/ja2.wav
