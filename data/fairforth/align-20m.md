# Fairforth/align-20m

## Resumen

Fairforth Align es un modelo de alineacion forzada (forced alignment) de palabras para audio, desarrollado por Fairforth. Su funcion no es transcribir, sino asignar marcas de tiempo a palabras de un texto que el usuario ya tiene, sincronizandolas con el audio correspondiente. Es un modelo de 20,35 millones de parametros, destilado del forced aligner omniASR CTC 300M de SajayR, y cubre 60 idiomas con licencia Apache-2.0.

Su relevancia practica reside en la relacion tamano/precision: segun la model card, iguala la precision de su profesor de 326M con 1/16 del tamano (error mediano de 24,5 ms frente a 24,0 ms en 25 idiomas no vistos), con un archivo de 81 MB en float y 27 MB en cuantizacion. Al ser un `Wav2Vec2ForCTC` estandar, se integra sin cambios de codigo en herramientas como WhisperX o ctc-forced-aligner, y puede ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer CTC) |
| Parametros totales | 20.351.728 (20M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float e int8 (ONNX); q8 en transformers.js |
| Idiomas soportados | 60 idiomas (af, am, ar, az, be, bg, bn, bs, cy, de, el, en, es, et, fa, fi, fr, gu, ha, he, hi, hu, hy, id, is, ja, ka, kk, km, kn, ko, lo, lt, mk, ml, mn, mr, ms, mt, my, ne, pa, pl, ps, pt, ru, sr, sw, ta, te, th, tr, uk, ur, uz, vi, yo, yue, zh, zu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (float e int8) |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` con 8 capas de transformer y anchura 384, con 20,35 millones de parametros totales. Fue destilado del forced aligner omniASR CTC 300M de SajayR sobre 575 horas del dataset FLEURS (licencia CC BY 4.0). La tarea es alineacion forzada basada en CTC: dado un audio y su transcripcion, el modelo produce marcas de tiempo por palabra.

La evaluacion publicada se realizo con el harness de Cis Labs sobre DoReCo, con habla espontanea en 25 idiomas que ninguno de los dos modelos habia visto y que se mantuvieron fuera del desarrollo. La puntuacion reportada es la mediana por idioma del error mediano en los bordes de palabra. La brecha frente al profesor es de +0,5 ms (intervalo del 95 %: -1,0 a +3,0) y de +2,0 ms dentro de WhisperX (0,0 a +4,5).

## Capacidades

- Alineacion forzada de palabras: asigna inicio y fin a cada palabra de una transcripcion existente.
- Generacion de marcas de tiempo a nivel de palabra para subtitulos (SRT).
- Soporte multilingue en 60 idiomas, incluido yue (cantonés) y zh.
- Integracion directa como `Wav2Vec2ForCTC` en transformers, WhisperX y ctc-forced-aligner.
- Ejecucion en CPU y en navegador mediante ONNX Runtime y transformers.js.
- Inferencia con cuantizacion int8 (27 MB) para entornos con recursos limitados.
- No transcribe audio: requiere el texto de entrada.

## Casos de uso

- Generacion de subtitulos SRT: a partir de un audio y su transcripcion, el modelo produce marcas de tiempo por palabra que se exportan a SRT con la CLI `fairforth-align talk.mp3 talk.txt -o talk.srt`, sin necesidad de GPU.
- Sincronizacion de transcripciones en WhisperX: se sustituye el modelo de alineacion por defecto con `--align_model Fairforth/align-20m`, cubriendo 60 idiomas con un unico modelo de 81 MB en lugar de modelos por idioma.
- Pipelines de diarizacion: en herramientas como whisper-diarization que romanizan el texto antes de alinear, se usa la variante `Fairforth/align-20m-rom` para mantener la correspondencia entre texto y audio.
- Edicion de video y podcast: se obtienen tiempos exactos por palabra para cortes precisos, busqueda por palabra clave en el audio o resaltado de subtitulos.
- Procesamiento en el navegador: con transformers.js y el modelo en q8 se puede alinear audio en cliente sin servidor, util para aplicaciones web de transcripcion.
- Corpus de investigacion en linguistica: la alineacion a nivel de palabra sobre grabaciones permite extraer duraciones y patrones temporales de palabras en estudios foneticos o de habla espontanea.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 27 MB cuantizados, es adecuado para servidores modestos o dispositivos con recursos limitados.

## Benchmarks y rendimiento

Datos de la model card (error mediano en bordes de palabra):

| Prueba | Fairforth Align | Profesor (326M) |
|---|---|---|
| Error mediano, 25 idiomas no vistos | 24,5 ms | 24,0 ms |
| Misma prueba dentro de WhisperX | 38,0 ms | 36,0 ms |
| Ingles dentro de WhisperX | 41,0 ms | 41,0 ms |
| Bordes de palabra dentro de 100 ms (25 idiomas) | 84,8 % | 86,5 % |

Comparaciones adicionales de la model card:
- El modelo ingles de 95M de WhisperX obtiene 40,0 ms en la prueba de ingles, frente a 41,0 ms de Fairforth Align.
- En ingles conversacional, Fairforth Align queda a 1 ms del modelo ingles de 95M de WhisperX en la mediana (41,0 frente a 40,0 ms), con mayor dispersion (78,9 % frente a 86,0 % de bordes dentro de 100 ms).
- Un frame equivale a 20 ms, por lo que el error tipico es de aproximadamente un frame.
- Algunos idiomas quedan por debajo de la mediana; por ejemplo, arapaho con 57 ms frente a 40 ms.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; el archivo float ocupa 81 MB y la version int8 27 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers (`AutoModelForCTC`), ONNX Runtime (archivos float e int8 en `onnx/`), transformers.js, WhisperX, ctc-forced-aligner y la CLI `fairforth-align`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Error mediano (25 idiomas) | Licencia |
|---|---|---|---|---|
| Fairforth/align-20m | 20M | 81 MB (27 MB int8) | 24,5 ms | Apache-2.0 |
| SajayR/omniasr-ctc-300m-forced-aligner (profesor) | 326M | 1,3 GB | 24,0 ms | no disponible |
| Modelo ingles de WhisperX | 95M | no disponible | 40,0 ms (solo ingles) | no disponible |

Fairforth Align iguala la precision del profesor con 1/16 del tamano y cubre 60 idiomas con un solo modelo, frente al modelo de WhisperX que solo cubre ingles.

## Limitaciones y advertencias

- No transcribe audio: necesita una transcripcion previa; para obtener las palabras hay que combinarlo con Whisper u otro transcriptor.
- Entrenado con habla leida (FLEURS); en habla espontanea mantiene la mediana pero con mayor dispersion (78,9 % frente a 86,0 % de bordes dentro de 100 ms).
- Solo 25 idiomas de los 60 estan medidos; el resto deberia funcionar pero no esta evaluado. Algunos idiomas rinden peor (arapaho: 57 ms frente a 40 ms).
- Riesgo de error en bordes de palabra de aproximadamente un frame (20 ms) en condiciones tipicas.
- En herramientas que romanizan el texto antes de alinear hay que usar la variante `Fairforth/align-20m-rom`.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Fairforth/align-20m
- Variante para texto romanizado: https://huggingface.co/Fairforth/align-20m-rom
- Demo en Spaces: https://huggingface.co/spaces/Fairforth/align
- Modelo base (profesor): https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner
- Harness de evaluacion: https://huggingface.co/Cis-Labs-Hub/forced-aligner
- Dataset de entrenamiento: google/fleurs (CC BY 4.0)
