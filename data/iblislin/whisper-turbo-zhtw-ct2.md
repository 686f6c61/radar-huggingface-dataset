# iblislin/whisper-turbo-zhtw-ct2

## Resumen

whisper-turbo-zhtw r7.1 es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW), desarrollado por iblislin. Se construye sobre openai/whisper-large-v3-turbo (transformer encoder-decoder con decoder de 4 capas) mediante un ajuste fino con LoRA (rank 32, alpha 64) que se fusiona con el modelo base y se convierte a CTranslate2 float16 y a ggml (f16, q8_0) para whisper.cpp.

El modelo resuelve dos problemas concretos del ASR en mandarín taiwanés: la escritura correcta en caracteres tradicionales sin conversión posterior (4,6 caracteres simplificados por cada 10.000 hanzi, frente a los 2.436 del modelo base) y la robustez frente a ruido de fondo. Incorpora además una capa de detección de no-voz para evitar transcripciones espurias en silencios, algo crítico en aplicaciones de dictado continuo.

Es relevante para desarrolladores que despliegan dictado offline en escritorio (la aplicación WhisperNib es el caso de uso principal) y para quienes necesitan ASR en mandarín con code-switching hacia inglés sin depender de servicios en la nube. El modelo tiene 121 descargas y 1 like en el momento de la consulta; el repositorio ocupa 8,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer, decoder de 4 capas) ajustado con LoRA y fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper) |
| Tipos de cuantizacion | float16 (CTranslate2); ggml f16 y q8_0 en el repo iblislin/whisper-turbo-zhtw-ggml |
| Idiomas soportados | zh (mandarin de Taiwan), en (code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (CT2) y ggml (f16, q8_0) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo y aplica un LoRA de rank 32 y alpha 64 que posteriormente se fusiona con los pesos base. La conversión final da lugar a dos formatos: CTranslate2 float16 y ggml (f16 y q8_0). No se ha partido de Breeze-ASR-25 ni de derivados suyos. Cada ronda de entrenamiento reentrena un LoRA desde el modelo base, no continúa pesos de rondas anteriores.

El conjunto de entrenamiento de r7.1 consta de 76.047 filas de voz real (frente a las 76.065 de r6, tras eliminar 18 filas de NTUML2021 cuyos textos se solapaban con el conjunto de evaluación). La innovación respecto a r6 es la siguiente: cada fila de voz tiene un 50 % de probabilidad de mezclarse con ruido ambiental real a un SNR uniforme entre 0 y 30 dB, y se añadieron 2.300 filas de no-voz con etiqueta vacía (459 señales sintéticas y 1.841 cortes de un pool de ruido). El pool de ruido tiene 3.719 grabaciones y 12,34 horas, todas con licencia de dominio público, CC0 o CC BY. El entrenamiento se ejecutó durante 3.673 pasos, seleccionando el checkpoint del paso 3.500 según el mejor valor en dev.

## Capacidades

- Transcripción ASR de mandarín taiwanés (zh-TW) con salida directa en caracteres tradicionales.
- Code-switching entre mandarín y palabras o términos técnicos en inglés.
- Robustez frente a ruido de fondo real: se entrenó con mezcla de ruido a SNR entre 0 y 30 dB y reportó MER del 10,87 % a 0 dB SNR.
- Detección de no-voz: aprende a no transcribir silencios; aunque en ocasiones emite un único signo de puntuación en ausencia de habla.
- Modo dictado offline: pensado para transcripción de pulsar-y-hablar con inserción directa en la ventana activa.
- Ejecución sin red: los formatos CT2 y ggml permiten inferencia local en escritorio.
- No dispone de tool calling ni de capacidades de agente, por ser un modelo exclusivamente ASR.
- No soporta visión, audio de entrada más allá del audio-asr ni razonamiento textual.

## Casos de uso

- Dictado de escritorio offline: la aplicación WhisperNib integra el modelo para transcripción de pulsar-y-hablar en Windows y Linux, con la ventaja de que la conversión a CT2 float16 y ggml permite ejecución local sin red y con latencia controlada.
- Atención al cliente para Taiwan: transcripción de llamadas o mensajes de voz en mandarín de Taiwán, con la ventaja de que la salida está en caracteres tradicionales correctos y no requiere un postprocesado OpenCC.
- Reconocimiento de voz en entornos ruidosos: aplicaciones de captura de notas en oficinas o call centers, donde el entrenamiento con mezcla de ruido 0-30 dB SNR aporta robustez sin retraining adicional.
- Subtitulado de contenido técnico con code-switching: transcripción de charlas o tutoriales en los que el hablante alterna entre mandarín taiwanés y términos de ingeniería en inglés, gracias a la mejora específica en code-switching.
- Sistemas de accesibilidad: integración en software de escritura por voz para usuarios con movilidad reducida, con el modelo operando en CPU o GPU modesta mediante ggml q8_0 en whisper.cpp.
- Transcripción de archivos largos segmentados: aunque la ventana no se documenta, el modelo puede procesar segmentos cortos de forma autónoma, útil para pipelines que trocean audio en chunks y los pasan a CT2 en vLLM o a whisper.cpp.

## Benchmarks y rendimiento

Resultados declarados por el autor (metrica MER, menor es mejor; 95 % CI entre corchetes; sin hotwords; se aplica OpenCC s2twp y se excluye puntuacion del MER):

| Conjunto de evaluacion | r6 | r7 | r7.1 |
|---|---|---|---|
| Maintainer dictation, 50 clips (privado) | 4,88 | 4,66 | 4,92 [3,37 - 6,71] |
| Common Voice zh-TW test, 300 clips | 5,33 | 5,12 | 5,08 [3,88 - 6,38] |
| Common Voice long inputs, 43 clips | 7,04 | 6,73 | 6,95 [5,54 - 8,43] |
| NTUML2021 eval, 300 clips (corregido 2026-12-24) | 7,23 | 6,94 | 7,34 [6,20 - 9,16] |
| Maintainer held-out, 413 clips (privado) | 3,57 | 3,77 | 3,73 [2,95 - 4,75] |
| Common Voice zh-TW con ruido a 0 dB SNR, 300 clips | no disponible | no disponible | 10,87 [8,78 - 13,07] |

El autor indica que en los cinco conjuntos limpios los intervalos de confianza contienen 0, por lo que no hay diferencia distinguible frente a r6 y r7 a ese tamaño muestral. Tambien reporta la tasa de caracteres simplificados sobre 11 millones de hanzi de FormosaSpeech: 4,6 por cada 10.000 caracteres en r7.1 frente a 2.436 en el modelo base, con un 2,0 % de las salidas conteniendo algún simplificado frente al 75 % del base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card; el repo ocupa 8,1 GB y los formatos disponibles son CT2 float16 y ggml f16/q8_0, lo que reduce sustancialmente el requisito respecto a float16 nativo.
- GPU recomendadas: la model card menciona evaluación en una Tesla V100; no se listan otras GPU.
- Cabe en consumer GPU: la disponibilidad de ggml q8_0 permite ejecución en GPU consumer vía whisper.cpp, aunque no se documenta el modelo mínimo en la informacion proporcionada.
- Opciones de despliegue: CTranslate2 (libreria del repo) y whisper.cpp (formato ggml en el repo hermano iblislin/whisper-turbo-zhtw-ggml).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MER Common Voice zh-TW | Licencia | Formatos |
|---|---|---|---|---|---|
| whisper-turbo-zhtw r7.1 | no disponible | no disponible | 5,08 | Apache 2.0 | CT2 float16, ggml f16/q8_0 |
| openai/whisper-large-v3-turbo (base) | linea large-v3-turbo de OpenAI (no se publica desglose) | no disponible | no disponible | no disponible | safetensors |
| Breeze-ASR-25 (MediaTek) | no disponible | no disponible | no disponible | no disponible | no disponible |
| openai/whisper-large-v3 | no disponible | no disponible | no disponible | MIT | safetensors |

Los valores de Breeze-ASR-25 y openai/whisper-large-v3 no aparecen en la informacion disponible; solo se menciona Breeze-ASR-25 para aclarar que no se ha usado en el entrenamiento.

## Limitaciones y advertencias

- En ausencia de habla el modelo puede devolver un unico signo de puntuacion (por ejemplo, "。"); conviene tratar como vacio cualquier salida compuesta solo de puntuacion.
- No garantiza la ausencia total de caracteres simplificados: la model card indica que para garantizarlo se necesita aplicar OpenCC additionalmente.
- Evaluacion con un solo entrenamiento y una unica semilla, lo que limita estimar la varianza inter-semillas.
- La mayoria de los conjuntos de evaluacion son privados (50 y 413 clips del autor) o pequenos (43 clips en entradas largas); no se documenta evaluacion a escala grande.
- La comparacion de rendimiento entre versiones no identifica diferencia distinguible en voz limpia; no se ha medido el impacto de la cuantizacion q8_0 sobre el MER.
- La model card solo reporta idiomas zh y en: no se documenta soporte de otros.
- Codigo y datos del pool de ruido: las atribuciones estan en ATTRIBUTION.txt; se ha eliminado la licencia MUSAN CC BY-SA/CC BY-ND/CC BY-ND para evitar efectos derivados.
- La version r7 no se publica; los tag r6, r4 y r3.2 tienen sus propias fichas.
- No hay documentacion de la longitud de contexto en tokens; Whisper procesa ventanas de audio fijas mientras no se documente otra configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Repo hermano en formato ggml: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Aplicacion WhisperNib (GitHub): https://github.com/iblislin/whisper-nib
- Modelo base: openai/whisper-large-v3-turbo (Hugging Face)
- Conjunto Common Voice 17.0 zh-TW: mozilla-foundation/common_voice_17_0 (configuracion zh-TW, split test)
- Repositorio de referencia para conversiones: CTranslate2 y whisper.cpp (no se enlazan en la model card, disponibles en Hugging Face/Symanto/GitHub de los proyectos).
