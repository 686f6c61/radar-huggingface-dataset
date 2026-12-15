# audio-cpp/ACE-Music-V1-Flash-GGUF

## Resumen

ACE Music V1 Flash GGUF es un paquete autocontenido en formato GGUF del modelo ACE Music V1 Flash, desarrollado por ACE-Music y empaquetado por audio-cpp para su uso nativo en el runtime audio.cpp. El modelo resuelve la generacion de musica y canciones a partir de texto: se le describe la musica en un prompt y opcionalmente se le proporcionan letras, y produce audio estereo a 48 kHz con generacion offline o en streaming. Esta orientado a la sintesis musical completa, incluyendo voz cantada, no solo a la generacion de audio ambiental.

Cada fichero GGUF incluye el modelo de lenguaje, el estado de bucle, los codificadores de texto, el transformer de difusion, el decodificador de forma de onda, los tokenizadores y el clasificador de idioma de las letras, de modo que no se necesita un proceso de inferencia en Python ni descargar un VAE por separado. El paquete se ofrece en tres cuantizaciones (Q4_0, Q8_0 y F16) con tamanos de descarga de 4,89 GB, 6,77 GB y 10,30 GB respectivamente. Es relevante ahora porque permite ejecutar un modelo de generacion musical de forma local con aceleracion CUDA y velocidades superiores a tiempo real (hasta 7,43x en Q4_0), algo poco habitual en modelos de esta categoria.

La licencia es `ace-music-v1-flash-community`, una licencia personalizada del modelo base, por lo que su uso comercial queda sujeto a los terminos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multimodal compuesto por modelo de lenguaje, transformer de difusion, codificadores de texto y decodificador de forma de onda |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 (tensores de control y decodificador en mayor precision) |
| Idiomas soportados | No disponible (el paquete incluye un clasificador de idioma de las letras) |
| Licencia | ace-music-v1-flash-community |
| Formato de pesos | GGUF |
| Frecuencia de muestreo de salida | 48 kHz estereo |
| Modos de generacion | Offline y streaming |
| Tamanos de descarga | Q4_0: 4,89 GB; Q8_0: 6,77 GB; F16: 10,30 GB |
| Tamano del repositorio | 44,0 GB |

## Arquitectura y entrenamiento

El paquete GGUF integra varios componentes en un unico fichero: un modelo de lenguaje, un estado de bucle, codificadores de texto, un transformer de difusion, un decodificador de forma de onda, tokenizadores y un clasificador de idioma de las letras. El pipeline es de texto a audio (`text-to-audio`) y genera audio estereo a 48 kHz. El borrador especulativo opcional del proyecto original no esta incluido en el paquete. No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens usados ni si hubo etapas de RLHF o DPO.

El empaquetado esta pensado para el runtime audio.cpp, que permite compilar desde el codigo fuente y ejecutar la generacion mediante la linea de comandos `audiocpp_cli` con la familia `ace_music`. El modelo acepta opciones de peticion como `duration_sec` (duracion en segundos) y `lyrics` (letras), ademas de una semilla (`--seed`) para reproducibilidad. Es destacable que los tensores de control y del decodificador se mantienen en mayor precision incluso en las cuantizaciones Q4_0 y Q8_0, lo que preserva calidad en componentes sensibles.

## Capacidades

- Generacion de musica instrumental a partir de una descripcion textual (caption).
- Generacion de canciones con voz cantada a partir de caption mas letras, respetando el orden de las secciones (verso, estribillo, puente).
- Salida de audio estereo a 48 kHz con generacion offline y en streaming.
- Control de la duracion mediante la opcion `duration_sec`.
- Reproducibilidad mediante semilla (`--seed`).
- Clasificacion del idioma de las letras incluida en el paquete.
- Ejecucion local con backend CUDA y multihilo (`--threads`).
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Generacion de canciones completas con letras: el modelo acepta un caption que describe el estilo y las letras en orden, y produce una cancion con voz cantada, como demuestra el ejemplo "Light Beside the Water" de 90 segundos con guitarra acustica, piano, bajo y bateria.
- Produccion de musica instrumental para fondos: se puede generar un trio de piano de 30 segundos o piezas de jazz relajado con una descripcion textual, util para bandas sonoras de video o podcasts.
- Prototipado rapido de ideas musicales: con velocidades superiores a tiempo real (hasta 7,43x en Q4_0), un compositor puede iterar sobre variaciones de una pieza cambiando el caption o la semilla en segundos.
- Generacion en streaming para aplicaciones interactivas: el modo `--mode streaming` permite generar audio de forma incremental, adecuado para interfaces donde el usuario escucha mientras se produce la pieza.
- Servicios de musica personalizada: con el paquete Q4_0 (4,89 GB de descarga y 6.812 MiB de VRAM pico) se puede desplegar en una GPU de consumo o de gama media para ofrecer generacion musical bajo demanda.
- Investigacion en sintesis musical: el paquete autocontenido, sin dependencias de Python ni VAE externo, facilita reproducir experimentos y comparar cuantizaciones (Q4_0, Q8_0, F16) con la misma semilla y el mismo prompt.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card corresponden a mediciones del port inicial y el autor advierte de que estan desactualizados. Se reproducen a continuacion como referencia.

