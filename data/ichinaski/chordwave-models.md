# ichinaski/chordwave-models

## Resumen

ChordWave models es un repositorio de modelos ONNX empaquetados para ChordWave, una aplicacion web que separa canciones en pistas (stems), detecta tempo y beats y reconoce acordes directamente en el navegador. El autor del repositorio es ichinaski, pero los modelos originales no son suyos: son copias fijadas (snapshot) de tres proyectos de investigacion en procesamiento de audio musical, empaquetadas para que la aplicacion no dependa de ficheros externos que puedan moverse o desaparecer.

El repositorio contiene tres familias de modelos: Demucs v4 (htdemucs y htdemucs_6s) de Meta AI para separacion de fuentes musicales, Beat This! del JKU Linz para seguimiento de beats y downbeats, y BTC (Bi-directional Transformer for Chord Recognition) para reconocimiento de acordes con un vocabulario de 170 clases. Los modelos se ejecutan con ONNX Runtime Web, con variantes optimizadas para WebGPU (incluida una en float16 que aprovecha la extension `shader-f16`).

La relevancia de este repositorio es practica: demuestra un pipeline completo de analisis musical (separacion, tempo, beats, acordes) ejecutandose integramente en el navegador del cliente, sin backend de inferencia. El repositorio pesa 0,9 GB e incluye tanto los ficheros ONNX listos para ejecutar como los checkpoints originales en PyTorch en la carpeta `source/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Demucs v4 (transformer hibrido con STFT), Beat This! (red convolucional/recurrente sobre log-mel), BTC (transformer bidireccional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entradas fijas: Beat This! `spect [1, 1500, 128]`; BTC `features [1, 108, 144]`) |
| Tipos de cuantizacion | float32 y float16 (mixed float16 para WebGPU con `shader-f16`) |
| Idiomas soportados | no aplica (modelos de audio, sin procesamiento de lenguaje) |
| Licencia | MIT (con textos de licencia upstream incluidos en `LICENSES/`) |
| Formato de pesos | ONNX (runtime) y checkpoints PyTorch `.ckpt`/`.pt`/`.th` (fuente) |

## Arquitectura y entrenamiento

El repositorio agrupa tres arquitecturas distintas. Demucs v4 (`htdemucs`) es un modelo hibrido que combina un codificador/decodificador convolucional sobre la forma de onda con un transformer que opera sobre la representacion tiempo-frecuencia; separa una mezcla en cuatro stems (bateria, bajo, otros, voz), y la variante `htdemucs_6s` anade guitarra y piano. En las conversiones ONNX, la STFT se mantiene fuera del modelo en las variantes de 4 stems y dentro del modelo en la de 6 stems.

Beat This! es un modelo de seguimiento de beats y downbeats que opera sobre un espectrograma log-mel de 1500 frames y 128 bandas, con una mascara de padding, y devuelve logits de beat y downbeat; su contribucion principal es eliminar el postprocesado con DBN (Dynamic Bayesian Network) manteniendo precision. BTC es un transformer bidireccional para reconocimiento de acordes que recibe caracteristicas de 108x144 y devuelve probabilidades sobre 170 clases de acordes. Los tres modelos fueron entrenados por sus autores originales; este repositorio no aporta entrenamiento nuevo, solo exportacion a ONNX (los tres modelos de Beat This! y BTC se exportaron con `scripts/export_models.py` del repo ChordWave y se validaron contra PyTorch).

## Capacidades

- Separacion de fuentes musicales en 4 stems (bateria, bajo, otros, voz) con `htdemucs`.
- Separacion en 6 stems (anade guitarra y piano) con `htdemucs_6s`.
- Deteccion de beats y downbeats con Beat This! (modelo principal y variante small).
- Reconocimiento de acordes con BTC sobre un vocabulario de 170 clases.
- Inferencia en el navegador mediante ONNX Runtime Web.
- Aceleracion por GPU via WebGPU, incluida ruta float16 con `shader-f16`.
- Ejecucion sin backend: todo el procesamiento ocurre en el cliente.
- Entradas y salidas de forma fija documentadas (tensores `spect`, `mask`, `features`, `beat`, `downbeat`, `probs`).

## Casos de uso

- Analisis musical en el navegador: una aplicacion web carga los ONNX con ONNX Runtime Web y procesa la cancion del usuario sin enviar audio a un servidor, lo que simplifica el cumplimiento de privacidad.
- Separacion de stems para practica musical: el usuario sube una cancion y obtiene pistas de bateria, bajo, voz y otros para practicar o remezclar; `htdemucs_6s` anade guitarra y piano cuando se necesita mayor granularidad.
- Generacion de partituras de acordes: BTC reconoce acordes con 170 clases y permite construir una transcripcion armonica alineada con los beats detectados por Beat This!.
- Sincronizacion de visualizaciones de audio: los beats y downbeats detectados alimentan visualizadores, metronomos o juegos musicales que necesitan marcar pulsos en tiempo real.
- Herramientas educativas de armonia: la combinacion de acordes y beats permite generar ejercicios interactivos o analisis armonico automatico de una grabacion.
- Prototipado rapido de aplicaciones de audio: al ser ONNX con licencia MIT, un desarrollador puede integrar el pipeline en una demo web o una extension sin montar infraestructura de GPU.
- Investigacion reproducible: la carpeta `source/` conserva los checkpoints PyTorch originales con revisiones fijadas, lo que permite reexportar o comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las exportaciones de Beat This! y BTC se validaron contra PyTorch, sin cifras de metricas.

## Requisitos de hardware

- Al ser modelos ONNX para navegador, el requisito principal es un navegador con soporte de WebGPU para la ruta acelerada; sin WebGPU se ejecuta en CPU via WASM de ONNX Runtime Web.
- La variante `htdemucs_fp16.onnx` requiere WebGPU con la extension `shader-f16`; en GPUs sin esa extension debe usarse la variante float32.
- No se dispone de cifras de VRAM ni de latencia/throughput en la informacion proporcionada; el rendimiento dependera del dispositivo del cliente.
- Opciones de despliegue documentadas: ONNX Runtime Web en el navegador. El repositorio no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelos).
- El tamano del repositorio es de 0,9 GB, lo que condiciona la carga inicial en una aplicacion web.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChordWave models (este repo) | Separacion, beats, acordes | no disponible | Entradas fijas por modelo | MIT | ONNX para navegador |
| Demucs (facebookresearch/demucs) | Separacion de fuentes | no disponible | no disponible | Licencia Demucs (ver `LICENSES/demucs.txt`) | PyTorch upstream |
| Beat This! (CPJKU/beat_this) | Beats y downbeats | no disponible | `spect [1, 1500, 128]` | Licencia Beat This (ver `LICENSES/beat_this.txt`) | PyTorch upstream |
| BTC (jayg996/BTC-ISMIR19) | Reconocimiento de acordes | no disponible | `features [1, 108, 144]` | Licencia BTC (ver `LICENSES/btc.txt`) | PyTorch upstream |

Las alternativas listadas son los propios proyectos upstream de los que derivan los modelos de este repositorio; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no entrena modelos nuevos: es un snapshot fijado de conversiones y checkpoints de terceros; las mejoras dependen de los proyectos upstream.
- La licencia del repositorio es MIT, pero los pesos de Demucs se rigen por la licencia de `facebookresearch/demucs` incluida en `LICENSES/demucs.txt`; conviene revisarla antes de uso comercial.
- La conversion float32 de Demucs proviene de `timcsy/demucs-web-onnx`, que no tiene fichero de licencia propio (su proyecto companero es MIT); es un caveat a verificar en produccion.
- Las entradas tienen formas fijas (por ejemplo, 1500 frames en Beat This! y 108x144 en BTC), lo que limita el procesamiento de audio de duracion arbitraria sin troceado previo.
- No hay informacion sobre sesgos, tasa de alucinacion ni cobertura de generos musicales; el rendimiento puede degradarse en repertorios alejados de los datos de entrenamiento originales.
- El rendimiento en navegador depende de WebGPU y de la GPU del cliente; en equipos sin soporte la ruta WASM puede ser notablemente mas lenta.
- El repositorio no documenta versionado semantico de los modelos; la aplicacion depende de un commit fijo, por lo que actualizar implica cambiar la referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ichinaski/chordwave-models
- Repositorio ChordWave: https://github.com/ichinaski/chordwave
- Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Demucs mantenido: https://github.com/adefossez/demucs
- Conversion float32 de Demucs: https://huggingface.co/timcsy/demucs-web-onnx
- Proyecto demucs-web: https://github.com/timcsy/demucs-web
- Conversion float16 de Demucs: https://huggingface.co/kreiners/htdemucs-fp16-web-onnx
- Conversion 6 stems WebGPU: https://huggingface.co/kramp/htdemucs-6s-webgpu-onnx
- Conversion 6 stems original: https://huggingface.co/StemSplitio/htdemucs-6s-onnx
- Beat This! (JKU Linz): https://github.com/CPJKU/beat_this
- BTC (reconocimiento de acordes): https://github.com/jayg996/BTC-ISMIR19
