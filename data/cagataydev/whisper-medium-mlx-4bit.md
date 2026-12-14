# cagataydev/whisper-medium-mlx-4bit

## Resumen

Whisper medium MLX 4-bit es una versión cuantizada a 4 bits del modelo de reconocimiento automático del habla (ASR) Whisper medium de OpenAI, convertida al formato MLX para su ejecución nativa en hardware de Apple (chips de la serie M y dispositivos iOS). El autor de la conversión es el usuario cagataydev, que publica además una variante de 8 bits. El modelo resuelve el problema de transcripción de audio a texto multilingüe en entornos Apple con un consumo de memoria reducido: el repositorio ocupa 436 MB, frente a los aproximadamente 1,5 GB del Whisper medium original en precisión completa.

La relevancia de esta ficha está en que permite ejecutar un modelo ASR de tamaño medio (arquitectura transformer encoder-decoder) directamente en un Mac o un iPhone sin depender de servicios en la nube, con una calidad que el autor mide en términos de tasa de error de palabras (WER). Es una pieza de infraestructura para aplicaciones de dictado, subtitulado o transcripción local con privacidad de datos.

La información disponible procede exclusivamente de la model card del autor y de los metadatos de Hugging Face; no se han publicado resultados de benchmarks estándar (como los de la suite original de Whisper) para esta variante cuantizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium de OpenAI), convertido a MLX y cuantizado |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la model card) |
| Tipos de cuantización | 4 bits (existe variante de 8 bits publicada por el mismo autor) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper medium de OpenAI, un transformer encoder-decoder entrenado para transcripción y traducción de voz. El encoder procesa espectrogramas de audio y el decoder genera tokens de texto de forma autorregresiva, con detección de idioma integrada. Esta variante no reentrena el modelo: aplica una conversión al formato MLX y una cuantización a 4 bits de los pesos, por lo que hereda íntegramente el entrenamiento original de OpenAI (datos multilingües supervisados y no supervisados, con una fase de ajuste fino para tareas de ASR y traducción).

La innovación técnica de esta publicación es exclusivamente de despliegue: el formato MLX permite ejecutar la inferencia de forma eficiente en la GPU unificada de los chips Apple Silicon y en dispositivos iOS, con un peso de 436 MB que reduce drásticamente el uso de memoria frente al modelo original. El autor documenta el impacto de la cuantización comparando 4 y 8 bits: la pérdida de precisión es de aproximadamente medio punto porcentual de WER en los idiomas medidos.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) multilingüe en 99 idiomas.
- Detección automática del idioma de entrada (el autor indica que la medición se hizo con el idioma detectado por el modelo).
- Transcripción de audio limpio y de grabaciones más difíciles (lectura en voz alta, frases cortas, YouTube, reuniones y entornos con ruido).
- Traducción de voz a texto en inglés (capacidad heredada de Whisper; no verificada de forma específica en esta variante).
- Ejecución local en Apple Silicon e iOS mediante la librería mlx-audio.
- No dispone de tool calling, function calling ni capacidades de agente: es un modelo puramente ASR.
- No dispone de modo de razonamiento, visión ni audio generativo.

## Casos de uso

- Dictado local en macOS e iOS: integración mediante `mlx_audio.stt.load` para transcribir voz a texto en aplicaciones de notas o mensajería, con los 436 MB de pesos en memoria y sin enviar audio a servidores externos.
- Subtitulado de vídeo en dispositivos Apple: el modelo puede transcribir pistas de audio de forma local y alimentar un pipeline de generación de subtítulos; su tamaño reducido permite procesar lotes en un Mac sin GPU dedicada.
- Transcripción de reuniones con privacidad: para audio de salas limpias el autor reporta un WER del 28,9 % en inglés sobre AMI; es adecuado cuando la confidencialidad pesa más que la precisión máxima, aunque conviene validar la calidad en el dominio concreto.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real en un iPhone para personas con dificultades auditivas o motoras, aprovechando la ejecución nativa en iOS que permiten los pesos MLX.
- Procesamiento por lotes de archivos de audio en un Mac: transcripción de entrevistas, pódcast o archivos de investigación en varios idiomas (turco, inglés, español, etc.) sin coste por API.
- Preprocesado de datos para otros modelos: generación de transcripciones que alimenten pipelines de NLP (resumen, búsqueda, análisis) en entornos donde no se quiere depender de servicios externos.
- Prototipado rápido de productos de voz: al ser una variante de 4 bits, permite iterar en un portátil Apple antes de decidir si se necesita la variante de 8 bits o el modelo completo.

