# adamdelman/visions-model-mirror

## Resumen

`adamdelman/visions-model-mirror` no es un modelo generativo de lenguaje, sino un repositorio espejo de modelos de terceros orientados al procesamiento de audio y musica. Lo mantiene el usuario de Hugging Face `adamdelman` y agrupa copias binarias sin modificar de ocho modelos distintos: deteccion de pulsos (`beat-this-small0`), separacion de fuentes musicales (`sc-former-small`), etiquetado de audio (`panns-cnn14`), transcripcion de audio a simbolico (`adt-str`), extraccion de caracteristicas (`discogs-effnet`), deteccion de tonalidades (`keysh`), estimacion de tono fundamental (`crepe-tiny`) y transcripcion polifonica de audio a MIDI (`basic-pitch`).

Su relevancia es de tipo practico: centraliza en un solo repositorio (0,7 GB) pesos con licencias permisivas o de redistribucion permitida, junto con el origen exacto de cada fichero y su hash SHA-256, lo que facilita la verificacion de integridad y la trazabilidad de licencias en pipelines de MIR (music information retrieval). Cada carpeta conserva su propia licencia y sus ficheros son copias literales del origen.

No se trata, por tanto, de un unico modelo con arquitectura propia: las especificaciones de abajo describen el repositorio en su conjunto y, cuando procede, se detallan los modelos que contiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio agregador; contiene CNN, transformers de audio y modelos ONNX de distinta naturaleza) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que ninguno de los modelos sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en precision original o fp16; un modelo en ONNX y otro en `.pth`, `.ckpt`, `.safetensors`) |
| Idiomas soportados | no disponible (modelos de audio/musica, no de texto) |
| Licencia | other (agregado); cada carpeta mantiene su licencia: MIT, CC BY 4.0, CC BY-SA 4.0, CC BY-NC-SA 4.0, Apache-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch (`.ckpt`, `.pth`), configuracion YAML/JSON y codigo Python |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica modelos propios. Su contenido es una coleccion de copias verificables de pesos ajenos:

- `beat-this-small0/`: modelo de seguimiento de pulsos (beat tracking) de JKU Linz, en formato `.ckpt`.
- `sc-former-small/`: SC-Former en fp16 entrenado sobre MUSDB18, con SDR reportado de 9,0584 en separacion de fuentes (`scformer_fp16_musdb_only_sdr_9.0584.ckpt`).
- `panns-cnn14/`: CNN14 de audio tagging con mAP 0,431 (`Cnn14_mAP=0.431.pth`).
- `adt-str/`: modelo de transcripcion de audio a simbolico con configuracion YAML, codigo Python y pesos `model.safetensors`.
- `discogs-effnet/`: extractor de caracteristicas estilo EffNet exportado a ONNX (`discogs-effnet-bsdynamic-1.onnx`).
- `keysh/`: detector de tonalidad exportado a ONNX (`keysh-162k.onnx`).
- `crepe-tiny/`: estimador de tono fundamental de CREPE, exportado a ONNX desde `torchcrepe`.
- `basic-pitch/`: transcripcion polifonica a MIDI de Spotify, exportado a ONNX (`basic-pitch-nmp.onnx`).

No hay informacion sobre datos de entrenamiento, proceso de entrega (RLHF/DPO), innovaciones tecnicas adicionales ni hiperparametros de los modelos originales en la documentacion del repositorio. La unica garantia documentada es la integridad: cada fichero incluye URL de origen y SHA-256.

## Capacidades

- Seguimiento de pulsos y tempo sobre audio musical (`beat-this-small0`).
- Separacion de fuentes musicales (stems) con SC-Former (`sc-former-small`).
- Etiquetado de eventos sonoros y clasificacion de audio genérica (`panns-cnn14`).
- Transcripcion de audio a representacion simbolica (`adt-str`).
- Extraccion de embeddings de audio para clasificacion o recomendacion (`discogs-effnet`, ONNX).
- Estimacion de tonalidad musical (`keysh`, ONNX).
- Estimacion de tono fundamental (pitch/f0) (`crepe-tiny`, ONNX).
- Transcripcion polifonica de audio a MIDI (`basic-pitch`, ONNX).
- Ejecucion en entornos con soporte ONNX Runtime para los modelos convertidos.
- Verificacion de integridad mediante SHA-256 y trazabilidad de licencias por carpeta.

## Casos de uso

- Pipeline de analisis musical en una aplicacion de entrenamiento o DJ: combinar `beat-this-small0` (pulsos), `keysh` (tonalidad) y `crepe-tiny` (pitch) para generar metadatos automaticos de pistas; la inclusión de hashes permite auditar la procedencia de los pesos.
- Separacion de stems para karaoke o remezcla: usar `sc-former-small`, que reporta SDR 9,0584 en MUSDB18, como modelo de referencia offline en una herramienta de escritorio o servidor.
- Generacion automatica de partituras o MIDI a partir de grabaciones: `basic-pitch` (Apache-2.0, apto para uso comercial) permite transcribir audio polifonico con un modelo ligero en ONNX.
- Clasificacion y etiquetado de grandes volumenes de audio: `panns-cnn14` (CC BY 4.0) o `discogs-effnet` (uso no comercial) proporcionan etiquetas y embeddings para indexacion, busqueda o clustering.
- Deteccion de similitud y recomendacion musical: usar los embeddings de `discogs-effnet` exportados a ONNX para calcular vecinos cercanos entre pistas dentro de una base de datos.
- Investigacion reproducible en MIR: el repositorio actua como snapshot verificable (URL de origen + SHA-256) para comparar resultados de experimentos con versiones fijas de los modelos.
- Prototipado en produccion con ONNX Runtime: desplegar `keysh`, `crepe-tiny`, `basic-pitch` y `discogs-effnet` en entornos sin PyTorch completo, reduciendo dependencias.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los del nombre de fichero de SC-Former (`sdr_9.0584`, SDR sobre MUSDB18) y el mAP del modelo CNN14 de PANNs (`mAP=0.431`). No hay tablas comparativas de MMLU, HumanEval, GSM8K ni equivalentes de audio en la informacion proporcionada.

