# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans-int8

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans-int8` es un paquete ONNX cuantizado a INT8 del modelo de reconocimiento automático del habla TinyASR Zipformer para chino simplificado (zh-Hans). Lo publica csukuangfj (mantenedor del proyecto sherpa-onnx) a partir del checkpoint des-cuantizado en FP32 del repositorio `TelegramMessenger/TinyASR`, y esta pensado para inferencia nativa y offline mediante sherpa-onnx.

La arquitectura Zipformer, combinada con un decoder recurrente y un joiner (esquema CTC/transducer), se exporta en tres grafos separados: encoder, decoder y joiner. El paquete ofrecido aplica cuantizacion dinamica de ONNX Runtime sobre el encoder y el joiner, manteniendo el decoder recurrente en FP32 por estabilidad numerica. El resultado es un paquete de unos 0,1 GB orientado a reconocimiento de voz en tiempo real y en dispositivos con recursos limitados.

Su relevancia practica inmediata es que permite integrar ASR en chino simplificado en aplicaciones locales sin GPUs dedicadas, aunque la licencia GPL-3.0 impone restricciones importantes para uso comercial propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer encoder-decoder-joiner) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, sin contexto de texto) |
| Tipos de cuantizacion | INT8 (encoder y joiner), FP32 (decoder); pack que combina `encoder.int8.onnx`, `decoder.onnx` y `joiner.int8.onnx` |
| Idiomas soportados | chino simplificado (`zh`, `zh-Hans`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.onnx`, variantes `*.int8.onnx`), mas `tokens.txt` |

## Arquitectura y entrenamiento

El modelo se construye sobre `TelegramMessenger/TinyASR`, cuyo checkpoint des-cuantizado en FP32 para chino se exporta con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. El pipeline de exportacion produce grafos ONNX separados para el encoder, el decoder y el joiner, y convierte `tokens.json` del upstream a `tokens.txt`. La cuantizacion a INT8 se aplica con cuantizacion dinamica de ONNX Runtime sobre los grafos FP32, generando los archivos `*.int8.onnx`.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si el modelo de base empleo tecnicas de alineacion o refinamiento. Si se especifica que el decoder recurrente se conserva en FP32 para evitar degradacion, por lo que el pack usa `decoder.onnx` junto con `encoder.int8.onnx` y `joiner.int8.onnx`. El repositorio de origen TinyASR puede contener mas detalles de arquitectura, pero no aparecen en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino simplificado con la tarea `automatic-speech-recognition`.
- Inferencia via ONNX Runtime con los tres grafos exportados (encoder, decoder, joiner).
- Soporte de inferencia nativa con una version de sherpa-onnx que incluya soporte para TinyASR Zipformer (ver pull request 4641 del repositorio sherpa-onnx).
- Paquete cuantizado a INT8 en encoder y joiner para reducir huella de memoria, con decoder en FP32.
- Ejecucion offline y local, sin dependencia de servicios en la nube.
- Salida de transcripcion usando `tokens.txt` para el vocabulario.
- No se documentan capacidades de traduccion, identificacion de idioma, puntuacion avanzada, diarizacion ni tool calling en la informacion disponible.

## Casos de uso

- Transcripcion de voz a texto en aplicaciones moviles y de escritorio para usuarios de chino simplificado: el paquete ONNX INT8 se ejecuta mediante sherpa-onnx en CPU y consume un tamano de repo de aproximadamente 0,1 GB, lo que facilita su distribucion empaquetada con la aplicacion.
- Subtitulado y transcripcion offline en grabaciones: al no requerir conexion a la nube, resulta adecuado para procesar audios localmente por lotes en herramientas de cumplimiento o privacidad estricta.
- Asistentes de voz en dispositivos embebidos (Raspberry Pi, sistemas ARM): el formato ONNX de bajo peso y la cuantizacion INT8 permiten despliegue en hardware con memoria y computo restringidos.
- Pipelines de datos para investigacion en ASR en chino: sirve como linea base ligera para compara experimentos de Zipformer y cuantizacion frente a modelos de mayor tamano.
- Integracion en producto de toma de notas por voz: la salida `tokens.txt` permite convertir hipotesis del transducer en texto sin post-procesado pesado.
- Evaluacion de herramientas de exportacion sherpa-onnx: el paquete ejemplifica el flujo de exportar un checkpoint TinyASR y aplicar cuantizacion dinamica, util para proyectos que necesitan reproducir el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/huella de memoria: no se indica cifra oficial. El tamano total del repo es de 0,1 GB, lo que sugiere una huella en memoria inferior a 1 GB en inferencia INT8, aunque no hay mediciones publicadas.
- Cabe previsiblemente en GPU de consumo (p. ej., RTX 3060, RTX 4090) y en CPU; en la mayoria de escenarios de ASR pequeno el cuello de botella sera la CPU y no la GPU.
- Despliegue recomendado: sherpa-onnx nativo (con soporte TinyASR Zipformer, ver PR 4641). Tambien puede cargarse con ONNX Runtime directamente, ya que los grafos estan en ONNX.
- No se recomienda asumir compatibilidad sin verificar con vLLM, llama.cpp, Ollama ni TGI: son motores para LLM y no para este esquema de ASR ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay suficiente informacion publicada en la ficha para hacer comparativas detalladas con otros modelos ASR Zipformer de tamano equivalente. Se indica no disponible para los valores comparativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans-int8` | no disponible | n/a (ASR) | no disponible | GPL-3.0 | HF, ONNX |
| Otros sherpa-onnx Zipformer zh | no disponible | n/a (ASR) | no disponible | Variable | HF, ONNX |
| Modelos Whisper de pequeno tamano | no disponible (no aparece en la informacion) | n/a (ASR) | no disponible | Variable | HF |

## Limitaciones y advertencias

- Licencia GPL-3.0: obliga a distribuir el codigo derivado bajo la misma licencia; puede ser incompatible con productos propietarios cerrados.
- Cubre solo chino simplificado: no se declaran otros idiomas en la informacion disponible.
- Es un modelo de ASR pequeno; las tasas de error en audio ruidoso, acentos marcados o terminologia tecnica pueden ser notables. No hay metricas publicadas para valorarlo.
- El decoder permanece en FP32: el archivo `decoder.onnx` debe usarse con `encoder.int8.onnx` y `joiner.int8.onnx`; mezclar cuantizaciones no documentadas puede degradar resultados.
- Requiere una version de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); versiones antiguas o compilaciones sin esta caracteristica pueden fallar.
- No se documenta soporte de puntuacion, mayusculas, numeros o marcas de tiempo en la salida; conviene validar el post-procesado antes de produccion.
- No hay resultados de benchmarks, latencia ni calidad; no se debe asumir rendimiento en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans-int8
- Repositorio base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint des-cuantizado zh: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (CC BY 4.0): https://huggingface.co/datasets/google/fleurs
