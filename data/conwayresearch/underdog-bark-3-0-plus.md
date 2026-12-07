# ConwayResearch/Underdog-Bark-3.0-Plus

## Resumen

Underdog Bark 3.0 Plus es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por ConwayResearch, afinado a partir de nvidia/parakeet-tdt-0.6b-v3. Con 0,6 mil millones de parametros, se distribuye en un fichero de pesos comprimido de solo 180 MB (formato propietario `model.bark`) y alcanza un 4,76 % de tasa de error de palabra (WER) promedio en los siete conjuntos ingleses del Open ASR Leaderboard. Segun la model card, supera en precision a modelos entre 10 y 14 veces mas grandes, incluidos Parakeet TDT 0.6B v3 (4,94 %), Qwen3-ASR-0.6B (5,16 %) y Whisper large-v3 (6,04 %).

Su propuesta principal es la transcripcion en dispositivo (on-device) con alta precision y huella minima: el runtime nativo de Underdog, escrito en Swift, descomprime los pesos en memoria en unos 2 segundos sobre Apple silicon y ejecuta la inferencia con MLX, sin depender de Python ni enviar audio a la nube. Tambien se puede usar desde Python con `transformers` y con un loader propio (`bark_loader.py`) sobre CUDA, CPU o MPS.

El modelo es relevante para quienes necesitan ASR privado, de baja latencia y con requisitos de memoria muy contenidos (portatiles, moviles, entornos sin GPU dedicada). Su licencia es no comercial (CC BY-NC 4.0), lo que limita su adopcion en productos comerciales sin acuerdo adicional con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de nvidia/parakeet-tdt-0.6b-v3; la model card no detalla la arquitectura interna) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo procesa audio; la model card advierte que la memoria crece con la duracion del audio) |
| Tipos de cuantizacion | no disponible; se distribuye con pesos de bajo bit en formato propietario `model.bark` (180 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | `model.bark` (formato propietario empaquetado) y carpeta MLX (`mlx/`); no se mencionan safetensors ni GGUF |
| Tamano del repo | 0,6 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Metricas declaradas | WER |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo mas alla de indicar que es un finetune de nvidia/parakeet-tdt-0.6b-v3, un modelo ASR de 0,6B parametros. Tampoco detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en ASR). Los detalles tecnicos disponibles se centran en el empaquetado y la ejecucion: los pesos se guardan en un fichero `model.bark` que el runtime nativo de Underdog descomprime en memoria, y que el loader de Python (`bark_loader.py`) reconstruye de forma bit-identica. El autor verifica el fichero descargado contra un tamano y un SHA-256 fijados.

La innovacion destacable no esta en el entrenamiento sino en el despliegue: pesos de bajo bit en un contenedor propietario, un runtime Swift nativo sobre MLX para Apple silicon y una ruta alternativa en Python compatible con CUDA, CPU y MPS. La funcion `transcribe` anade 0,25 s de silencio antes del audio, ajuste con el que se obtuvieron las cifras publicadas. En MLX, la transcripcion se hace en una sola pasada, por lo que la memoria crece con la duracion del fichero (un audio de 10 minutos alcanzo unos 15 GB de pico en un M2 de 16 GB).

## Capacidades

- Transcripcion de voz a texto en ingles con alta precision en dominios diversos: conversacional (LS clean/other), reuniones (AMI), earnings calls, discurso parlamentario (VoxPopuli), GigaSpeech y SPGISpeech.
- Manejo de habla disfluente: transcribe literalmente muletillas ("um", "uh"), reinicios y repeticiones, sin limpiarlas (3,21 % WER en DisfluencySpeech).
- Ejecucion en dispositivo: el runtime nativo de Underdog procesa el audio localmente, sin salir del dispositivo.
- Inferencia en Apple silicon via MLX (unos 41x tiempo real en un M2) y en CUDA, CPU o MPS via el loader de Python.
- Integracion con `transformers` como pipeline `automatic-speech-recognition`.
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento; es un modelo exclusivamente ASR.
- Multilingue: no; solo ingles.

## Casos de uso

- Dictado en aplicaciones de escritorio para macOS: el runtime nativo Swift con MLX permite transcribir en local con privacidad total; una variante del mismo autor (Bark 3.0 Clean) elimina muletillas y reinicios, lo que encaja en herramientas de dictado.
- Transcripcion de reuniones y notas de voz: con 7,76 % WER en AMI y capacidad de procesar audio conversacional, es adecuado para generar actas o resumenes posteriores, troceando el audio en segmentos de pocos minutos si la memoria es limitada.
- Subtitulado y archivado de contenido audiovisual en ingles: el WER de 1,92 % en VoxPopuli y 3,64 % en SPGISpeech lo hacen util para transcripcion de discurso formal y locuciones limpias.
- Analisis de llamadas de atencion al cliente o earnings calls: el 6,70 % en Earnings-22 permite indexar y buscar conversaciones de negocio, aunque la licencia no comercial obliga a revisar el uso en produccion.
- Prototipado e investigacion en ASR de bajo consumo: sirve como referencia de precision por tamano (frontera de 163 MB a 1,25 GB de la familia Bark 3.0) para comparar tecnicas de compresion y cuantizacion.
- Aplicaciones moviles o embebidas con restricciones de memoria: el fichero de 180 MB y la ejecucion sin Python facilitan integrar ASR en dispositivos Apple sin GPU dedicada.
- Pipeline de transcripcion por lotes en servidor con CUDA: el loader de Python permite procesar ficheros con `transformers` y PyTorch en GPU, util para backfills de audio ya almacenado.

