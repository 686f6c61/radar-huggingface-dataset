# AEmotionStudio/cohere-transcribe-2-models

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere y Cohere Labs, distribuido en dos tamanos: una variante completa de 2B parametros y una variante Nano de 450M parametros. El modelo transcribe audio en 14 idiomas e incorpora funcionalidades que van mas alla de la transcripcion basica: marcas de tiempo a nivel de palabra, deteccion automatica del idioma, transcripcion literal o limpia y alineamiento forzado. Esta pensado para integrarse en pipelines de subtitulado, analisis de audio y sistemas de accesibilidad.

El repositorio que nos ocupa, AEmotionStudio/cohere-transcribe-2-models, no es un modelo nuevo sino un espejo (mirror) de los pesos oficiales, creado para que el descargador integrado de la aplicacion MAESTRO disponga de una fuente estable para ambos tamanos. Los ficheros son byte a byte identicos a los publicados por Cohere en la revision indicada, y se acompanan de un sha256.json con los hashes de verificacion. Se han omitido los directorios tests/ y assets/ del repositorio original, la model card original y el fichero fp8_scales.safetensors.

La relevancia de esta ficha radica en que consolida en un unico punto de descarga dos modelos ASR con licencia Apache 2.0, lo que facilita su evaluacion y despliegue en entornos de produccion sin depender de multiples repositorios. La variante de 2B ocupa 4,29 GB en bf16 y la Nano 0,91 GB, lo que permite escoger entre precision y eficiencia segun los recursos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR basado en transformers, grafo `cohere_asr_v2`) |
| Parametros totales | 2B (variante completa) / 450M (variante Nano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en los pesos publicados; se menciona un runtime FP8 con escalas de calibracion (`fp8_scales.safetensors`), no incluido en el espejo |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), bf16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La model card del espejo identifica el grafo de inferencia como `cohere_asr_v2` y lo clasifica como un modelo de secuencia a secuencia para reconocimiento del habla (`AutoModelForSpeechSeq2Seq`), lo que encaja con un encoder de audio seguido de un decoder autorregresivo. No se especifican el numero de capas, la dimension oculta, el tipo de encoder de audio ni la composicion del dataset de entrenamiento.

Tampoco se documentan en la informacion proporcionada el numero de tokens de audio o texto empleados en el entrenamiento, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. Si se sabe que el modelo incorpora un tokenizer de alineamiento especifico (`alignment_tokenizer/`), lo que sugiere que el alineamiento forzado y las marcas de tiempo a nivel de palabra estan integrados en el propio modelo y no se resuelven con un modulo externo. Para los detalles de arquitectura y entrenamiento, la model card remite a los repositorios upstream de CohereLabs.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Generacion de marcas de tiempo a nivel de palabra, utiles para subtitulado y sincronizacion.
- Deteccion automatica del idioma del audio.
- Dos modos de transcripcion: literal (verbatim), que conserva muletillas y repeticiones, y limpia (clean), que normaliza el texto.
- Alineamiento forzado: alineacion de una transcripcion existente con el audio para obtener tiempos precisos.
- Compatibilidad con la libreria transformers (`AutoModelForSpeechSeq2Seq` y `AutoProcessor`) a partir de la version 5.27.0.
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio).
- No se documentan en la informacion disponible capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso, por tratarse de un modelo especializado en ASR.

## Casos de uso

