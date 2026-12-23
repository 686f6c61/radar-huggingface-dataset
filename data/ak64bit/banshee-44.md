# ak64bit/banshee-44

## Resumen

banshee-44 es un modelo de síntesis de voz (text-to-speech) en inglés, de un solo hablante, desarrollado por ak64bit (repositorio de código en GitHub bajo el usuario ashw1nkumars). El modelo se entrenó desde cero sobre el conjunto de datos público LJSpeech (127.921 pasos acústicos en 6 horas y 428.584 pasos de vocoder en 4 horas sobre un Apple M4 con 24 GB de memoria) y se distribuye en dos formatos: checkpoints de PyTorch para uso por línea de comandos y un conjunto de tres ficheros ONNX (encoder, decoder y vocoder) de aproximadamente 21 MB en total pensados para ejecutarse íntegramente en el navegador con onnxruntime-web, sin servidor.

La relevancia del modelo es su huella mínima y su despliegue completamente local: el repositorio completo ocupa 0,1 GB, la inferencia en CPU tiene un factor de tiempo real de 0,00305 y un tiempo hasta el primer audio de 11,8 ms, lo que permite síntesis por frases con inicio casi inmediato. No es un modelo de propósito general ni multilingüe: está entrenado con una única voz y un único idioma, y su calidad es funcional pero claramente sintética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico secuencial (encoder/decoder) con alineamiento monotónico y predictor de duración, más vocoder de STFT inversa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (síntesis por frases, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y checkpoints PyTorch sin cuantizar) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, vocoder.onnx, meta.json) y PyTorch (acoustic.pt, vocoder.pt) |

## Arquitectura y entrenamiento

El pipeline sigue una arquitectura clásica de TTS en dos etapas. Primero, el texto se normaliza y se convierte a fonemas mediante el CMU Pronouncing Dictionary junto con reglas de respaldo simples. Después, un modelo acústico predice un espectrograma mel; durante el entrenamiento utiliza búsqueda de alineamiento monotónico (monotonic alignment search) y en inferencia emplea un predictor de duración. Finalmente, un vocoder de STFT inversa transforma el espectrograma mel en audio a 22.050 Hz. La síntesis se realiza frase a frase, de modo que el audio comienza a reproducirse antes de procesar el texto completo.

El entrenamiento se llevó a cabo en una única ejecución sobre el conjunto completo de LJSpeech (audios en dominio público, un solo hablante), con 127.921 pasos acústicos en 6 horas y 428.584 pasos de vocoder en 4 horas en un Apple M4 con 24 GB de memoria. No se menciona uso de RLHF, DPO ni pérdida adversarial: de hecho, el autor indica explícitamente que el vocoder se entrenó sin pérdida adversarial, lo que explica el carácter sintético de la voz.

## Capacidades

- Generación de voz en inglés a partir de texto, con una única voz de hablante.
- Conversión de texto a fonemas mediante el CMU Pronouncing Dictionary y reglas de respaldo para palabras no cubiertas.
- Predicción de duración de fonemas para controlar el ritmo del habla.
- Síntesis por frases con inicio de audio temprano (streaming a nivel de frase).
- Ejecución en navegador mediante ONNX Runtime Web, sin servidor ni backend.
- Ejecución por línea de comandos mediante el código del repositorio de GitHub.
- Salida de audio a 22.050 Hz.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de texto en el navegador: el modelo ONNX de 21 MB se carga con onnxruntime-web y permite leer artículos o avisos en la propia página sin enviar datos a un servidor, gracias a su reducido tamaño y a la síntesis por frases con 11,8 ms hasta el primer audio.
- Prototipado de interfaces de voz: al ejecutarse en CPU con un factor de tiempo real de 0,00305, sirve para pruebas de accesibilidad o lectura de notificaciones en aplicaciones de escritorio y web sin infraestructura de GPU.
- Generación de avisos y locuciones fijas en inglés: frases predecibles (alertas, mensajes de estado, tutoriales) donde la voz sintética es aceptable y se prioriza el despliegue local y la licencia MIT.
- Educación y experimentación en TTS: el repositorio incluye el pipeline de entrenamiento completo (checkpoints, ficheros de resultados y muestras), lo que lo convierte en una base reproducible para estudiar alineamiento monotónico, predictores de duración y vocoders de STFT inversa en un portátil.
- Pruebas de integración continua de sistemas de voz: el modelo y sus ficheros de evaluación (results.json, bench.json, eval.json) permiten montar tests de regresión de inteligibilidad con faster-whisper sobre un conjunto reducido de frases.
- Demos educativas offline: al no requerir servidor ni conexión, encaja en entornos con restricciones de red o de privacidad donde no se pueden usar servicios de TTS en la nube.

## Benchmarks y rendimiento

| Medida | Valor |
|---|---|
| Word error rate del habla sintetizada | 6,85 % |
| Word error rate de las grabaciones reales | 4,76 % |
| Factor de tiempo real en CPU | 0,00305 |
| Tiempo hasta el primer audio en CPU | 11,8 ms |

El WER se midió con faster-whisper `base.en` sobre 20 enunciados reservados. El propio autor advierte que la muestra es pequeña y que la métrica mide inteligibilidad, no naturalidad. Los datos de velocidad excluyen la carga del modelo y el calentamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para GPU; el modelo ONNX ocupa unos 21 MB y los checkpoints PyTorch forman parte de un repositorio de 0,1 GB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en un Apple M4 con 24 GB de memoria y la inferencia medida es en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin aceleración, dado el factor de tiempo real de 0,00305.
- Opciones de despliegue: onnxruntime-web en navegador, PyTorch con el código del repositorio de GitHub (comando `banshee synth`), y exportación a otros runtimes ONNX si se requiere.
- Latencia y throughput: 11,8 ms hasta el primer audio en CPU y factor de tiempo real de 0,00305 (excluyendo carga y calentamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banshee-44 | no disponible (repo de 0,1 GB) | no disponible | WER 6,85 % (síntesis), RTF 0,00305 en CPU | MIT | ONNX y PyTorch, ejecución en navegador |
| Piper (rhasspy) | no disponible | no disponible | no disponible | MIT | ONNX, ejecución local en CPU |
| Coqui TTS (VITS) | no disponible | no disponible | no disponible | MPL 2.0 | PyTorch, multi-hablante |
| LJSpeech Tacotron 2 de referencia | no disponible | no disponible | no disponible | no disponible | PyTorch, un solo hablante |

No se han publicado resultados de benchmarks comparativos con estos modelos en la información disponible; la comparación se limita a características de despliegue y licencia.

## Limitaciones y advertencias

- Solo inglés y una única voz; no admite cambio de hablante ni otros idiomas.
- El vocoder se entrenó sin pérdida adversarial, por lo que la voz tiene un carácter claramente sintético.
- Los nombres propios y grafías poco habituales se pronuncian mal con frecuencia, al depender del CMU Pronouncing Dictionary y de reglas de respaldo.
- El WER de 6,85 % se midió sobre solo 20 enunciados con faster-whisper `base.en`; es una muestra pequeña que mide inteligibilidad y no naturalidad.
- La licencia MIT permite uso comercial, pero el CMU Pronouncing Dictionary no está incluido en los ficheros y debe obtenerse por separado.
- No hay datos publicados de parámetros totales, cuantizaciones disponibles ni rendimiento en GPU.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ak64bit/banshee-44
- Repositorio de código y pipeline de entrenamiento: https://github.com/ashw1nkumars/banshee-44
- Demo en navegador: https://ashw1nkumars.github.io/banshee-44/
- Dataset LJSpeech: https://huggingface.co/datasets/keithito/lj_speech
