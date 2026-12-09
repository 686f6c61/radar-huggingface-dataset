# kindlingai/nemotron-3-diarization-exlr8

## Resumen

Nemotron-3-diarization-exlr8 es una versión cuantizada del modelo nvidia/Nemotron-3-Diarization, un sistema de diarización de hablantes (speaker diarization) basado en la arquitectura Streaming Sortformer. Lo desarrolla el usuario kindlingai mediante su herramienta de cuantización EXLR8, que aplica una técnica de "trellis quantization" densa con rotación de Hadamard y LDLQ hessiano. El modelo original, de NVIDIA, contiene 99,2 millones de parámetros en FP32 y realiza clasificación de tramas de audio para identificar quién habla en cada momento, además de detección de actividad de voz (VAD).

La relevancia de esta versión radica en su empaquetado compacto: el release en disco ocupa 278,4 MB (265,5 MiB) frente a los aproximadamente 400 MB del modelo FP32, manteniendo una calidad de diarización muy cercana a la del original. Se ofrecen tres variantes de cuantización (K4, K3 y K2, es decir, 4, 3 y 2 bits por matriz) con manifiestos separados, lo que permite elegir el equilibrio entre tamaño y precisión. El modelo está pensado para su uso dentro del framework kindlingai/tessera, que soporta modos offline y de streaming con latencia baja y muy baja.

