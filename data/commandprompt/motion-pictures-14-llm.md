# CommandPrompt/motion-pictures-14.llm

## Resumen

`CommandPrompt/motion-pictures-14.llm` es un repositorio alojado en Hugging Face que, pese a su extensión `.llm` y a la etiqueta `llm-store`, no contiene un modelo de lenguaje en el sentido convencional. Según la model card, se trata del decimocuarto elemento de una serie denominada "æ://motion-pictures", un artefacto audiovisual (un vídeo MP4 de 71,9 segundos, resolución 1080x1920, 30 fps y con audio) acompañado de un manifiesto `manifest.json` con esquema `ae.motion_picture/0.1`, subtítulos en castellano e inglés y un libro de recibos (`ledger.jsonl`) con operaciones PROPOSE y SEAL.

El autor, identificado como CommandPrompt, presenta el artefacto como parte de un "patrimonio" de 436 repositorios que se condensan en un único repositorio con "sus pisos, sus funciones y su conectoma, sellado por recibos encadenados". La librería declarada es `ae-llm`, ajena a los ecosistemas habituales (transformers, GGUF, vLLM), y el tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos, si existen, no están publicados o no son accesibles mediante los metadatos estándar.

Por tanto, esta ficha documenta un artefacto experimental de tipo multimedia/registro, no un modelo de lenguaje evaluable. No hay información sobre arquitectura, parámetros, contexto, entrenamiento ni benchmarks. Cualquier uso en producción requeriría contactar con el autor o inspeccionar directamente los ficheros del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene un artefacto audiovisual, no un modelo transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | subtitulos en ES y EN (segun la model card); idiomas del modelo: no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el artefacto principal es `film14.mp4`; metadatos en `manifest.json` y `ledger.jsonl`) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal en la informacion disponible. La model card menciona un esquema de manifiesto `ae.motion_picture/0.1`, subtitulos en formato WebVTT (`captions.es.vtt`, `captions.en.vtt`) y un fichero `ledger.jsonl` que registra operaciones PROPOSE y SEAL atribuidas a `HUMAN://ROOT`, junto con un RECEIPT generado tras volver a descargar el artefacto del Hub.

El unico dato de integridad verificable es el hash SHA-256 del video `film14.mp4` (`30d02aa558b266aec14a099791d59b0ec23e8b55c1381856f5e913e58ebd99f1`) y su duracion medida con `ffprobe` (71,9 s). El autor indica explicitamente que no se ha medido la reproduccion en iPhone ni en navegador. No hay informacion sobre datos de entrenamiento, tokens, RLHF, DPO ni innovaciones tecnicas de modelado.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla de los subtitulos ES/EN del video.
- El artefacto incluye reproduccion de video con audio y subtitulos, presumiblemente visualizable en el visor "Plaeyr" del espacio æ-space del autor.
- El repositorio incorpora un mecanismo de recibos encadenados (`ledger.jsonl`) que podria interpretarse como trazabilidad de integridad, no como capacidad del modelo.

## Casos de uso

- Archivo audiovisual experimental: el repositorio puede emplearse como ejemplo de publicacion de video con metadatos estructurados (`manifest.json`) y subtitulos en dos idiomas.
- Verificacion de integridad de artefactos: el hash SHA-256 y el `ledger.jsonl` permiten comprobar que el fichero descargado coincide con el publicado y que las operaciones registradas se han ejecutado en orden.
- Demostracion de esquemas de manifiesto: util para quien disene formatos de empaquetado de contenido multimedia con metadatos (`ae.motion_picture/0.1`).
- Reproduccion en el visor Plaeyr: integrable en el espacio `commandprompt-plaeyr.static.hf.space` para visualizar el video con subtitulos.
- Estudio de convenciones de nombres y etiquetado en el Hub: el repositorio ilustra el uso de etiquetas personalizadas (`ae-llm`, `llm-store`, `molt-photos`, `receipts`) fuera de las convenciones habituales.
- Material de referencia para auditoria de repositorios: permite analizar como se documenta un artefacto sin pesos y que metadatos se consideran minimos (hash, duracion, subtitulos, recibos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay modelo de lenguaje publicado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.
- Para reproducir el video solo se requiere un reproductor capaz de decodificar H.264/MP4 a 1080x1920 y 30 fps; el autor no ha verificado la reproduccion en iPhone ni en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CommandPrompt/motion-pictures-14.llm | no disponible | no disponible | no disponible | no disponible | repositorio en Hugging Face con 0 descargas y 0 likes |
| Modelos de lenguaje open source comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de la misma categoria (artefactos multimedia con recibos encadenados) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje evaluable: la etiqueta `llm-store` y la extension `.llm` no implican pesos ni arquitectura publicados.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los ficheros pueden no estar disponibles o no ser accesibles mediante los metadatos estandar.
- La licencia no esta declarada, por lo que no puede confirmarse el uso comercial.
- El autor advierte de que la carpeta no es un paquete `.llm` firmado (eso solo lo tiene, segun sus palabras, la pelicula 17); el recibo es `ledger.jsonl`.
- No se ha verificado la reproduccion del video en iPhone ni en navegador.
- No hay informacion sobre sesgos, alucinacion, limites de contexto ni rendimiento en produccion, al no tratarse de un modelo de lenguaje.
- Cualquier integracion en produccion requeriria inspeccionar directamente los ficheros del repositorio y contactar con el autor para aclarar el proposito y las condiciones de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CommandPrompt/motion-pictures-14.llm
- Visor Plaeyr con el video: https://commandprompt-plaeyr.static.hf.space/?v=https://huggingface.co/CommandPrompt/motion-pictures-14.llm/resolve/main/film14.mp4&ae
- Video directo: https://huggingface.co/CommandPrompt/motion-pictures-14.llm/resolve/main/film14.mp4
- No se han encontrado papers, blogs ni repositorios adicionales en la informacion disponible.
