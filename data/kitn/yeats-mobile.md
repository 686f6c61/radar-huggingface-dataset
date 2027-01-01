# KitN/yeats-mobile

## Resumen

Yeats Mobile es un modelo de reconocimiento automático del habla (ASR) desarrollado por Lumbni (publicado bajo el identificador `KitN/yeats-mobile` en Hugging Face) y afinado a partir de TinyASR de TelegramMessenger. Su propósito es transcribir inglés, hindi y habla mezclada *hinglish* (code-switching entre ambos idiomas), con una particularidad: el hindi se escribe en script latino (romanizado), por ejemplo «kal meeting ke baad mujhe call karna». Está orientado a transcripción local y offline, sin necesidad de GPU ni PyTorch.

El modelo ocupa 45,1 MB en disco (el peso cuantizado `.tzf.gz` son 39,2 MB y la tabla de conteos de contexto 5,9 MB), lo que lo sitúa en la categoría de ASR ultraligero para dispositivos con recursos limitados. Se distribuye en cuantizaciones de 4 y 8 bits en formato TZF3, junto con una tabla de conteos de tokens que se emplea durante la decodificación.

Es relevante ahora porque propone una alternativa de ~91 % menos almacenamiento que Yeats V2 (528 MB) manteniendo un WER comparable en hinglish (31,774 % frente a 30,797 %) y mejor en hindi romanizado (27,970 % frente a 29,752 %), a costa de peor rendimiento en inglés del sur de Asia (12,289 % frente a 5,025 %). El proyecto está en fase de vista previa (etiqueta `v0.1.0-preview`), con 0 descargas y 0 «likes».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: TelegramMessenger/TinyASR, fine-tune) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el runner segmenta audio de más de 20 segundos en fragmentos; entrada a 16 kHz mono) |
| Tipos de cuantizacion | 4 bits y 8 bits (formato TZF3) |
| Idiomas soportados | en, hi (incluye hinglish / code-switching; hindi en script latino) |
| Licencia | apache-2.0 |
| Formato de pesos | TZF3 cuantizado (`.tzf.gz`) + tabla `context-counts.npz`; no hay GGUF |

## Arquitectura y entrenamiento

Yeats Mobile es un *fine-tune* de TelegramMessenger/TinyASR según la model card. La arquitectura concreta de la red (transformer, conformer, SSM u otra) no se detalla en la información disponible; sí se indica que el paquete consta de un modelo cuantizado en TZF3 (39,2 MB) y una tabla de conteos de tokens (5,9 MB) que puntúa secuencias cortas de tokens durante la decodificación, lo que se traduce en una decodificación con búsqueda en haz de cuatro ramas (*four-beam search*). No se aportan cifras de parámetros ni detalles sobre innovaciones de atención.

Los datos de afinado citados en la model card son tres conjuntos: `speechlab/SPRING_INX_R1`, `ai4bharat/IndicVoices` e `ishands/commonvoice-indian_accent`. No se informa del número de tokens, horas de audio, composición del dataset ni de si hubo RLHF o DPO. La evaluación publicada se realizó sobre 1.544 clips reservados, comparando Yeats Mobile con Yeats V2; la card advierte de que ambas descargas se evaluaron con ajustes de decodificación distintos (haz de 4 para Mobile, decodificación greedy para V2 con GGUF) y que el resultado de hinglish tiene un intervalo de confianza que incluye el cero.

## Capacidades

- Reconocimiento de voz (*speech-to-text*) en inglés y hindi, con soporte explícito de *code-switching* hinglish.
- Transcripción de hindi en script latino (romanizado), no en devanagari, según los ejemplos de la card («Discount to itna nahi milta hai lekin hum aapko phir bhi five percent discount de denge»).
- Segmentación automática de audio largo: el runner divide las grabaciones de más de 20 segundos en segmentos cortos.
- Conversión de entrada de audio a WAV/FLAC a 16 kHz mono; con FFmpeg instalado, soporta formatos adicionales como M4A.
- Salida en texto plano o en JSON (`python transcribe.py --json`), lo que facilita el consumo programático.
- Ejecución local y offline tras el despliegue: no requiere clave de API, GPU ni PyTorch.
- No se documentan capacidades de traducción, diarización, puntuación, marcas temporales, tool calling ni agentes.

