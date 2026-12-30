# joeynyc/TinyASR-MLX-4bit

## Resumen
TinyASR-MLX-4bit es la conversión no oficial al framework MLX de TinyASR, el modelo de reconocimiento automático de voz (ASR) publicado por Telegram bajo el identificador TelegramMessenger/TinyASR. El paquete, mantenido por el usuario joeynyc, adapta los pesos originales en 4 bits para ejecutarse en Apple silicon (macOS) mediante MLX y NumPy, con un runner en Python que transcribe audio offline sin depender de la nube. El modelo cubre 38 paquetes de idiomas y 94 códigos de idioma (incluyendo dialectos), con un tamaño total de pesos de 1,77 GB y una licencia Apache-2.0 permisiva. Es relevante ahora por dos motivos: ofrece ASR local y multilingüe con una huella muy pequeña —el paquete en-ru-uk pesa solo 47,0 MB— y lo hace en hardware de consumo como un Mac mini con chip M4, lo que facilita despliegues privados y sin coste de API.

El modelo se apoya en arquitecturas Zipformer y Zapformer según el paquete de idioma, y la conversión conserva los códigos de 4 bits y las escalas de grupo originales de Telegram, evitando una segunda ronda de cuantización que degradaría la precisión.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (la empleada depende del paquete de idioma) |
| Parametros totales | no disponible (pesos completos cifrados en 1,77 GB en 4 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (adicionalmente existe una edición 8-bit en joeynyc/TinyASR-MLX-8bit) |
| Idiomas soportados | 94 codigos agrupados en 38 paquetes (af, am, ar y dialectos, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, mas codigo Python del runner (tinyasr.py) y requirements.txt |

## Arquitectura y entrenamiento
La arquitectura base corresponde a TinyASR de Telegram, que emplea modelos de tipo Zipformer para algunos paquetes (por ejemplo, arabe) y Zapformer para la mayoria de los demas. Esta conversión no reentrena ni modifica el modelo: traduce los pesos al formato MLX y mantiene los códigos de 4 bits y las escalas de grupo generadas por Telegram, por lo que se evita una segunda cuantización y se conserva fielmente el comportamiento del original INT4.

No se dispone de detalles publicados en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste con RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de conversión a MLX.

## Capacidades
- Reconocimiento automático de voz offline en 94 códigos de idioma y 38 paquetes, con dialectos y variantes de escritura (por ejemplo, árabe con acentos egipcio, levantino, del Golfo, marroquí, etc.).
- Transcripción en tiempo real o en diferido con inferencia local mediante MLX y NumPy, sin dependencia de servicios externos.
- Incluye un runner `tinyasr.py` para procesar archivos WAV mono 16 kHz PCM 16 bits y helper `load_wav`.
- Reutilización del modelo cargado en memoria mediante una API Python (`TinyASR`, `transcribe`).
- Separación de paquetes por idioma, lo que permite descargar solo los que se necesitan y mantener el tamaño de instalación mínimo (por ejemplo, 47 MB para en-ru-uk).
- Procesamiento troceado de audios largos soportado por el runner MLX (aunque el modelo base de Rust usa la locución completa en la evaluación).

## Casos de uso
- Transcripción privada de notas de voz: en un Mac se procesa el audio localmente sin subir datos a la nube, con la ventana de contexto suficiente al trocear audios largos mediante el runner, lo que reduce riesgos de confidencialidad en negocios y periodismo.
- Subtitulado rápido de aplicación de mensajería: al integrar `tinyasr.py` en un script que llama a FFmpeg para convertir a WAV 16 kHz, se generan subtítulos offline para vídeos cortos con un modelo de apenas 40-70 MB por paquete.
- Asistentes de voz locales en aplicaciones macOS: la librería MLX permite cargar el paquete del idioma (por ejemplo, `en-es-it-pt`) una sola vez y transcribir continuamente en un servicio local, con la latencia observada de 4,24 s para 481,03 s de audio en un Apple M4.
- Procesamiento de llamadas o reuniones en lote: el troceado conversational de audios y la separación por paquetes de idioma permiten transcribir lotes en un Mac mini sin coste por API, manteniendo los datos junto al equipo.
- Investigación lingüística multilingüe: el modelo permite comparar transcripciones en más de 90 idiomas con un mismo pipeline offline, útil para trabajos de dialectología o evaluación comparada sin conexión.
- Prototipado de aplicaciones inclusivas: un desarrollador puede empaquetar el paquete del idioma de una comunidad específica (por ejemplo, tags de bajo recurso como am, bn o sw por el grupo de paquetes afines) y ofrecer dictado sin conexión en dispositivos Apple.
- Integración en una cadena de CI local para control de calidad de locuciones: mediante el ejemplo de evaluación mostrado en la model card, se puede reutilizar el evaluador sobre un pequeño conjunto de audios en cada cambio de código para detectar regresiones en la WER.

## Benchmarks y rendimiento
| Implementacion | Ediciones / palabras de referencia | WER |
|---|---:|---:|
| TinyASR Rust original (INT4) | 91 / 1.150 | 7,91 % |
| TinyASR-MLX-4bit | 92 / 1.150 | 8,00 % |

La evaluación se realizó sobre 73 clips del conjunto de validación pequeño de LibriSpeech (librispeech_asr_dummy), con el paquete `en-ru-uk`, selección de idioma inglés y decodificación voraz. La puntuación normaliza a minúsculas, conserva letras inglesas y apóstrofos internos y cuenta inserciones, borrados y sustituciones. Es una prueba de regresión pequeña, no una estimación para otros hablantes o idiomas. Las cifras de precisión de otros idiomas distintos del inglés no se han medido en esta conversión.

Rendimiento observado en un Apple M4 Mac mini con 24 GB, Python 3.12.12, MLX 0.32.2 y NumPy 2.5.3: 481,03 segundos de audio inglés procesados en 4,24 segundos en una ejecución en caliente, incluyendo extracción de características y decodificación voraz, sin descargas, carga del modelo ni decodificación del WAV. Es aproximadamente 113,4 veces más rápido que tiempo real en ese hardware.

No se han publicado resultados de benchmarks sobre MMLU, HumanEval, GSM8K ni similares porque el modelo no cubre esas tareas; la única métrica reportada es la WER en inglés arriba indicada.

## Requisitos de hardware
- VRAM estimada: no disponible como VRAM (al ser MLX sobre Apple silicon se usa memoria unificada). El consumo de memoria se puede estimar a partir del tamaño de los pesos: 47,0 MB para el paquete `en-ru-uk`, 66,0 MB para el paquete árabe y 41,9–44,0 MB para el resto; el total de la conversión es de 1,77 GB si se cargan todos los paquetes.
- GPU recomendadas: Apple silicon con soporte MLX (los chips de la familia M, M1 hacia adelante, y en particular Mac mini M4 con 24 GB donde se realizó la medición); no es compatible con GPUs NVIDIA o AMD porque MLX está diseñado para Apple silicon.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple silicon; el consumo en memoria es del orden de decenas de megas por paquete cargado.
- Opciones de despliegue: librería MLX con el runner incluido `tinyasr.py`, Python 3.12; no se ofrecen vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un modelo ASR en MLX.
- Latencia y throughput: 4,24 s para 481,03 s de audio (≈ 113× tiempo real) en un M4 Mac mini con 24 GB; la medición excluye carga del modelo y WAV.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros / tamano | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| TinyASR-MLX-4bit | ASR offline en MLX para Apple silicon | ≈ 47 MB por paquete en-ru-uk; 1,77 GB todos los paquetes | no aplica (ASR) | WER 8,00 % en prueba pequeña de LibriSpeech en inglés | Apache-2.0 |
| TinyASR original (Telegram, Rust INT4) | ASR offline multiplataforma | Mismos pesos en INT4, tamano no disponible | no aplica (ASR) | WER 7,91 % en la misma prueba | Apache-2.0 (misma familia) |
| TinyASR-MLX-8bit | ASR offline en MLX, 8 bits | 74,9 MB por paquete en-ru-uk; 28 paquetes | no aplica (ASR) | WER 8,00 % en la misma prueba | Apache-2.0 |
| Whisper small / medium (referencia habitual) | ASR offline | No disponible en la informacion proporcionada | no aplica (ASR) | no disponible | MIT / licencias del usuario |

Observación: cualquier comparación con Whisper u otros ASR requiere re-evaluar en el mismo conjunto de 73 clips; la model card no aporta esos números.

## Limitaciones y advertencias
- La única medición de precisión disponible es en inglés y sobre un conjunto reducido de 73 clips; no hay estimaciones fiables para los otros 93 códigos de idioma ni para distintos acentos o condiciones de audio.
- Conversión no oficial: los pesos originales son de Telegram; el autor de esta conversión no está afiliado a Telegram y la compatibilidad o continuidad futura no está garantizada.
- No se recomienda usar en dispositivos que no sean Apple silicon; MLX no funciona en Windows/Linux con GPU dedicada ni en CPU x86 estándar.
- La licencia Apache-2.0 permite uso comercial, pero obliga a conservar los avisos de autoría y licencia; como conversión de pesos, debe respetarse la licencia original del modelo base (Apache-2.0) y los avisos correspondientes.
- Riesgo de alucinación del ASR: en segmentos cortos, silencios o ruido puede producir texto inexistente; conviene filtrar con heurísticas y no usar transcripciones como fuente de verdad sin supervisión humana.
- El tamaño del paquete en disco depende del idioma (41,9–66,0 MB); para mercados multilingües hay que planificar la descarga de varios paquetes o del conjunto completo (1,77 GB).
- No se documentan sesgos específicos por idioma o acento; el corto tamaño del conjunto de evaluación impide confirmar o descartar sesgos.
- La decodificación voraz empleada en la evaluación podría no ser óptima para otros idiomas; no se han publicado comparaciones con otras estrategias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/joeynyc/TinyASR-MLX-4bit
- Modelo base (Telegram): https://huggingface.co/TelegramMessenger/TinyASR
- Edición 8-bit relacionada: https://huggingface.co/joeynyc/TinyASR-MLX-8bit
- Repositorio de referencia en Rust: https://github.com/dkaraush/tinyasr
- Conjunto de evaluación (LibriSpeech dummy): https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
- FFmpeg (conversión de audio a WAV 16 kHz): https://ffmpeg.org/
