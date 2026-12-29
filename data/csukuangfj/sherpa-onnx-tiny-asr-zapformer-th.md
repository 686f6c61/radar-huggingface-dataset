# csukuangfj/sherpa-onnx-tiny-asr-zapformer-th

## Resumen
`csukuangfj/sherpa-onnx-tiny-asr-zapformer-th` es una exportación a formato ONNX del checkpoint thai-lao de TinyASR (Zapformer), un modelo de reconocimiento automático del habla para tailandés. Lo publica el mantenedor del proyecto sherpa-onnx, `csukuangfj`, a partir del modelo original `TelegramMessenger/TinyASR`. El repositorio ocupa 0,3 GB y se ha creado y actualizado el 29 de diciembre de 2026.

El valor principal de esta ficha es ofrecer los grafos ONNX (encoder, decoder y joiner) listos para inferencia en runtime, junto con variantes cuantizadas a int8 mediante cuantización dinámica de ONNX Runtime. Está pensado para integrarse en aplicaciones locales de transcripción con sherpa-onnx, sin depender del framework de entrenamiento del modelo original.

La licencia es GPL-3.0 (heredada del modelo base) y el único idioma declarado es tailandés. No se han publicado benchmarks ni métricas de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (modelo base TinyASR; encoder, decoder y joiner exportados a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e int8 (cuantización dinámica de ONNX Runtime) |
| Idiomas soportados | tailandés (th) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (grafos FP32 e int8), tokens.txt |

## Arquitectura y entrenamiento
El modelo se basa en `TelegramMessenger/TinyASR`, en concreto en el checkpoint conjunto tailandés-laotés `th-lo`. La exportación separa el modelo en las tres piezas típicas de una arquitectura de reconocimiento de voz tipo transducer: encoder, decoder y joiner. sherpa-onnx genera los grafos mediante `scripts/tiny_asr/export_onnx.py`, y a partir de esos grafos FP32 obtiene los ficheros `*.int8.onnx` con cuantización dinámica de ONNX Runtime. El vocabulario original (`tokens.json`) se convierte a `tokens.txt`.

No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, la duración del audio empleado ni si se aplicaron técnicas de ajuste como RLHF o DPO. El checkpoint de origen tiene SHA-256 `5c441ceed14152ac8ef9b40248525ee1c82997d21f16466644da2ca6fc83b2d6`, dato que permite verificar la procedencia de la conversión.

## Capacidades
- Reconocimiento automático del habla (ASR) en tailandés.
- Inferencia por transducer con encoder, decoder y joiner en formato ONNX.
- Ejecución con cuantización int8 dinámica para reducir el tamaño y el coste computacional.
- Compatible con el runtime sherpa-onnx (C++, Python y bindings asociados).
- Integración en pipelines offline o de servidor sin framework de entrenamiento.
- No se documentan capacidades de traducción, diarización, emoción, puntuación o marcas temporales.
- No se documentan capacidades de tool calling ni de razonamiento agéntico.

## Casos de uso
- Transcripción local de audio en tailandés: usar los grafos ONNX en sherpa-onnx permite transcribir ficheros WAV convertidos a PCM de 16 bits sin GPU ni servicios externos.
- Subtitulado de contenido en tailandés: el modelo puede alimentar un pipeline que trocee el audio, transcriba cada segmento y lo combine con una capa de alineación temporal externa.
- Búsqueda por voz en aplicaciones móviles: los grafos int8 reducen el coste de memoria, lo que facilita su inclusión en apps con presupuesto limitado.
- Procesado por lotes de archivos de centro de atención telefónica: el modelo es adecuado para transcribir grandes volúmenes de audio de forma asíncrona en un servidor.
- Prototipado de asistentes de voz en tailandés: el formato ONNX permite cargar el modelo en Python con onnxruntime o sherpa-onnx para iterar rápidamente.
- Verificación de calidad de audio: en aplicaciones donde se necesita una transcripción ligera para detectar segmentos vacuos o silencios, el modelo ofrece una alternativa de bajo coste.
- Integración en sistemas embebidos: el soporte de sherpa-onnx y las variantes int8 permiten desplegar el modelo en dispositivos con pocos recursos, siempre que el soporte de ONNX Runtime esté disponible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única evidencia de uso es el audio de prueba de Google FLEURS (conjunto `th_th`), que se referencia en la model card como material de validación, pero sin cifras de WER/CER.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible concretamente; el repositorio ocupa 0,3 GB y las variantes int8 reducen aún más el peso.
- GPU recomendadas: no disponible; el modelo ONNX puede ejecutarse en CPU y en GPUs con soporte de ONNX Runtime (por ejemplo, CUDA). No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se ofrecen cifras de VRAM por variante.
- Opciones de despliegue: sherpa-onnx (runtime principal) y ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos de benchmarks en la información proporcionada. La única referencia directa es el modelo base `TelegramMessenger/TinyASR`, del que esta ficha es una conversión a ONNX; no se han encontrado otras alternativas comparables en el material disponible.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zapformer-th` | ASR (Zapformer, th) | no disponible | no disponible | GPL-3.0 | ONNX FP32/int8 |
| `TelegramMessenger/TinyASR` (checkpoint th-lo) | ASR (Zapformer, th-lo) | no disponible | no disponible | GPL-3.0 | safetensors |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia GPL-3.0: el uso comercial en productos propietarios puede verse condicionado por las obligaciones de copyleft; conviene revisar el impacto antes de distribuirlo.
- Idioma restringido: el modelo está entrenado y etiquetado para tailandés, por lo que la transcripción de otras lenguas no está soportada y puede producir resultados incorrectos.
- Riesgo de alucinación específico de ASR: el modelo puede inventar texto en segmentos con ruido, silencios o audio de baja calidad; no se documentan mecanismos de detección de no-voz.
- Sin métricas públicas: no hay WER/CER publicados para el checkpoint `th-lo` ni para las variantes int8, por lo que el rendimiento real en producción debe medirse con un conjunto propio.
- La cuantización int8 puede degradar ligeramente la precisión frente al modelo FP32; no se ofrece comparación cuantitativa.
- Documentación limitada: no se especifican parámetros, contexto ni detalles de entrenamiento del modelo original.
- Repositorio recién publicado con 0 descargas y 0 likes en el momento de la consulta: no existe evidencia comunitaria de uso en producción.
- Formato y vocabulario acoplados a sherpa-onnx (`tokens.txt`), lo que puede complicar la integración con otros runtimes.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-th
- Modelo base `TelegramMessenger/TinyASR`: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint `th-lo` (referencia): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/th-lo/model.safetensors
- Directorio de checkpoints `th-lo`: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación `scripts/tiny_asr/export_onnx.py`: https://github.com/k2-fsa/sherpa-onnx/blob/master/scripts/tiny_asr/export_onnx.py
- Dataset Google FLEURS (audio de prueba, CC BY 4.0): https://huggingface.co/datasets/google/fleurs
- Fichero de audio de prueba: https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/th_th/audio/test.tar.gz
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
