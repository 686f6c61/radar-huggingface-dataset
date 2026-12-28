# mikasa0231/Haas-ja-v1.5-sherpa-onnx-int8-fast

## Resumen

Haas-ja-v1.5-sherpa-onnx-int8-fast es una conversión no oficial del modelo de reconocimiento automático del habla (ASR) en japonés Haas-ja-v1.5, orientada a ejecutarse en CPU con sherpa-onnx. El modelo original lo desarrolla Third Intelligence; esta variante la publica el usuario mikasa0231 y parte de la conversión intermedia en formato ONNX int8 de sakurasui. El propósito es reducir el coste de inferencia en CPU sin reentrenar el modelo.

La aportación concreta de esta versión es la conversión de 50 convoluciones pointwise (1x1) que seguían en float32 a multiplicaciones de matrices int8, mientras que las MatMul ya cuantizadas se mantienen sin cambios. El fichero del encoder pasa de 880 MB a 653 MB, el pico de memoria del proceso disminuye de 1484 MB a 1261 MB y el tiempo de inferencia por longitud de audio mejora alrededor de un 10 % con dos hilos, a costa de una degradación mínima de la tasa de error de caracteres.

Se trata de un modelo de transcripción offline (no streaming) en japonés, de arquitectura NeMo TDT, con licencia Apache 2.0 y distribuido en formato ONNX junto con los ficheros decoder, joiner y tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo TDT (transducer con decodificación Token-and-Duration) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo offline por segmento de audio; entrada en 16 kHz mono) |
| Tipos de cuantizacion | int8 (MatMul y 50 convoluciones 1x1) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.tuned.onnx, decoder.onnx, joiner.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo TDT (Token-and-Duration Transducer), un transducer que predice conjuntamente el token y su duración, implementado y ejecutado mediante sherpa-onnx. Se compone de encoder, decoder y joiner, más el fichero de tokens. La entrada esperada es audio de 16 kHz en mono con `feature_dim=128`.

No se ha realizado reentrenamiento: esta versión es únicamente una conversión computacional del modelo base third-intelligence/Haas-ja-v1.5, pasando por la cuantización int8 de sakurasui. El cambio técnico es la sustitución de 50 convoluciones pointwise (1x1) en float32 por multiplicaciones de matrices int8 mediante el script `tune.py`; las MatMul ya en int8 no se tocaron. Los ficheros decoder, joiner y tokens son idénticos a los del paquete origen. No se dispone de datos sobre el dataset o el procedimiento de entrenamiento del modelo base.

## Capacidades

- Reconocimiento automático del habla (transcripción) en japonés.
- Extracción de texto desde audio de 16 kHz mono.
- Decodificación offline: procesa segmentos de audio completos, no streaming.
- Modelo TDT con predicción de duración de token integrada.
- Ejecución en CPU mediante sherpa-onnx 2.0.4.
- No incluye tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Capacidades multilingües: no; solo japonés.

## Casos de uso

- Transcripción de reuniones y entrevistas en japonés: el modelo procesa audio pregrabado en bloques de 16 kHz mono, adecuado para generar actas o subtítulos offline en un servidor sin GPU.
- Subtitulado diferido de vídeo: al ser offline, se transcriben pistas de audio completas por segmentos antes de sincronizar subtítulos, con bajo consumo de memoria (pico de ~1,3 GB).
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones en japonés en entornos CPU para construir índices de texto buscable.
- Despliegue en dispositivos sin GPU: dado que está optimizado para CPU (probado en Intel Core i7-13700H), encaja en portátiles, mini-PC o servidores sin acelerador dedicado.
- Procesamiento de llamadas de atención al cliente: transcripciones por lotes de grabaciones a 16 kHz para análisis de calidad, siempre que el audio ya esté segmentado.
- Transcripción integrada en aplicaciones de escritorio con sherpa-onnx: el paquete ONNX puede incrustarse mediante la librería sherpa-onnx en tools locales (por ejemplo, en Windows x64).
- Prototipado e investigación en ASR japonés: sirve como base ligera para experimentar con decodificación o postprocesado sin cargar el modelo en float32.

## Benchmarks y rendimiento

