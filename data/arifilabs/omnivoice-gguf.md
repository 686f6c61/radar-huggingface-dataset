# ArifiLabs/OmniVoice-GGUF

## Resumen

OmniVoice-GGUF es la distribucion en formato GGUF de OmniVoice, un modelo de sintesis de voz (text-to-speech) de 613 millones de parametros desarrollado originalmente por k2-fsa (Next-Gen Kaldi) y convertido a GGUF por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp`. Emplea una arquitectura no autoregresiva de difusion enmascarada (masked diffusion) y cubre mas de 600 idiomas, con soporte de clonacion de voz, Voice Design sin audio de referencia y eventos inline como `[sigh]`.

Su relevancia practica radica en que permite sintetizar voz multilingue en CPU/GPU de consumo con cuantizaciones Q5_0 (413,5 MiB) y Q8_0 (626,6 MiB), alcanzando 4,52x tiempo real en Vulkan con unos 308 MiB de VRAM activa y una latencia de primer audio de 436 ms. Ademas, la model card advierte de que `llama-voice.cpp` sera sustituido por el nuevo motor Vulkan llamado Sada, por lo que este repositorio quedara como archivo historico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autoregresivo de difusion enmascarada (masked diffusion) |
| Parametros totales | 612.577.280 (~613 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0 (413,5 MiB) y Q8_0 (626,6 MiB) |
| Idiomas soportados | 600+ en el modelo original; la model card enumera en, ar, ro, bs, hr, sr, fr, de, es, it, pl, pt, zh, ja, ko entre los demostrados |
| Licencia | Apache-2.0 (pesos); el vocoder HiggsDAC asociado usa Boson Higgs Audio 2 Community License; runtime y scripts de Arifi Labs bajo MITNC-1.0 |
| Formato de pesos | GGUF (C++20 / ggml-vulkan) |

## Arquitectura y entrenamiento

OmniVoice es un modelo TTS no autoregresivo basado en difusion enmascarada: en lugar de generar tokens de audio secuencialmente, predice de forma iterativa las regiones enmascaradas de la secuencia de codigos de audio, lo que permite generar frases completas con menor latencia que los modelos autoregresivos. El modelo base pesa 613 M de parametros e incluye cabeceras de audio que, en la cuantizacion Q5_0, se mantienen bloqueadas en Q8_0 para preservar calidad. La sintesis requiere un vocoder companion, `higgs-dac-decoder-f16.gguf` (42,7 MiB), de ArifiLabs/Higgs-Audio-V2-Codec-GGUF.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Entre las innovaciones destacadas por el autor de la cuantizacion figuran el Voice Design sin referencia (descripcion textual del timbre, edad, acento y tono), el modo Auto-Voice nativo por idioma, la emision de eventos inline como `[sigh]` y una implementacion en C++20 sobre `ggml-vulkan` con 4,52x tiempo real y 436 ms de tiempo hasta el primer audio en la primera clausula.

## Capacidades

- Sintesis de voz multilingue con cobertura declarada de mas de 600 idiomas en el modelo original; la model card incluye muestras verificadas en frances, bosnio, serbio (cirilico), arabe y rumano, ademas de listar ingles, espanol, aleman, italiano, polaco, portugues, chino, japones y coreano.
- Clonacion de voz (voice cloning) a partir de ficheros `.voice` de referencia.
- Voice Design sin audio de referencia: permite describir la voz con atributos como genero, edad, tono y acento (por ejemplo, `male, elderly` o `female, middle-aged, moderate pitch, american accent`).
- Modo Auto-Voice nativo por idioma, sin referencia externa.
- Emision de eventos paralinguisticos inline, como `[sigh]`.
- Generacion rapida: 4,52x tiempo real en Vulkan y 436 ms de TTFA para la primera clausula.
- Ejecucion sin Python mediante el CLI `llama-voice-cli` con descarga integrada del paquete (`--download omnivoice-pack`).
- No se mencionan capacidades de razonamiento, codigo, vision, tool calling ni agentes; es un modelo exclusivamente TTS.

## Casos de uso

- Sintesis de voz multilingue en local: desplegar `omnivoice-q5_0.gguf` con `llama-voice-cli --omnivoice ... --dac ... --voice auto --text "..."` para generar audio en cualquiera de los idiomas soportados sin depender de APIs en la nube y con unos 308 MiB de VRAM activa.
- Clonacion de voz para audiolibros o narracion: usar un fichero `.voice` con la voz del narrador para mantener consistencia de timbre a lo largo de capitulos, gracias al modo de clonacion del modelo y a su generacion a 4,52x tiempo real.
- Voice Design para prototipado de personajes: describir textualmente la voz (edad, genero, tono, acento) para generar locuciones de personajes sin necesidad de grabar referencias, util en videojuegos, doblaje o podcasts.
- Atencion al cliente y avisos por voz: integrar el CLI en un backend para sintetizar respuestas en varios idiomas con Auto-Voice nativo, aprovechando la baja latencia (436 ms de TTFA) para respuestas conversacionales.
- Accesibilidad y lectura de contenido: convertir articulos, notificaciones o correos en audio para usuarios con discapacidad visual, ejecutando el modelo en hardware de consumo (por ejemplo, un mini-PC con Vulkan) sin GPU dedicada de gama alta.
- Generacion de audio para pruebas y QA: sustituir locuciones grabadas por sintesis en pipelines de CI, usando los checksums SHA-256 publicados para verificar la integridad de los GGUF descargados.
- Demos interactivas y showcases: emplear el espacio ArifiLabs/llama-voice-showcase o el comparador web para evaluar calidad frente a otros 25 modelos antes de integrar el modelo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento aportados son de inferencia y calidad perceptual:

| Metrica | Valor |
|---|---|
| Velocidad (Vulkan, Q5_0) | 4,52x tiempo real |
| TTFA primera clausula | 436 ms |
| TTFA en reposo (v0.7.3) | 723 ms (3,6x RT) |
| Stall en carga | 0,0 ms (3,5x RT; 0,0 ms con LLM de 6K) |
| VRAM activa | ~308 MiB |
| DNSMOS OVRL (muestras) | 3,15 (serbio) a 3,52 (voz masculina mayor con `[sigh]`) |
| Voicing en muestra whisper | 19,5% |

## Requisitos de hardware

- VRAM activa estimada: ~308 MiB en el ejemplo verificado con Q5_0 y vocoder F16 HiggsDAC (42,7 MiB).
- Tamano en disco: 413,5 MiB (Q5_0) o 626,6 MiB (Q8_0), mas el vocoder de 42,7 MiB; el repositorio completo ocupa 1,1 GB.
- GPU: funciona en hardware de consumo con Vulkan; el ejemplo de la model card se ejecuto en un SER7 con Vulkan. No se especifican modelos de GPU concretos como A100, H100 o RTX 4090.
- Cabe en cualquier GPU de consumo con soporte Vulkan y en CPU via `ggml-vulkan` (no se detalla el rendimiento en CPU pura).
- Opciones de despliegue: `llama-voice-cli` de ArifiLabs/llama-voice.cpp v0.7.3 (C++20, ggml-vulkan), con descarga integrada (`--download omnivoice-pack`). No se mencionan vLLM, Ollama, llama.cpp ni TGI para este modelo.
- Latencia y throughput: 436 ms de TTFA y 4,52x tiempo real en Vulkan; 723 ms de TTFA en reposo con 3,6x RT segun la verificacion en v0.7.3.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OmniVoice-GGUF (este) | ~613 M | 600+ (original) | Apache-2.0 (pesos) | GGUF | Clonacion multilingue, Voice Design, 4,52x RT |
| k2-fsa/OmniVoice | ~613 M | 600+ | Apache-2.0 | Pesos originales | Modelo base sin cuantizar |
| Breeze-TTS-2-GGUF | No disponible | No disponible | No disponible | GGUF | Recomendado por el autor para actuacion teatral en ingles con cues `(laugh)`/`(sigh)` |
| HiggsDAC vocoder (ArifiLabs) | No disponible | No aplica | Boson Higgs Audio 2 Community License | GGUF | Componente obligatorio de decodificacion de audio |

No se dispone de datos comparativos de parametros, contexto ni rendimiento para Breeze-TTS-2-GGUF ni para el vocoder.

## Limitaciones y advertencias

- Requiere obligatoriamente el vocoder `higgs-dac-decoder-f16.gguf` de 42,7 MiB; sin el no hay sintesis.
- La model card anuncia que `llama-voice.cpp` sera reemplazado por el nuevo motor Sada (Vulkan, clean-room) y que este repositorio quedara como archivo historico; conviene planificar la migracion.
- La licencia de los pesos OmniVoice es Apache-2.0, pero el vocoder asociado usa la Boson Higgs Audio 2 Community License, con condiciones propias que deben revisarse para uso comercial.
- El runtime y los scripts de conversion de Arifi Labs usan MITNC-1.0, una licencia no estandar que debe verificarse.
- Riesgo de alucinacion o artefactos de audio en cuantizaciones bajas: la Q5_0 mantiene cabeceras de audio en Q8_0, pero Q8_0 se ofrece como referencia cercana a FP16.
- La cobertura de 600+ idiomas procede del modelo base; la model card solo demuestra un subconjunto (en, ar, ro, bs, hr, sr, fr, de, es, it, pl, pt, zh, ja, ko). La calidad por idioma no esta documentada de forma uniforme.
- Los valores DNSMOS reportados (3,15-3,52) indican calidad buena pero no excelente en algunos idiomas, como el serbio.
- No se documentan sesgos de voz, genero o acento, ni limites de contexto en la informacion disponible.
- No se mencionan benchmarks academicos ni comparaciones formales de calidad con modelos de referencia.
- La licencia permite uso comercial de los pesos, pero la clonacion de voz plantea riesgos legales y eticos (suplantacion, derechos de imagen) que no cubre la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- Modelo original: https://huggingface.co/k2-fsa/OmniVoice
- Vocoder HiggsDAC: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Showcase interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de voice GGUFs de ArifiLabs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
