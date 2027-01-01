# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo-int8

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo-int8` es una exportación a ONNX Runtime en cuantización dinámica INT8 del checkpoint tailandés-lao de TinyASR (arquitectura Zapformer), un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Telegram Messenger y convertido al formato de sherpa-onnx por el autor de esta ficha. El modelo resuelve la transcripción de audio en lao (`lo`) en entornos de inferencia ligeros, con un tamaño de repositorio de 0,2 GB y sin dependencia de Python para el despliegue.

El interés actual radica en que ofrece un pipeline ASR completo (encoder, decoder y joiner, típico de un modelo transducer/CTC-like) en grafos ONNX int8 listos para sherpa-onnx, lo que permite ejecutar reconocimiento de voz en CPU, dispositivos embebidos o móviles. El modelo deriva del checkpoint FP32 `th-lo` de `TelegramMessenger/TinyASR` (SHA-256 `5c441ceed14152ac8ef9b40248525ee1c82997d21f16466644da2ca6fc83b2d6`), por lo que cubre tanto tailandés como lao, aunque la etiqueta de idioma declarada es únicamente `lo`.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (TinyASR), exportada como encoder + decoder + joiner en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de ASR; no aplica ventana de texto) |
| Tipos de cuantizacion | INT8 (cuantización dinámica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | Lao (`lo`); el checkpoint de origen contiene tailandés y lao (`th-lo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.int8.onnx`), con vocabulario `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un export de TinyASR con arquitectura Zapformer. El exportador `scripts/tiny_asr/export_onnx.py` de sherpa-onnx separa la red en tres grafos ONNX: encoder, decoder y joiner, el esquema habitual de un modelo transducer para ASR. La cuantización se realiza con cuantización dinámica de ONNX Runtime sobre los grafos FP32 originales, generando los ficheros `*.int8.onnx`; el vocabulario original `tokens.json` se convierte a `tokens.txt`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales del checkpoint base. El checkpoint de origen es `TelegramMessenger/TinyASR` (rama `checkpoints/float32/th-lo/model.safetensors`, commit `7a22af6`), y el audio de prueba se extrae de Google FLEURS (lao, CC BY 4.0), convertido a PCM de 16 bits.

## Capacidades

- Reconocimiento automático del habla (ASR) en lao, con pipeline `automatic-speech-recognition`.
- Exportación a ONNX int8 con grafos separados de encoder, decoder y joiner, compatible con sherpa-onnx.
- Inferencia ligera en CPU y dispositivos embebidos gracias a la cuantización INT8 y al tamaño reducido del repositorio (0,2 GB).
- Entrada de audio en PCM de 16 bits (según el ejemplo de la model card con audio de FLEURS).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidades multilingües: la etiqueta declara solo `lo`; el checkpoint de origen cubre tailandés y lao, pero no se garantiza el comportamiento en tailandés tras el export etiquetado como `lo`.

## Casos de uso

- Transcripción de audio en lao en aplicaciones móviles o de escritorio: al estar en ONNX int8 y ser compatible con sherpa-onnx, puede integrarse en apps nativas sin runtime de Python, con un footprint de disco de 0,2 GB.
- Subtitulado y actas de reuniones en lao: el pipeline ASR permite convertir grabaciones PCM de 16 bits en texto para generar subtítulos o resúmenes posteriores con un LLM.
- Procesamiento por lotes en servidores sin GPU: la cuantización dinámica INT8 reduce el coste de inferencia en CPU para transcripciones masivas de archivos de audio.
- Asistentes de voz en dispositivos embebidos (Raspberry Pi, sistemas Android): sherpa-onnx está diseñado para despliegues ligeros, lo que encaja con un modelo TinyASR cuantizado.
- Indexación y búsqueda de archivos de audio en lao: transcripción previa para construir índices de texto searchable sobre grabaciones de archivo o centros de atención.
- Evaluación y prototipado de ASR de bajo coste: el modelo sirve como baseline reproducible (checkpoint con SHA-256 documentado) para comparar calidad frente a modelos mayores en lao.
- Integración en pipelines de datos para investigación en lenguas de bajos recursos: el export ONNX facilita la ejecución en entornos heterogéneos y la comparación con el checkpoint FP32 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la huella en memoria es reducida y apta para CPU. La cuantización INT8 reduce el consumo frente al checkpoint FP32 de origen.
- GPU recomendadas: no se especifican; al ser un modelo TinyASR en ONNX, puede ejecutarse en CPU y, opcionalmente, con ONNX Runtime en GPU (CUDA) o aceleradores como CoreML/ROCm según el backend disponible.
- Cabe en GPU de consumo: sí, por tamaño (0,2 GB de repo), aunque no hay datos de VRAM exacta; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería sobrada, y también funciona en CPU.
- Opciones de despliegue: sherpa-onnx (opción principal, con los grafos `*.int8.onnx`), ONNX Runtime directamente, y potencialmente otros runtimes compatibles con ONNX. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zapformer-lo-int8 (este) | no disponible | no aplica (ASR) | sin benchmarks publicados | Apache 2.0 | ONNX int8 en Hugging Face |
| TelegramMessenger/TinyASR (checkpoint `th-lo` FP32) | no disponible | no aplica (ASR) | sin benchmarks publicados en la información | Apache 2.0 (según LICENSE del upstream) | safetensors FP32 en Hugging Face |
| Alternativas ASR en lao | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos ASR en lao en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado sobre datos mayoritariamente de tailandés y lao, puede presentar sesgos de dominio y acento.
- Riesgo de alucinación: propio de los modelos ASR en audio ruidoso o fuera de dominio; no hay evaluación publicada.
- Limitaciones de contexto o idioma: la etiqueta declara solo `lo`; aunque el checkpoint de origen incluye tailandés, el export está etiquetado únicamente para lao y no se garantiza calidad en tailandés.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribución y aviso de licencia; se debe respetar la licencia del modelo upstream `TelegramMessenger/TinyASR` (ver `LICENSE` en el repositorio). El audio de prueba de FLEURS es CC BY 4.0.
- Caveats para producción: la cuantización dinámica INT8 puede degradar ligeramente la precisión frente al checkpoint FP32; no hay métricas WER publicadas. El modelo tiene 0 descargas y 1 like en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en producción.
- El modelo es solo de reconocimiento de voz: no incluye puntuación, diarización ni corrección gramatical más allá de lo que produzca el decoder.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (FP32 th-lo): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/th-lo/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset de audio de prueba (Google FLEURS, lao): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/lo_la/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
