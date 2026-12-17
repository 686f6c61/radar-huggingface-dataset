# alirasoli/Nava-gguf

## Resumen

Nava-gguf es la conversion al formato GGUF (cuantizacion Q8_0) de Nimruz/Nava, un modelo de reconocimiento automatico del habla (ASR) especializado en persa (farsi) y derivado de OpenAI whisper-large-v3-turbo. Lo publica el usuario alirasoli en Hugging Face y esta pensado para transcripcion y dictado completamente offline en local, sin necesidad de entorno Python, CUDA ni API en la nube.

El modelo conserva la arquitectura Whisper large-v3-turbo (encoder de 32 capas, decoder de 4 capas, d_model 1280) con 809 millones de parametros y un checkpoint cuantizado de 845 MB en disco. Su relevancia actual radica en que permite integrar ASR persa de calidad en aplicaciones de escritorio ligeras (como Hex de Anomaly) y en runtimes basados en transcribe.cpp sobre CPU, Apple Silicon (Metal), Windows y Linux.

La ficha describe exclusivamente el artefacto GGUF; los datos de entrenamiento y evaluacion provienen del modelo base Nimruz/Nava, que fue ajustado con unas 579 horas de audio persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder 32 capas, decoder 4 capas, d_model 1280, 128 mel bins) |
| Parametros totales | 809 M (808.904.208 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por defecto en Whisper; decodificacion por ventanas en transcribe.cpp) |
| Tipos de cuantizacion | Q8_0 (589 tensores; pesos Q8_0 y normas/embeddings en F32) |
| Idiomas soportados | Persa (fa) en la practica; la cabecera GGUF hereda la lista de ~100 idiomas del modelo base con autodeteccion |
| Licencia | MIT |
| Formato de pesos | GGUF (transcribe.cpp, `general.architecture=whisper`), 845 MB en disco; no es el formato `.bin` legacy de whisper.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Whisper en su variante large-v3-turbo, con encoder de 32 capas, decoder reducido a 4 capas, dimension de modelo 1280 y 128 bins mel. El checkpoint original Nimruz/Nava fue ajustado por Nimruz sobre whisper-large-v3-turbo (MIT) con aproximadamente 579 horas de voz persa procedente de PerSets (YouTube y Filimo Persian ASR), Mozilla Common Voice 25 Persian y el corpus Mana TTS.

La conversion a GGUF se realizo con `scripts/convert-whisper.py` de transcribe.cpp (variante `nava`) y posteriormente se cuantizo de F16 a Q8_0 con `transcribe-quantize`. No se reentrenaron pesos: la unica alteracion respecto al checkpoint safetensors es la cuantizacion con perdida, por lo que la precision esperada es equivalente hasta el ruido de cuantizacion. El modelo se entreno sin tokens de timestamp y sobre texto normalizado (sin puntuacion ni mayusculas, numeros escritos como palabras).

## Capacidades

- Transcripcion de voz a texto en persa (farsi) en modo offline.
- Dictado en tiempo real integrable en aplicaciones de escritorio mediante Hex (macOS, Windows y Linux).
- Ejecucion en CPU y en Apple Silicon con Metal, sin CUDA ni dependencias de Python.
- Entrada de audio en WAV mono a 16 kHz (requiere conversion previa con ffmpeg para otros formatos).
- Decodificacion por ventanas para audio continuo mediante transcribe.cpp.
- Autodeteccion de idioma presente en la cabecera (heredada del modelo base), aunque en la practica solo funciona bien forzando `fa`.
- No dispone de puntuacion, mayusculas, formato numerico con digitos ni timestamps fiables.

## Casos de uso

