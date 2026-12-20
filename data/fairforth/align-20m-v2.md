# Fairforth/align-20m-v2

## Resumen

Fairforth Align v2 es un modelo de alineamiento forzado (forced alignment) basado en Wav2Vec2ForCTC, desarrollado por Fairforth, que asigna marcas de tiempo a nivel de palabra a un audio cuando ya se dispone de la transcripcion. Con 20,35 millones de parametros y una licencia Apache-2.0, resuelve el problema de sincronizar texto y audio para generar subtitulos, anotaciones o datos de entrenamiento, sin necesidad de un reconocedor completo.

La version v2 mantiene el mismo tamano de 20M que su predecesor (Fairforth/align-20m) pero mejora notablemente la precision temporal: el 66% de los bordes de palabra caen a menos de 20 ms de la marca humana en ingles, frente al 39% de v1. Cubre 60 idiomas con un unico modelo y el repositorio ocupa 0,2 GB, con pesos en safetensors y ONNX (float e int8).

Su relevancia actual radica en que es un modelo ligero, ejecutable en CPU, compatible con WhisperX y con la libreria `fairforth-align`, y que se integra en herramientas existentes sin cambios de codigo al ser un `Wav2Vec2ForCTC` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer convolucional + CTC) |
| Parametros totales | 20.351.728 (20M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | float e int8 (archivos ONNX); 81 MB en float, 27 MB cuantizado |
| Idiomas soportados | 60 idiomas: af, am, ar, az, be, bg, bn, bs, cy, de, el, en, es, et, fa, fi, fr, gu, ha, he, hi, hu, hy, id, is, ja, ka, kk, km, kn, ko, lo, lt, mk, ml, mn, mr, ms, mt, my, ne, pa, pl, ps, pt, ru, sr, sw, ta, te, th, tr, uk, ur, uz, vi, yo, yue, zh, zu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (float e int8) |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` estandar, es decir, una red convolucional de extraccion de caracteristicas seguida de un transformer codificador y una cabeza CTC para clasificacion temporal. No emplea atencion lineal ni decodificacion especulativa; su innovacion principal reside en el entrenamiento especifico para alineamiento temporal, marcando los huecos entre palabras de forma implicita para que un decodificador simple obtenga la mayor parte de la mejora.

Se fine-tuneo desde Fairforth Align v1 sobre 986 horas de audio: 458 horas de LibriSpeech con marcas de palabra del Montreal Forced Aligner y 528 horas de FLEURS en 59 idiomas (ambos datasets CC BY 4.0). Durante el entrenamiento se desplazaron los bordes de palabra en las pausas hacia el sonido real, y mas de la mitad de los clips se entrenaron con eco, ruido o un segundo hablante anadido. No se entreno nunca con TIMIT, Buckeye ni DoReCo. El paquete pip `fairforth-align` anade una pequena comprobacion de energia en las pausas sobre el decodificador plano.

## Capacidades

- Alineamiento forzado a nivel de palabra: asigna inicio y fin a cada palabra cuando ya se tiene la transcripcion.
- Generacion de subtitulos (SRT) a partir de audio y texto.
- Marcado de huecos entre palabras de forma implicita, sin postprocesado obligatorio.
- Compatible con 60 idiomas con un unico modelo de 20M.
- Integracion directa en WhisperX (`--align_model Fairforth/align-20m-v2`).
- Ejecucion en CPU y en navegador via ONNX Runtime y transformers.js.
- No realiza reconocimiento de voz por si mismo: requiere transcripcion previa.
- No dispone de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Generacion de subtitulos SRT: a partir de un audio y su transcripcion, el modelo produce marcas de tiempo por palabra que se exportan a SRT con `fairforth-align talk.mp3 talk.txt -o talk.srt`, adecuado por su precision de 66% dentro de 20 ms en ingles.
- Sincronizacion en WhisperX: se usa como modelo de alineamiento sustituyendo al modelo ingles de 95M de WhisperX, con 58% de bordes dentro de 20 ms frente al 26% de v1, y cubriendo 60 idiomas con un solo modelo.
- Anotacion de datasets de habla: genera marcas de palabra para corpus de entrenamiento (por ejemplo, alineando transcripciones de FLEURS o LibriSpeech) gracias a su licencia Apache-2.0 y a su bajo coste computacional.
- Edicion de video y postproduccion: alinear guiones con locuciones para cortar o ajustar clips con precision de decenas de milisegundos, incluso con ruido de fondo (59% dentro de 20 ms) o eco (57%).
- Busqueda y resaltado en audio: localizar en una grabacion larga el instante exacto de una palabra o frase a partir de la transcripcion, util en actas, entrevistas o podcasts.
- Despliegue en navegador o edge: los archivos ONNX int8 (27 MB) permiten alineamiento en cliente con transformers.js sin servidor GPU.
- Evaluacion de calidad de ASR: comparar marcas de tiempo de un reconocedor con las del alineador para detectar desajustes en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card (el autor advierte que son puntuaciones de desarrollo, ya que las pruebas guiaron el desarrollo; la puntuacion oficial de FA-Bench esta pendiente):

| Prueba | Align v2 | Align v1 |
|---|---|---|
| Ingles, marcas humanas (muestra TIMIT, 128 frases) | 66% | 39% |
| Misma prueba dentro de WhisperX | 58% | 26% |
| Ingles conversacional | 51% | 39% |
| Con ruido de fondo | 59% | 39% |
| Con eco de sala | 57% | 32% |
| Error mediano, 3 idiomas no vistos | 24 ms | 23 ms |

El modelo ingles de 95M de WhisperX obtiene un 29% en la primera prueba. El ruido de prueba es ruido blanco 10 dB por debajo del habla y el eco es una sala simulada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) por no ser un modelo de texto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float (81 MB de pesos) y aproximadamente 27 MB en int8; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia.
- Cabe en GPU consumer: si, en todas, y tambien en CPU.
- Opciones de despliegue: `fairforth-align` (pip), WhisperX, Transformers (`AutoModelForCTC`), ONNX Runtime, transformers.js.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que se ejecuta en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Precision (bordes <20 ms, TIMIT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fairforth Align v2 | 20M | 60 | 66% | Apache-2.0 | Hugging Face, ONNX, pip |
| Fairforth Align v1 | 20M | 60 | 39% | Apache-2.0 | Hugging Face |
| WhisperX align (ingles) | 95M | 1 | 29% | no disponible | integrado en WhisperX |

No se dispone de datos de otros alineadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No transcribe: necesita el texto ya transcrito; para obtener las palabras hay que emparejarlo con Whisper u otro ASR.
- Las puntuaciones de la model card son de desarrollo y pueden estar sesgadas al haber guiado el diseno; falta la puntuacion oficial de FA-Bench.
- En idiomas no incluidos en el entrenamiento, la precision temporal es equivalente a la de v1 (error mediano de 24 ms frente a 23 ms).
- El modelo se entreno con ruido y eco simulados; el rendimiento en condiciones reales de grabacion puede diferir.
- Riesgo de alucinacion: no aplica como modelo generativo, pero puede producir marcas imprecisas si la transcripcion no coincide con el audio.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fairforth/align-20m-v2
- Modelo base (Align v1): https://huggingface.co/Fairforth/align-20m
- FA-Bench: https://github.com/olewave/fa-bench