Datos comparativos publicados por el autor entre el paquete origen (sakurasui/Haas-ja-v1.5-sherpa-onnx-int8) y esta versión, medidos en Intel Core i7-13700H con sherpa-onnx 2.0.4 y configuración por defecto. La velocidad y la memoria se midieron sobre 8 utterances (115 segundos de audio); el CER se midió sobre FLEURS ja_jp dev (135 utterances, sin puntuación). El propio autor indica que son comprobaciones locales, no un benchmark formal.

| Metrica | Paquete origen | Esta version |
|---|---:|---:|
| Tamano del fichero encoder | 880 MB | 653 MB |
| Tiempo / longitud de audio (2 hilos) | 0.046 | 0.041 |
| Tiempo de CPU / longitud de audio (2 hilos) | 0.150 | 0.140 |
| Memoria pico del proceso | 1484 MB | 1261 MB |
| CER (FLEURS ja_jp dev, 135 utterances) | 3.33 % | 3.42 % |

Además, 120 de las 135 transcripciones son idénticas al paquete origen y difiere un 0.55 % de los caracteres (sin considerar puntuación). El autor señala que la mejora de velocidad es solo de aproximadamente un 10 % y que el beneficio principal es el menor tamaño de fichero y el menor uso de memoria; la diferencia de CER está dentro del margen de error para ese número de utterances.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está orientado a CPU y no se ha probado en GPU.
- GPU recomendadas: no disponible (no se ha validado en GPU).
- Cabe en consumer hardware: sí, en CPU; memoria pico del proceso de 1261 MB medidos.
- CPU de referencia probada: Intel Core i7-13700H, sherpa-onnx 2.0.4, Windows x64.
- Opciones de despliegue: sherpa-onnx (método principal, `OfflineRecognizer.from_transducer` con `model_type="nemo_transducer"` y `feature_dim=128`); no se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI no son aplicables a un modelo ASR ONNX).
- Latencia y throughput: tiempo por longitud de audio de 0.041 con 2 hilos y tiempo de CPU por longitud de audio de 0.140 (sobre 115 segundos de audio, 8 utterances).
- Entrada requerida: audio 16 kHz mono.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano encoder | CER (FLEURS ja_jp dev) | Streaming | Licencia | Estado |
|---|---|---:|---:|---|---|---|
| mikasa0231/Haas-ja-v1.5-sherpa-onnx-int8-fast | ONNX int8 (NeMo TDT, CPU) | 653 MB | 3.42 % | No | Apache 2.0 | Conversión no oficial |
| sakurasui/Haas-ja-v1.5-sherpa-onnx-int8 | ONNX int8 (NeMo TDT) | 880 MB | 3.33 % | No | Apache 2.0 | Conversión |
| third-intelligence/Haas-ja-v1.5 | Modelo base original | no disponible | no disponible | no disponible | Apache 2.0 | Modelo oficial |

Para otros modelos ASR japoneses comparables (por ejemplo, Whisper u otros transducers NeMo), no hay datos en la información disponible.

## Limitaciones y advertencias

- No es más preciso que el paquete origen; solo reduce coste de ejecución. El CER empeora ligeramente (3.33 % a 3.42 % en la prueba local).
- No es un modelo de streaming: requiere audio segmentado y entregado en bloque.
- Diseñado para CPU; no se ha verificado su funcionamiento ni rendimiento en GPU.
- Solo se ha medido en un único procesador (Intel Core i7-13700H); la mejora de velocidad observada (~10 %) puede no reproducirse en otros.
- Solo soporta japonés; no hay cobertura multilingüe.
- Es una conversión no oficial, no producida ni respaldada por Third Intelligence.
- El encoder incorpora una marca `#tdt` en una URL para que sherpa-onnx lo decodifique como TDT, heredada del paquete origen; futuras versiones de sherpa-onnx podrían dejar de aceptar esa marca.
- La model card advierte de que puede haber sesgos o errores propios del modelo base, aunque no se detallan sesgos específicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y soporte no están garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikasa0231/Haas-ja-v1.5-sherpa-onnx-int8-fast
- Paquete de conversión origen: https://huggingface.co/sakurasui/Haas-ja-v1.5-sherpa-onnx-int8
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Script de conversión mencionado: `tune.py` (incluido en el repositorio)