## Casos de uso

- Dictado en escritorio o portátil en entornos indios: el modelo convierte notas de voz en inglés, hindi o hinglish a texto con hindú romanizado, que es el formato más cómodo para usuarios que escriben en teclado latino. Su tamaño de 45 MB permite tenerlo residente en memoria sin impacto apreciable.
- Transcripción de notas de voz de mensajería: el runner procesa archivos locales y admite varios en una misma ejecución (`--json examples/party.wav examples/rain.wav`), lo que encaja con el procesado por lotes de audios cortos típicos de mensajería instantánea.
- Análisis de conversaciones de atención al cliente en hinglish: los ejemplos de la card (negociación de descuentos, planes de fiesta, regateo de precios) muestran llamadas comerciales cortas donde el *code-switching* es la norma; el modelo evita tener que separar por idioma antes de transcribir.
- Prototipado en entornos sin GPU: al no depender de PyTorch ni de aceleradores, sirve para construir pruebas de concepto de ASR en máquinas modestas o máquinas de desarrollo con CPU.
- Integración en pipelines de datos de habla india: la salida JSON y la ejecución por línea de comandos permiten encadenar la transcripción a procesos de etiquetado, búsqueda o clasificación de audios sin infraestructura adicional.
- Evaluación comparativa de ASR compacto: al estar publicado con hashes SHA-256 y un script de verificación (`build.py --verify-only`), es útil como referencia reproducible para comparar WER en hinglish frente a modelos más grandes como Yeats V2.
- Transcripción en dispositivos Apple silicon: la card indica que el runner incluido se probó en macOS con Apple silicon; es un caso realista de dictado local en ese hardware.

## Benchmarks y rendimiento

Los únicos datos publicados son de WER sobre 1.544 clips reservados, comparando Yeats Mobile con Yeats V2 (GGUF Q8_0). Menor es mejor.

| Tipo de habla | Yeats V2 (GGUF) | Yeats Mobile |
|---|---:|---:|
| Hinglish | 30,797 % | 31,774 % |
| Hindi en script latino | 29,752 % | 27,970 % |
| Inglés del sur de Asia | 5,025 % | 12,289 % |

Notas de metodología que da la card: V2 usó decodificación greedy con el archivo GGUF; Mobile usó búsqueda en haz de cuatro ramas con su tabla de contexto. La diferencia en hinglish es inferior a un punto porcentual y su intervalo de confianza incluye cero. El benchmark de V2 en precisión completa emplea un formato y unos ajustes de decodificación diferentes. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de audio como LibriSpeech.

## Requisitos de hardware

- VRAM estimada: no aplica GPU; el modelo ocupa 45,1 MB en disco (39,2 MB de pesos TZF3 + 5,9 MB de tabla de contexto) y el repositorio completo unos 46,2 MB. La memoria de trabajo del runner no se cuantifica en la información disponible.
- GPU recomendadas: no se requiere GPU. La card indica que la transcripción no necesita GPU ni PyTorch.
- Cabe en cualquier equipo, incluidos portátiles y, presumiblemente, dispositivos móviles, aunque el rendimiento en teléfono está sin probar según el autor.
- Opciones de despliegue: runner propio en Rust (decodificador compilado desde fuente con `python build.py`) más un script de Python (`transcribe.py`). Se probó con Python 3.11 y Rust 1.91.1 en macOS (Apple silicon). No hay soporte de vLLM, llama.cpp, Ollama ni TGI; tampoco se publica GGUF.
- Latencia y throughput: no disponibles. Solo se indica que el audio de más de 20 segundos se divide en segmentos.
- Otras dependencias: `huggingface-hub` para la descarga, `requirements.txt` del repositorio y FFmpeg opcional para formatos como M4A. El compilador de Rust se construye sin crates de terceros.

## Comparativa con modelos similares