Commit 5c0720, preset `cuda_perf`:

| Paquete | RTF (por defecto → preset) | Tiempo real (por defecto → preset) | Ganancia de throughput | TTFA (s) | VRAM pico (MiB) |
|---|---|---|---|---|---|
| Q4_0 | 0,1547 → 0,1346 | 6,46x → 7,43x | +15,0% | 3,89 → 3,74 | 6.812 → 6.862 |
| Q8_0 | 0,1730 → 0,1476 | 5,78x → 6,78x | +17,3% | 4,46 → 4,52 | 8.608 → 8.660 |
| F16 | 0,1973 → 0,1753 | 5,07x → 5,70x | +12,5% | 5,40 → 5,59 | 11.974 → 12.028 |

Commit 231079a:

| Implementacion | RTF | Velocidad en tiempo real | TTFA | VRAM pico del proceso |
|---|---|---|---|---|
| Antes de 231079a, Q8_0 | 0,2348 | 4,26x | 5,04 s | 9.850 MiB |
| 231079a, Q8_0 | 0,1692 | 5,91x | 4,44 s | 8.608 MiB |
| 231079a, Q8_0 con memory saver | 0,1961 | 5,10x | 5,21 s | 6.506 MiB |
| Antes de 231079a, Q4_0 | 0,2218 | 4,51x | 4,57 s | 8.054 MiB |
| 231079a, Q4_0 | 0,1547 | 6,46x | 3,89 s | 6.812 MiB |
| 231079a, Q4_0 con memory saver | 0,1844 | 5,42x | 4,84 s | 5.186 MiB |
| 231079a, Q4_0 con cuDNN | 0,1525 | 6,56x | 4,09 s | 7.340 MiB |

No se han publicado resultados de benchmarks de calidad musical (por ejemplo, metricas subjetivas o FAD) en la informacion disponible.

## Requisitos de hardware

- VRAM pico medida en inferencia con CUDA: Q4_0 aproximadamente 6.812 MiB (5.186 MiB con memory saver), Q8_0 aproximadamente 8.608 MiB (6.506 MiB con memory saver), F16 aproximadamente 11.974 MiB.
- Los tamanos de descarga (4,89 GB, 6,77 GB y 10,30 GB) no equivalen a los requisitos de VRAM.
- No se especifican GPU recomendadas concretas en la informacion disponible; las mediciones se hicieron con backend CUDA y el preset `cuda_perf`.
- Q4_0 con memory saver (5.186 MiB) es la configuracion mas ligera documentada, aunque sigue por encima de los 5 GB de VRAM, por lo que no cabe en GPUs de consumo con 4 GB u 8 GB en configuracion por defecto sin recurrir a opciones de ahorro de memoria.
- Opciones de despliegue: runtime audio.cpp compilado desde el codigo fuente, con `audiocpp_cli` y backend CUDA; existen precompilados en la release v0.9.8-mr3-acemusic. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFA entre 3,74 s y 5,59 s segun cuantizacion y preset; velocidad de 5,07x a 7,43x en tiempo real segun configuracion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de generacion musical en la informacion proporcionada, por lo que la comparativa no esta disponible.

## Limitaciones y advertencias

- Los datos de rendimiento de la model card corresponden al port inicial y el propio autor advierte de que estan desactualizados; deben tomarse como referencia orientativa.
- El borrador especulativo opcional del proyecto original no esta incluido en el paquete.
- La licencia `ace-music-v1-flash-community` es una licencia personalizada; el uso comercial queda sujeto a los terminos del fichero LICENSE del modelo base, que no se detallan en la informacion disponible.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion musical, limites de contexto ni idiomas soportados.
- Los requisitos de VRAM superan los 5 GB incluso en la configuracion mas ligera documentada, lo que limita su ejecucion en GPUs de consumo de gama baja.
- El despliegue requiere compilar audio.cpp desde el codigo fuente o usar los precompilados de la release; no hay integracion documentada con runtimes de inferencia estandar como llama.cpp u Ollama.
- El repositorio ocupa 44,0 GB, aunque cada fichero GGUF individual pesa entre 4,89 GB y 10,30 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Licencia del modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/blob/main/LICENSE
- Web oficial de ACE Music: https://acemusic.ai
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Precompilados (release v0.9.8-mr3-acemusic): https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Demo de audio (Q8_0, 90 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-q8.wav
- Demo de audio (F16, 90 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-f16.wav
- Demo de audio (Q4_0, 30 s): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/light-beside-the-water-q4_0-30s.wav
- Demo de audio (trio de piano, Q8_0): https://huggingface.co/audio-cpp/ACE-Music-V1-Flash-GGUF/resolve/main/demos/piano-trio-q8.wav