| Modelo | Metrica | Valor | Conjunto |
|---|---|---|---|
| SC-Former Small | SDR | 9,0584 | MUSDB18 |
| PANNs CNN14 | mAP | 0,431 | no disponible en la ficha (segun nombre de fichero del checkpoint) |

## Requisitos de hardware

- El repositorio completo ocupa 0,7 GB, por lo que la suma de todos los modelos es pequena.
- No se dispone de cifras individuales de VRAM por modelo; se trata de modelos de audio de tamano pequeno a medio (CNN, transformers de audio y redes ligeras), en su mayoria aptos para GPU de consumo.
- GPU recomendadas: no disponible. Dada la naturaleza y tamano aparente de los modelos (todos los ficheros caben en un repositorio de 0,7 GB), es previsible que funcionen en GPUs consumer como RTX 3060/4070/4090; no hay confirmacion en la informacion proporcionada.
- CPU: los modelos en ONNX (`discogs-effnet`, `keysh`, `crepe-tiny`, `basic-pitch`) estan pensados para ejecutarse con ONNX Runtime, lo que permite inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (para los cuatro modelos ONNX); PyTorch y el codigo asociado para los `.ckpt` y `.pth` (`beat-this-small0`, `sc-former-small`, `panns-cnn14`); safetensors y codigo Python para `adt-str`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Este repositorio no es comparable como modelo, sino como agregador. A modo de referencia, comparativa de los modelos de transcripcion/separacion disponibles dentro del mismo:

| Modelo | Tarea | Formato | Licencia | Uso comercial |
|---|---|---|---|---|
| SC-Former Small | Separacion de fuentes | `.ckpt` | MIT | Si |
| Basic Pitch | Transcripcion a MIDI | ONNX | Apache-2.0 | Si |
| ADT_STR | Transcripcion simbolica | safetensors | CC BY-SA 4.0 | Si (con atribucion y share-alike) |
| Discogs-EffNet | Embeddings de audio | ONNX | CC BY-NC-SA 4.0 | No |
| Keysh | Tonalidad | ONNX | CC BY-NC-SA 4.0 | No |
| PANNs CNN14 | Audio tagging | `.pth` | CC BY 4.0 | Si (con atribucion) |

Modelos comparables fuera del repositorio: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo unico: cada carpeta tiene su propia licencia y sus propios requisitos de atribucion; mezclarlas en un producto exige revisar caso por caso.
- Dos modelos (`discogs-effnet` y `keysh`) tienen licencia CC BY-NC-SA 4.0, que prohibe el uso comercial. Cualquier producto con animo de lucro debe excluirlos o sustituirlos.
- `adt-str` es CC BY-SA 4.0, lo que implica obligaciones share-alike sobre obras derivadas.
- Los modelos de terceros son copias sin modificar: los errores, sesgos o limitaciones del original se trasladan sin correccion.
- Los modelos de audio no tienen soporte de contexto textual ni de idioma; las filas correspondientes se han marcado como no disponibles.
- Algunos modelos dependen de codigo adicional del autor original (`adt-str` incluye `model.py`, `config.py` y utilidades) que no ha sido auditado en este repositorio.
- No se publican benchmarks exhaustivos, requisitos de hardware ni metricas de latencia en la ficha.
- No hay garantia de mantenimiento ni de soporte por parte del autor del repositorio espejo.
- La popularidad del repositorio es nula (0 descargas, 0 likes) en el momento de la consulta; conviene contrastar con los repositorios originales enlazados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adamdelman/visions-model-mirror
- Repositorios relacionados del mismo autor:
  - https://huggingface.co/adamdelman/discogs-maest-int8
  - https://huggingface.co/adamdelman/visions-style-index
  - https://huggingface.co/adamdelman/visions-analysis-onnx
- Origenes de los modelos incluidos:
  - Beat This!: https://github.com/CPJKU/beat_this
  - SC-Former / Music-Source-Separation-Training: https://github.com/ZFTurbo/Music-Source-Separation-Training
  - PANNs CNN14: https://zenodo.org/records/3987831
  - ADT_STR: https://github.com/pier-maker92/ADT_STR y https://huggingface.co/Pierfrancesco/adt-str
  - Discogs-EffNet: https://essentia.upf.edu/models/feature-extractors/discogs-effnet/discogs-effnet-bsdynamic-1.onnx
  - Keysh: https://huggingface.co/dmckean44/keysh
  - CREPE: https://github.com/marl/crepe y https://github.com/maxrmorrison/torchcrepe
  - Basic Pitch: https://github.com/spotify/basic-pitch