## Benchmarks y rendimiento

El autor publica tasas de error de palabras (WER, menor es mejor) medidas con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS, ignorando mayúsculas y puntuación:

| Versión | Turco | Inglés |
|---|---|---|
| 8 bits | 7,8 % | 4,3 % |
| 4 bits (esta) | 8,3 % | 4,7 % |

Grabaciones más difíciles con esta variante de 4 bits:

| Tipo de grabación | Turco | Inglés |
|---|---|---|
| Lectura en voz alta (FLEURS, 100 clips) | 8,3 % | 4,7 % |
| Frases cortas (Common Voice 17, 200 turco y 150 inglés) | 18,4 % | 21,5 % |
| YouTube (MediaSpeech, 150) | 17,5 % | no disponible |
| Reuniones (AMI, 150) | no disponible | 28,9 % |
| Sala ruidosa (FLEURS con eco, ruido y voces simulados, 100) | 62,8 % | 28,4 % |

El propio autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros de la suite original de Whisper) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 436 MB, por lo que la inferencia requiere del orden de esa cifra de memoria unificada, más el overhead de la librería MLX y del búfer de audio.
- GPU recomendadas: cualquier chip Apple Silicon (serie M1, M2, M3, M4 y posteriores) con memoria unificada; también dispositivos iOS compatibles con MLX.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica, ya que el formato MLX está pensado para hardware Apple y no para CUDA.
- Cabe en cualquier Mac con Apple Silicon y en iPhone/iPad compatibles; no requiere GPU dedicada.
- Despliegue: librería mlx-audio (`from mlx_audio.stt import load`); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-mlx-4bit (esta ficha) | no disponible | no disponible | 4,7 % inglés / 8,3 % turco en FLEURS (autor) | Apache 2.0 | Hugging Face, formato MLX |
| whisper-medium-mlx-8bit (mismo autor) | no disponible | no disponible | 4,3 % inglés / 7,8 % turco en FLEURS (autor) | Apache 2.0 | Hugging Face, formato MLX |
| openai/whisper-medium (original) | no disponible en la información | no disponible | no disponible en la información | Apache 2.0 | Hugging Face, safetensors/PyTorch |
| whisper-medium-mlx-4bit frente a otros ASR (p. ej. variantes de Whisper small o large) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa solo es posible entre las dos variantes del mismo autor, que comparten metodología de medición. No se dispone de datos verificables para comparar con modelos ASR de otros tamaños o familias.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una pérdida de precisión medible: aproximadamente 0,4-0,5 puntos de WER frente a la variante de 8 bits en los idiomas medidos.
- Degradación severa en audio ruidoso: 62,8 % de WER en turco y 28,4 % en inglés en la prueba de sala con eco, ruido y voces simulados.
- El rendimiento en reuniones y audio de YouTube es notablemente peor que en lectura limpia (17,5-28,9 % de WER frente a 4,7-8,3 %).
- Las mediciones del autor se basan en 100 clips por conjunto; con ese tamaño muestral, diferencias de un punto pueden ser ruido estadístico.
- Solo se han publicado métricas para turco e inglés; el rendimiento en los otros 97 idiomas declarados no está verificado en esta variante.
- Riesgo de alucinación: los modelos Whisper pueden generar texto plausible en segmentos de silencio o audio ininteligible; no se documenta mitigación específica en esta conversión.
- Sesgos: no se documentan en la model card; se heredan los del modelo original de OpenAI, entrenado con datos de distribución desigual entre idiomas.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el modelo convertido; los términos aplicables son los del modelo original.
- El formato MLX limita el despliegue a hardware Apple; no es portable a entornos CUDA ni a servidores x86 sin GPU Apple.
- No se dispone de información sobre latencia, throughput ni consumo energético en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-medium-mlx-4bit
- Variante de 8 bits del mismo autor: https://huggingface.co/cagataydev/whisper-medium-mlx-8bit
- Modelo base original: https://huggingface.co/openai/whisper-medium
