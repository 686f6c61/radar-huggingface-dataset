# gitmodelmujtaba/kokoro-grounded-documentary

## Resumen

Kokoro Grounded Documentary v2.0 es un paquete de sintesis de voz (text-to-speech) en espanol no, en ingles, publicado por el usuario gitmodelmujtaba en Hugging Face. No es un modelo entrenado desde cero, sino un pipeline de narracion listo para produccion que envuelve el modelo acustico Kokoro-82M en formato ONNX (310 MB) junto con un banco de embeddings de voz (`voices-v1.0.bin`, 27 MB) y un vector de estilo pre-mezclado en float32 (`grounded_documentary.npy`, forma 510 x 1 x 256, 510 KB). El resultado es una voz baritono britanica (RP) pensada para documentales de larga duracion, contenido filosofico, clinico y regulatorio.

El valor anadido del repositorio no reside en la arquitectura del modelo base, sino en el post-procesado: una mezcla ponderada de tres voces (0.60 bm_george + 0.25 bm_lewis + 0.15 bm_daniel), un ritmo contemplativo con pausas calibradas (0.30 s entre clausulas, 0.65 s entre frases, 1.05 s entre parrafos), un lexico fonetico vedico y sanscrito para evitar pronunciaciones anglicanizadas, y una cadena de mastering broadcast EBU R128 a -16 LUFS con limitador a -1.5 dBTP. Es relevante para desarrolladores que necesitan generar voiceover de calidad broadcast de forma totalmente local, sin depender de APIs de terceros, y con cumplimiento de loudness de YouTube y podcast desde el primer render.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo acustico TTS en ONNX; arquitectura interna no detallada en la model card) |
| Parametros totales | 82 millones (segun el nombre del modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por fragmentos; la model card no especifica limite de caracteres ni tokens) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (lang="en-gb" en el ejemplo; tag de idioma: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`kokoro-v1.0.onnx`), banco de voces binario (`voices-v1.0.bin`), vector de estilo NumPy (`grounded_documentary.npy`) |
| Tamano del repositorio | 0.4 GB |
| Pipeline | text-to-speech |
| Frecuencia de muestreo | no disponible |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: reutiliza los pesos de Kokoro-82M en formato ONNX (310 MB) y el banco completo de embeddings de hablante de Kokoro v1.0 (27 MB). La innovacion esta en la capa de estilo y post-procesado. El vector `grounded_documentary.npy` es una mezcla lineal en float32 de tres embeddings de voz con pesos 0.60, 0.25 y 0.15, con forma (510, 1, 256), que se pasa directamente al metodo `create` de `kokoro-onnx` en lugar de un nombre de voz.

El pipeline de narracion (`narrator.py`) aplica una cadencia contemplativa con velocidad 0.91 y pausas escalonadas por clausula, frase y parrafo. El lexico fonetico (`pronunciation.py`) contiene entradas para terminos sanscritos y vedicos como Rsis, Rig Veda, Nasadiya Sukta, Yajnavalkya, Rta, Brahman, Atman y Ekam Sat, con el objetivo de eliminar pronunciaciones anglicanizadas. El mastering broadcast se implementa con FFmpeg: filtro paso alto a 75 Hz, realce de +3.2 dB a 180 Hz, atenuacion de -1.8 dB a 480 Hz, realce de +1.2 dB a 3.2 kHz, atenuacion de -3.0 dB a 7.2 kHz, paso bajo a 11 kHz, de-esser, compresor con rodilla suave y `loudnorm` a -16 LUFS con techo de -1.5 dBTP y LRA de 9. No se documenta RLHF, DPO ni datos de entrenamiento del modelo base.

## Capacidades

- Sintesis de voz en ingles britanico (en-gb) con timbre baritono RP.
- Generacion de voiceover de formato largo con pausas configurables entre clausulas, frases y parrafos.
- Pronunciacion controlada de terminos sanscritos y vedicos mediante lexico fonetico propio.
- Mastering de audio integrado a estandares de broadcast (EBU R128, -16 LUFS, -1.5 dBTP).
- Inferencia 100% local via `kokoro-onnx` en Python, sin llamadas a APIs externas.
- Control de velocidad de habla (parametro `speed`, valor por defecto 0.91 en este perfil).
- Exportacion a WAV y, tras mastering con FFmpeg, a MP3 a 192 kbps.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso: es un modelo exclusivamente TTS.

