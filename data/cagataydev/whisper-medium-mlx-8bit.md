# cagataydev/whisper-medium-mlx-8bit

## Resumen

`cagataydev/whisper-medium-mlx-8bit` es una conversión cuantizada a 8 bits del modelo de reconocimiento automático del habla `openai/whisper-medium`, empaquetada para el framework MLX de Apple. El autor, cagataydev, distribuye esta variante pensada para ejecución local en hardware Apple Silicon (macOS, iOS), con un tamaño de repositorio de 0,8 GB que la hace viable en dispositivos con memoria unificada limitada. El modelo base es la arquitectura Whisper de OpenAI, un transformer encoder-decoder entrenado para transcripción multilingüe.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desplegar ASR de calidad media en entornos Apple sin depender de servicios en la nube. Frente al Whisper medium original (que ronda los 1,5 GB en precisión completa), la versión 8-bit reduce el peso aproximadamente a la mitad con una degradación de precisión medida y acotada. El autor publica además una variante 4-bit (436 MB) para escenarios con aún menos memoria.

El modelo conserva la cobertura multilingüe del original (más de 90 idiomas listados) y la licencia Apache 2.0. No obstante, el autor advierte explícitamente de que el rendimiento cae de forma notable en grabaciones con ruido, eco o habla espontánea, por lo que su uso en producción debe evaluarse según el tipo de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium de OpenAI) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, segun la arquitectura Whisper estandar) |
| Tipos de cuantizacion | 8 bits (esta version); existe variante 4 bits publicada por el mismo autor |
| Idiomas soportados | mas de 90 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper medium de OpenAI: un transformer encoder-decoder con atención completa, diseñado para transcripción y traducción de voz. El encoder procesa ventanas de audio de 30 segundos convertidas en espectrogramas mel, y el decoder genera texto de forma autorregresiva. La conversión realizada por cagataydev no altera la arquitectura: únicamente transforma los pesos al formato MLX y aplica cuantización de 8 bits sobre las capas lineales.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, el número de tokens ni el proceso de alineación (RLHF/DPO). El autor documenta el proceso de conversión y cuantización, pero no aporta innovaciones técnicas adicionales sobre el modelo base. La innovación práctica es el empaquetado para MLX, que permite ejecutar inferencia en GPU de Apple Silicon mediante la librería `mlx-audio`.

## Capacidades

- Transcripción automática de voz a texto (ASR) en más de 90 idiomas.
- Detección automática del idioma del audio (el propio modelo identifica la lengua, según la metodología de evaluación del autor).
- Traducción de voz a texto en inglés (capacidad estándar de Whisper, no documentada explícitamente en esta model card).
- Procesamiento de segmentos de audio de hasta 30 segundos por ventana.
- Ejecución local en dispositivos Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking mode); no aplica a un modelo ASR.
- No se documentan capacidades de visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar grabaciones de reuniones en inglés con una tasa de error de palabras del 27,8 % en el conjunto AMI (150 clips), adecuado para actas aproximadas o búsqueda de contenido, no para transcripción literal certificada.
- Subtitulado de vídeos multilingües: con cobertura de más de 90 idiomas, permite generar subtítulos en español, inglés, turco y otros idiomas en un Mac sin subir el audio a la nube, útil por privacidad.
- Dictado en aplicaciones iOS/macOS: al estar empaquetado para MLX y con 0,8 GB, puede integrarse en apps nativas de Apple para dictado local con latencia baja y sin conexión.
- Transcripción de audio limpio de lectura: en FLEURS (frases leídas, audio limpio) logra un 4,3 % de error en inglés y un 7,8 % en turco, apropiado para audiolibros, podcasts o notas de voz bien grabadas.
- Archivado y búsqueda de contenido hablado: para indexar grandes volúmenes de audio en inglés o turco, la variante 8-bit ofrece mejor precisión que la 4-bit (4,3 % frente a 4,7 % en inglés) a cambio de más memoria.
- Prototipado e investigación en ASR: sirve como punto de partida para experimentos con cuantización, comparación de precisión entre 4 y 8 bits, o evaluación de MLX frente a otros runtimes.
- Procesamiento por lotes en estaciones de trabajo Apple: con memoria unificada de 16 GB o más, permite ejecutar transcripciones en serie sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica tasas de error de palabras (WER, menor es mejor) medidas con `mlx-audio 0.6.10` sobre los primeros 100 clips de cada conjunto de test FLEURS, con detección de idioma por parte del modelo e ignorando mayúsculas y puntuación:

