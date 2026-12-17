# mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder

## Resumen

MS2 Latent Encoder es un codificador de audio de 41 millones de parametros desarrollado por el usuario mcnameface, disenado para convertir audio estereo a 48 kHz en el espacio latente del decodificador de ACE Music v1 Flash. El modelo transforma cualquier cancion en una representacion latente de 128 canales a 25 Hz (un frame cada 1920 muestras) mediante una unica pasada forward, sin optimizacion por cancion, y es capaz de codificar 40 segundos de audio en menos de un segundo en una RTX 3090.

Su relevancia radica en que habilita el uso del ecosistema ACE Music v1 Flash sobre audio arbitrario: el latente generado puede decodificarse de vuelta a la cancion con el decodificador Flash o enviarse al DiT para tareas de covers, remixes y continuaciones. La arquitectura combina un tronco basado en STFT con un "bass patch" que compara el bajo de la entrada con el renderizado del decodificador para corregir el latente en las direcciones que determinan el tono del bajo. El modelo se distribuye bajo la licencia comunitaria ACE Music v1 Flash y esta etiquetado como solo para investigacion y aprendizaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador latente de audio con tronco STFT y modulo de correccion de graves (bass patch); no disponible el detalle exacto de capas |
| Parametros totales | 41M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio completo; ejemplo de 89 s en una pasada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | ace-music-v1-flash-community-license (codigo Apache 2.0) |
| Formato de pesos | safetensors (repo de 0.3 GB) |

## Arquitectura y entrenamiento

El MS2 Latent Encoder mapea audio estereo de 48 kHz al latente del decodificador de ACE Music v1 Flash: 128 canales a 25 Hz, con un frame por cada 1920 muestras. El flujo de datos pasa por un STFT hacia un tronco (trunk) cuyo latente alimenta tanto al bass patch como a la esquina baja del decodificador Flash. El bass patch compara el bajo de la entrada con el renderizado del decodificador del latente del tronco y corrige el latente en las pocas direcciones que fijan el tono del bajo del decodificador; por ello, la codificacion carga tambien el decodificador Flash (solo se ejecutan sus bins de frecuencia mas bajos).

El modelo se entrena sobre el corpus "ACE Music v1 Flash minted corpus" (dataset de scragnog en Hugging Face). La model card referencia un archivo RECIPE.md con la arquitectura, los datos, las etapas de entrenamiento y la justificacion de cada decision. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si hubo tecnicas de RLHF o DPO. En una prueba de ida y vuelta sobre una cancion generada (fc04940, 89 s, fuera de entrenamiento), el latente de MS2 presenta un error cuadratico relativo de 0,011 frente al latente verdadero y una similitud coseno media por frame de 0,9946; el audio re-decodificado mide 13,7 dB de SNR de forma de onda frente al audio del corpus.

## Capacidades