## Casos de uso

- Voiceover de documentales: el pipeline genera narracion con cadencia pausada (0.65 s entre frases, 1.05 s entre parrafos) y mastering a -16 LUFS, listo para subir a YouTube sin retoques adicionales de audio.
- Podcasts narrativos de formato largo: la voz baritono britanica y el control de velocidad permiten producir episodios completos de forma local, sin coste por caracter y sin depender de servicios cloud.
- Contenido filosofico y religioso comparado: el lexico fonetico evita errores de pronunciacion en terminos como Rta, Brahman o Nasadiya Sukta, algo critico en audiolibros y ensayos academicos.
- Narracion clinica o regulatoria: el mastering a -16 LUFS con techo de -1.5 dBTP cumple los requisitos de loudness de plataformas de distribucion y de sistemas de megafonia, lo que facilita su uso en material formativo o institucional.
- Accesibilidad y audiolibros: generacion de versiones en audio de articulos, informes o capitulos en ingles britanico, ejecutandose en local para evitar enviar contenido sensible a terceros.
- Prototipado de locuciones en estudios de doblaje: el vector de estilo pre-mezclado permite generar demos de voz de forma reproducible (mismos pesos, misma salida) antes de pasar a grabacion humana.
- Integracion en pipelines de video automatizados: la API Python (`kokoro.create`) y el comando FFmpeg documentado se pueden encadenar en scripts de CI/CD para renderizar voz sobre plantillas de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo acustico pesa 310 MB en ONNX; con el banco de voces (27 MB) y el vector de estilo (510 KB), el consumo de memoria es inferior a 1 GB, aunque la model card no publica cifras exactas.
- GPU recomendadas: no disponible; el pipeline es compatible con ejecucion en CPU y en GPU, pero no se especifican modelos concretos.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (82M de parametros, 310 MB en disco), aunque no se documenta compatibilidad verificada con tarjetas especificas.
- Opciones de despliegue: `kokoro-onnx` en Python (documentado en la model card); el autor menciona un Space con WebGPU/WASM para el Kokoro Broadcast Studio, pero no se detallan otros servidores de inferencia como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan datos comparativos en la informacion disponible. El repositorio referencia dos modelos del mismo autor (mms-tts-urd-adab-onnx y mms-tts-pan-onnx), pero corresponden a otros idiomas (urdu y punyabi) y no se aportan metricas de rendimiento para comparar. Tampoco se documenta comparacion con otros TTS en ingles como Piper, Coqui XTTS o Bark.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidad multilingue documentada.
- El modelo base Kokoro-82M no ha sido entrenado por el autor del repositorio: las limitaciones de sesgo y alucinacion acustica del modelo original aplican igualmente.
- El lexico fonetico es una lista cerrada de terminos sanscritos y vedicos; fuera de esa lista, la pronunciacion de nombres propios o terminos tecnicos puede ser incorrecta.
- No se documenta el limite de longitud de texto por llamada; la generacion de audio de larga duracion probablemente requiera fragmentar el texto manualmente en parrafos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la licencia del modelo base Kokoro-82M y de los pesos ONNX redistribuidos, ya que la model card no detalla la procedencia exacta de los pesos.
- El mastering a -16 LUFS esta calibrado para YouTube, podcast y broadcast; para otros destinos (cine, radio con otros estandares) sera necesario reajustar la cadena de FFmpeg.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.
- El vector de estilo es un archivo binario pre-mezclado; modificarlo requiere reconstruir la mezcla a partir de los embeddings originales, que no se incluyen en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gitmodelmujtaba/kokoro-grounded-documentary
- Space Kokoro Broadcast Studio: https://huggingface.co/spaces/gitmodelmujtaba/kokoro-broadcast-studio
- Modelo Urdu Adab Baritone ONNX: https://huggingface.co/gitmodelmujtaba/mms-tts-urd-adab-onnx
- Modelo Punjabi VITS ONNX: https://huggingface.co/gitmodelmujtaba/mms-tts-pan-onnx
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
