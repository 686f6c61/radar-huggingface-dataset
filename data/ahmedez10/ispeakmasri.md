# ahmedez10/IspeakMasri

## Resumen

IspeakMasri es una aplicación de estudio de texto a voz (TTS) y clonación de voz en árabe egipcio, construida sobre el modelo Chatterbox Multilingual TTS (`ChatterboxMultilingualTTS`). No es un modelo de lenguajes entrenado desde cero, sino un proyecto de despliegue que empaqueta los pesos de Chatterbox junto con un backend FastAPI, una interfaz web RTL y una capa de preprocesado y postprocesado de audio orientada específicamente al dialecto egipcio. Lo publica el usuario ahmedez10 en Hugging Face con licencia MIT.

El problema que resuelve es la generación de voz en árabe egipcio con clonación zero-shot: permite subir una muestra de audio, grabar desde el micrófono o usar una voz por defecto, y sintetizar habla con la identidad del hablante de referencia. Incluye calibración automática de parámetros por voz, generación best-of-N con puntuación heurística de calidad y una tubería de audio que remuestrea a 24 kHz, recorta silencios y normaliza a -3 dBFS.

Es relevante porque ejecuta todo en local y sin conexión a partir del directorio `checkpoint/` (con `HF_HUB_OFFLINE=1` por defecto), lo que facilita el despliegue en entornos sin acceso a la red. El repositorio en Hugging Face ocupa 0.0 GB, por lo que los pesos no están alojados allí y deben obtenerse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS: encoder de voz + tokenizador de grafemas + T3 (backbone Llama) + S3Gen (flow-matching + vocoder HiFi-GAN) |
| Parametros totales | no disponible (pesos locales de aproximadamente 3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; límite de generación de 300 caracteres por petición en `/api/generate`, troceado por frases de hasta 120 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe egipcio (tokenizador multilingüe con `language_id="ar"`); resto de idiomas de Chatterbox Multilingual no detallados |
| Licencia | MIT |
| Formato de pesos | `t3_mtl23ls_v2.safetensors`, `ve.pt`, `s3gen.pt`, `conds.pt`, `grapheme_mtl_merged_expanded_v1.json` |

## Arquitectura y entrenamiento

La síntesis se implementa en `src/chatterbox/mtl_tts.py` mediante la clase `ChatterboxMultilingualTTS`, que carga cinco componentes desde `checkpoint/`. El encoder de voz (`ve.pt`) extrae un embedding de identidad del hablante a partir de audio de referencia a 16 kHz. El tokenizador (`grapheme_mtl_merged_expanded_v1.json`) normaliza y tokeniza texto árabe con `language_id="ar"`. El módulo T3 (`t3_mtl23ls_v2.safetensors`) es un transformer con backbone Llama que predice tokens discretos de habla S3 token a token. S3Gen (`s3gen.pt`) combina flow-matching con un vocoder HiFi-GAN para convertir tokens de habla y prompt en audio a 24 kHz. `conds.pt` aporta condicionales precomputados de hablante y prompt como respaldo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las innovaciones destacables del proyecto son de ingeniería de inferencia: detección automática de género por estimación de F0 mediante autocorrelación (`detect_voice_gender()`), calibración de voz con 6 sondas de parámetros sobre una frase egipcia, generación best-of-N con 2, 3, 5 o 7 candidatos y jitter de parámetros puntuados por heurísticas de señal (ratio de silencio, suavidad RMS, duración, clipping, calidad espectral), y valores de muestreo por defecto con `repetition_penalty=2.5` y `min_p=0.02`.

## Capacidades

- Síntesis de voz (TTS) en árabe egipcio con salida a 24 kHz.
- Clonación de voz zero-shot a partir de una muestra WAV, arrastrando un archivo, grabando desde el micrófono o usando la voz por defecto `female_voice.wav`.
- Detección automática de género del hablante y aplicación de presets de parámetros ajustados a `female`, `male` o `unknown`.
- Calibración automática de voz mediante el endpoint `/api/calibrate-voice`.
- Generación best-of-N con puntuación y ranking automático de candidatos mediante `/api/generate-best`.
- Preprocesado de referencia: remuestreo a 24 kHz, selección del segmento vocalizado de 8 s con mayor energía y normalización de pico a -3 dBFS.
- Troceado de texto por puntuación árabe (`. ! ? ؟ ،`) y unión con crossfade de 25 ms.
- Postprocesado de audio: filtro paso alto de 80 Hz, recorte de silencios inicial y final, y normalización de pico a -3 dBFS.
- Reproductor interactivo con forma de onda de 80 barras, búsqueda por clic, resaltado tipo karaoke palabra a palabra, velocidades de 0.75x, 1x y 1.25x, y descarga en WAV.
- Persistencia local de las últimas 5 tomas en IndexedDB del navegador (`ispeakmasri_db`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de la referencia de voz, ni razonamiento multi-paso.

## Casos de uso

- Doblaje de contenido en árabe egipcio: clonar la voz de un locutor a partir de una muestra y generar narraciones nuevas manteniendo su timbre, útil para vídeos y audiolibros.
- Atención al cliente con voz personalizada: el endpoint `/api/generate` permite sintetizar respuestas de hasta 300 caracteres con una voz corporativa concreta, y el troceado por frases mantiene una cadencia estable en mensajes más largos.
- Accesibilidad y lectura de texto: la interfaz RTL y el reproductor con velocidad ajustable (0.75x, 1x, 1.25x) facilitan la escucha de documentos en árabe egipcio para personas con dificultades de lectura.
- Generación de voces para prototipos de asistentes conversacionales: la calibración automática de parámetros por voz reduce el ajuste manual al integrar una voz nueva en un flujo de desarrollo.
- Producción de audio sin conexión: con `HF_HUB_OFFLINE=1` y los pesos en `checkpoint/`, el sistema funciona en máquinas aisladas de red, adecuado para entornos con requisitos de privacidad.
- Selección de la mejor toma en producción: `/api/generate-best` con 5 o 7 candidatos y puntuación heurística permite elegir automáticamente la toma de mayor calidad sin revisión manual.
- Investigación sobre TTS dialectal: el proyecto sirve como base reproducible para experimentar con Chatterbox Multilingual TTS en árabe egipcio y comparar configuraciones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos locales ocupan aproximadamente 3 GB, por lo que se requiere al menos esa cantidad de memoria más el overhead de activaciones y del vocoder.
- GPU recomendadas: no disponible. El proyecto incluye un script `test cuda.py` para verificar la disponibilidad de CUDA con PyTorch.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el tamaño de pesos de aproximadamente 3 GB sugiere que puede caber en GPU de consumo con 8 GB o más, pero no se aporta dato verificado.
- Opciones de despliegue: servidor FastAPI propio (`python app.py`) escuchando en el puerto 7860, con PyTorch y torchaudio (build CUDA 12.4 como ejemplo en la documentación). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Entorno: Python 3.10 a 3.12, instalación mediante `requirements.txt`, ejecución offline desde `checkpoint/`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IspeakMasri (Chatterbox Multilingual TTS) | TTS con clonación de voz | no disponible (pesos ~3 GB) | no aplica (límite de 300 caracteres por petición) | MIT | Hugging Face (repo sin pesos) y despliegue local |
| Chatterbox Multilingual TTS | TTS multilingüe base | no disponible | no aplica | no disponible | modelo base sobre el que se construye el proyecto |
| Alternativas TTS open source (p. ej. XTTS, Bark) | TTS con clonación | no disponible | no aplica | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face ocupa 0.0 GB: los pesos no están incluidos y deben obtenerse por separado en el directorio `checkpoint/` (aproximadamente 3 GB).
- El límite de 300 caracteres por petición en `/api/generate` obliga a trocear textos largos; el troceado automático por frases de hasta 120 caracteres mitiga el problema pero no lo elimina.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento fuera del árabe egipcio.
- Riesgo de alucinación y de artefactos de audio: la documentación menciona el uso de `repetition_penalty=2.5` y `min_p=0.02` para reducir bucles, lo que indica que el modelo base puede producir repeticiones sin esos ajustes.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad); la licencia MIT no impone restricciones específicas de uso responsable, por lo que la responsabilidad recae en el desplegador.
- La detección de género es heurística (estimación de F0 por autocorrelación) y puede fallar en voces atípicas, lo que afecta a los presets aplicados.
- La puntuación de calidad en best-of-N se basa en heurísticas de señal, no en una evaluación perceptual, por lo que la toma mejor puntuada no necesariamente es la mejor percibida.
- No se documentan requisitos mínimos de hardware verificados ni métricas de latencia.
- El proyecto se actualizó por última vez el 2026-12-13 y tiene 14 descargas y 1 like, lo que indica un nivel de validación comunitario muy bajo.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedez10/IspeakMasri
- Documentación de PyTorch para builds CUDA: https://pytorch.org/get-started/locally/
- Repositorio local del proyecto: `app.py`, `static/index.html`, `src/chatterbox/mtl_tts.py`, `TUTORIAL.md`, `requirements.txt`, `test cuda.py` (referenciados en la model card, sin URL pública adicional)