| Version | Turco | Ingles |
|---|---|---|
| 8-bit (esta version) | 7,8 % | 4,3 % |
| 4-bit | 8,3 % | 4,7 % |

El autor advierte de que, con 100 clips, diferencias de alrededor de un punto pueden deberse al azar.

Rendimiento en grabaciones más difíciles (esta versión de 8 bits):

| Tipo de grabacion | Turco | Ingles |
|---|---|---|
| Lectura en voz alta (FLEURS, 100 clips) | 7,8 % | 4,3 % |
| Frases cortas (Common Voice 17, 200 turco y 150 ingles) | 17,7 % | 19,1 % |
| YouTube (MediaSpeech, 150) | 15,4 % | no disponible |
| Reuniones (AMI, 150) | no disponible | 27,8 % |
| Sala con ruido (FLEURS con eco, ruido y voces simulados, 100 clips) | 56,3 % | 24,3 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- Tamaño de pesos: 814 MB en 8 bits (frente a 436 MB en la variante 4 bits).
- Memoria estimada para inferencia: no disponible de forma oficial; el tamaño del repositorio (0,8 GB) da una referencia del peso de los pesos, pero la memoria total depende del runtime y del audio procesado.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta conversión MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; el modelo 4-bit es aún más ligero.
- Opciones de despliegue: librería `mlx-audio` (Python), con carga mediante `mlx_audio.stt.load`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS, ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagataydev/whisper-medium-mlx-8bit | no disponible | no disponible (ventanas de 30 s) | 4,3 % | apache-2.0 | Hugging Face, MLX |
| cagataydev/whisper-medium-mlx-4bit | no disponible | no disponible (ventanas de 30 s) | 4,7 % | apache-2.0 | Hugging Face, MLX |
| openai/whisper-medium (original) | no disponible | no disponible (ventanas de 30 s) | no disponible | apache-2.0 | Hugging Face, transformers |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de otros modelos ASR comparables (por ejemplo, whisper-large o alternativas de otros autores). No se dispone de datos de rendimiento del original en precisión completa para contrastar la pérdida por cuantización.

## Limitaciones y advertencias

- Degradación notable en audio difícil: el WER sube al 56,3 % en turco y al 24,3 % en inglés en grabaciones con eco, ruido y voces superpuestas, según el propio autor.
- Rendimiento flojo en habla espontánea: 17,7 % en turco y 19,1 % en inglés en Common Voice 17, y 27,8 % en inglés en reuniones (AMI).
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir texto plausible no presente en el audio, especialmente en silencios o segmentos ruidosos.
- Sesgos: no documentados en la información proporcionada; el modelo hereda los sesgos del Whisper medium original, no evaluados aquí.
- Limitaciones de idioma: aunque se listan más de 90 idiomas, la evaluación publicada solo cubre turco e inglés; el rendimiento en el resto no está verificado.
- Limitaciones de contexto: procesa ventanas de audio de 30 segundos; audios más largos requieren segmentación externa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y remite a los términos del modelo original de OpenAI.
- Dependencia de hardware Apple: al estar en formato MLX, no es directamente portable a GPU NVIDIA ni a otros runtimes sin reconversión.
- Diferencias de precisión pequeñas: el propio autor advierte que con 100 clips, diferencias de un punto en WER pueden ser ruido estadístico.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-medium-mlx-8bit
- Variante 4 bits: https://huggingface.co/cagataydev/whisper-medium-mlx-4bit
- Modelo base: https://huggingface.co/openai/whisper-medium
