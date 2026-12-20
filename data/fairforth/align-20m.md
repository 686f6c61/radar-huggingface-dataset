# Fairforth/align-20m

## Resumen

Fairforth Align es un modelo de alineamiento forzado (forced alignment) de palabras sobre audio, desarrollado por Fairforth. Su tarea no es transcribir audio, sino anadir marcas temporales a palabras de un texto que ya se posee: dado un audio y su transcripcion, devuelve el instante de inicio y fin de cada palabra. Está construido como un `Wav2Vec2ForCTC` estandar, con 20,35 millones de parametros y 8 capas de transformer de anchura 384, y es un destilado del alineador omniASR CTC 300M de SajayR.

Su relevancia radica en la relacion tamano/precision: con 1/16 de los parametros de su profesor (20M frente a 326M) y un fichero de 81 MB (27 MB cuantizado en int8), alcanza un error mediano de 24,5 ms en 25 idiomas no vistos, practicamente identico a los 24,0 ms del profesor. Un fotograma equivale a 20 ms, por lo que el error tipico es de aproximadamente un fotograma. Cubre 60 idiomas con una licencia Apache-2.0 y puede ejecutarse en CPU, lo que lo hace adecuado para pipelines de subtitulado y sincronizacion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer CTC, 8 capas, anchura 384) |
| Parametros totales | 20.351.728 (20M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; un fotograma = 20 ms) |
| Tipos de cuantizacion | float e int8 (ficheros ONNX en `onnx/`); fichero int8 de 27 MB |
| Idiomas soportados | 60 idiomas (af, am, ar, az, be, bg, bn, bs, cy, de, el, en, es, et, fa, fi, fr, gu, ha, he, hi, hu, hy, id, is, ja, ka, kk, km, kn, ko, lo, lt, mk, ml, mn, mr, ms, mt, my, ne, pa, pl, ps, pt, ru, sr, sw, ta, te, th, tr, uk, ur, uz, vi, yo, yue, zh, zu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` estandar de 8 capas de transformer y anchura 384, con 20,35 millones de parametros. Se destilo a partir del alineador forzado omniASR CTC 300M de SajayR sobre 575 horas del dataset FLEURS (licencia CC BY 4.0). Al ser un modelo CTC estandar, es compatible sin cambios de codigo con herramientas existentes como WhisperX o ctc-forced-aligner.

La evaluacion se realizo con el harness publico de Cis Labs sobre DoReCo, con habla espontanea en 25 idiomas que ninguno de los dos modelos habia visto y que se mantuvieron fuera del desarrollo. La metrica es la mediana por idioma del error mediano en los bordes de palabra. La diferencia frente al profesor es de +0,5 ms (intervalo del 95 % de -1,0 a +3,0) y de +2,0 ms dentro de WhisperX (0,0 a +4,5). El modelo fue entrenado con habla leida y se midio en idiomas adicionales a los 60 de entrenamiento; otros deberian funcionar pero no estan medidos.

## Capacidades

- Alineamiento forzado de palabras: asigna marcas temporales de inicio y fin a cada palabra de una transcripcion ya existente.
- Generacion de word timestamps a partir de audio y texto, con una resolucion de fotograma de 20 ms.
- Compatibilidad directa con WhisperX (`--align_model Fairforth/align-20m`) y con ctc-forced-aligner (`--alignment_model Fairforth/align-20m`).
- Uso mediante la libreria `transformers` con `AutoModelForCTC` y `AutoProcessor`.
- Exportacion ONNX en precision float e int8 para despliegue en CPU.
- Cobertura multilingue de 60 idiomas, incluidos espanol, ingles, arabe, hindi, chino, yoruba y cantonés, entre otros.
- No realiza transcripcion de audio por si mismo: requiere el texto de entrada y, para obtener las palabras, se combina con Whisper o cualquier otra transcripcion.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Subtitulado y sincronizacion de video a escala: dado un audio y su transcripcion, el modelo genera marcas temporales por palabra con un error mediano de ~24,5 ms, suficiente para subtitulos karaoke o resaltado de palabras en reproductores.
- Pipeline de WhisperX: se sustituye el modelo de alineamiento por defecto por `Fairforth/align-20m` con un solo parametro, manteniendo la precision del modelo de 95M en ingles (41,0 ms) y cubriendo 60 idiomas con un unico modelo.
- Procesamiento en CPU sin GPU: con 81 MB en float y 27 MB en int8, el modelo cabe en cualquier servidor o portatil y permite alinear horas de audio en entornos sin acelerador.
- Busqueda y navegacion dentro de audio: las marcas temporales por palabra permiten indexar podcasts, entrevistas o clases y saltar al instante exacto donde se pronuncia un termino.
- Datasets de habla para investigacion: alineacion de corpus multilingues (por ejemplo, FLEURS o DoReCo) para generar etiquetas a nivel de palabra en 60 idiomas con licencia Apache-2.0.
- Herramientas de edicion y transcripcion: integracion en editores de texto/audio para sincronizar la transcripcion con la reproduccion, con la ventaja de un unico modelo para todos los idiomas en lugar de un modelo por idioma.
- Evaluacion de calidad de ASR: comparar los tiempos alineados con los esperados para detectar desajustes en transcripciones automaticas.

## Benchmarks y rendimiento

| Metrica | Fairforth Align (20M) | Profesor (326M) |
|---|---|---|
| Parametros | 20M | 326M |
| Tamano de fichero | 81 MB (27 MB cuantizado) | 1,3 GB |
| Error mediano de tiempos, 25 idiomas no vistos | 24,5 ms | 24,0 ms |
| Mismo test dentro de WhisperX | 38,0 ms | 36,0 ms |
| Ingles dentro de WhisperX | 41,0 ms | 41,0 ms |
| Bordes de palabra dentro de 100 ms (25 idiomas) | 84,8 % | 86,5 % |
| Diferencia frente al profesor (mediana) | +0,5 ms (IC 95 %: -1,0 a +3,0) | referencia |
| Diferencia dentro de WhisperX | +2,0 ms (IC 95 %: 0,0 a +4,5) | referencia |

Datos adicionales de la model card: en ingles conversacional el modelo queda a 1 ms del modelo ingles de 95M de WhisperX en la mediana (41,0 frente a 40,0 ms) con un quinto del tamano, aunque con mayor dispersion (78,9 % frente a 86,0 % de bordes dentro de 100 ms). Algunos idiomas quedan por debajo de la mediana, por ejemplo arapaho con 57 ms frente a 40 ms. El modelo ingles de 95M de WhisperX obtiene 40,0 ms en el test de ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo ocupa 81 MB en float y 27 MB en int8.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 4090) o incluso CPU es suficiente dado el tamano.
- Cabe en cualquier GPU consumer y en CPU; el propio autor indica que "funciona en una CPU".
- Opciones de despliegue: `transformers` (`AutoModelForCTC`), ONNX Runtime (ficheros float e int8 en `onnx/`), WhisperX, ctc-forced-aligner y el Space de demostracion en Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Error mediano (25 idiomas no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fairforth Align | 20M | 60 | 24,5 ms | Apache-2.0 | Hugging Face, ONNX, Space |
| omniASR CTC 300M forced aligner (profesor) | 326M | no disponible | 24,0 ms | no disponible | Hugging Face |
| Modelo ingles de WhisperX | 95M | 1 (ingles) | 40,0 ms (ingles) | no disponible | integrado en WhisperX |

El modelo de WhisperX de 95M solo cubre ingles y obtiene 40,0 ms en el test de ingles, frente a los 41,0 ms de Fairforth Align con un quinto del tamano y cobertura de 60 idiomas. Frente a su profesor, la perdida de precision es de +0,5 ms a cambio de reducir el tamano 16 veces.

## Limitaciones y advertencias

- No transcribe audio: necesita un texto previo; para obtener las palabras hay que combinarlo con Whisper u otro sistema de transcripcion.
- Entrenado con habla leida; en habla espontanea la precision se degrada algo mas que la del profesor (78,9 % frente a 86,0 % de bordes dentro de 100 ms en ingles conversacional).
- Algunos idiomas tienen un error notablemente mayor que la mediana, como arapaho (57 ms frente a 40 ms).
- Solo se ha medido en 25 idiomas adicionales a los 60 de entrenamiento; el resto deberia funcionar pero no esta medido.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir marcas temporales erroneas si la transcripcion no coincide con el audio.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial sin restricciones significativas, pero el dataset de entrenamiento FLEURS tiene licencia CC BY 4.0, por lo que conviene revisar las obligaciones de atribucion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fairforth/align-20m
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Fairforth/align
- Modelo base (profesor): https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner
- Harness de evaluacion de Cis Labs: https://huggingface.co/Cis-Labs-Hub/forced-aligner
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