## Benchmarks y rendimiento

WER (%) en los siete conjuntos ingleses del Open ASR Leaderboard (menor es mejor). Las filas de Bark usan el codigo de puntuacion del leaderboard pero aun no figuran en el; las filas marcadas con † son las publicadas por el leaderboard a 9 de octubre de 2026.

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Promedio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bark 3.0 Pro | 1.254 MB | 1,38 | 3,11 | 7,16 | 5,65 | 7,46 | 3,54 | 1,70 | 4,29 |
| **Bark 3.0 Plus** | **180 MB** | 1,71 | 3,82 | 7,76 | 6,70 | 7,77 | 3,64 | 1,92 | 4,76 |
| Bark 3.0 | 163 MB | 1,89 | 4,08 | 7,82 | 7,05 | 7,95 | 3,72 | 2,05 | 4,94 |
| Phonon-2† | 164 MB | 1,73 | 3,92 | 9,32 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Parakeet TDT 0.6B v3† | 2.508 MB | 1,52 | 3,13 | 9,42 | 5,85 | 7,99 | 3,63 | 3,05 | 4,94 |
| Qwen3-ASR-0.6B† | 1.876 MB | 1,70 | 4,01 | 9,33 | 7,83 | 7,62 | 2,74 | 2,90 | 5,16 |
| Whisper large-v3† | 9.261 MB | 1,56 | 3,52 | 13,63 | 7,99 | 8,35 | 2,71 | 4,53 | 6,04 |
| Whisper large-v3-turbo† | 1.618 MB | 2,13 | 3,71 | 13,88 | 8,09 | 8,47 | 2,79 | 7,02 | 6,58 |

Habla disfluente (DisfluencySpeech, 250 clips, transcripcion literal con muletillas):

| Modelo | WER (%) |
|---|---:|
| Bark 3.0 Pro | 2,95 |
| Bark 3.0 | 3,15 |
| Bark 3.0 Plus | 3,21 |
| Phonon-2 | 3,39 |

Rendimiento declarado: unos 1,5 segundos por minuto de audio (41x tiempo real) en un portatil Apple M2 con mlx-audio estandar.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero de pesos ocupa 180 MB; el runtime MLX descomprime los pesos en memoria (unos 2 segundos en Apple silicon). La memoria de inferencia crece con la duracion del audio: en un M2 de 16 GB, un fichero de 10 minutos alcanzo unos 15 GB de pico.
- GPU recomendadas: no se especifican modelos concretos. El loader de Python soporta `cuda`, `cpu` y `mps`; el runtime nativo esta orientado a Apple silicon (MLX).
- GPU de consumo: cabe en Apple silicon (M1/M2/M3 y posteriores); en Mac de 8 o 16 GB se recomienda trocear grabaciones largas en segmentos de pocos minutos. No hay datos publicados para GPU NVIDIA de consumo.
- Opciones de despliegue: runtime nativo Underdog (Swift + MLX, sin Python), `bark_mlx.py` con mlx-audio, y `bark_loader.py` con `transformers`, PyTorch y `constriction`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41x tiempo real en Apple M2 (1,5 s por minuto de audio) con mlx-audio estandar. Sin datos para CUDA o CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Descarga | WER medio (7 sets EN) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Underdog Bark 3.0 Plus | 0,6B | 180 MB | 4,76 | CC BY-NC 4.0 | Hugging Face; runtime Underdog |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | 2.508 MB | 4,94 | no disponible en la informacion | Hugging Face (modelo base) |
| Qwen3-ASR-0.6B | 0,6B | 1.876 MB | 5,16 | no disponible en la informacion | Hugging Face |
| Whisper large-v3-turbo | ~0,8B | 1.618 MB | 6,58 | no disponible en la informacion | Hugging Face, ecosistema amplio |

La ventaja de Bark 3.0 Plus es la relacion precision/tamano: con 180 MB supera en promedio a los tres modelos comparados, todos ellos con descargas entre 9 y 14 veces mayores. A cambio, su licencia no comercial y su formato de pesos propietario limitan la portabilidad frente a alternativas con safetensors o GGUF.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, lo que descarta su uso en entornos multilingues.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion del autor; revisar antes de integrarlo en productos o servicios de pago.
- Formato de pesos propietario (`model.bark`): requiere el loader del autor o el runtime Underdog; no es compatible directamente con ecosistemas estandar como llama.cpp o vLLM.
- Memoria creciente con la duracion del audio en la ruta MLX: ficheros largos pueden agotar la memoria de equipos de 8 o 16 GB; hay que trocear el audio.
- Riesgo de alucinacion y errores en audio ruidoso o con acentos no representados: no se publican analisis de sesgo ni de robustez fuera de los conjuntos del leaderboard.
- Transcripcion literal de disfluencias: si se necesita texto limpio, hay que usar la variante Bark 3.0 Clean o postprocesar.
- Cifras de benchmarks no verificadas de forma independiente: las filas de Bark usan el codigo del leaderboard pero aun no estan publicadas en el.
- El modelo base (Parakeet TDT 0.6B v3) y sus condiciones de licencia deben comprobarse por separado antes de cualquier uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Plus
- Variante con limpieza de disfluencias: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Clean
- Runtime Underdog: https://underdog.ai
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Open ASR Leaderboard: no disponible en la informacion proporcionada (enlace no incluido en la model card)
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada
