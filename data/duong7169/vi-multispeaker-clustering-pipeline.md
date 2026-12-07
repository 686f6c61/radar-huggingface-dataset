# duong7169/vi-multispeaker-clustering-pipeline

## Resumen

`vi-multispeaker-clustering-pipeline` es un pipeline de diarización y agrupación de hablantes (speaker clustering) orientado específicamente a audio en vietnamita con múltiples interlocutores. No es un modelo de lenguaje ni un transformer generativo: es un sistema compuesto que encadena detección de actividad de voz (Silero VAD), segmentación de hablantes (pyannote segmentation-3.0), embeddings de voz (ECAPA-vi), agrupación jerárquica aglomerativa (AHC) y un módulo de control de calidad con interfaz web local. Lo publica el usuario `duong7169` en Hugging Face bajo el identificador `duong7169/vi-multispeaker-clustering-pipeline`.

El problema que resuelve es concreto: dado un archivo de audio (WAV 16 kHz mono, o cualquier formato decodificable con ffmpeg) de hasta 1000 segundos, produce una línea temporal de quién habla en cada momento y exporta clips WAV de entre 5 y 15 segundos etiquetados por hablante local (`speaker_XX`), sin afirmar identidad entre distintos vídeos. Está diseñado para ejecutarse en CPU (la model card lo etiqueta como "hướng A, CPU") y para construir datasets de voz vietnamita a partir de conversaciones reales, incluyendo búsqueda y descarga automática de vídeos de YouTube con al menos dos hablantes.

Su relevancia actual es la de una herramienta de ingeniería de datos más que la de un modelo fundacional: automatiza la curación de corpus de voz multihablante en un idioma con poca cobertura de recursos, con un pipeline reproducible por pasos (`scripts/00_setup` a `07_visualize`), informes de benchmark y temporización generados automáticamente, y un bucle de etiquetado humano (`qc_app.py`) que retroalimenta los umbrales del sistema. El repositorio ocupa 0,5 GB y acumula 64 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: Silero VAD + pyannote segmentation-3.0 + embeddings ECAPA-vi + clustering AHC/spectral |
| Parametros totales | no disponible (no es un modelo único; ver componentes) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; ventana de audio de 0 a 1000 s por archivo (configurable) |
| Tipos de cuantizacion | no disponible (los componentes se ejecutan en CPU; no se documentan variantes cuantizadas) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | no disponible (depende de los modelos de terceros: Silero VAD, pyannote seg-3.0, ECAPA-vi) |

## Arquitectura y entrenamiento

El sistema no entrena un modelo propio de extremo a extremo; orquesta componentes preexistentes. La cadena es: Silero VAD para detectar regiones de habla; pyannote `segmentation-3.0` para localizar solapamientos de voz y puntos de cambio de hablante (con un margen de ±0,25 s y votación entre chunks de 10 s); un extractor ECAPA-vi (el mismo modelo del repositorio `voice` del autor) que calcula embeddings sobre ventanas de 1,5 s con salto de 0,75 s restringidas a las zonas de habla sin solapamiento; y un módulo de clustering que agrupa mediante AHC con criterio de parada por similitud coseno por debajo de 0,45, fusiona clústeres pequeños (menos de 15 s de anclaje) en clústeres mayores si la similitud es ≥ 0,50, y asigna el resto de segmentos si la similitud es ≥ 0,35 con margen ≥ 0,08, dejando `unknown` en caso contrario.

La innovación técnica está en la ingeniería del etiquetado y el control de calidad, no en el aprendizaje. Cada segmento se convierte en un "turn" (segmentos del mismo hablante separados solo por silencios de hasta 1 s), se corta en clips de 5 a 15 s que caen íntegramente dentro del turn, y se somete a un filtro de calidad (`vsd/quality.py`) que evalúa SNR, nivel, ancho de banda, clipping, ruido de fondo y golpes. Los clips se clasifican en `reject`, `needs_review` (similitud < 0,55, margen < 0,10, presencia de un segundo hablante detectada por seg-3.0 por encima de 0,4, o SNR desconocida) y `auto_pass`. La model card documenta explícitamente que el 18/11/2026 se eliminaron varias reglas heurísticas (detector de borde `edge_voice`, `voice_outlier`, `soft_change`, `osd_peak`, `unstable_noise`, cambio de hablante por embedding) porque, medidas contra etiquetas humanas, no mejoraban la pureza de los clips. Los umbrales viven en `config.yaml` y son sobreescribibles por línea de comandos con `--set`.

## Capacidades

- Diarización de audio multihablante en vietnamita con línea temporal de turnos y etiquetas locales por vídeo (`speaker_XX`).
- Detección de solapamiento de voz y de puntos de cambio de hablante mediante pyannote `segmentation-3.0`.
- Extracción de embeddings de voz con ECAPA-vi para agrupar hablantes por similitud coseno.
- Segmentación de turnos en clips WAV de 5 a 15 s, con control de pureza por clip.
- Filtrado automático de calidad acústica por segmento (SNR, nivel, ancho de banda, clipping, ruido, golpes).
- Clasificación triestado de clips: `auto_pass`, `needs_review`, `reject`.
- Interfaz web local de control de calidad (`qc_app.py`, `http://127.0.0.1:8765`) para escuchar, etiquetar, anotar, fusionar y separar hablantes, y reejecutar el pipeline aplicando las etiquetas.
- Búsqueda automática de vídeos de conversación con al menos dos hablantes en YouTube (`search.py`), descarga de 1000 s y ejecución del pipeline; extracción desde una URL arbitraria (`extract.py`).
- Exportación a WAV, línea temporal, `clips.csv`, `changes.csv` y registro de QC.
- Generación de informes automáticos de benchmark (`BENCHMARK_REPORT.md`) y de temporización por etapa (`PIPELINE_TIMING_REPORT.md`).
- Ejecución offline con el entorno virtual del repositorio `voice`.
- No soporta tool calling, function calling, agentes ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Construcción de corpus de voz vietnamita multihablante: el pipeline procesa conversaciones de hasta 1000 s, agrupa por hablante local y exporta clips de 5 a 15 s listos para entrenamiento de modelos TTS o ASR, con un filtro de calidad que descarta segmentos con clipping, SNR baja o solapamiento superior al 30 %.
- Curación semiautomática de datasets con revisión humana: los clips marcados como `needs_review` se escuchan en `qc_app.py`, se etiquetan y las decisiones se persisten en `qc/<video_id>.csv`; al reejecutar, `qc_apply.py` aplica las etiquetas y las decisiones por pares de hablantes, de modo que el esfuerzo humano se concentra solo en los casos ambiguos.
- Extracción de diálogo desde YouTube para investigación lingüística: `search.py` lanza consultas, filtra candidatos por reglas y por puntuación de títulos con Claude, descarga 1000 s de los vídeos seleccionados y ejecuta el pipeline, registrando en `data/search/queries.json` y `candidates.json` la eficacia de cada consulta y los motivos de descarte.
- Auditoría de calidad de un pipeline de diarización: los scripts de `experiments/` (`calibrate_ecapa.py`, `ablation.py`, `evaluate_qc.py`, `cluster_compare.py`, `merge_pairs.py`) permiten medir la distribución de similitudes entre hablantes, ablacionar bloques del sistema, comparar AHC contra PCA/kNN/centering y estimar la tasa de error frente a etiquetas manuales.
- Generación de material para anotación de hablantes: la línea temporal y los clips por turno sirven como preanotación para herramientas de anotación externas, reduciendo el coste de etiquetar conversaciones largas.
- Reproducción y evaluación de investigación en diarización en CPU: el repositorio incluye `REPRODUCTION.md`, scripts numerados del 00 al 07, logs por paso y visualizaciones de clustering (`evaluation/visualize_clusters.py` genera `figures/*.png` e `index.html`), lo que permite repetir experimentos sin GPU.
- Prototipado de sistemas de transcripción con separación por hablante: la salida de turnos puede alimentar un ASR posterior para producir transcripciones atribuidas a cada `speaker_XX` dentro de un mismo vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de `BENCHMARK_REPORT.md` (errores por estado con intervalos de confianza por vídeo, motivos y rendimiento) y `PIPELINE_TIMING_REPORT.md` (tiempos por etapa y descarga, generados desde `logs/*.csv`), pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- Inferencia en CPU: el pipeline está diseñado explícitamente para CPU ("hướng A, CPU"); no requiere GPU.
- VRAM estimada: no aplica en la configuración documentada; para los componentes individuales (Silero VAD, pyannote seg-3.0, ECAPA-vi) no se especifican requisitos de VRAM.
- GPU recomendadas: no disponible; no se documenta ejecución en GPU.
- Cabe en GPU de consumo: no disponible; el diseño es CPU-first.
- Opciones de despliegue: ejecución directa con el intérprete del entorno virtual del repositorio `voice` (`..\voice\.venv\Scripts\python.exe run.py ...`), con los modelos en caché de Hugging Face y funcionamiento offline. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de pipeline).
- Latencia y throughput: no disponible en cifras; la model card remite a `experiments/results/timing.md` y a `PIPELINE_TIMING_REPORT.md`, sin valores numéricos en la información proporcionada.
- Almacenamiento: repositorio de 0,5 GB; además requiere espacio para `data/input/`, `outputs/<video_id>/` y `qc/`.

## Comparativa con modelos similares

| Sistema | Tipo | Idioma | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vi-multispeaker-clustering-pipeline | Pipeline de diarización y clustering | Vietnamita | Silero VAD + pyannote seg-3.0 + ECAPA-vi + AHC, CPU | no disponible | Hugging Face (`duong7169/...`) |
| pyannote speaker-diarization-3.x | Pipeline de diarización | Multilingüe | Segmentación + embeddings + clustering | requiere aceptar condiciones en Hugging Face | Hugging Face |
| NeMo (NVIDIA) speaker diarization | Toolkit de diarización | Multilingüe | VAD + embeddings + clustering | Apache 2.0 (mayoritariamente) | GitHub / NGC |
| WhisperX | ASR con diarización | Multilingüe | Whisper + pyannote | MIT / BSD según componentes | GitHub |

La comparativa es cualitativa: no se dispone de cifras de rendimiento comparables en la información proporcionada. La diferencia principal del sistema de `duong7169` es su especialización en vietnamita, su ejecución en CPU y su bucle de control de calidad con etiquetado humano e informes de ablación.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y verificar las licencias de los componentes de terceros (Silero VAD, pyannote segmentation-3.0, ECAPA-vi), que pueden imponer restricciones adicionales.
- Las etiquetas `speaker_XX` son locales a cada vídeo; el sistema no afirma identidad entre vídeos distintos.
- Solo soporta vietnamita (`vi`); no se documenta comportamiento en otros idiomas.
- Ventana de procesamiento por archivo limitada por defecto a 1000 s (`audio.start_s` + `audio.duration_s`), configurable.
- Riesgo de agrupación errónea en conversaciones con voces similares, solapamiento alto o ruido: los umbrales (AHC 0,45; fusión 0,50; asignación 0,35 con margen 0,08) son valores de partida calibrados sobre el corpus del autor y pueden requerir ajuste.
- Los clips con similitud < 0,55, margen < 0,10, segundo hablante detectado > 0,4 o SNR desconocida se marcan como `needs_review`, lo que implica intervención humana; no es un sistema totalmente autónomo.
- La model card reconoce que varias reglas heurísticas fueron retiradas por no mejorar la pureza medida contra etiquetas humanas; el comportamiento puede variar entre versiones.
- Dependencia de YouTube y `yt-dlp` para la captación automática de datos: cambios en la plataforma o en la herramienta pueden romper `search.py` y `extract.py`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier expectativa en ese sentido es un error de categoría.
- No se documentan sesgos específicos; al trabajar con voz, pueden aparecer sesgos de rendimiento según acento, género, edad y calidad de grabación, no cuantificados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/duong7169/vi-multispeaker-clustering-pipeline
- Repositorio `voice` del autor (referenciado como dependencia, entorno virtual y modelo ECAPA-vi): no disponible como URL en la información proporcionada
- pyannote segmentation-3.0: no disponible como URL en la información proporcionada
- Silero VAD: no disponible como URL en la información proporcionada
- `REPORT_pipeline.md`, `REPRODUCTION.md`, `BENCHMARK_REPORT.md`, `PIPELINE_TIMING_REPORT.md`: documentación interna del repositorio, sin URL pública en la información proporcionada
