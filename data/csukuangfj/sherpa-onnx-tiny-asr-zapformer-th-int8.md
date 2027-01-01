# csukuangfj/sherpa-onnx-tiny-asr-zapformer-th-int8

## Resumen

TinyASR Zapformer (th) en formato ONNX e int8 es una exportación cuantizada del checkpoint original de reconocimiento automático de voz (ASR) para tailandés y lao de TelegramMessenger/TinyASR. El modelo lo publica csukuangfj, autor de sherpa-onnx, el framework de inferencia en C/C++ y ONNX Runtime que permite ejecutar modelos de voz en dispositivos de borde, móviles y navegadores. La variante aquí descrita está especializada en tailandés (`th`) y se distribuye como tres grafos ONNX (encoder, decoder y joiner) con cuantización dinámica int8 generados mediante ONNX Runtime.

El interés de esta ficha radica en que ofrece un reconocedor de voz tailandés de tamaño reducido (el repositorio completo ocupa 0,2 GB) listo para producción con sherpa-onnx. TinyASR emplea la arquitectura Zapformer (familia de transformers con atención lineal) y un esquema transducer (encoder-decoder-joiner) típico de ASR en streaming. La licencia Apache 2.0 y el formato ONNX permiten desplegarlo en entornos sin GPU y en aplicaciones con requisitos de privacidad o de latencia estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (transformer con atención lineal), transducer encoder-decoder-joiner |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización dinámica de ONNX Runtime sobre grafos FP32); el checkpoint original es float32 |
| Idiomas soportados | tailandés (`th`); el checkpoint upstream es tailandés-lao (`th-lo`) |
| Licencia | Apache 2.0 (licencia del modelo upstream) |
| Formato de pesos | ONNX (`.onnx` float32 y `*.int8.onnx`), más `tokens.txt` |

## Arquitectura y entrenamiento

TinyASR es un modelo de ASR basado en Zapformer, una arquitectura de transformador con atención lineal pensada para ser eficiente en secuencias largas de audio. La exportación a ONNX mantiene la partición estándar de un reconocedor transducer: un encoder que procesa las características acústicas, un decoder (predictor) que modela el historial de tokens y un joiner que combina ambos para emitir cada token. El checkpoint utilizado proviene de la ruta `checkpoints/float32/th-lo/model.safetensors` del repositorio TelegramMessenger/TinyASR (SHA-256 `5c441ceed14152ac8ef9b40248525ee1c82997d21f16466644da2ca6fc83b2d6`), que cubre tailandés y lao.

La conversión la realiza el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que también transforma el vocabulario upstream `tokens.json` en `tokens.txt`. Los ficheros `*.int8.onnx` se generan aplicando cuantización dinámica de ONNX Runtime sobre los grafos FP32, reduciendo el peso del despliegue sin necesidad de recalibración. No se dispone de detalles sobre el conjunto de entrenamiento, el número de tokens procesados ni si se usó RLHF o ajuste por preferencias.

## Capacidades

- Reconocimiento automático de voz (ASR) en tailandés, tanto en modo offline sobre ficheros como en streaming si se ejecuta con sherpa-onnx.
- Reconocimiento en tiempo real con baja latencia gracias a la arquitectura transducer, que permite emisión incremental de tokens.
- Ejecución en CPU y dispositivos de borde mediante ONNX Runtime, sin necesidad de GPU.
- Cuantización int8 lista para usar que reduce el tamaño del modelo y el consumo de memoria.
- Soporte de vocabulario tailandés derivado del upstream (los tokens se convierten a `tokens.txt`).
- Integración con sherpa-onnx para Android, iOS, WebAssembly, Linux y C/C++, Python y otros bindings.
- No incluye capacidades de traducción, diálogo, visión, tool calling ni razonamiento multietapa: es exclusivamente un modelo acústico-léxico.

## Casos de uso