- Subtitulado automatico de video: el modelo genera marcas de tiempo a nivel de palabra, lo que permite producir ficheros de subtitulos (SRT, VTT) sincronizados sin necesidad de un alineador externo. La variante de 2B ofrece mayor precision para contenido de produccion.
- Transcripcion de reuniones y actas: con deteccion automatica de idioma, un mismo pipeline puede procesar reuniones multilingues y producir transcripciones limpias listas para resumen posterior.
- Analisis de llamadas de atencion al cliente: la transcripcion literal conserva las muletillas y el habla espontanea, lo que resulta util para analisis de calidad, formacion y deteccion de patrones conversacionales.
- Accesibilidad: generacion de subtitulos en directo o diferidos para contenido audiovisual en los 14 idiomas soportados, con la variante Nano como opcion de bajo consumo en dispositivos con recursos limitados.
- Alineamiento forzado de transcripciones existentes: si se dispone de un texto ya transcrito manualmente, el modelo puede alinearlo con el audio para obtener tiempos exactos por palabra, util en doblaje y localizacion.
- Investigacion en procesamiento del habla: la disponibilidad de dos tamanos (2B y 450M) bajo Apache 2.0 permite comparar el equilibrio entre precision y eficiencia, y sirve como linea base en experimentos de ASR.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un archivo audiovisual para permitir busqueda por texto dentro del contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo remite explicitamente a los repositorios upstream para consultar los benchmarks y limitaciones del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante de 2B ocupa 4,29 GB en bf16, por lo que necesita aproximadamente 5-6 GB de VRAM para cargar los pesos, mas el espacio para activaciones y buffers de audio. La variante Nano ocupa 0,91 GB en bf16 y puede ejecutarse con aproximadamente 1,5-2 GB de VRAM.
- GPU recomendadas: para la variante de 2B, GPU de clase profesional como A100 o H100 para procesamiento por lotes de alto rendimiento; tambien funciona en GPU de consumo con al menos 8 GB de VRAM. La Nano cabe en practicamente cualquier GPU de consumo moderna.
- Cabe en GPU de consumo: si. La Nano en GPU con 4 GB o mas; la de 2B en GPU con 8 GB o mas.
- Opciones de despliegue: la libreria transformers es la via documentada (`AutoModelForSpeechSeq2Seq` y `AutoProcessor`). No se confirma en la informacion disponible el soporte de vLLM, llama.cpp, Ollama o TGI para este modelo concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, Whisper de OpenAI u otros modelos ASR multilingues) que permitan una comparacion cuantitativa fiable. La comparacion se limita a los datos estructurales conocidos de este modelo:

| Modelo | Parametros | Idiomas | Marcas de tiempo por palabra | Licencia |
|---|---|---|---|---|
| Cohere Transcribe 2 (2B) | 2B | 14 | si | Apache 2.0 |
| Cohere Transcribe 2 Nano | 450M | 14 | si | Apache 2.0 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

Para una comparativa con benchmarks reales frente a otros modelos ASR, es necesario consultar la model card oficial de CohereLabs/cohere-transcribe-2.0.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no esta afiliado a Cohere, y la model card original, los tests y los assets no se incluyen. Para citas, benchmarks y limitaciones oficiales debe consultarse el repositorio upstream.
- No se documentan en la informacion disponible los sesgos conocidos del modelo; al ser un modelo ASR, es previsible que el rendimiento varie segun el idioma, el acento y la calidad del audio, pero no se aportan datos concretos.
- Riesgo de alucinacion: no se documenta en la informacion disponible; en modelos ASR es un fenomeno relevante en audio con ruido o silencios, pero no se confirma para este modelo.
- El modelo cubre 14 idiomas; el rendimiento fuera de ese conjunto no esta soportado.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia (`LICENSE`) y el `NOTICE` incluidos en el repositorio.
- El fichero de escalas FP8 no se incluye en el espejo, por lo que un despliegue en FP8 requeriria obtenerlo del repositorio upstream.
- La carga desde ruta local requiere transformers 5.27.0 o superior.
- La longitud de contexto de audio no esta documentada en la informacion disponible, lo que impide planificar la duracion maxima de los segmentos a transcribir sin consultar la documentacion oficial.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AEmotionStudio/cohere-transcribe-2-models
- Modelo original (2B): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo original (Nano): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision del espejo para 2B: `9a3e4a35285e4d7a390bd632bc6a90c871fc7531`
- Revision del espejo para Nano: `6ae4cfe3a74eb329fc34d991e52fc027d0210ff7`
