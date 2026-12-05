# DavidAkh/Harkn-Orchestra

## Resumen

Harkn Orchestra es un modelo de transcripcion musical automatica desarrollado por DavidAkh que convierte audio de guitarra en tablatura. Se trata de un transformer encoder-decoder de 8,7 millones de parametros, entrenado desde cero, que recibe una grabacion de guitarra y genera una secuencia de tokens que codifica cuerda, traste, tiempo, tecnica de ejecucion, rasgueos y pulsos. El modelo esta implementado con MLX, el framework de Apple para Apple Silicon, y se distribuye en formato safetensors.

El modelo aborda un problema clasico y dificil: la transcripcion automatica de tablatura requiere no solo detectar la altura de las notas sino tambien resolver la ambiguedad de en que cuerda y traste se ejecuta cada nota, ademas de identificar tecnicas como hammer-on, bend o vibrato. Harkn Orchestra lo hace con un vocabulario de 1.053 tokens que incluye pasos temporales de 10 ms, cuerdas 1-6, trastes 0-24, 13 tecnicas y marcadores de rasgueo y compas.

Su relevancia radica en el enfoque de datos: el autor genero 100.000 clips (unas 194 horas y 4,2 millones de notas) con un sintetizador de guitarra propio que compone musica original y la interpreta sobre un modelo fisico de seis cuerdas, evitando asi cualquier problema de derechos de autor. El modelo alcanza un F1 de tablatura del 89,9% y un F1 de pitch del 93,2% en test sintetico, aunque su rendimiento en audio real es notablemente inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con front-end convolucional (2 x Conv1d, kernel 3) |
| Parametros totales | 8.685.597 (8,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 10 segundos de audio; 8.192 tokens por lote en entrenamiento |
| Tipos de cuantizacion | float16 (inferencia opcional con `--fp16`), float32; no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | en (etiquetas y documentacion; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder clasico. La entrada de audio (22,05 kHz mono, hasta 10 s) se transforma en un espectrograma de constant-Q con 252 bins, 3 por semitono, empezando en D2, con hop de 512 (aproximadamente 23 ms). Ese espectrograma pasa por dos capas Conv1d de kernel 3 y entra en un encoder transformer de 4 capas con dimension 256 y 4 cabezas de atencion. El decoder, tambien de 4 capas, hace atencion cruzada sobre la representacion de audio y genera los tokens de tablatura uno a uno de forma greedy, sin cache de clave-valor.

El vocabulario de 1.053 tokens cubre pasos temporales (`time_0` a `time_1000`, en incrementos de 10 ms), cuerdas (`string_1` a `string_6`), trastes (`fret_0` a `fret_24` y `fret_x` para nota muerta), 13 tecnicas (hammer-on, pull-off, slide, slide-out, bends de medio, entero y 1,5 tonos, release, vibrato, armonico, palm mute, ghost note y let ring) y marcadores de rasgueo (`strum_down`, `strum_up`) y compas (`beat`, `downbeat`). El tokenizador reconstruye sin perdida los 100.000 clips de entrenamiento.

El entrenamiento se realizo en un unico Mac Studio durante aproximadamente 23 horas, con precision mixta (float16 en computo, float32 en pesos maestros y escalado dinamico de perdida), 60 epocas y unos 140.000 pasos con lotes de 8.192 tokens, learning rate 5e-4 y 1.000 pasos de warmup. La perdida de validacion alcanzo su minimo en la epoca 33 (0,2835) y ese es el checkpoint publicado; a partir de ahi el modelo empieza a sobreajustar. Los datos se dividieron por partitura para evitar fugas: 90.079 clips de entrenamiento, 4.972 de validacion y 4.949 de test. La composicion incluye guitarras electrica (36%), de acero (28%) y nylon (16%), con fisica de cuerdas, pastillas, amplificadores, efectos, ruido y sala aleatorizados; el 55% es guitarra sola, el 25% guitarra en mezcla de banda y el 20% musica sin guitarra (el modelo inventa una parte de guitarra).

## Capacidades

- Transcripcion de audio de guitarra a tablatura ASCII y a JSON estructurado con onset, cuerda, traste y tecnicas por nota.
- Deteccion de altura (pitch) con F1 del 93,2% en test sintetico.
- Asignacion de cuerda y traste con F1 del 89,9% en test sintetico (±50 ms).
- Identificacion de 13 tecnicas de ejecucion: hammer-on, pull-off, slide, slide-out, bends de medio, entero y 1,5 tonos, release, vibrato, armonico, palm mute, ghost note y let ring.
- Deteccion de rasgueos hacia abajo y hacia arriba, agrupando notas de acorde.
- Marcado de pulsos y tiempos fuertes (`beat`, `downbeat`).
- Procesamiento de grabaciones largas en ventanas de 10 segundos.
- Acepta cualquier formato de audio legible por librosa.
- Generacion de una parte de guitarra para musica que no la contiene (capacidad derivada del 20% de datos sin guitarra).
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un modelo especializado de transcripcion.

## Casos de uso

- Transcripcion de riffs propios para guitarristas: el usuario graba una idea en su telefono o interfaz y obtiene la tablatura en ASCII o JSON, util para documentar composiciones rapidamente sin escribir la tablatura a mano.
- Generacion de tablaturas para bibliotecas de ejercicios: con grabaciones de arpegios, escalas y acordes de potencia, el modelo produce tablatura etiquetada con tecnica, aprovechable en plataformas de aprendizaje de guitarra.
- Analisis de tecnicas de ejecucion en grabaciones: al etiquetar hammer-ons, bends y vibrato, permite estudiar el estilo tecnico de un interprete o comparar ejecuciones.
- Prototipado en produccion musical: transcribir una linea de guitarra a notacion estructurada para integrarla en un DAW o en un pipeline de notacion (MusicXML, MIDI) mediante postproceso del JSON de salida.
- Investigacion en transcripcion automatica: el modelo y su dataset sintetico etiquetado sirven como linea base reproducible para comparar arquitecturas de transcripcion de tablatura, dado que el codigo y los pesos son abiertos (MIT).
- Educacion musical asistida: un profesor puede grabar un fragmento y obtener la tablatura con marcas de tecnica para compartirla con el alumno, con la advertencia de que conviene revisar la asignacion de cuerdas.
- Generacion de partes de guitarra sobre una mezcla: para musica sin guitarra, el modelo propone una parte, util en maquetas o ejercicios de arreglo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tab F1 (cuerda + traste, ±50 ms) | 89,9% |
| Pitch F1 | 93,2% |
| Clips transcritos perfectamente | 50% |
| Pitch correcto en audio real (60 notas) | 55/60 (92%) |
| Cuerda y traste exactos en audio real | 20/60 (54%) |
| Una sola nota escrita en audio real | 41/60 |

Los resultados de las tres primeras filas corresponden a 4.949 clips de test sintetico cuyas partituras nunca aparecieron en entrenamiento. Las tres ultimas filas provienen de 60 grabaciones cortas de nota suelta con la guitarra real del autor, cubriendo las seis cuerdas y trastes 0-19; el modelo nunca entreno con audio real. No se han publicado comparaciones con otros modelos de transcripcion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 y aproximadamente 0,5 GB en float16, dado el tamano de 8,7 M de parametros; el cuello de botella es el procesamiento del espectrograma y la generacion secuencial, no la memoria.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX, que es la via nativa y la usada en entrenamiento. En Linux se puede instalar `mlx[cpu]` junto con librosa y soundfile, pero sin aceleracion GPU.
- Cabe en cualquier GPU consumer, pero el modelo esta pensado para MLX; no se documenta soporte para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Opciones de despliegue: script `transcribe.py` incluido en el repositorio, con flags `--json` para exportar notas y `--fp16` para acelerar en Apple Silicon. Uso desde Python mediante `load_model`, `transcribe` y `ascii_tab`.
- Latencia y throughput: no se publican cifras exactas. El autor advierte que en CPU pura la generacion greedy sin cache de clave-valor tarda de uno a varios minutos por cada ventana de 10 segundos; en GPU de Apple es sensiblemente mas rapido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, Basic Pitch (Spotify) y MT3 (Google) abordan la transcripcion multipista a MIDI, mientras que Harkn Orchestra se limita a guitarra de seis cuerdas en afinacion estandar y produce tablatura con tecnica, no solo MIDI. No se han publicado comparaciones directas de rendimiento entre estos sistemas y Harkn Orchestra.

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harkn Orchestra | 8,7 M | ventanas de 10 s | tablatura con tecnica | MIT | Hugging Face, MLX |
| Basic Pitch | no disponible | no disponible | MIDI multipista | no disponible | abierto |
| MT3 | no disponible | no disponible | MIDI multipista | no disponible | abierto |

## Limitaciones y advertencias

- La mayoria de las metricas publicadas provienen de audio sintetico; en grabaciones reales el rendimiento cae de forma notable (54% de acierto exacto en cuerda y traste frente al 89,9% sintetico).
- La eleccion de cuerda es el punto debil: una nota aislada puede tocarse en varias posiciones del mastil y el modelo a menudo elige otra igualmente valida, o repite la nota o anade un acorde.
- Solo guitarra de seis cuerdas en afinacion estandar; no soporta bajo, piano, afinaciones alternativas ni cejilla.
- Ventanas de 10 segundos: una nota que suena a caballo entre dos ventanas puede cortarse o duplicarse.
- Generacion greedy sin cache de clave-valor, lo que la hace lenta en CPU (de uno a varios minutos por ventana de 10 s).
- El modelo sobreajusto a partir de la epoca 33; el checkpoint publicado es el de validacion minima, no el de mas epocas.
- Riesgo de alucinacion en el sentido de inventar notas o tecnicas cuando la senal es ambigua o contiene instrumentos distintos de la guitarra.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la precision en produccion; conviene validar las transcripciones antes de usarlas en contextos criticos.
- El modelo no procesa lenguaje natural ni instrucciones; su unica tarea es la transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAkh/Harkn-Orchestra
- MLX (framework de Apple): https://github.com/ml-explore/mlx
- Perfil del autor en Hugging Face: https://huggingface.co/DavidAkh