- Subtitulado y transcripción de audio en tailandés: el modelo convierte grabaciones de voz en texto, y la versión int8 permite procesar ficheros en servidores modestos o en lotes sin GPU.
- Reconocimiento en tiempo real en aplicaciones móviles: mediante los bindings de sherpa-onnx para Android o iOS, el modelo puede alimentar un dictado por voz o un asistente local sin enviar audio a la nube.
- Transcripción en navegador (WebAssembly): el formato ONNX y el tamaño reducido permiten ejecutar el reconocedor en el cliente, con privacidad y sin costes de backend.
- Sistemas de atención al cliente con notas de voz: transcripción de mensajes de audio en tailandés para luego derivar el texto a un motor de búsqueda o a un clasificador de intenciones.
- Indexación y búsqueda de archivos de audio: convertir audios de podcasts, llamadas o reuniones en tailandés a texto para su indexación semántica en un motor de búsqueda.
- Accesibilidad para personas con discapacidad auditiva: generación de subtítulos en aplicaciones de videoconferencia o reproducción multimedia ejecutadas localmente.
- Prototipado y evaluación de pipelines de ASR multilingües: usar la variante `th` junto a otros exportados de TinyASR para pruebas comparativas de precisión por idioma sin requisitos de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo exportado a ONNX con cuantización int8 y con un repositorio de 0,2 GB, la memoria necesaria es mínima; no requiere VRAM de GPU para inferencia en CPU.
- GPU recomendadas: innecesaria. El modelo está pensado para ejecutarse en CPU; en caso de usarse GPU, cualquier tarjeta con soporte de ONNX Runtime (por ejemplo, una NVIDIA T4 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU (incluso integradas), dado que no precisa memoria dedicada apreciable.
- Opciones de despliegue: sherpa-onnx (recomendado por el autor), ONNX Runtime (Python, C++, C#), WebAssembly para navegador. No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un LLM.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-th-int8 | Zapformer transducer | Tailandés | ONNX int8 | Apache 2.0 | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint th-lo) | Zapformer transducer | Tailandés y lao | safetensors FP32 | Apache 2.0 | Hugging Face |
| Whisper (variantes `small`/`medium`, OpenAI) | Transformer encoder-decoder | Multilingüe, incluye tailandés | PyTorch, CTranslate2, ONNX (comunidad) | MIT | Hugging Face y otras |
| wav2vec2 (variantes para tailandés) | Transformer encoder + CTC | Tailandés en variantes de la comunidad | PyTorch, ONNX | Variable según variante | Hugging Face |

No se dispone de cifras comparativas de velocidad ni de precisión en la información proporcionada; la comparación se limita a arquitectura, idioma, formato y licencia.

## Limitaciones y advertencias

- Solo reconoce tailandés (`th`); el checkpoint upstream cubre tailandés y lao, pero la etiqueta de esta exportación es únicamente tailandés.
- Es un modelo de ASR puro: no genera texto libre, no entiende instrucciones ni soporta diálogo.
- La cuantización int8 puede degradar ligeramente la precisión respecto al checkpoint FP32; no se ha publicado una evaluación de la pérdida introducida en esta versión específica.
- Riesgo de errores en nombres propios, números y jerga poco representada en los datos de entrenamiento; no hay información disponible sobre la composición del corpus de entrenamiento.
- El modelo está entrenado, presumiblemente, con datos de audio reales, por lo que puede heredar sesgos acústicos y demográficos de esos datos; no se documentan en la model card.
- Licencia Apache 2.0: uso comercial permitido con atribución y conservación del aviso de licencia; verificar el fichero LICENSE del repositorio para los términos exactos del upstream.
- No se proporcionan pesos FP32 ONNX ni métricas de rendimiento oficiales en la información disponible.
- Es una exportación no oficial del checkpoint upstream; la responsabilidad de la corrección del pipeline recae en el usuario que la despliega.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-th-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original (th-lo): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/th-lo/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación ONNX: `scripts/tiny_asr/export_onnx.py` dentro del repositorio de sherpa-onnx
- Audio de prueba (Google FLEURS, tailandés): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/th_th/audio/test.tar.gz
- Licencia del dataset FLEURS: https://creativecommons.org/licenses/by/4.0/
