# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans` es un paquete de modelos ONNX para reconocimiento automatico del habla (ASR) en chino mandarin simplificado, exportado por el autor csukuangfj a partir del checkpoint en precision FP32 de `TelegramMessenger/TinyASR`. Se distribuye listo para su uso con el runtime sherpa-onnx, lo que permite integrar ASR en aplicaciones nativas (C++, Python, Android, iOS, etc.) sin depender de frameworks de Python pesados.

El modelo emplea una arquitectura Zipformer, un encoder basado en transformers eficientes con atencion downsampling y conexiones recurrentes, combinada con un decoder y un joiner al estilo de los modelos Transducer. El paquete incluye grafos ONNX en FP32 y variantes cuantizadas dinamicamente a INT8 mediante ONNX Runtime, manteniendo el decoder recurrente en FP32 para preservar la precision del estado.

Es relevante porque facilita el despliegue de reconocimiento de voz en dispositivos de recursos limitados (edge, movil, embebido) con una licencia permisiva Apache 2.0 y un flujo de exportacion reproducible documentado (script `export_onnx.py`). El modelo base ha sido desarrollado por TelegramMessenger y el paquete ONNX se actualiza en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder) + decoder + joiner al estilo Transducer/RNN-T |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming/no streaming segun configuracion de sherpa-onnx; longitud de audio no especificada) |
| Tipos de cuantizacion | FP32 y INT8 (cuantizacion dinamica con ONNX Runtime); el decoder recurrente se mantiene en FP32 |
| Idiomas soportados | Chino mandarin simplificado (zh-Hans) |
| Licencia | Apache 2.0 (hereda la del modelo base) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx`, `encoder.int8.onnx`, `joiner.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX de un checkpoint Zipformer de `TelegramMessenger/TinyASR` en la variante de chino simplificado. Zipformer es una variante de Transformer diseñada para ASR que aplica downsampling de resolucion variable en las capas y bloques recurrentes con memoria para reducir el coste computacional frente a un Transformer estandar. La cabeza de decodificacion sigue el esquema Transducer: un encoder que procesa las features acusticas, un decoder que modela el historial de tokens y un joiner que combina ambos para predecir el siguiente token.

El proceso de exportacion lo realiza sherpa-onnx mediante `scripts/tiny_asr/export_onnx.py`. A partir de los grafos FP32 se generan variantes `*.int8.onnx` con cuantizacion dinamica de ONNX Runtime, y se convierte `tokens.json` a `tokens.txt`. El checkpoint de origen tiene SHA-256 `f875fb6aae8cde09a5df1f503e88560db878f52d5c324ba59590c3938f0bdb15`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en chino mandarin simplificado (zh-Hans).
- Inferencia nativa mediante sherpa-onnx, sin dependencia de Python para la ejecucion.
- Soporta ejecucion en modo offline y en streaming segun la configuracion del runtime (TinyASR Zipformer en sherpa-onnx).
- Cuantizacion a INT8 para reducir el uso de memoria y acelerar la inferencia en CPU.
- Compatible con distintos lenguajes via bindings de sherpa-onnx (C++, Python, Android, iOS, C#, etc.).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo multimodal ni genera texto libre, solo transcripcion.
- Capacidades multilingues limitadas: unicamente chino simplificado.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones moviles: el modelo, al ejecutarse con sherpa-onnx en INT8, se puede integrar en apps Android/iOS para convertir voz en texto sin conexion.
- Subtitulado automatico de audio en chino: transcripcion offline de ficheros de audio en pipelines locales sin enviar datos a la nube.
- Asistentes de voz integrados en dispositivos embebidos: al estar exportado a ONNX y cuantizado a INT8, encaja en hardware con poca RAM.
- Sistemas de dictado para aplicaciones en escritorio: integracion en editores o herramientas de productividad mediante bindings de sherpa-onnx en Python o C++.
- Analisis de llamadas o grabaciones en lote: procesamiento batch de ficheros WAV convertidos a PCM de 16 bits con un coste computacional reducido.
- Preprocesado de audio para pipelines de NLP en chino: transcripcion previa a tareas de analisis de sentimiento, resumen o clasificacion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0.5 GB; con la variante INT8 el consumo en inferencia es notablemente menor, aunque no se indican cifras exactas. No disponible cifra precisa.
- GPU recomendadas: no especificadas. Al ser ONNX, es ejecutable en CPU y en GPU compatibles con ONNX Runtime (CUDA/TensorRT si se compila el runtime con esos proveedores).
- Cabe en GPU de consumo: si, el modelo cuantizado en INT8 esta pensado para hardware modesto, aunque no se publican requisitos minimos concretos.
- Opciones de despliegue: sherpa-onnx (requiere una build con soporte TinyASR Zipformer, PR #4641), ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans | No disponible | No disponible | zh-Hans | Apache 2.0 | Hugging Face + sherpa-onnx |
| TelegramMessenger/TinyASR (base) | No disponible | No disponible | zh (y variantes) | Apache 2.0 | Hugging Face |
| Otros modelos Zipformer de sherpa-onnx para chino | No disponible | No disponible | zh | Apache 2.0 (tipicamente) | Hugging Face |

No se dispone de detalle suficiente en la informacion proporcionada para comparar numericamente con alternativas especificas.

## Limitaciones y advertencias

- El modelo solo cubre chino mandarin simplificado; no se garantiza transcripcion en otros idiomas o dialectos.
- Al ser un modelo "Tiny", la precision en entornos ruidosos o con acentos marcados puede ser inferior a modelos mayores; no se han publicado benchmarks que lo acrediten.
- Existe riesgo de errores de transcripcion (sustituciones, omisiones, alucinaciones del decoder); en produccion se recomienda postprocesado o verificacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE` del repositorio y las condiciones heredadas del modelo base.
- La parte INT8 mantiene el decoder en FP32, por lo que no se puede cuantizar todo el grafo sin perdida; es necesario usar `decoder.onnx` con `encoder.int8.onnx` y `joiner.int8.onnx`.
- El modelo no es de proposito general: no razona, no genera texto libre y no soporta tool calling.
- No se dispone de informacion sobre sesgos demograficos especificos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hans
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs
