# audio-cpp/ACE-Music-V1-Flash-GGUF

## Resumen

ACE Music V1 Flash GGUF es un paquete autocontenido en formato GGUF del modelo ACE Music v1 Flash, un sistema de generacion de musica y canciones a partir de texto (y opcionalmente letra) desarrollado por ACE-Music. La version GGUF la mantiene el proyecto audio.cpp (autor audio-cpp) y esta disenada para ejecutarse de forma nativa en el runtime C++ audio.cpp, sin necesidad de un proceso de inferencia en Python ni de descargar un VAE por separado.

Cada fichero GGUF incluye el modelo de lenguaje, el estado de loop, los codificadores de texto, el transformer de difusion, el decodificador de forma de onda, los tokenizadores y el clasificador de idioma de la letra. La salida es audio estereo a 48 kHz, con generacion tanto offline como en streaming. El paquete esta disponible en tres cuantizaciones (Q4_0, Q8_0 y F16) y ofrece un rendimiento en tiempo real de entre 5,7x y 7,4x segun la cuantizacion y el preset, con un TTFA de entre 3,7 y 5,6 segundos.

El modelo es relevante ahora porque demuestra que la generacion musical de alta fidelidad puede ejecutarse de forma local y autocontenida mediante un runtime C++ ligero, con requisitos de VRAM que van desde unos 5,2 GiB (Q4_0 con memory saver) hasta unos 12 GiB (F16), lo que lo hace accesible en GPUs de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete combina LLM, transformer de difusion y decodificador de forma de onda) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 |
| Idiomas soportados | No disponible (incluye clasificador de idioma de la letra) |
| Licencia | ace-music-v1-flash-community (license: other) |
| Formato de pesos | GGUF (autocontenido, libreria audio.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ACE Music v1 Flash ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card del paquete GGUF indica que cada fichero integra varios componentes: un modelo de lenguaje, un estado de loop, codificadores de texto, un transformer de difusion, un decodificador de forma de onda, tokenizadores y un clasificador de idioma de la letra. Esta composicion sugiere un pipeline de generacion de audio basado en difusion condicionada por texto y letra, aunque no se especifican los detalles arquitectonicos de cada submodulo.

Un detalle tecnico destacable es que el paquete no incluye el "speculative drafter" opcional del modelo original (upstream), por lo que no se aprovecha la decodificacion especulativa. Todos los paquetes conservan mayor precision en tensores seleccionados de control y decodificador. La model card menciona un preset `cuda_perf` que, pese a su nombre, puede mejorar el rendimiento tambien en otros backends.

## Capacidades

- Generacion de musica instrumental a partir de una descripcion textual (caption).
- Generacion de canciones con letra: admite letra en texto y la canta en orden, con secciones de verso, estribillo y puente.
- Salida de audio estereo a 48 kHz.
- Generacion offline y en streaming.
- Control de duracion mediante el parametro `duration_sec`.
- Reproducibilidad mediante semilla (`seed`).
- Clasificador de idioma de la letra incluido en el paquete.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- **Generacion de canciones completas con letra**: el modelo puede producir canciones de 30 a 90 segundos cantando una letra proporcionada, con secciones de verso, estribillo y puente, como demuestran los ejemplos de "Light Beside the Water". Es adecuado para prototipado musical rapido sin infraestructura en la nube.
- **Produccion de musica instrumental para video o podcasts**: con una caption descriptiva (por ejemplo, "piano trio con contrabajo y bateria con escobillas, jazz relajado") se obtienen pistas instrumentales de duracion controlada mediante `duration_sec`, utiles como fondos musicales.
- **Generacion en streaming para aplicaciones interactivas**: la salida en streaming con un TTFA de 3,7-5,6 segundos permite empezar a reproducir audio antes de completar la generacion, adecuado para demos en vivo o interfaces de creacion musical.
- **Ejecucion local en estaciones de trabajo con GPU de consumo**: con Q4_0 y el modo memory saver el pico de VRAM baja a unos 5,2 GiB, lo que permite ejecutar el modelo en GPUs de gama alta para consumo (por ejemplo, RTX 4090 de 24 GB) sin depender de servicios externos.
- **Prototipado de bandas sonoras y jingles**: el control de duracion y la semilla permiten iterar rapidamente sobre variaciones de una misma idea musical, comparando cuantizaciones (Q4_0 frente a Q8_0/F16) segun la calidad requerida.
- **Integracion en pipelines de audio.cpp**: al ser un GGUF autocontenido con la CLI `audiocpp_cli`, puede integrarse en scripts y flujos de automatizacion en C++ para generar lotes de pistas musicales de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad musical (tipo MMLU, HumanEval o GSM8K no aplican a este tipo de modelo) en la informacion disponible. Si se publican metricas de rendimiento de inferencia del paquete GGUF en audio.cpp (commit 5c0720, preset `cuda_perf`):

| Paquete | RTF (default → preset) | Velocidad en tiempo real | Ganancia | TTFA (s) | VRAM pico (MiB) |
|---|---|---|---|---|---|
| Q4_0 | 0,1547 → 0,1346 | 6,46x → 7,43x | +15,0 % | 3,89 → 3,74 | 6.812 → 6.862 |
| Q8_0 | 0,1730 → 0,1476 | 5,78x → 6,78x | +17,3 % | 4,46 → 4,52 | 8.608 → 8.660 |
| F16 | 0,1973 → 0,1753 | 5,07x → 5,70x | +12,5 % | 5,40 → 5,59 | 11.974 → 12.028 |

Metricas adicionales del commit 231079a (Q8_0 y Q4_0, con y sin memory saver y cuDNN):

| Implementacion | RTF | Velocidad en tiempo real | TTFA | VRAM pico (MiB) |
|---|---|---|---|---|
| Q8_0 (antes de 231079a) | 0,2348 | 4,26x | 5,04 s | 9.850 |
| Q8_0 (231079a) | 0,1692 | 5,91x | 4,44 s | 8.608 |
| Q8_0 (231079a, memory saver) | 0,1961 | 5,10x | 5,21 s | 6.506 |
| Q4_0 (antes de 231079a) | 0,2218 | 4,51x | 4,57 s | 8.054 |
| Q4_0 (231079a) | 0,1547 | 6,46x | 3,89 s | 6.812 |
| Q4_0 (231079a, memory saver) | 0,1844 | 5,42x | 4,84 s | 5.186 |
| Q4_0 (231079a, cuDNN) | 0,1525 | 6,56x | 4,09 s | 7.340 |

## Requisitos de hardware

- **VRAM estimada para inferencia** (pico de proceso medido en la model card): Q4_0 entre 5.186 MiB (memory saver) y 6.862 MiB (preset `cuda_perf`); Q8_0 entre 6.506 MiB (memory saver) y 8.660 MiB; F16 entre 11.974 y 12.028 MiB.
- **GPU recomendadas**: los datos de la model card se obtuvieron con backend CUDA (no se especifica el modelo de GPU). Por los requisitos de VRAM, F16 requiere GPUs de 16 GB o mas (RTX 4080/4090, A100, H100); Q8_0 cabe en GPUs de 12 GB o mas; Q4_0 con memory saver cabe en GPUs de 8 GB o mas.
- **Cabe en GPU de consumo**: si, Q4_0 y Q8_0 caben en RTX 4090 (24 GB) con holgura; Q4_0 en modo memory saver puede caber en GPUs de 8-12 GB.
- **Opciones de despliegue**: runtime nativo audio.cpp (CLI `audiocpp_cli`), con backends CUDA y otros; hay prebuilts publicados en el release v0.9.8-mr3-acemusic del repositorio de audio.cpp. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: TTFA de 3,74-5,59 segundos segun cuantizacion; velocidad de generacion entre 5,70x y 7,43x en tiempo real (RTF de 0,1346 a 0,1753) con el preset `cuda_perf`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es ACE-Music/ACE-Music-V1-Flash, del que esta version GGUF es una cuantizacion; no se han facilitado metricas de calidad ni especificaciones de otros sistemas de generacion musical texto-a-audio para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music V1 Flash GGUF (este) | No disponible | No disponible | 5,7x-7,4x tiempo real, TTFA 3,7-5,6 s | ace-music-v1-flash-community | Hugging Face, audio.cpp |
| ACE Music V1 Flash (base) | No disponible | No disponible | No disponible | ace-music-v1-flash-community | Hugging Face |
| Alternativas de generacion musical texto-a-audio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Licencia**: la licencia `ace-music-v1-flash-community` es de tipo "other"; no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el enlace de licencia antes de usar el modelo en produccion.
- **Calidad y sesgos**: no hay evaluaciones publicadas de sesgos, calidad musical subjetiva ni riesgo de alucinacion (en el sentido de letras o estructuras no solicitadas).
- **Idiomas**: no se especifican los idiomas soportados para la letra; el paquete incluye un clasificador de idioma, pero no se documenta la cobertura.
- **Contexto y duracion**: no se indica la longitud maxima de contexto ni la duracion maxima de audio generable; los ejemplos publicados son de 30 y 90 segundos.
- **Dependencia del runtime**: el paquete esta disenado para audio.cpp; no se documenta compatibilidad con otros runtimes (llama.cpp, vLLM, etc.). El preset `cuda_perf` esta recomendado incluso sin CUDA, pero su efecto en otros backends no se cuantifica.
- **Sin decodificacion especulativa**: el speculative drafter opcional del modelo original no esta incluido, por lo que no se aprovecha esa optimizacion.
- **Tamanos de descarga frente a VRAM**: los tamanos de fichero (4,89 GB Q4_0, 6,77 GB Q8_0, 10,30 GB F16) no equivalen a los requisitos de RAM/VRAM; deben consultarse las cifras de pico de VRAM de la tabla de rendimiento.
- **Repositorio de gran tamano**: el repo ocupa 87,9 GB, lo que puede complicar la descarga completa; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Licencia: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Sitio del modelo: https://acemusic.ai
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Prebuilts: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Demo WAV Q8_0: https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-q8.wav
- Demo WAV F16: https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-f16.wav
- Demo WAV Q4_0 (30 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-q4_0-30s.wav
- Demo WAV piano trio: https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/piano-trio-q8.wav
