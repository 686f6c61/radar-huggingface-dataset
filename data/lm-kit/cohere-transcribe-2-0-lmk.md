# lm-kit/cohere-transcribe-2.0-lmk

## Resumen

Cohere Transcribe 2.0 LMK es un paquete de pesos en formato `.lmk` para el reconocimiento automatico del habla (ASR) basado en los modelos CohereLabs/cohere-transcribe-2.0 y cohere-transcribe-2.0-nano, empaquetados por lm-kit para su uso con el runtime LM-Kit. El paquete incluye en un unico archivo el decodificador, el codificador de audio y los pesos de alineacion forzada necesarios para generar transcripciones con marcas de tiempo a nivel de palabra.

El modelo resuelve el problema de la transcripcion de audio multilingue con timestamps precisos, algo relevante para pipelines de subtitulado, analisis de llamadas o generacion de actas. Cubre 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) y se distribuye bajo licencia Apache 2.0.

La relevancia actual radica en que se ofrece una version cuantizada a Q8_0 en un unico archivo de 2,31 GB (modelo completo) o 504 MB (variante Nano), lo que permite despliegue local en hardware modesto sin depender de APIs en la nube. El paquete esta pensado para el ecosistema .NET de LM-Kit, con una API `SpeechToText` que unifica transcripcion y alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (codificador de audio + decodificador + cabezas de alineacion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.lmk` (archivo propietario LM-Kit que contiene pesos GGUF) |

## Arquitectura y entrenamiento

La model card del paquete LMK no detalla la arquitectura interna del modelo base. Se sabe que cada archivo `.lmk` contiene tres componentes empaquetados: el codificador de audio, el decodificador y los pesos de alineacion forzada. Esta estructura es coherente con un sistema ASR de tipo encoder-decoder con un modulo de alineacion para producir marcas de tiempo a nivel de palabra.

Los pesos incluidos son los mismos que los del release GGUF de LM-Kit (lm-kit/cohere-transcribe-2.0-gguf), con las cabezas de alineacion anadidas. No se proporcionan en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO. La informacion sobre el entrenamiento original debe consultarse en las model cards de CohereLabs.

## Capacidades

- Transcripcion automatica del habla (speech-to-text) en 14 idiomas.
- Generacion de marcas de tiempo a nivel de palabra mediante alineacion forzada (`EnableWordTimestamps`).
- Deteccion de idioma mediante el parametro de idioma en la llamada `Transcribe(audio, "en")`.
- Procesamiento local de audio en formato WAV (clase `WaveFile`).
- Dos variantes: modelo completo (2,31 GB) y Nano (504 MB) para escenarios con menos recursos.
- Integracion con el runtime LM-Kit y el playground Transcribe de LM-Kit One.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Subtitulado automatico de video: el modelo genera transcripcion con timestamps por palabra, lo que permite construir archivos SRT/VTT con sincronizacion precisa sin post-procesado manual.
- Generacion de actas de reuniones: transcribir grabaciones multilingues (por ejemplo, espanol e ingles en la misma organizacion) y obtener texto con marcas temporales para localizar intervenciones.
- Analisis de llamadas de atencion al cliente: procesar lotes de audio en local con la variante Nano para extraer transcripciones y alimentar analitica sin enviar datos a terceros.
- Busqueda sobre archivos de audio: indexar transcripciones con timestamps para permitir busqueda por palabra y salto directo al momento exacto del audio.
- Accesibilidad: generar subtitulos en tiempo casi real para contenido grabado en cualquiera de los 14 idiomas soportados, desplegando en local.
- Pipelines de investigacion en linguistica: alineacion forzada de audio con texto para estudios foneticos o de corpus, usando los pesos de alineacion incluidos en el paquete.
- Transcripcion en entornos con requisitos de privacidad: al ejecutarse en local con LM-Kit, el audio no sale del equipo, adecuado para sectores sanitarios o legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el archivo Q8_0 ocupa 2,31 GB (modelo completo) y 504 MB (Nano), por lo que la memoria necesaria sera del orden del tamano del archivo mas el overhead del runtime.
- GPU recomendadas: no disponible. Al ser un modelo de audio de tamano moderado, es probable que funcione en GPU consumer, pero no se confirma en la informacion.
- Cabe en GPU consumer: probablemente si, dado el tamano de los archivos, aunque no se especifica en la documentacion.
- Opciones de despliegue: runtime LM-Kit (requiere soporte de archivos de voz LMK) y LM-Kit One (playground Transcribe). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 LMK | No disponible | No disponible | 14 | Apache 2.0 | `.lmk` (GGUF) |
| Cohere Transcribe 2.0 Nano LMK | No disponible | No disponible | 14 | Apache 2.0 | `.lmk` (GGUF) |
| Whisper (OpenAI) | No disponible en esta ficha | No disponible | Multilingue | MIT | Varios |
| CohereLabs/cohere-transcribe-2.0 (upstream) | No disponible | No disponible | 14 | Apache 2.0 | No disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a aspectos de licencia, idiomas y formato.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; deben consultarse las model cards upstream de CohereLabs.
- Riesgo de alucinacion en audio con ruido, solapamiento de hablantes o idiomas no soportados; no se cuantifica en la informacion.
- El paquete requiere un runtime LM-Kit con soporte de archivos de voz LMK; no es directamente usable en otros frameworks sin conversion.
- El formato `.lmk` es propietario y contiene pesos GGUF; la portabilidad a otras herramientas no esta documentada.
- Solo se documenta entrada de audio en WAV mediante `WaveFile`; no se mencionan otros formatos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base upstream.
- No hay datos publicados de latencia, throughput ni benchmarks que permitan estimar rendimiento en produccion.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/lm-kit/cohere-transcribe-2.0-lmk
- Release GGUF de LM-Kit: https://huggingface.co/lm-kit/cohere-transcribe-2.0-gguf
- Modelo base Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