| Modelo | Descarga | Modelo base | Formato | Licencia | WER hinglish | WER hindi | WER ingles |
|---|---:|---|---|---|---:|---:|---:|
| Yeats V2 | 528 MB | Cohere Transcribe 2.0 Nano | GGUF Q8_0 | no indicada en esta ficha | 30,797 % | 29,752 % | 5,025 % |
| Yeats Mobile | 45,1 MB | TinyASR | TZF3 4 y 8 bits + tabla de tokens | apache-2.0 | 31,774 % | 27,970 % | 12,289 % |
| TinyASR (TelegramMessenger) | no disponible | — | no disponible | no disponible | no disponible | no disponible | no disponible |

Yeats Mobile reduce el almacenamiento un 91 % respecto a Yeats V2 con un WER de hinglish casi idéntico y mejor en hindi romanizado, pero empeora bastante en inglés del sur de Asia. No se han encontrado en la información proporcionada otros modelos comparables de ASR en hinglish; los datos de TinyASR no están documentados en esta ficha.

## Limitaciones y advertencias

- En fase de vista previa (`v0.1.0-preview`): 0 descargas y 0 «likes» en el momento de la consulta. No hay aplicaciones de Android ni iOS ni archivo GGUF; el decodificador debe compilarse desde fuente.
- Rendimiento en teléfono sin probar, pese al nombre «Mobile». Solo se validó en Apple silicon con Python 3.11 y Rust 1.91.1 sobre macOS.
- Error en inglés claramente superior al de Yeats V2 (12,289 % frente a 5,025 % de WER), por lo que no es la mejor opción para transcripción en inglés si la precisión es prioritaria.
- La evaluación en hinglish no es concluyente: la diferencia con V2 es inferior a un punto porcentual y el intervalo de confianza incluye cero. Además, los ajustes de decodificación difieren entre ambos modelos, lo que impide una comparación estrictamente homogénea.
- Alucinación y errores de transcripción documentados: en el ejemplo «Wet season», el modelo transcribe «web» en lugar de «wet»; los ejemplos de la card incluyen frases gramaticalmente irregulares, como corresponde a habla espontánea.
- El hindi se emite solo en script latino; si se necesita devanagari, hace falta una conversión posterior.
- Idiomas limitados a inglés y hindi (con mezcla); no se documentan otros idiomas indios.
- Licencia: Apache 2.0 cubre el trabajo original de los contribuyentes, pero la card remite a `NOTICES.md` por créditos de las fuentes y cuestiones de licencia sin resolver en relación con SPRING-INX, LIPI y la tabla de conteos de tokens. Debe revisarse antes de reutilizar el modelo en producción o en un producto derivado.
- No se especifican parámetros totales, datos de entrenamiento, ni métricas de latencia o memoria, lo que dificulta estimar costes de despliegue.
- El runner solo lee archivos locales; no hay inferencia remota (`inference: false` en la card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KitN/yeats-mobile
- Yeats V2 (modelo de mayor tamaño): https://huggingface.co/KitN/yeats
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Pesos cuantizados: https://huggingface.co/KitN/yeats-mobile/resolve/v0.1.0-preview/yeats-mobile.tzf.gz?download=true
- Tabla de conteos de contexto: https://huggingface.co/KitN/yeats-mobile/resolve/v0.1.0-preview/context-counts.npz?download=true
- Evaluación emparejada (revisión v0.1.0-preview): https://huggingface.co/KitN/yeats-mobile/blob/v0.1.0-preview/EVALUATION.md
- Benchmark de Yeats V2 en precisión completa: https://huggingface.co/KitN/yeats/blob/v0.2.0-preview/EVALUATION.md
- Ejemplo de audio (descuento, hinglish): https://huggingface.co/KitN/yeats-mobile/resolve/v0.1.0-preview/examples/discount.wav
- Conjuntos de datos de afinado: https://huggingface.co/datasets/speechlab/SPRING_INX_R1, https://huggingface.co/datasets/ai4bharat/IndicVoices, https://huggingface.co/datasets/ishands/commonvoice-indian_accent
- Licencia y avisos: archivos `LICENSE`, `NOTICES.md` y `SHA256SUMS` incluidos en el repositorio del modelo
- Paper y repositorio de código: no disponibles en la información proporcionada
