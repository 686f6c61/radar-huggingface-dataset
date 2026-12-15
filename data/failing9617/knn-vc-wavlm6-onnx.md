# Failing9617/knn-vc-wavlm6-onnx

## Resumen

knn-vc-wavlm6-onnx es un paquete de conversión de voz a voz (voice conversion, tarea audio-to-audio) publicado por el usuario Failing9617, que empaqueta en formato ONNX los tres componentes del método kNN-VC de Baas, van Niekerk y Kamper (Interspeech 2023, licencia MIT). El objetivo es ejecutar la conversión de voz directamente en el navegador mediante `onnxruntime-web`, sin depender de Python ni de servidores externos.

El repositorio contiene tres grafos ONNX: un extractor de características WavLM-Large truncado a las seis primeras capas transformer (`wavlm6_int8.onnx`, 127 MB) con pesos MatMul cuantizados a int8, un módulo de búsqueda de vecinos más cercanos por similitud coseno (`knn.onnx`) y un vocoder HiFi-GAN "prematched" (`vocoder.onnx`, 66 MB). El conjunto completo ocupa aproximadamente 0,2 GB.

Su relevancia es práctica: permite integrar conversión de voz en aplicaciones web (por ejemplo, el laboratorio TTS de chylek/tts-lab) transformando la salida de un sistema TTS en la voz del usuario, con una fidelidad de características declarada de 0,998 de coseno por fotograma frente a fp32. No es un modelo generativo de lenguaje ni tiene parámetros entrenables propios: es un pipeline de inferencia derivado de kNN-VC y WavLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline kNN-VC: extractor WavLM-Large (6 capas transformer) + búsqueda kNN coseno + vocoder HiFi-GAN |
| Parametros totales | No disponible (pesos en ONNX; WavLM-Large truncado a 6 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de audio a 16 kHz, variable en tiempo) |
| Tipos de cuantizacion | int8 en pesos MatMul de WavLM (coseno 0,998 por fotograma frente a fp32); resto de grafos sin cuantizar |
| Idiomas soportados | No disponible (depende de los datos de referencia usados en kNN-VC) |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecutable con onnxruntime / onnxruntime-web) |

## Arquitectura y entrenamiento

El pipeline replica el método kNN-VC (k-Nearest Neighbours Voice Conversion): se extraen características del audio de origen con WavLM-Large, se sustituyen por la media de los 4 fotogramas más cercanos en coseno de un conjunto de referencia de la voz objetivo, y se reconstruye la forma de onda con un vocoder HiFi-GAN. En esta exportación, WavLM se trunca a las seis primeras capas transformer (kNN-VC lee la capa 6) y produce características de dimensión 1024 con un salto temporal de 320 muestras (`[1, T/320, 1024]` a partir de `[1, T]` a 16 kHz).

No se ha entrenado ningún modelo nuevo: los pesos proceden de WavLM (Microsoft, MIT) y del vocoder HiFi-GAN "prematched" de kNN-VC (Stellenbosch University, MIT). La única transformación es la exportación a ONNX y la cuantización int8 de las matrices MatMul de WavLM, que según el autor mantiene un coseno de 0,998 por fotograma respecto a fp32. El script de exportación se encuentra en `tools/export_knnvc.py` del repositorio chylek/tts-lab. No se documentan datos de entrenamiento propios, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Conversión de voz a voz (audio-to-audio) a 16 kHz: transforma la identidad vocal de una locución manteniendo el contenido.
- Extracción de características WavLM-Large (capa 6, 1024 dimensiones) en formato ONNX.
- Búsqueda de vecinos más cercanos por similitud coseno sobre un conjunto de referencia (k=4).
- Reconstrucción de forma de onda mediante vocoder HiFi-GAN.
- Ejecución en navegador con `onnxruntime-web` (sin backend Python).
- Integración en aplicaciones TTS para convertir la salida de un sintetizador en la voz del usuario.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio más allá de la conversión de voz.

## Casos de uso

