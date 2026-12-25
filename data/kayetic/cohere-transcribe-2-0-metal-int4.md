# Kayetic/cohere-transcribe-2.0-metal-int4

## Resumen

Kayetic/cohere-transcribe-2.0-metal-int4 es una version cuantizada a 4 bits (INT4, con redondeo GPTQ) del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, de 2B de parametros. El modelo original lo desarrolla Cohere Labs y esta orientado a transcripcion en ingles; Kayetic produce esta variante optimizada para GPUs de Apple Silicon con aceleradores neuronales (Metal). Reside en un unico fichero de pesos de 1,13 GB (repositorio de 1,1 GB) y esta pensada para dictado en local en dispositivos Apple.

La relevancia de esta ficha es doble: por un lado ilustra una tecnica de compresion agresiva (INT4 por fila con GPTQ sobre encoder, decoder y atencion cruzada, manteniendo embeddings, normas y frontend en FP16/FP32); por otro, incorpora decodificacion especulativa mediante una pequena cabeza CTC borrador de tres capas convolucionales (6,6 MB) que predice la transcripcion completa a partir de la salida del encoder y cuya propuesta valida el decoder en una sola pasada. El resultado, segun el autor, es una reduccion sustancial de latencia sin perdida apreciable de precision.

Conviene advertir que no es un checkpoint compatible con Transformers ni con MLX: solo funciona con el motor Metal propio del proyecto Super, y requiere hardware M5 o posterior y macOS 27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (base CohereLabs/cohere-transcribe-2.0) con cabeza CTC borrador auxiliar; cuantizacion INT4 + GPTQ |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con una escala por fila, redondeo GPTQ; embeddings, normas y frontend en FP16/FP32 |
| Idiomas soportados | Ingles (solo ingles; salida limitada a tokens de escritura latina) |
| Licencia | Apache 2.0 |
| Formato de pesos | weights.bin (tensores alineados a 256 bytes en el orden que leen los kernels), index.json (configuracion y offsets), vocab.json; no compatible con Transformers ni MLX |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0, un encoder-decoder de 2B de parametros para reconocimiento automatico del habla. Kayetic aplica cuantizacion INT4 de una escala por fila con GPTQ a las matrices del encoder, del decoder y de la atencion cruzada, dejando embeddings, normas y frontend en FP16 o FP32. Ademas elimina las cabezas de marcas de tiempo del modelo original.

Sobre esa base se anade una cabeza CTC borrador de tres capas convolucionales (6,6 MB) que genera una hipotesis completa de transcripcion a partir de la salida del encoder. El decoder verifica esa hipotesis en una sola pasada y mantiene la decision final sobre cada token, de modo que una prediccion pobre del borrador penaliza la latencia pero no la precision. La cabeza borrador se entreno con la propia salida del modelo sobre AMI Meeting Corpus (licencia CC BY 4.0) y grabaciones privadas de dictado en ingles; el mismo tipo de audio guio el redondeo a 4 bits. No se publica el numero de tokens de entrenamiento del modelo base ni la composicion detallada de su dataset en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ingles.
- Dictado en local con latencia baja gracias a cuantizacion INT4 y decodificacion especulativa con cabeza CTC.
- Transcripcion de audio de reuniones (evaluado sobre AMI Meeting Corpus) y de habla limpia (evaluado sobre LibriSpeech).
- Procesamiento exclusivamente en dispositivo (on-device) via motor Metal en Apple Silicon.
- No incluye cabezas de marcas de tiempo (eliminadas respecto al modelo original).
- No soportado: tool calling, agentes, vision, audio generativo, ni traduccion o transcripcion en idiomas distintos del ingles.
- Salida limitada a tokens de escritura latina.

## Casos de uso

