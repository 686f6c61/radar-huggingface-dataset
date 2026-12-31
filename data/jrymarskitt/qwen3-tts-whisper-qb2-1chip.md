# jrymarskiTT/qwen3-tts-whisper-qb2-1chip

## Resumen

`jrymarskiTT/qwen3-tts-whisper-qb2-1chip` es un paquete de despliegue (bundle) publicado por el usuario jrymarskiTT que sirve dos modelos de voz —Whisper distil-large-v3 para reconocimiento automático del habla (ASR) y Qwen3-TTS-12Hz-0.6B para síntesis de voz (TTS)— de forma conjunta sobre una única tarjeta Tenstorrent Blackhole. No es un modelo entrenado de nuevo, sino un artefacto de inferencia: contiene el motor bare-metal `tt-lab`, el frontend HTTP compatible con la API de audio de OpenAI y los scripts de arranque, mientras que los pesos originales se descargan aparte (unos 4 GB).

El paquete resuelve un problema de despliegue concreto: exponer transcripción y síntesis de voz con una interfaz estándar (`/v1/audio/transcriptions` y `/v1/audio/speech`) ocupando un solo chip, de modo que los demás chips de un QuietBox 2 queden libres para otros modelos. El repositorio pesa 0,0 GB porque solo incluye el bundle (unos 18 MB) y no los checkpoints.

