# ArifiLabs/OmniVoice-GGUF

## Resumen

OmniVoice-GGUF es la version cuantizada en formato GGUF de OmniVoice, un modelo de sintesis de voz (text-to-speech) de 613 millones de parametros desarrollado originalmente por k2-fsa (Next-Gen Kaldi) y empaquetado por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp`. El modelo emplea una arquitectura no autorregresiva de difusion enmascarada (masked-diffusion) y cubre mas de 600 idiomas, con soporte de clonacion de voz, diseno de voz sin referencia (Voice Design) y eventos vocales en linea como `[sigh]`.

La relevancia de esta ficha radica en que permite ejecutar sintesis de voz multilingue de calidad cercana a FP16 en hardware de consumo, sin dependencias de Python y con aceleracion Vulkan. Los GGUFs publicados alcanzan 4,52 veces tiempo real con una latencia de primer audio de 436 ms y unos 308 MiB de VRAM activa, lo que lo convierte en una opcion practica para aplicaciones locales de TTS en escritorio, movil o entornos con GPU integrada.

El repositorio incluye dos cuantizaciones (Q5_0 y Q8_0) y requiere un vocoder complementario (HiggsDAC) distribuido por separado en el mismo ecosistema ArifiLabs. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque el vocoder asociado tiene una licencia distinta que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS no autorregresivo de difusion enmascarada (masked-diffusion) |
| Parametros totales | 612.577.280 (~613M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (413,5 MiB), Q8_0 (626,6 MiB) |
| Idiomas soportados | 600+ idiomas, con soporte explicito para en, ar, ro, bs, hr, sr, fr, de, es, it, pl, pt, zh, ja, ko |
| Licencia | Apache-2.0 (vocoder HiggsDAC bajo Boson Higgs Audio 2 Community License) |
| Formato de pesos | GGUF |
| Libreria / runtime | gguf; llama-voice.cpp (C++20, ggml-vulkan) |
| Modelo base | k2-fsa/OmniVoice |
| Tamano del repo | 1,1 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

OmniVoice emplea una arquitectura no autorregresiva basada en difusion enmascarada (masked-diffusion), una familia distinta de los TTS autorregresivos tipo decoder-only. En lugar de predecir tokens acusticos uno a uno, el modelo genera el audio refinando iterativamente una representacion enmascarada, lo que permite sintesis paralela y reduce la latencia. El modelo base tiene 613 millones de parametros y esta disenado para cubrir mas de 600 idiomas, incluyendo lenguas de bajos recursos como bosnio, serbio o croata.

La cuantizacion la realiza ArifiLabs mediante un script de conversion (`tools/convert_omnivoice_to_gguf.py`) y la implementacion del modelo en `src/models/reverb_tts.cpp` dentro de `llama-voice.cpp`. El paquete requiere un vocoder externo, HiggsDAC (`higgs-dac-decoder-f16.gguf`, 42,7 MiB), que convierte la representacion latente en forma de onda. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz multilingue con cobertura de mas de 600 idiomas, con enfasis en lenguas europeas y de Oriente Medio (frances, arabe, bosnio, serbio, croata, rumano, aleman, espanol, italiano, polaco, portugues, chino, japones, coreano).
- Clonacion de voz a partir de referencias (archivos `.voice`).
- Diseno de voz sin referencia (Voice Design): permite especificar atributos como genero, edad, tono y acento sin audio de referencia.
- Modo Auto-Voice nativo para sintesis sin referencia en varios idiomas.
- Eventos vocales en linea, como `[sigh]` (suspiro) incrustados en el texto.
- Ejecucion nativa sin Python mediante `llama-voice-cli`.
- Aceleracion por GPU via `ggml-vulkan`.

## Casos de uso

- **Locucion multilingue para contenido editorial**: el modelo puede generar narraciones en decenas de idiomas con una sola instalacion, usando Voice Design para fijar estilo y tono sin necesidad de locutores reales, lo que simplifica la produccion de audiolibros o podcasts en varios mercados.
- **Atencion al cliente con voz sintetica en tiempo real**: gracias a sus 4,52x tiempo real y 436 ms de latencia de primer audio, es adecuado para respuestas habladas en agentes conversacionales desplegados en local, sin depender de APIs en la nube.
- **Accesibilidad y lectura de pantalla**: integracion en sistemas operativos o aplicaciones de escritorio para leer contenido en voz alta en multiples idiomas, con la ventaja de que el modelo cabe en unos 308 MiB de VRAM activa.
- **Prototipado de asistentes de voz sin Python**: el runtime `llama-voice-cli` permite generar audio desde linea de comandos en entornos C++ o embebidos, util para demos y validaciones rapidas en dispositivos con Vulkan.
- **Doblaje y localizacion de videos cortos**: la clonacion de voz permite mantener una voz consistente entre idiomas, util para canales de video que publican en varias lenguas.
- **Generacion de avisos y notificaciones habladas en dispositivos IoT**: el bajo consumo de VRAM y la licencia Apache-2.0 facilitan su integracion en firmware o dispositivos de consumo con GPU integrada.
- **Investigacion en TTS multilingue**: al ser una cuantizacion GGUF reproducible con checksums SHA-256 publicados, sirve como base para experimentos de evaluacion de calidad (DNSMOS) y comparativas entre cuantizaciones.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se centran en metricas de inferencia y calidad subjetiva (DNSMOS), no en benchmarks academicos estandar:

| Metrica | Valor |
|---|---|
| Velocidad (Q5_0, Vulkan) | 4,52x tiempo real |
| TTFA (clausula 1) | 436 ms |
| VRAM activa | ~308 MiB |
| DNSMOS OVRL (femenino, US) | 3,39 |
| DNSMOS OVRL (masculino, elderly, con `[sigh]`) | 3,52 |
| DNSMOS OVRL (frances) | 3,46 |
| DNSMOS OVRL (bosnio) | 3,40 |
| DNSMOS OVRL (serbio, cirilico) | 3,15 |
| DNSMOS OVRL (arabe) | 3,41 |
| DNSMOS OVRL (rumano) | 3,45 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de sintesis de voz y no de un modelo de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: ~308 MiB activos en inferencia con Q5_0 segun la model card; el Q8_0 (626,6 MiB) requiere algo mas de memoria pero sigue siendo muy reducido.
- **GPU recomendadas**: el runtime usa `ggml-vulkan`, por lo que funciona en GPUs con soporte Vulkan (AMD, Intel, NVIDIA). En la model card se menciona una generacion nativa en un SER7 con Vulkan0, lo que indica que es viable en iGPU.
- **Cabe en GPU de consumo**: si, con margen amplio; cualquier GPU con al menos 1 GB de VRAM disponible y soporte Vulkan deberia poder ejecutarlo.
- **Opciones de despliegue**: `llama-voice-cli` con `llama-voice.cpp` (C++20, ggml-vulkan); no se mencionan vLLM, llama.cpp estandar, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: 436 ms de TTFA y 4,52x tiempo real en Q5_0 con Vulkan.
- **Vocoder companion**: requiere `higgs-dac-decoder-f16.gguf` (42,7 MiB) del repositorio ArifiLabs/Higgs-Audio-V2-Codec-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVoice-GGUF (este) | ~613M | no disponible | TTS multilingue, 600+ idiomas, Voice Design | Apache-2.0 (modelo); vocoder con licencia propia | GGUF en HF, runtime C++ |
| Breeze-TTS-2-GGUF | no disponible | no disponible | TTS en ingles con cues teatrales `(laugh)`/`(sigh)` | personal/research segun model card | GGUF en HF, mismo ecosistema ArifiLabs |
| k2-fsa/OmniVoice (upstream) | ~613M | no disponible | TTS multilingue original en formato nativo | Apache-2.0 | HF, requiere Python |
| Higgs-Audio-V2-Codec-GGUF | no disponible | no disponible | Vocoder complementario (no es TTS) | Boson Higgs Audio 2 Community License | GGUF en HF |

La comparativa con otros TTS multilingues de codigo abierto (por ejemplo, XTTS, Bark o F5-TTS) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Dependencia del vocoder**: el modelo no genera audio por si solo; requiere `higgs-dac-decoder-f16.gguf`, cuya licencia (Boson Higgs Audio 2 Community License) es distinta de Apache-2.0 y debe revisarse antes de uso comercial.
- **Calidad variable por idioma**: los DNSMOS publicados oscilan entre 3,15 (serbio en cirilico) y 3,52, lo que indica diferencias notables entre lenguas; conviene validar en el idioma objetivo.
- **Riesgo de alucinacion acustica**: como todo TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en textos atipicos, nombres propios o idiomas de bajos recursos.
- **Sesgos**: no se dispone de informacion sobre sesgos de genero, edad o acento en la model card; el Voice Design permite controlar atributos, pero no hay auditoria publicada.
- **Contexto**: no se especifica la longitud maxima de texto por inferencia; el ejemplo de la model card menciona "clausula 1" como unidad de TTFA, pero no un limite duro.
- **Madurez del runtime**: `llama-voice.cpp` es un proyecto de ArifiLabs con pocas descargas (351) y sin likes, lo que sugiere un ecosistema joven y con menor validacion comunitaria que llama.cpp.
- **Formato GGUF y cuantizacion**: Q5_0 se presenta como "sin perdida de calidad", pero no se aportan metricas objetivas que lo respalden mas alla de DNSMOS subjetivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/OmniVoice-GGUF
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Vocoder companion: https://huggingface.co/ArifiLabs/Higgs-Audio-V2-Codec-GGUF
- Runtime C++: https://github.com/ArifiLabs/llama-voice.cpp
- Coleccion de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