- Conversión de voz en el navegador: una aplicación web puede cargar los tres ONNX y transformar la salida de un TTS (por ejemplo, Pocket TTS) en la voz del usuario sin enviar audio a un servidor, gracias a que todo el pipeline corre en `onnxruntime-web`.
- Personalización de asistentes de voz: sustituir la voz sintética por defecto de un asistente por una voz de referencia del propio usuario, usando el conjunto de referencia en `knn.onnx` como huella vocal.
- Doblaje y localización de contenido: convertir locuciones de un narrador a una voz objetivo manteniendo la prosodia y el contenido, con la ventaja de que el pipeline no requiere entrenamiento por hablante.
- Prototipado de investigación en conversión de voz: disponer de una implementación ONNX ligera (0,2 GB) de kNN-VC para experimentar con distintos conjuntos de referencia y valores de k sin montar el entorno Python original.
- Aplicaciones de privacidad vocal: anonimizar la voz de un hablante antes de publicar un audio, sustituyéndola por una voz de referencia genérica mediante el módulo kNN.
- Integración en pipelines de audio en el edge: desplegar la conversión en dispositivos o navegadores con recursos limitados gracias a la cuantización int8 de WavLM (127 MB) y al vocoder de 66 MB.
- Educación y accesibilidad: adaptar la voz de materiales formativos o lectores de pantalla a la voz preferida del usuario sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de fidelidad aportado por el autor es que la cuantización int8 de WavLM mantiene un coseno de 0,998 por fotograma frente a fp32.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 0,2 GB (WavLM int8 127 MB, vocoder 66 MB, kNN mínimo), por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponible; al ser ONNX ejecutable en `onnxruntime-web`, el objetivo principal es CPU o GPU del navegador (WebGPU/WebGL según el backend de onnxruntime-web).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos ~1 GB de memoria libre, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: `onnxruntime-web` (navegador), `onnxruntime` (Python/C++/C#), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| knn-vc-wavlm6-onnx (este) | Pipeline kNN-VC en ONNX (WavLM 6 capas + kNN + HiFi-GAN) | No disponible (repo 0,2 GB) | No aplica (audio variable) | MIT | Hugging Face, onnxruntime-web |
| kNN-VC original (bshall/knn-vc) | Implementación de referencia en PyTorch | WavLM-Large completo + HiFi-GAN | No aplica | MIT | GitHub |
| WavLM-Large (Microsoft) | Modelo de representación de voz | ~317 M (estimado, no confirmado en la información) | No aplica | MIT | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas; su única función es la conversión de voz.
- La calidad de la conversión depende críticamente del conjunto de referencia de la voz objetivo y del valor de k (4 en la configuración descrita); no se documentan métricas objetivas de naturalidad o similitud.
- La cuantización int8 introduce una pequeña degradación (coseno 0,998 por fotograma frente a fp32), aceptable pero no idéntica al modelo original.
- No se especifican idiomas soportados ni dominio de entrenamiento de WavLM/kNN-VC; el rendimiento fuera de inglés o de voces no representadas en el conjunto de referencia es incierto.
- Riesgo de artefactos y alucinaciones acústicas propias de los vocoders HiFi-GAN y de la sustitución por vecinos más cercanos en segmentos ruidosos o con solapamiento de hablantes.
- Licencia MIT en los componentes (kNN-VC, Stellenbosch University; WavLM, Microsoft), lo que permite uso comercial, pero se recomienda verificar los términos de los modelos base y de los conjuntos de referencia empleados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- La fecha de creación indicada (2026-12-15) es posterior a la fecha actual, lo que sugiere un posible error de metadatos o una publicación programada; conviene verificarlo antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Failing9617/knn-vc-wavlm6-onnx
- kNN-VC original (GitHub): https://github.com/bshall/knn-vc
- Aplicación TTS lab: https://github.com/chylek/tts-lab
- Script de exportación: `tools/export_knnvc.py` en https://github.com/chylek/tts-lab
