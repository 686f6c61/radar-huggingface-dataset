# manateelazycat/wav2vec2-xlsr-53-espeak-trt-hf

## Resumen

Wav2Vec2-XLSR-53 IPA (TensorRT FP16) es una conversión optimizada del modelo `facebook/wav2vec2-xlsr-53-espeak-cv-ft` para su despliegue en dispositivos NVIDIA Jetson mediante TensorRT y ONNX. El autor, manateelazycat, publica motores TensorRT en FP16 con dos perfiles de entrada (audio corto de 0,25 a 6 segundos y audio largo de 6 a 30 segundos), junto con una exportación ONNX limpia, orientados a plataformas Jetson AGX Thor y Jetson AGX Orin con distintas versiones de JetPack.

El modelo base es un wav2vec2 preentrenado con XLSR-53 (multilingüe) y ajustado para reconocimiento de fonemas en alfabeto fonético internacional (IPA) mediante CTC, usando el vocabulario de espeak-ng como etiquetas. Esta conversión elimina la dependencia en tiempo de ejecución de `espeak-ng` o `phonemizer`: la decodificación CTC greedy en IPA se ejecuta directamente a partir del `vocab.json`.

Es relevante para quienes necesitan transcripción fonética de baja latencia en hardware embebido NVIDIA, sin cadena de dependencias de fonemización, y con motores ya compilados para arquitecturas `sm_110a` y `sm_87`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder Transformer), decodificacion CTC |
| Parametros totales | no disponible (heredados de facebook/wav2vec2-xlsr-53-espeak-cv-ft) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de audio de 0,25-6 s y 6-30 s segun perfil TensorRT |
| Tipos de cuantizacion | FP16 (motores TensorRT); exportacion ONNX limpia |
| Idiomas soportados | no disponible (modelo base multilingue XLSR-53; salida en IPA) |
| Licencia | Apache 2.0 |
| Formato de pesos | motores TensorRT (`.engine`/`.plan`) y ONNX; repo de 3,2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `facebook/wav2vec2-xlsr-53-espeak-cv-ft`, un wav2vec2 con preentrenamiento XLSR-53 sobre 53 idiomas y ajuste fino supervisado para reconocimiento de fonemas con etiquetas IPA derivadas de espeak-ng (conjunto Common Voice). La cabeza de salida es CTC sobre el vocabulario fonético, de modo que la inferencia produce secuencias de fonemas IPA.

Esta ficha corresponde a una conversión de despliegue, no a un nuevo entrenamiento: el autor exporta el modelo a ONNX y compila motores TensorRT en precisión FP16 con dos perfiles de longitud de audio (`short_0.25s_6s` y `long_6s_30s`). Los motores están compilados para Jetson AGX Thor (`sm_110a`, TensorRT 10.16.2.10), Jetson AGX Orin con JetPack 7 (`sm_87`, TensorRT 10.16.2.10) y Jetson AGX Orin con JetPack 6 (`sm_87`, TensorRT 10.7.0). La innovación principal es la eliminación de `espeak-ng` y `phonemizer` en tiempo de ejecución, decodificando CTC greedy directamente desde `vocab.json`.

## Capacidades

- Reconocimiento de fonemas en alfabeto fonético internacional (IPA) a partir de audio.
- Decodificacion CTC greedy sin dependencias externas de fonemizacion.
- Procesamiento de audio corto (0,25-6 s) y largo (6-30 s) mediante perfiles TensorRT dedicados.
- Inferencia acelerada en FP16 sobre GPUs NVIDIA Jetson (Thor y Orin).
- Exportacion ONNX reutilizable para otros runtimes.
- Soporte multilingue heredado del preentrenamiento XLSR-53 (la salida es siempre IPA).
- No incluye tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion fonetica en dispositivos embebidos: ejecutar el motor TensorRT en Jetson AGX Orin o Thor para convertir audio en secuencias IPA sin depender de espeak-ng, util en asistentes de pronunciacion offline.
- Ensenanza de idiomas: generar transcripciones IPA de grabaciones de alumnos para comparar con la pronunciacion de referencia y dar retroalimentacion fonetica.
- Sistemas de sintesis de voz (TTS) en pipeline: usar la salida IPA como entrada intermedia para un sintetizador fonetico, aprovechando el perfil de audio largo para frases completas.
- Investigacion linguistica de campo: transcribir corpus orales multilingues a IPA con un modelo ligero desplegado en hardware de bajo consumo.
- Preprocesado para reconocimiento de habla: emplear los fonemas como caracteristica intermedia en pipelines de ASR o de evaluacion de pronunciacion.
- Procesamiento por lotes en el borde: con el perfil `short_0.25s_6s`, procesar segmentos cortos en tiempo casi real en Jetson con latencia reducida por FP16.
- Integracion en aplicaciones de accesibilidad: transcripcion fonetica local sin conexion para herramientas de apoyo a la pronunciacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo ocupa 3,2 GB e incluye motores FP16 y ONNX, por lo que la huella en memoria es del orden de cientos de MB a pocos GB segun el motor cargado.
- GPU objetivo: NVIDIA Jetson AGX Thor (`sm_110a`) y Jetson AGX Orin (`sm_87`).
- Versiones de runtime: TensorRT 10.16.2.10 (Thor y Orin JetPack 7) y TensorRT 10.7.0 (Orin JetPack 6).
- Cabe en GPU consumer: no confirmado; los motores estan compilados para arquitecturas Jetson especificas y no son portables a GPUs de escritorio sin recompilar.
- Opciones de despliegue: TensorRT (motores precompilados) y ONNX Runtime u otros runtimes que acepten el ONNX exportado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manateelazycat/wav2vec2-xlsr-53-espeak-trt-hf | no disponible | audio 0,25-30 s | IPA | Apache 2.0 | Hugging Face (motores Jetson) |
| facebook/wav2vec2-xlsr-53-espeak-cv-ft | no disponible | audio variable | IPA | Apache 2.0 | Hugging Face (PyTorch) |
| facebook/wav2vec2-large-xlsr-53 | no disponible | audio variable | texto (ASR) | Apache 2.0 | Hugging Face (PyTorch) |

La diferencia principal frente al modelo base es el formato de despliegue (TensorRT/ONNX frente a PyTorch) y la ausencia de dependencia de espeak-ng en inferencia.

## Limitaciones y advertencias

- Los motores TensorRT estan compilados para arquitecturas concretas (`sm_110a`, `sm_87`) y versiones especificas de TensorRT; no son portables a otras GPUs sin recompilar.
- El modelo realiza reconocimiento de fonemas, no transcripcion ortografica; la salida es IPA y requiere postprocesado para texto.
- Riesgo de errores en fonemas ante ruido, acentos no representados en el ajuste fino o audio fuera de los rangos de los perfiles (0,25-6 s y 6-30 s).
- Idiomas soportados no documentados explicitamente en esta conversion; la cobertura depende del modelo base.
- Sesgos del modelo base (XLSR-53 y Common Voice) pueden trasladarse a la salida fonetica.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se han publicado metricas de precision ni latencia para esta conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manateelazycat/wav2vec2-xlsr-53-espeak-trt-hf
- Modelo base: https://huggingface.co/facebook/wav2vec2-xlsr-53-espeak-cv-ft