Su relevancia es acotada pero clara para quien trabaja con aceleradores Tenstorrent: es una referencia reproducible de cómo portar Whisper y un códec TTS a Blackhole con un reparto explícito de tareas entre CPU y chip, y con métricas de latencia medidas publicadas (58 ms por cada 80 ms de audio en TTS). El idioma soportado es únicamente inglés y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos combinados: Whisper distil-large-v3 (encoder-decoder transformer para ASR) y Qwen3-TTS-12Hz-0.6B (talker de 28 capas + code predictor de 5 capas + codec a 12 Hz para TTS) |
| Parametros totales | No disponible de forma desglosada; el checkpoint TTS se identifica como 0.6B y el checkpoint ASR es distil-large-v3 (tamano exacto no indicado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible. En ASR cada peticion se procesa como una ventana completa de 30 s de audio |
| Tipos de cuantizacion | No disponible. El motor convierte los checkpoints a su formato propio (aproximadamente 1 minuto, una sola vez); el engine ocupa 1,35 GB de memoria de chip |
| Idiomas soportados | Ingles unicamente (limitacion explicita del autor) |
| Licencia | Apache-2.0 (motor: Apache-2.0 con LICENSE y NOTICE; la seccion de licencias de pesos queda truncada en la model card) |
| Formato de pesos | Checkpoints originales descargados aparte (unos 4 GB) y convertidos al formato del motor `tt-lab`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El bundle no documenta entrenamiento propio: reutiliza dos modelos preentrenados ya existentes. Para ASR emplea Whisper distil-large-v3, con las capas lineales del encoder y el decoder ejecutadas en el chip Blackhole y la atención del encoder ejecutada en CPU con AVX2; el espectrograma log-mel de 128 bins se calcula en CPU (`front/wmel.py`). Para TTS emplea Qwen3-TTS-12Hz-0.6B, cuyo talker (28 capas) y code predictor (5 capas) corren en el chip, mientras que la construcción del prompt (embedding de texto, hablante e idioma) y el codec de 12 Hz que convierte los códigos en onda de 24 kHz se ejecutan en CPU con PyTorch.

El componente diferencial es el motor: se trata del engine bare-metal `tt-lab` del bundle `moconnor/qwen4-35b-a3b-qb2-regen`, ampliado con los modelos de voz y un modo `--voice-only` que prescinde por completo del modelo de lenguaje. El frontend (`front/openai_audio.py`) hace el trabajo ligero en CPU y delega en el engine; `run.sh` arranca ambos procesos, espera el `/health` del engine en un puerto interno y publica el frontend en el puerto solicitado, cerrando el chip correctamente ante SIGTERM o Ctrl+C. El muestreo y una protección de tono sostenido (`held-tone guard`) también residen en CPU.

## Capacidades

- Reconocimiento automático del habla en ingles mediante `POST /v1/audio/transcriptions`, aceptando ficheros wav, mp3, ogg/opus, m4a y webm.
- Sintesis de texto a voz mediante `POST /v1/audio/speech`, con salida a 24 kHz y formatos `pcm` (en streaming, frase a frase), wav, mp3, opus, flac y aac.
- Compatibilidad con la API de audio de OpenAI en un unico puerto: `GET /v1/models` y `GET /health` adicionales, de modo que cualquier cliente OpenAI funciona apuntando su base URL a `http://127.0.0.1:20000/v1`.
- Seleccion de voz por nombre en la peticion de sintesis (el ejemplo de la model card usa `"voice":"ryan"`).
- Streaming de audio con prebuffer configurable (`TT_VOICE_TTS_PREBUF`, por defecto 0,4 s) para que un reproductor en streaming no se quede sin datos.
- Gestion multichip: el chip se elige por `TT_VISIBLE_DEVICES`, por `--chip N` o por defecto el 0, y permite reservar chips concretos.
- No soporta tool calling, agentes, vision, audio bidireccional ni modo de razonamiento: es exclusivamente un servicio de voz.

## Casos de uso

- Transcripcion de notas de voz y reuniones en ingles: el endpoint `/v1/audio/transcriptions` acepta m4a, webm y opus directamente, lo que permite enviar grabaciones de telefonos y navegadores sin conversiones previas. Cada peticion se procesa como ventana de 30 s, con unos 2,7 s de latencia por peticion en un chip.
- Asistentes de voz con bucle cerrado en local: la misma instancia expone TTS y ASR, de modo que un cliente puede sintetizar una respuesta y verificar la salida volviendo a transcribirla (el autor lo hizo con cinco frases, con coincidencia palabra por palabra). Es util para pruebas automatizadas de calidad de sintesis.
- Locucion de contenidos en streaming: con 58 ms por cada 80 ms de audio (1,4 veces mas rapido que tiempo real) y prebuffer de 0,4 s, el servicio puede alimentar un reproductor que consuma el flujo `pcm` frase a frase sin cortes.
- Sustitucion directa de un backend de voz de OpenAI: cualquier libreria cliente compatible apunta a `http://127.0.0.1:20000/v1` con una clave cualquiera, lo que simplifica migrar aplicaciones existentes a inferencia sobre Blackhole sin cambiar codigo.
- Coexistencia con modelos de lenguaje en un QuietBox 2: al ocupar un solo chip y 1,35 GB de memoria de chip, deja los otros tres libres para un modelo mayor (el propio autor publica la variante de cuatro chips `jrymarskiTT/qwen4-35b-a3b-qb2-voice`).
- Automatizacion de pruebas de accesibilidad o generacion de avisos por voz en ingles: el modelo admite multiples contenedores de audio de salida (wav, mp3, opus, flac, aac), lo que encaja con pipelines que reenvian mensajes a canales de mensajeria.
- Prototipado y evaluacion de hardware Tenstorrent: el bundle incluye `tt_kernel_manifest.json` y `PROVENANCE.json` (commits, sumas de control y revisiones de pesos), lo que facilita reproducir el build y auditar que kernels se ejecutan en el chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni WER/CER). El autor si publica mediciones de latencia y velocidad, tomadas en un chip de un QuietBox 2 el 2026-12-30:

| Metrica | Un chip (este bundle) | Cuatro chips (bundle de voz Qwen4) |
|---|---|---|
| Texto a voz, por cada 80 ms de audio | 58 ms (1,4 veces mas rapido que tiempo real) | 42 ms |
| Texto a voz, primer audio tras recibir el texto | Aproximadamente 0,75 s (0,4 s son de prebuffer) | Aproximadamente 0,55 s |
| Voz a texto, peticion de hasta 30 s de audio | Aproximadamente 2,7 s | Aproximadamente 0,1 s |
| Carga del engine | Aproximadamente 1 s, 1,35 GB de memoria de chip | No disponible |

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole; el bundle esta probado solo en un chip de un QuietBox 2 (Blackhole p300c, KMD 2.11) y no se ha probado en una tarjeta p150.
- Memoria: el engine ocupa 1,35 GB de memoria de chip; el proceso de TTS necesita ademas PyTorch en CPU y el codec de Qwen3-TTS (entorno de aproximadamente 1,7 GB).
- CPU: la atencion del encoder de Whisper se ejecuta en CPU con AVX2, de modo que se requiere un procesador con esa extension; el muestreo, el constructor de prompt y el codec de 12 Hz tambien consumen CPU.
- GPU convencionales: no aplica; no hay soporte documentado para A100, H100 ni RTX 4090 en este bundle.
- Almacenamiento: unos 18 MB de bundle mas unos 4 GB de checkpoints originales, mas la cache de pesos convertidos en `~/.cache/tt-lab-voice/...`.
- Despliegue: `tt model pull`, `tt serve` y `tt model stop`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia y arranque: una peticion de voz y una de transcripcion simultaneas como maximo; el servicio esta listo en unos 10 s y la primera conversion de pesos tarda aproximadamente un minuto.