- Dictado en macOS con Apple Silicon: la variante esta pensada para el proyecto Super y su dictado en ingles; el modelo de 1,13 GB y la baja latencia (22,1 ms medianos por clip tras grabar) permiten transcripcion casi inmediata sin conexion.
- Aplicaciones de escritorio con requisitos estrictos de memoria: el fichero de pesos CABE en 1,1 GB, lo que facilita empaquetar un transcriptor dentro de una app para portatil sin depender de la nube.
- Transcripcion de reuniones en local: evaluado sobre AMI Meeting Corpus, el modelo es adecuado para generar actas o subtitulos de grabaciones internas manteniendo los datos en el dispositivo.
- Subtitulado y accesibilidad para contenido en ingles: procesado por lotes de clips cortos con la cabeza CTC borrador acelerando la generacion.
- Automatizacion de notas de voz y dictado profesional: las pruebas de dictado privadas reportan un WER del 1,23 %, adecuado para entradas de texto por voz en herramientas de productividad.
- Prototipado de pipelines ASR sobre Metal: sirve como referencia de cuantizacion INT4+GPTQ con decodificacion especulativa para quienes desarrollan kernels propios para GPUs de Apple.

## Benchmarks y rendimiento

Mediciones del autor sobre un M5 Pro con 16 nucleos GPU, comparando frente al motor previo de Super (encoder INT8, decoder paso a paso):

| Metrica | Antes | Esta version |
|---|---:|---:|
| Tiempo mediano por clip tras grabar, 54 clips | 48,0 ms | 22,1 ms |
| WER, LibriSpeech y AMI, 360 clips | 2,69 % | 2,61 % |
| WER, dictados privados, 181 clips | 1,22 % | 1,23 % |

El autor indica que las diferencias de precision estan dentro del ruido. No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K u otros), que no aplican a un modelo ASR.

## Requisitos de hardware

- Hardware obligatorio: Apple M5 o posterior con aceleradores neuronales; macOS 27.
- Tamanio en memoria: 1,13 GB de pesos (repositorio de 1,1 GB), mas state de inferencia; no se publica el consumo total de memoria unificada.
- Aceleracion: solo kernel Metal propio de Super (worker + kernels en el repositorio); no funciona con Transformers, MLX ni vLLM.
- No cabe esperar compatibilidad con GPUs NVIDIA ni con hardware no Apple.
- Latencia reportada: 22,1 ms medianos por clip en M5 Pro de 16 nucleos GPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kayetic/cohere-transcribe-2.0-metal-int4 | 2B | no disponible | WER 2,61 % (LibriSpeech+AMI), 1,23 % (dictados privados); 22,1 ms/clip en M5 Pro | Apache 2.0 | Hugging Face (solo motor Metal propio) |
| CohereLabs/cohere-transcribe-2.0 | 2B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros ASR en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos ASR comparables en parametros y contexto, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Solo ingles: los demas idiomas no se han probado y la salida se limita a tokens de escritura latina.
- No es un checkpoint portable: no funciona en Transformers ni MLX, y esta atado a los kernels Metal de Super y a hardware M5 o posterior.
- Requiere macOS 27, lo que restringe el despliegue a equipos y versiones de sistema muy recientes.
- No se incluyen cabezas de marcas de tiempo, por lo que no sirve para casos que necesiten alineamiento temporal.
- Las cifras de WER provienen de evaluaciones del propio autor sobre conjuntos limitados (360 clips publicos, 181 clips privados) y no de una validacion independiente; no debe inferirse su precision fuera de las condiciones descritas.
- Riesgo de alucinacion tipico de modelos ASR generativos: el decoder puede introducir texto no presente en el audio, especialmente en silencios o audio ruidoso.
- Sesgos: no se han publicado analisis de sesgo ni evaluacion por acentos o variedades del ingles.
- Licencia Apache 2.0, igual que el original; se recomienda revisar el fichero NOTICE con los cambios introducidos por el autor por si se requiere atribucion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Kayetic/cohere-transcribe-2.0-metal-int4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio Super (motor Meteor): https://github.com/nocdn/super
- Worker Metal: https://github.com/nocdn/super/tree/main/CohereMetalWorker
- Kernels Metal: https://github.com/nocdn/super/tree/main/CohereMetalAssets
- Documentacion de rendimiento: https://github.com/nocdn/super/blob/main/Docs/cohere-performance.md