- Dictado offline en escritorio: con Hex, el usuario mantiene pulsado un atajo, habla en persa y el texto se pega en cualquier aplicacion; el modelo corre en local sin cuenta ni conexion, lo que resulta adecuado para entornos con requisitos de privacidad.
- Transcripcion de reuniones o entrevistas en persa: convertir grabaciones a WAV 16 kHz mono con ffmpeg y procesarlas por lotes con `transcribe-cli -l fa`; el tamano de 845 MB permite ejecutarlo en portatiles.
- Subtitulado o indexacion de contenido en persa: generar transcripciones de videos de YouTube o Filimo para busqueda y archivado, asumiendo que habra que anadir puntuacion a posteriori.
- Prototipado de asistentes de voz en persa: integrar el GGUF en un pipeline local con un runtime transcribe.cpp para alimentar un LLM con la transcripcion del usuario sin salir del dispositivo.
- Aplicaciones de accesibilidad: dictado para usuarios con movilidad reducida en sistemas Windows, Linux o macOS donde no se quiere depender de servicios en la nube.
- Investigacion en ASR persa: servir como referencia cuantizada y reproducible (SHA-256 publicado) para comparar el impacto de Q8_0 frente al checkpoint safetensors original.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo base Nimruz/Nava, no al GGUF cuantizado. El autor indica que la precision esperada coincide con la del original hasta el ruido de cuantizacion.

| Metrica | Nimruz/Nava (base) | Nava-gguf Q8_0 |
|---|---|---|
| CER en FLEURS fa_ir | 4,3 % | no disponible (esperado ~4,3 % + ruido de cuantizacion) |
| CER en Common Voice 25 Persian dev | 8,4 % | no disponible (esperado ~8,4 % + ruido de cuantizacion) |

No se han publicado resultados de benchmarks adicionales (WER, latencia o throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q8_0 (845 MB de pesos mas buffers de activacion y audio); en la practica cabe en cualquier GPU moderna y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Silicon con Metal y GPU NVIDIA/AMD mediante runtimes compatibles con transcribe.cpp.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta (RTX 3060, RTX 4090, integradas) e incluso sin GPU.
- Opciones de despliegue: Hex de Anomaly (aplicacion de dictado), CLI `transcribe-cli` de transcribe.cpp; no es compatible con whisper.cpp legacy ni con el formato `.bin` clasico.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idioma principal | Licencia | Formato |
|---|---|---|---|---|---|
| Nava-gguf (este) | 809 M | ventana Whisper 30 s | Persa | MIT | GGUF Q8_0 (transcribe.cpp) |
| Nimruz/Nava (original) | 809 M | ventana Whisper 30 s | Persa | MIT | safetensors |
| openai/whisper-large-v3-turbo | 809 M | ventana Whisper 30 s | Multilingue (~100 idiomas) | MIT | safetensors / .bin whisper.cpp |
| whisper-large-v3 | ~1.550 M | ventana Whisper 30 s | Multilingue | MIT | safetensors / .bin whisper.cpp |

Nava-gguf ofrece la misma arquitectura y tamano que whisper-large-v3-turbo, pero especializado en persa y empaquetado para runtimes ligeros offline. Frente al checkpoint original Nimruz/Nava, sacrifica algo de precision por cuantizacion a cambio de un unico fichero de 845 MB listo para ejecutar sin entorno Python.

## Limitaciones y advertencias

- Solo persa en la practica: aunque la cabecera declara ~100 idiomas y autodeteccion, los pesos estan especializados; hay que forzar `fa` en lugar de Auto.
- Salida en flujo de palabras sin puntuacion, sin mayusculas y con numeros escritos como palabras (por ejemplo, «یک هزار و سیصد و نود و هشت» en lugar de digitos).
- Entrenado sin tokens de timestamp: los timestamps por segmento deben considerarse aproximados.
- El audio en ingles u otros idiomas se transcribe como texto en escritura persa; el modelo "oye" todo como persa.
- La cuantizacion Q8_0 introduce ruido: la precision no es identica bit a bit al checkpoint safetensors original.
- No es compatible con whisper.cpp legacy (`.bin`); requiere un runtime basado en transcribe.cpp como Hex.
- Requiere audio de entrada en WAV mono a 16 kHz; otros formatos deben convertirse previamente con ffmpeg.
- Licencia MIT: uso comercial permitido, pero el autor pide acreditar a Nimruz al redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alirasoli/Nava-gguf
- Modelo base Nimruz/Nava: https://huggingface.co/Nimruz/Nava
- Modelo original OpenAI whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- transcribe.cpp (runtime GGUF): https://github.com/anomalyco/transcribe.cpp
- Hex de Anomaly (aplicacion de dictado offline): https://anoma.ly/hex
- Hex para macOS: https://anoma.ly/hex/mac