Esta ficha describe una cuantización de un modelo de audio, no un modelo de lenguaje: no genera texto ni código, sino que produce etiquetas de hablante por trama de audio. Por tanto, las secciones de capacidades y casos de uso se centran en procesamiento de audio y diarización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (encoder transformer de audio, 31 capas, clasificación de tramas) |
| Parámetros totales | 99,2 M (FP32, modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio por tramas, no aplica ventana de tokens) |
| Tipos de cuantización | K4 (4 bits), K3 (3 bits), K2 (2 bits) sobre las 31 capas del encoder; cola en BF16/FP32 |
| Idiomas soportados | no disponible (independiente del idioma; procesa señal de audio) |
| Licencia | openmdw-1.1 (modelo base NVIDIA; licencia "other" en el repo) |
| Formato de pesos | EXLR8 trellis empaquetado (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base es un clasificador de tramas de audio (`Nemotron3DiarizationForAudioFrameClassification`) con arquitectura Streaming Sortformer. Consta de un encoder transformer de audio de 31 capas, cada una con 6 matrices lineales, que en conjunto suman 97,5 M parámetros (98,3 % del total). La salida pasa por un proyector de cabeza, una convolución de sobremuestreo sub-píxel y un clasificador de hasta 8 hablantes. La cuantización EXLR8 abarca únicamente las 31 capas del encoder, aplicando rotación Hadamard 128x128 y LDLQ hessiano con el esquema `exlr8-e4m3-v2` y semilla `mul1` `0x83DCD12D`. La cola (proyección de apilado de features, layer norms, `silence_embeds`, proyector de cabeza, convolución de sobremuestreo y clasificador) se mantiene en BF16, con normas y sesgos 1D en FP32.

La calibración se realizó con el corpus `nemotron-3-diarization-calib-v1`, compuesto por audio de reuniones multiparlante que cubre tanto pasadas offline como streaming AOSC. No se dispone de información sobre el entrenamiento original del modelo base (número de horas de audio, composición del dataset ni si hubo ajuste fino con RLHF u otras técnicas). El modelo cuantizado conserva los cuatro modos de inferencia del original: offline, low_latency, very_low_latency y ultra_low_latency.

## Capacidades

- Diarización de hablantes: identifica y separa hasta 8 hablantes distintos en una señal de audio, emitiendo etiquetas por trama.
- Detección de actividad de voz (VAD): el pipeline declarado es `voice-activity-detection`, por lo que distingue segmentos con voz de silencio.
- Procesamiento en streaming: soporta modos de latencia baja, muy baja y ultra baja, adecuados para audio en tiempo real.
- Procesamiento offline: modo de mayor precisión para audio pregrabado.
- Clasificación de tramas de audio: salida a nivel de frame, no de transcripción ni de texto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No soporta generación de texto, código, matemáticas ni visión.
- Capacidades multilingües: no aplica directamente; al operar sobre señal acústica, es en principio independiente del idioma, aunque no se documenta evaluación por idioma.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el modelo etiqueta cada tramo de audio con el hablante correspondiente, lo que permite posprocesar una transcripción ASR y asignar cada frase a su interlocutor. Es adecuado por su clasificador de hasta 8 hablantes y su modo offline de mayor precisión.
- Subtitulado en directo con identificación de quién habla: en modo ultra_low_latency, el modelo puede alimentar un pipeline de subtitulado en tiempo real que marque el hablante activo en cada instante.
- Análisis de llamadas de atención al cliente: separar agente y cliente en grabaciones permite calcular tiempos de habla, solapamientos y turnos, útil para métricas de calidad y cumplimiento.
- Indexación y búsqueda de archivos de audio: la diarización permite segmentar un archivo largo por hablante y facilitar la búsqueda posterior por interlocutor en archivos de podcasts, entrevistas o archivos periodísticos.
- Sistemas de reunión y videoconferencia: integrado en el framework tessera, puede ejecutarse en el dispositivo o en servidor para resaltar al hablante activo y mejorar la experiencia de reunión.
- Investigación en lingüística y ciencias sociales: etiquetar corpus de conversaciones multiparlante para estudiar turnos de palabra, solapamientos y patrones de interacción, con la ventaja de un modelo compacto de 278 MB desplegable en hardware modesto.
- Moderación y monitorización de audio en directo: detectar actividad de voz y número de hablantes en streams para activar alertas o segmentar emisiones.

## Benchmarks y rendimiento

Los datos de calidad publicados en la model card comparan las variantes cuantizadas con el modelo FP32 en términos de DER (Diarization Error Rate) y métricas de probabilidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de audio.

| Variante | Modo | DER (collar=0 s) | DER (collar=0,25 s) | Prob MAE vs FP32 | Prob Cosine |
|---|---|---:|---:|---:|---:|
| fp32 | offline | 38,25 % | 36,04 % | 0,00000 | 1,000000 |
| fp32 | low_latency | 39,01 % | 36,49 % | 0,00000 | 1,000000 |
| fp32 | very_low_latency | 39,60 % | 37,03 % | 0,00000 | 1,000000 |
| fp32 | ultra_low_latency | 39,75 % | 37,15 % | 0,00000 | 1,000000 |
| k4 | offline | 38,16 % | 35,93 % | 0,00123 | 0,999247 |
| k4 | low_latency | 38,81 % | 36,25 % | 0,00198 | 0,997380 |
| k4 | very_low_latency | 39,29 % | 36,69 % | 0,00203 | 0,997342 |
| k4 | ultra_low_latency | 39,36 % | 36,61 % | 0,00211 | 0,997208 |
| k3 | offline | 37,83 % | 35,74 % | 0,00361 | 0,988776 |
| k3 | low_latency | 39,65 % | 37,09 % | 0,00568 | 0,934996 |
| k3 | very_low_latency | 39,14 % | 36,61 % | 0,00358 | 0,994261 |
| k3 | ultra_low_latency | 39,33 % | 36,54 % | 0,00371 | 0,992085 |
| k2 | offline | 37,79 % | 35,48 % | 0,01311 | 0,914203 |
| k2 | low_latency | 40,01 % | 37,22 % | 0,01333 | 0,900621 |
| k2 | very_low_latency | 40,11 % | 37,34 % | 0,01367 | 0,899420 |
| k2 | ultra_low_latency | 40,49 % | 37,64 % | 0,01370 | 0,897250 |

Observaciones: la variante K4 mantiene un DER prácticamente idéntico al FP32 (diferencias de décimas de punto) y una similitud coseno de 0,997 o superior. K3 degrada ligeramente la similitud (hasta 0,935 en low_latency) pero mantiene el DER en rango similar. K2 es la más agresiva, con similitud coseno en torno a 0,90 y un aumento del DER de hasta 1,4 puntos en ultra_low_latency. En general, las variantes cuantizadas no empeoran el DER de forma sistemática y en algunos modos incluso lo mejoran ligeramente, aunque estas diferencias deben interpretarse con cautela por el tamaño del conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: el release empaquetado ocupa 278,4 MB en disco; en memoria, el modelo FP32 base ronda los 400 MB, y las variantes cuantizadas reducen el peso del encoder (98,3 % de los parámetros) a 4, 3 o 2 bits, por lo que la huella en memoria es del orden de cientos de MB, no de GB.
- GPU recomendadas: al ser un modelo de 99,2 M de parámetros, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia offline. Para streaming de baja latencia se recomienda una GPU con soporte de kernels rápidos.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también es viable en hardware embebido o CPU.
- Opciones de despliegue: el modelo está empaquetado para el framework kindlingai/tessera (librería `exlr8`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no a este formato trellis.
- Latencia y throughput: no disponibles en la información proporcionada. Los modos low_latency, very_low_latency y ultra_low_latency del modelo base sugieren configuraciones progresivamente más agresivas en latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base nvidia/Nemotron-3-Diarization es la alternativa directa (FP32, ~400 MB, mayor precisión nominal pero mayor tamaño), y existen otros sistemas de diarización como pyannote o NeMo Diarization, pero no se aportan métricas comparativas en la documentación disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-3-diarization-exlr8 | 99,2 M (cuantizado K4/K3/K2) | no aplica | openmdw-1.1 | EXLR8 trellis | Hugging Face (kindlingai) |
| nvidia/Nemotron-3-Diarization | 99,2 M FP32 | no aplica | openmdw-1.1 | no disponible | Hugging Face (nvidia) |
| Otros sistemas de diarización (pyannote, NeMo) | no disponible | no aplica | varía | varía | varía |

## Limitaciones y advertencias

- El DER del modelo base es elevado (en torno al 36-40 % en los modos evaluados), lo que indica un rendimiento modesto en diarización; debe validarse en el dominio concreto antes de usarlo en producción.
- La cuantización K2 introduce una degradación notable de la similitud de probabilidades (coseno ~0,90) y un aumento del DER de hasta 1,4 puntos; para aplicaciones sensibles se recomienda K4.
- El modelo está limitado a un máximo de 8 hablantes por el clasificador de cabeza; no se documenta comportamiento con más hablantes.
- No es un modelo de lenguaje: no genera transcripciones ni texto, solo etiquetas de hablante y actividad de voz. Cualquier caso de uso que requiera texto necesita un ASR adicional.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de audio, puede verse afectado por sesgos acústicos (acentos, ruido, calidad de micrófono) no evaluados aquí.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir etiquetas erróneas de hablante en segmentos con solapamiento o ruido.
- Licencia openmdw-1.1: debe revisarse el texto completo en el enlace de licencia antes de un uso comercial; el repo declara `license: other` con nombre openmdw-1.1.
- El formato de pesos EXLR8 trellis no es estándar (no es safetensors ni GGUF), por lo que requiere el framework kindlingai/tessera para su carga; esto limita la portabilidad a otros ecosistemas.
- No se documentan idiomas soportados ni evaluaciones por idioma; el rendimiento puede variar según la lengua y las condiciones acústicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/nemotron-3-diarization-exlr8
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Framework tessera: https://github.com/kindlingai/tessera
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