- Codificacion de audio estereo a 48 kHz en latentes de 128 canales a 25 Hz (25 frames por segundo).
- Inferencia en una sola pasada forward, sin optimizacion por cancion.
- Velocidad: codifica 40 s de audio en menos de un segundo en una RTX 3090.
- Round trip: el latente puede decodificarse con el decodificador Flash para reconstruir la cancion.
- Interoperabilidad con el DiT de ACE Music v1 Flash para covers, remixes y continuaciones.
- Correccion de graves integrada mediante el bass patch, que mejora la fidelidad del bajo en la reconstruccion.
- Extraccion de caracteristicas (pipeline feature-extraction) para pipelines de musica y audio.
- No es un modelo generativo de texto: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reconstruccion y transcodificacion de canciones: codificar un archivo FLAC/WAV con MS2 y decodificarlo con el decodificador Flash para obtener una version renderizada por el modelo, util para normalizar el formato de un catalogo musical.
- Covers y remixes: codificar una cancion existente a latente y enviarlo al DiT de ACE Music v1 Flash para generar variaciones estilisticas o remezclas manteniendo la estructura armonica.
- Continuaciones musicales: obtener el latente de una pista y usarlo como prefijo para que el DiT genere continuaciones coherentes con el material original.
- Preprocesado para pipelines de generacion musical: convertir audio real a latentes compatibles con el ecosistema ACE Music, habilitando fine-tuning o condicionamiento sobre canciones propias.
- Investigacion en representaciones latentes de audio: el modelo permite estudiar la fidelidad del espacio latente del decodificador Flash (error cuadratico relativo, similitud coseno por frame) sobre audio real y generado.
- Limpieza y mejora de audio: combinado con herramientas del ecosistema como Hissyfilter, el round trip MS2 + decodificador + filtro permite reducir ruido de fondo en grabaciones (la model card incluye ejemplos con grabaciones de dominio publico).
- Extraccion de caracteristicas para analisis musical: los latentes de 128 canales a 25 Hz sirven como representacion compacta para tareas posteriores de clasificacion, segmentacion o recuperacion de audio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error cuadratico relativo del latente (fc04940, 89 s, fuera de entrenamiento) | 0,011 |
| Similitud coseno media por frame frente al latente verdadero | 0,9946 |
| SNR de forma de onda del audio re-decodificado frente al audio del corpus | 13,7 dB |
| SNR del latente verdadero decodificado frente al audio del corpus | 41,4 dB |
| Tiempo de codificacion de 40 s de audio en RTX 3090 | menos de 1 segundo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de audio y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,3 GB en safetensors, por lo que el modelo cabe holgadamente en cualquier GPU consumer. La codificacion requiere cargar tambien el decodificador Flash (solo sus bins de frecuencia mas bajos).
- GPU recomendadas: RTX 3090 (referencia del autor, menos de 1 s para 40 s de audio); cualquier GPU con suficiente VRAM para el modelo y el decodificador.
- Cabe en GPU consumer: si, dado el tamano de 41M de parametros y el repositorio de 0,3 GB.
- Opciones de despliegue: inferencia via PyTorch (libreria pytorch); la model card muestra el comando `python -m ms2_latent_encoder song.flac song.npy --weights ms2_latent_encoder.safetensors --decoder models/decoder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de audio).
- Latencia y throughput: 40 s de audio en menos de 1 s en RTX 3090; el resto de configuraciones no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de codificacion latente para decodificadores de audio musical con las mismas caracteristicas (128 canales a 25 Hz, 48 kHz estereo, 41M de parametros).

## Limitaciones y advertencias

- Licencia restrictiva: los pesos usan la ACE Music v1 Flash Community License, etiquetada como "research and learning only"; el uso comercial requiere revisar los terminos de la licencia enlazada.
- El modelo esta acoplado al decodificador de ACE Music v1 Flash: los latentes solo son interpretables por ese decodificador y su DiT asociado.
- La codificacion carga el decodificador Flash (bins de frecuencia mas bajos), lo que anade requisitos de memoria y dependencias mas alla del propio codificador.
- La reconstruccion no es perfecta: el round trip mide 13,7 dB de SNR frente a los 41,4 dB del latente verdadero, por lo que hay perdida de fidelidad respecto al audio original.
- El bass patch corrige solo las direcciones que determinan el tono del bajo; otras caracteristicas musicales pueden degradarse en la reconstruccion.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni comportamiento con generos musicales no representados.
- No hay datos publicados sobre cuantizacion ni sobre despliegue en entornos de produccion.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica un ecosistema muy incipiente y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder
- Modelo base ACE Music V1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Dataset ACE Music v1 Flash minted corpus: https://huggingface.co/datasets/scragnog/ace-music-flash-minted-corpus
- Hissyfilter (herramienta complementaria): https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter
- Licencia de pesos: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder/blob/main/LICENSE-ACE-Music-v1-Flash
- Sitio de ACE Music: https://acemusic.ai
