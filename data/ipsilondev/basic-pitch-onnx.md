# ipsilondev/basic-pitch-onnx

## Resumen

basic-pitch-onnx es un espejo del modelo Basic Pitch de Spotify, un sistema ligero e independiente del instrumento para transcripcion musical automatica (AMT) que realiza deteccion polifonica de notas y estimacion de multipitch. El modelo original se presento en el paper "A Lightweight Instrument-Agnostic Model for Polyphonic Note Transcription and Multipitch Estimation" (ICASSP 2022) y este repositorio redistribuye, sin modificaciones, el fichero ONNX que se incluye en el paquete pip `basic-pitch` 0.4.0, pensado para inferencia en dispositivo (Android con sherpa-onnx / ONNX Runtime).

No se trata de un modelo de lenguaje ni de un transformer generativo: es una red neuronal convolucional que convierte audio mono a 22050 Hz en una posteriorgrama de notas (88 teclas de piano, desde A0 = 27,5 Hz), onsets y contornos de pitch. Su relevancia actual radica en que permite transcripcion musical en tiempo real en moviles y dispositivos embebidos con un coste computacional minimo, gracias a un grafo ONNX de apenas 230 KB.

El repositorio es un mirror de trazabilidad verificada: incluye los ficheros LICENSE y NOTICE del wheel original y documenta los hashes SHA-256 de cada artefacto. No aporta pesos nuevos ni fine-tuning, sino una redistribucion empaquetada para consumidores que no quieren depender del paquete Python completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con front-end log-CQT integrado en el grafo (exportado con tf2onnx 1.15.1, IR version 8, opset 15 + ai.onnx.ml 2) |
| Parametros totales | no disponible (pesos en `nmp.onnx`, 230.444 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 2 s (43.844 muestras a 22050 Hz, 172 frames a 86 fps); procesamiento por ventanas con solape de 30 frames |
| Tipos de cuantizacion | no disponible (el fichero distribuido es float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de audio, independiente del idioma) |
| Licencia | Apache 2.0 (copyright 2022 Spotify AB) |
| Formato de pesos | ONNX (`nmp.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional que opera sobre una representacion log-CQT calculada dentro del propio grafo ONNX (operaciones Conv, Pad, Log, Sqrt, ReduceMax, Sigmoid, sin operadores personalizados). La entrada es audio mono float32 de forma `[batch, 43844, 1]` y produce tres salidas: `note` `[batch, 172, 88]` (posteriorgrama de frame por tecla), `onset` `[batch, 172, 88]` y `contour` `[batch, 172, 264]` (3 bins por semitono). La tasa de anotacion es de 86 frames por segundo (hop FFT de 256 muestras a 22050 Hz).

El pipeline de inferencia de upstream corta el audio en ventanas de 43.844 muestras con solape de 30 frames (7.680 muestras, hop de 36.164), antepone 3.840 muestras de ceros, rellena con ceros la ultima ventana y recorta la mitad del solape en cada extremo de la salida antes de concatenar. El modelo es independiente del instrumento y esta pensado para polifonia.

Los datos de entrenamiento no se describen en el paquete; el paper de ICASSP 2022 documenta el metodo y los datasets, y los scripts de `basic_pitch/data` del repositorio upstream procesan una seleccion de esos datasets. Upstream indica que el modelo publicado mejora respecto al descrito en el paper. Los terminos de los datasets no han sido verificados por el autor del mirror; los pesos los publica Spotify bajo Apache 2.0.

## Capacidades

- Transcripcion polifonica de notas musicales a partir de audio mono (deteccion simultanea de varias notas).
- Estimacion de multipitch (frecuencia fundamental por frame).
- Deteccion de onsets (inicio de nota) mediante la salida `onset`.
- Estimacion de contornos de pitch con resolucion de 3 bins por semitono (salida `contour`).
- Funcionamiento independiente del instrumento (instrument-agnostic), segun el paper y la model card de upstream.
- Inferencia en dispositivo via ONNX Runtime y sherpa-onnx (Android).
- No soporta tool calling, agentes, vision, audio generativo ni capacidades multilingues: es exclusivamente un modelo de analisis de audio musical.

## Casos de uso

- Afinador y asistente de practica en apps moviles: el modelo detecta pitch y onsets en ventanas de 2 s y permite mostrar al usuario la nota tocada y su desviacion en tiempo casi real, con un grafo de 230 KB que cabe en el APK.
- Transcripcion de partituras a partir de grabaciones: se procesa el audio por ventanas solapadas y se concatenan las salidas `note` y `onset` para generar una representacion tipo MIDI de la interpretacion.
- Analisis de practicas musicales y evaluacion automatica: comparar la posteriorgrama de una interpretacion con la de una referencia para medir precision ritmica y de altura.
- Extraccion de caracteristicas musicales para sistemas de recomendacion o etiquetado: las salidas de note/onset/contour sirven como embedding ligero de contenido musical.
- Procesamiento en dispositivos con recursos limitados (Android, Raspberry Pi, microcontroladores con ONNX Runtime): al no requerir GPU dedicada y tener un coste de memoria minimo, encaja en pipelines de borde.
- Herramientas de karaoke o visualizacion en directo: seguimiento de pitch y onsets sobre streams de audio para sincronizar letras o efectos visuales.
- Preprocesado para pipelines de separacion de fuentes o generacion musical: la transcripcion a notas puede alimentar etapas posteriores de sintesis o edicion simbolica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de ICASSP 2022 (https://arxiv.org/abs/2203.09893) contiene las metricas del modelo original, pero no se han reproducido ni verificado en este mirror.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el fichero ONNX ocupa 230 KB y las activaciones para batch pequeno son minimas (entrada de 43.844 muestras float32 por item).
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime CUDA (GTX 1050, RTX 3060, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU (moviles, SBC).
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, NNAPI, CoreML), sherpa-onnx, integracion en apps Android; no aplica vLLM, llama.cpp ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del backend de ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basic-pitch-onnx (este) | no disponible (230 KB ONNX) | 2 s por ventana, 86 fps | AMT polifonica, multipitch, onsets, contornos | Apache 2.0 | Hugging Face (mirror) |
| spotify/basic-pitch (original) | mismo modelo | mismo | misma tarea | Apache 2.0 | GitHub / PyPI |
| CREPE | no disponible | ventana corta de audio | estimacion monofonica de pitch | MIT (upstream) | GitHub / TF Hub |
| MT3 (Google) | no disponible | secuencias largas | transcripcion multi-instrumento | Apache 2.0 (upstream) | GitHub |

La comparativa con CREPE y MT3 se ofrece como referencia cualitativa de categoria; no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- La salida esta limitada a 88 teclas de piano (A0 a C8); instrumentos con alturas fuera de ese rango o con microtonalismo pueden no representarse correctamente.
- El modelo esta entrenado para audio mono a 22050 Hz; otras frecuencias de muestreo requieren remuestreo previo.
- Ventana fija de 2 s: la transcripcion de piezas largas depende del pipeline de ventaneo con solape, que puede introducir artefactos en las fronteras.
- Riesgo de falsos positivos en grabaciones con ruido, reverb intensa o instrumentos no vistos en entrenamiento; el paper de upstream documenta el comportamiento, pero no se ha verificado en este mirror.
- Los terminos de los datasets de entrenamiento no han sido verificados por el autor del mirror; la licencia Apache 2.0 cubre los pesos publicados por Spotify, pero el uso comercial de las salidas debe evaluarse segun el caso.
- Este repositorio es un mirror sin modificaciones y con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni de soporte por parte del autor.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ipsilondev/basic-pitch-onnx
- Repositorio upstream: https://github.com/spotify/basic-pitch
- Paper ICASSP 2022: https://arxiv.org/abs/2203.09893
- Paquete PyPI `basic-pitch` 0.4.0: https://files.pythonhosted.org/packages/99/0e/3a36d22562daeb0ae3c78ac78da3f8dba96543c5576ed57d4acb8ddbab5b/basic_pitch-0.4.0-py2.py3-none-any.whl
- Dataset Vocadito (audio de test de upstream, CC BY 4.0): https://zenodo.org/record/5578807
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- ONNX Runtime: https://onnxruntime.ai/
