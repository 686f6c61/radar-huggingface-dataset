# coder543/neutts-mini-1-glade

## Resumen
NeuTTS Mini 1 para Glade es una conversión cuantizada del modelo de síntesis de voz NeuTTS Mini 1 de Neuphonic, un TTS que convierte texto en voz de 24 kHz y 1 canal, con soporte multilingüe, clonación de voz y paquetes específicos para Apple Silicon mediante Core AI, Metal y el runtime Glade. Incluye 22 voces predefinidas, síntesis completa y en streaming, eventos temporales por palabra con resolución de 20 ms y posibilidades de acondicionamiento mediante 1 a 8 segundos de audio de referencia con su transcripción. El repositorio pesa unos 0,3 GB; la descarga completa es de 318,9 MB (209,6 MB si solo se piden el modelo y las voces en inglés, sin el diccionario japonés).

La relevancia de esta ficha radica en que es una alternativa local y muy optimizada para TTS de baja latencia —se cita una latencia mediana de 19,65 ms hasta las primeras muestras PCM en un MacBook Pro M5 Max— que conserva el modelo base NeuTTS Mini 1 y añade un empaquetado cuantizado Q8_0, grafos Core AI en FP16 para las etapas de prompt processing, decodificación en CPU, flow matching y referencia, y tablas en FP32.

No se ha realizado entrenamiento adicional en la conversión. El resultado es adecuado para desarrolladores que buscan una experiencia de despliegue sencilla en Apple Silicon (comando `glade models download` y `glade tts`) y que quieren integrar TTS en aplicaciones, pipelines o asistentes, siempre con las limitaciones de la licencia NeuTTS Open License v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NeuTTS Mini 1; empaquetado con Core AI, Metal y decodificador en CPU) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como modelo de texto; se mencionan 1–8 s de audio de referencia para conditioning) |
| Tipos de cuantizacion | Q8_0 en el decodificador Metal; grafos Core AI en FP16; tablas y voces en FP32 |
| Idiomas soportados | inglés, francés, alemán, español, portugués, italiano, chino mandarín, japonés, coreano |
| Licencia | neutts-open-license-1.1 ("other") |
| Formato de pesos | safetensors Q8_0; grafos Core AI; modelos y tablas auxiliares en FP32 (según descripción del autor) |

## Arquitectura y entrenamiento
El modelo base es NeuTTS Mini 1 de Neuphonic, un sistema TTS que sintetiza voz mono a 24 kHz a partir de texto. No se dispone en la información proporcionada de la arquitectura interna del base (tipo transformer, difusión/flow matching, attention, etc.). La conversión de coder543 conserva los códigos y escalas de proyección cuantizados del checkpoint original Q8_0; el decodificador Metal mantiene esos códigos cuantizados y las escalas. Cinco grafos Core AI usan pesos FP16 para: procesamiento de prompt, decodificador en CPU, flow matching, síntesis de waveform y codificación de referencia. Las tablas restantes y las voces predefinidas se guardan en FP32. No hubo entrenamiento adicional.

La normalización de texto, la tokenización y el muestreo los implementa Glade en Swift. La documentación advierte que las pronunciaciones, la expansión de números y el troceado del texto pueden diferir del frontend original. El material incluye `metadata.json` con los ajustes de muestreo y los hashes de los archivos originales, y `languages.json` con la descripción de descargas opcionales por idioma. No se indica el volumen del dataset de entrenamiento, su composición, ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades
- Generación de audio TTS mono a 24 kHz a partir de texto, en modo completo y en streaming.
- 22 voces predefinidas repartidas por idiomas: inglés (amelia, oscar), francés (camille, chloe, louis), alemán (jonas, lena, felix), español (lucia, carmen, diego), portugués (rafael, beatriz), italiano (giulia, marco), chino mandarín (wei, mei, hao), japonés (haruka, kenji) y coreano (minji, junho).
- Clonación de voz / conditioning por referencia: acepta de 1 a 8 segundos de voz clara y su transcripción; Glade puede reutilizar el prompt codificado entre peticiones.
- Eventos de temporización por palabra con resolución de 20 ms (sobre unidades habladas normalizadas, que pueden no coincidir con las palabras escritas).
- Procesamiento por lotes offline con selección automática de batch size (se muestran resultados con batch 1, 2 y 4).
- Soporte multilingüe (nueve idiomas). El japonés requiere descarga adicional del diccionario; cada idioma requiere sus archivos de voz.
- No se mencionan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento simbólico.

## Casos de uso
- Atención al cliente automatizada: con streaming (primeros PCM en 19,65 ms en el hardware de referencia) y voces en varios idiomas, se puede generar respuestas habladas en tiempo casi real en IVR o aplicaciones móviles.
- Narración y accesibilidad para interfaces: usar los eventos temporales por palabra a 20 ms para sincronizar subtítulos y resaltado de texto en lectores o aplicaciones de aprendizaje de idiomas.
- Clonación de voz con consentimiento: con 1–8 segundos de referencia y su transcripción se puede generar contenido con una voz autorizada (formación, marketing interno) usando las voces preinstaladas como punto de partida.
- Generación masiva de locuciones: por lotes, con batch size 4 y RTFx de 107,61 en M5 Max, se pueden producir catálogos de audios (pronunciación de productos, avisos, audiolibros cortos) en máquinas Apple Silicon.
- Pipelines de contenido multimedia locales: uso desde CLI (`glade tts --stream --output example.wav`) dentro de scripts de vídeo o podcast para producir archivos WAV en macOS sin servicios en la nube.
- Aplicaciones conversacionales en Apple Silicon: integrar TTS en asistentes o agentes que ya corren en Mac con Metal/Core AI, aprovechando la reutilización del prompt codificado para reducir la latencia por turno.
- Internacionalización de producto: combinando voces en en, fr, de, es, pt, it, zh, ja y ko, generar saludos y mensajes de error localizados en aplicaciones multiplataforma desplegadas en Mac.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Sí se ofrecen mediciones de rendimiento del runtime en un MacBook Pro con M5 Max, 64 GB de memoria y macOS 27.3 (versión de lanzamiento de GladeCLI). El texto de ejemplo en inglés generó 5,48 s de audio; el streaming entregó las primeras muestras PCM en una mediana de 19,65 ms.

| Carga de trabajo | Modo | Batch | RTFx | WPM |
|---|---|---:|---:|---:|
| Una petición | Completo | 1 | 59,62 | 9.792 |
| Una petición | Streaming | 1 | 57,55 | 9.451 |
| Cuatro copias de la misma petición | Completo | 1 | 59,69 | 9.804 |
| Cuatro copias de la misma petición | Completo | 2 | 86,74 | 14.246 |
| Cuatro copias de la misma petición | Completo | 4 | 107,61 | 17.673 |

RTFx = duración del audio generado dividido por el tiempo transcurrido; WPM = palabras de entrada separadas por espacios (15 por petición). Medias/medianas de cinco ejecuciones individuales o tres de cuatro copias tras un calentamiento.

## Requisitos de hardware
- Disco: 0,3 GB de tamaño de repositorio; la descarga completa declarada es de 318,9 MB; sin japonés ni voces extra, 209,6 MB.
- Memoria y VRAM: no se indican requisitos concretos de memoría. Las mediciones de referencia se hicieron en un MacBook Pro con M5 Max y 64 GB.
- GPU recomendadas: Apple Silicon (se menciona Metal y Core AI); el decodificador puede ejecutarse en CPU. No se documentan GPU NVIDIA/AMD ni CUDA.
- GPU de consumo: diseñado para Apple Silicon (Silver/Metal), no para GPU de escritorio de NVIDIA/AMD según la documentación disponible.
- Despliegue: Glade CLI (`glade models download`, `glade tts`), con streaming y reutilización de prompt codificado. No se informa soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer PCM en streaming con mediana de 19,65 ms; RTFx 59,62 en petición única completa y 107,61 con batch 4 en M5 Max. Batch size offline seleccionado automáticamente por Glade.

## Comparativa con modelos similares

| Modelo | Idiomas | Voces/Clonación | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| coder543/neutts-mini-1-glade (este) | 9 (en, fr, de, es, pt, it, zh, ja, ko) | 22 predefinidas + referencia con transcript (1–8 s) | NeuTTS Open License v1.1 | Hugging Face + Glade CLI | Empaquetado Q8_0 + Core AI/Metal; RTFx hasta 107,61 en M5 Max |
| neuphonic/neutts-mini-1 (base) | no disponible | no disponible | neuphonic/…checkpoint original | Hugging Face | Checkpoint Q8_0 original; no se dispone de métricas equivalentes en la búsqueda |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas públicas en la información proporcionada |

No se dispone de datos suficientes para comparar este modelo con alternativas equivalentes (por ejemplo, otros TTS locales o clonadores de voz comerciales) en parámetros, contexto o rendimiento. La única comparación explícita es con el checkpoint base y con el frontend original de NeuTTS del que se deriva; el aviso del autor indica que la normalización, pronunciations y troceado pueden diferir del frontend de origen.

## Limitaciones y advertencias
- Sesgos: no se indica información sobre sesgos; el modelo hereda los del base NeuTTS Mini 1 (tampoco detallados).
- Alucinación y errores de pronunciación: el propio README indica diferencias de pronunciación, expansión de números y troceado respecto al frontend original, lo que puede derivar en lecturas incorrectas o inesperadas. Los eventos de timing se refieren a unidades habladas normalizadas, que pueden no coincidir con las palabras escritas.
- Condicionamiento de voz: las referencias deben tener permiso de uso y aportarse con su transcripción; 1–8 s de audio claro. Se advierte explícitamente usar grabaciones autorizadas.
- Licencia: NeuTTS Open License v1.1. El README remite a la sección 5 para "commercial use limits", de modo que hay que revisar los límites de uso comercial antes de producción.
- Descargas por idioma: cada idioma añade archivos de voz; el japonés requiere además un diccionario. Los nombres, vocabulario y licencias de terceros se documentan en THIRD_PARTY_NOTICES.md y VOICES.md.
- Plataforma: el empaquetado está orientado a Apple Silicon (Metal/Core AI) y a Glade; no se documenta funcionamiento en CUDA ni en otros runtimes de inferencia.
- Idiomas sin verificar: no hay resultados de calidad subjetiva ni benchmarks ASR/UTMOS en la información; no se puede afirmar calidad objetiva de cada idioma.
- Fecha de creación: el repo aparece con fechas de diciembre de 2026 y 0 descargas/0 likes, por lo que no hay validación externa de la comunidad en los datos proporcionados.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/coder543/neutts-mini-1-glade
- Modelo base: https://huggingface.co/neuphonic/neutts-mini-1
- Checkpoint fuente (commit 0d00c58515ae2063ef41a9781a64005a0bab6ed0): https://huggingface.co/neuphonic/neutts-mini-1/tree/0d00c58515ae2063ef41a9781a64005a0bab6ed0
- Voces originales de NeuTTS (repositorio neuphonico/neutts): https://github.com/neuphonic/neutts/tree/4041ce56190932e061ba9103e3175ddc9f29e868/neutts/voices
- Archivos del repo: `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`, `VOICES.md`, `metadata.json`, `languages.json`, `japanese/COPYING` (todos dentro de la página del modelo en Hugging Face).
