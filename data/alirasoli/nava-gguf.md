# alirasoli/Nava-gguf

## Resumen

Nava-gguf es la conversión al formato GGUF (cuantización Q8_0) del modelo Nimruz/Nava, un ajuste fino de OpenAI Whisper large-v3-turbo especializado en reconocimiento automático de voz en persa (farsi). Lo publica el usuario alirasoli y está pensado para transcripción y dictado completamente offline en máquinas locales, sin dependencia de Python, CUDA ni APIs en la nube. El modelo base fue entrenado por Nimruz sobre aproximadamente 579 horas de audio en persa.

El modelo conserva la arquitectura de Whisper large-v3-turbo: encoder de 32 capas, decoder de 4 capas, dimensión de modelo 1280 y 128 bins mel, con 809 millones de parámetros. Esta conversión Q8_0 ocupa 845 MB en disco y contiene 589 tensores (pesos Q8_0 más normas y embeddings F32 a precisión completa). El formato es GGUF específico de transcribe.cpp, no el formato .bin legado de whisper.cpp.

Su relevancia radica en que empaqueta un ASR especializado en persa en un formato ligero y portable que puede cargarse en aplicaciones de dictado local como Hex (Anomaly), en CPU y Apple Silicon con Metal, en macOS, Windows y Linux. Es una pieza práctica para desarrolladores que necesitan transcripción en persa sin infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder 32 capas, decoder 4 capas, d_model 1280, 128 bins mel) |
| Parametros totales | 809M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; decodificación por ventanas en transcribe.cpp) |
| Tipos de cuantizacion | Q8_0 (pesos Q8_0, normas y embeddings en F32) |
| Idiomas soportados | Persa (farsi) en la practica; cabecera hereda lista de ~100 idiomas con autodeteccion, pero los pesos estan especializados en persa |
| Licencia | MIT |
| Formato de pesos | GGUF (transcribe.cpp), tamano 845 MB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Whisper. El encoder tiene 32 capas y el decoder 4 capas, con d_model de 1280 y 128 bins mel de entrada, siguiendo la configuracion de whisper-large-v3-turbo de OpenAI (MIT). Nimruz realizo el ajuste fino sobre aproximadamente 579 horas de audio en persa, compuestas por PerSets (YouTube y Filimo Persian ASR), Mozilla Common Voice 25 Persian y el corpus Mana TTS.

La conversion a GGUF se realizo con scripts/convert-whisper.py de transcribe.cpp (variante `nava` registrada localmente) y posteriormente se cuantizo de F16 a Q8_0 con transcribe-quantize. No se reentreno ni altero ningun peso mas alla de la conversion de formato y la cuantizacion. El modelo se entreno sin tokens de timestamp y con texto normalizado (sin puntuacion, sin mayusculas, numeros escritos como palabras).

## Capacidades

- Reconocimiento automatico de voz (ASR) en persa con salida en escritura persa.
- Transcripcion de audio continuo mediante decodificacion por ventanas de transcribe.cpp.
- Funcionamiento completamente offline en CPU y Apple Silicon (Metal), Windows y Linux.
- Integracion como modelo de dictado en la aplicacion Hex (Anomaly).
- Carga mediante cualquier runtime compatible con transcribe.cpp (CLI incluida).
- Salida en flujo de palabras plano, sin puntuacion ni mayusculas, con numeros deletreados.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No soporta vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada en la practica: el audio en otros idiomas se transcribe como texto en persa.

## Casos de uso

- Dictado local en persa: un usuario configura el archivo nava-Q8_0.gguf en Hex, selecciona persa explicitamente y dicta en cualquier aplicacion; el audio se transcribe en el dispositivo y se pega en el cursor, sin conexion ni cuenta.
- Transcripcion por lotes desde linea de comandos: con transcribe-cli se convierte audio a WAV mono de 16 kHz con ffmpeg y se transcribe con `-l fa`, adecuado para procesar grabaciones archivadas en servidores sin GPU.
- Subtitulado y documentacion de reuniones en persa: el modelo genera borradores de texto plano a partir de grabaciones largas, que despues se limpian y puntuan manualmente.
- Herramientas de accesibilidad: integracion en aplicaciones de escritorio para dictado por voz en persa en macOS, Windows y Linux, aprovechando el bajo peso (845 MB) y la ejecucion en CPU.
- Investigacion en ASR persa: punto de partida reproducible para comparar el ajuste fino de Nimruz frente a Whisper large-v3-turbo original, con la misma precision hasta el ruido de cuantizacion.
- Prototipado de asistentes de voz offline: uso del modelo como componente de transcripcion en pipelines locales donde no se permite enviar audio a la nube por privacidad.
- Transcripcion en dispositivos con recursos limitados: al ocupar 845 MB y ejecutarse en CPU, es viable en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

Los datos de precision reportados corresponden al modelo original Nimruz/Nava, no a esta conversion cuantizada; se espera una precision equivalente hasta el ruido de cuantizacion, segun el autor.

| Benchmark | Resultado (modelo original) |
|---|---|
| FLEURS fa_ir (CER) | 4,3 % |
| Common Voice 25 Persian dev (CER) | 8,4 % |

No se han publicado resultados de benchmarks de esta conversion Q8_0 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo ocupa 845 MB en disco y el modelo corre en CPU, por lo que la huella de memoria es del orden de 1 GB o algo superior en ejecucion.
- GPU recomendadas: no se especifican; el autor indica ejecucion en CPU y Apple Silicon (Metal).
- Cabe en GPU de consumo: si, dado el tamano reducido, aunque no se documentan requisitos de VRAM concretos.
- Opciones de despliegue: transcribe.cpp (CLI y runtimes derivados) y la aplicacion Hex (Anomaly) en macOS, Windows y Linux. No es compatible con el formato .bin legado de whisper.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nava-gguf (esta ficha) | 809M | ventana de 30 s (Whisper) | persa en la practica | MIT | GGUF transcribe.cpp |
| openai/whisper-large-v3-turbo | 809M | ventana de 30 s | ~100 idiomas | MIT | safetensors, .bin |
| Nimruz/Nava | 809M | ventana de 30 s | persa especializado | MIT | safetensors |

No se dispone de datos de benchmarks comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- En la practica solo funciona en persa: la cabecera GGUF hereda ~100 idiomas con autodeteccion, pero los pesos estan especializados; debe seleccionarse persa (`fa`) explicitamente en lugar de Auto.
- Salida en flujo de palabras plano: sin puntuacion, sin mayusculas y con numeros escritos como palabras; requiere limpieza posterior.
- Entrenado sin tokens de timestamp: la transcripcion de audio continuo funciona con decodificacion por ventanas, pero los timestamps de segmento son aproximados.
- El audio en ingles u otros idiomas se transcribe como texto en escritura persa; el modelo interpreta todo como persa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a los modelos ASR.
- Licencia MIT: permite uso comercial, pero el autor pide acreditar a Nimruz por el ajuste fino original al redistribuir.
- No es compatible con el formato .bin legado de whisper.cpp; requiere un runtime compatible con transcribe.cpp.
- La entrada debe ser WAV mono de 16 kHz para la CLI.

## Enlaces

- Hugging Face: https://huggingface.co/alirasoli/Nava-gguf
- Modelo base: https://huggingface.co/Nimruz/Nava
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
- Aplicacion Hex (Anomaly): https://anoma.ly/hex
- Hex para macOS: https://anoma.ly/hex/mac