## Comparativa con modelos similares

| Aspecto | Este bundle (1 chip) | `jrymarskiTT/qwen4-35b-a3b-qb2-voice` (4 chips) | Backend de voz de OpenAI (API en la nube) |
|---|---|---|---|
| Funcion | ASR Whisper + TTS Qwen3 en un chip | Los mismos modelos de voz mas un LLM Qwen4 en cuatro chips | Transcripcion y sintesis gestionadas |
| Hardware | 1 chip Blackhole | 4 chips Blackhole | Servicio externo |
| TTS por 80 ms de audio | 58 ms | 42 ms | No disponible |
| ASR por peticion de 30 s | Aproximadamente 2,7 s | Aproximadamente 0,1 s | No disponible |
| Idiomas | Ingles | No disponible en la informacion | Multiples |
| Concurrencia | 1 TTS + 1 ASR | No disponible | Mayor |
| Licencia | Apache-2.0 (motor) | No disponible en la informacion | Propietaria |
| Disponibilidad | Repo publico en Hugging Face | Repo publico en Hugging Face | Comercial |

No se dispone de comparativa con alternativas locales tipo Whisper.cpp o Piper porque la informacion proporcionada no las menciona.

## Limitaciones y advertencias

- Solo ingles: tanto la transcripcion como la sintesis rechazan otros idiomas, segun la limitacion explicita del autor.
- Concurrencia minima: una peticion de voz y una de transcripcion a la vez, lo que descarta su uso como servicio multiusuario de alto trafico.
- ASR lento en un chip: unos 2,7 s por peticion porque la atencion del encoder corre en CPU; en cuatro chips baja a unos 0,1 s. Si la latencia de transcripcion es critica, este no es el despliegue adecuado.
- Ventana fija de 30 s en ASR: cada peticion se procesa como una ventana completa de 30 s, ya que ventanas mas cortas hacian que Whisper perdiera o alterara palabras. Esto penaliza audios cortos y complica audios largos.
- Margen ajustado en TTS: 1,4 veces mas rapido que tiempo real obliga a mantener 0,4 s de audio en buffer para evitar cortes, lo que se traduce en aproximadamente 0,75 s hasta el primer audio.
- Partes del pipeline siguen en CPU (muestreo, constructor de prompt y codec de 12 Hz), por lo que el rendimiento depende tambien del procesador anfitrion.
- Reparto de esfuerzo incompleto: no se han probado tarjetas p150 y el funcionamiento esta verificado solo en KMD 2.11; otras versiones del driver o del firmware podrian romper la ejecucion bare-metal.
- Exclusividad del chip: si otro modelo ya ocupa el dispositivo, el arranque falla con "holds device N"; es necesario planificar la asignacion de chips.
- Licencias: el motor es Apache-2.0, pero la seccion de licencias de los pesos aparece truncada en la model card, por lo que las condiciones exactas de los checkpoints de Whisper y Qwen3-TTS deben verificarse en sus repositorios originales antes de un uso comercial.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, con creacion y actualizacion el mismo dia (2026-12-31); es un artefacto reciente y poco validado por terceros.
- Riesgo de alusiones erroneas en voz: el ASR puede transcribir mal nombres propios o terminos tecnicos, y el TTS puede fallar en texto fuera de dominio; no hay datos de WER ni de MOS publicados para cuantificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/jrymarskiTT/qwen3-tts-whisper-qb2-1chip
- Bundle de voz con cuatro chips: https://huggingface.co/jrymarskiTT/qwen4-35b-a3b-qb2-voice
- Bundle original del engine: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Imagen del flujo de ejecucion (incluida en el repo): `assets/flow.png`
