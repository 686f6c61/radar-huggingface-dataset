# ethiopic/ethiopic-studio-models

## Resumen

Ethiopic Studio Models es un paquete de modelos publicado por EthiopicAI en Hugging Face orientado a un estudio de voz para amárico. No se trata de un unico modelo generativo, sino de un conjunto de componentes que cubren el reconocimiento automatico del habla (ASR) con marcas de tiempo por palabra, la correccion y puntuacion de texto, la sintesis de voz con clonacion opcional, la edicion de voz y el codec de audio empleado por OmniVoice (Higgs Audio v2). El repositorio se distribuye como un bundle de 21,3 GB con variantes versionadas en un `manifest.json` que registra tamanos, sumas SHA-256 y dependencias.

El componente mas documentado en la model card es el ASR: modelos especializados en amárico entrenados por EthiopicAI a partir de checkpoints preentrenados de Meta Omnilingual ASR y mas de 2000 horas de audio de podcasts y noticias en amárico. El resto de componentes incluyen un corrector de texto, un generador de voz entrenado desde cero (no derivado de los pesos preentrenados de OmniVoice) y un editor de voz que combina ASR y sintesis.

La relevancia del paquete es que cubre el ciclo completo de produccion de voz en un idioma con recursos limitados como el amárico, con licencias permisivas para parte de los pesos (CC BY 4.0) y terminos especificos por variante para otros componentes. La model card no detalla arquitecturas internas, numero de parametros ni ventanas de contexto, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (bundle de componentes ASR, corrector de texto, TTS, editor de voz y codec de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en ONNX y safetensors) |
| Idiomas soportados | am (amárico) |
| Licencia | variant-specific-model-terms (CC BY 4.0 para pesos ASR, corrector y TTS desde cero; no comercial para el fine-tune de Pocket TTS; acuerdos Boson y Meta Llama 3 para el codec) |
| Formato de pesos | safetensors y ONNX |
| Tamano del repositorio | 21,3 GB |
| Pipeline declarado | text-to-speech |
| Variantes publicadas | 12 (segun `manifest.json` version 2) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de cada componente. El ASR parte de checkpoints preentrenados de Meta Omnilingual ASR y se especializa en amárico mediante entrenamiento con mas de 2000 horas de audio de podcasts y noticias. El generador de voz de amárico se entrena desde cero y no reutiliza los pesos preentrenados de OmniVoice; la libreria OmniVoice (Apache-2.0) se usa como infraestructura de inferencia. El codec de audio corresponde a Higgs Audio v2, que convierte audio en codigos discretos y viceversa, y que incorpora acuerdos de Boson AI y de la licencia comunitaria de Meta Llama 3.

El repositorio se organiza como un bundle con carpetas de variante que deben mantenerse juntas para que la sintesis y la edicion localicen los componentes compartidos. El `manifest.json` version 2 documenta los nombres canonicos de familia y release, tamanos exactos de fichero, sumas SHA-256, dependencias y una revision de descarga inmutable. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento del corrector, tecnicas de alineacion forzada, decodificacion especulativa ni procesos de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en amárico con transcripcion y marcas de tiempo a nivel de palabra.
- Correccion de texto en amárico, incluida la puntuacion.
- Sintesis de voz en amárico a partir de texto, con voz de referencia opcional para clonacion.
- Edicion de voz: a partir de una grabacion y una transcripcion revisada se genera el audio editado.
- Codec de audio bidireccional (audio a codigos discretos y vuelta) mediante Higgs Audio v2.
- Soporte de despliegue en ONNX y safetensors, lo que facilita la integracion en pipelines locales.
- Capacidades multilingues limitadas al amárico segun la metadata del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada mas alla del propio ASR.

## Casos de uso

- Transcripcion de archivos de audio de podcasts y noticias en amárico: el componente ASR genera transcripcion y marcas de tiempo por palabra, lo que permite subtitulado y busqueda dentro del audio.
- Generacion de subtitulos sincronizados: las marcas de tiempo por palabra facilitan la alineacion de subtitulos en video para contenido en amárico.
- Locucion automatizada de articulos: el componente de sintesis convierte texto en amárico en voz, util para publicar versiones audio de noticias o boletines.
- Clonacion de voz para produccion de contenido: con una muestra de referencia se puede generar voz consistente para un narrador o presentador concreto, respetando las condiciones de licencia de cada variante.
- Edicion de locuciones: el editor de voz permite corregir una grabacion a partir de una transcripcion revisada, util para retocar tomas sin regrabar.
- Normalizacion y puntuacion de texto en amárico: el corrector prepara textos para TTS o para publicacion, mejorando la legibilidad y la prosodia de entrada.
- Archivado y busqueda de material audiovisual: la combinacion de ASR y marcas de tiempo permite indexar grandes volumenes de audio en amárico para recuperacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del componente y de la variante concreta descargada del bundle.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no determinada; el repositorio incluye pesos ONNX, lo que puede facilitar ejecucion en CPU y GPU, pero no se especifican requisitos.
- Opciones de despliegue: inferencia mediante las librerias de los componentes (OmniVoice, codigo del corrector y del editor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: el bundle completo ocupa 21,3 GB, por lo que conviene descargar solo las variantes necesarias segun el `manifest.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ethiopic Studio Models | Bundle ASR + TTS + correccion + codec | am | Terminos por variante (CC BY 4.0 en parte de los pesos) | Hugging Face, 21,3 GB |
| Meta Omnilingual ASR | ASR multilingue (base de los checkpoints) | Multiples | Apache-2.0 (codigo y modelos base) | Hugging Face / Meta |
| Kyutai Pocket TTS | TTS | No disponible | CC BY 4.0 y terminos de uso aceptable; fine-tune de amárico no comercial | Hugging Face |
| Higgs Audio v2 (codec) | Codec de audio | No disponible | Acuerdos Boson y Meta Llama 3 | Hugging Face |

La comparacion directa con alternativas especializadas en amárico no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada al amárico; no se documentan otros idiomas.
- No se han publicado datos de arquitectura, parametros ni contexto, lo que dificulta estimar rendimiento y coste de despliegue.
- Riesgo de alucinacion y errores propios de sistemas ASR y TTS: transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento, y prosodia o pronunciacion imperfecta en la sintesis.
- Sesgos potenciales derivados del corpus de entrenamiento (podcasts y noticias), que puede sobrerrepresentar determinados registros y voces.
- La licencia es especifica por variante: el fine-tune de amárico de Pocket TTS es no comercial; el codec esta sujeto a los acuerdos de Boson AI y de Meta Llama 3; conviene revisar `MODEL_LICENSES.md` y los ficheros de licencia antes de un uso comercial.
- La clonacion de voz plantea riesgos de suplantacion y requiere consentimiento de la persona cuya voz se replica, ademas de cumplir los terminos de uso aceptable aplicables.
- El bundle exige mantener las carpetas de variante juntas y verificar las sumas SHA-256 del manifiesto para garantizar la integridad de los componentes compartidos.
- No se documentan procesos de moderacion, filtros de contenido ni garantias de calidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ethiopic/ethiopic-studio-models
- Licencias de pesos de EthiopicAI: https://huggingface.co/ethiopic/ethiopic-studio-models/blob/main/MODEL_LICENSES.md
- Terminos de Pocket TTS: https://huggingface.co/ethiopic/ethiopic-studio-models/blob/main/LICENSES/Pocket-TTS-terms.txt
- Repositorio del corrector de texto en amárico: https://github.com/ethiopicai/amharic-text-corrector
- Pocket TTS de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
