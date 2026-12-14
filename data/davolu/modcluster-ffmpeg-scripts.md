# davolu/modcluster-ffmpeg-scripts

## Resumen

ModCluster FFmpeg script writer es un modelo especializado de generacion de codigo desarrollado por davolu, publicado bajo el paraguas del proyecto ModCluster. Su unica tarea es convertir una peticion en lenguaje natural sobre edicion de video o audio en un script Python legible que invoca FFmpeg paso a paso. Con 63,4 MB en cuantizacion int4 y un consumo de RAM de aproximadamente 74 MB, esta disenado para ejecutarse en CPU convencional sin GPU.

El modelo parte de un base de 116M parametros con arquitectura Mamba y un cabezal de copia (copy-head) para tokens de identificadores y numeros, lo que permite reproducir con exactitud nombres de fichero, marcas de tiempo y tamanos. Se ha afinado con 16.915 ejemplos generados programaticamente y verificados mediante ejecucion real con ffprobe. Su relevancia radica en que demuestra que un modelo diminuto y especializado puede superar ampliamente a un modelo generalista de Python en una tarea acotada, con un coste de inferencia minimo y ejecucion local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba con copy-head (base ModCluster 116M) |
| Parametros totales | 116M (modelo base); tamano del fichero 63,4 MB en int4 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4, group 64 (cuantizacion-aware training en el ultimo 30% de pasos) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (runtime C propio, cr4gen.c) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mamba de 116M parametros, un modelo de espacio de estados (SSM) en lugar de un transformer clasico, lo que explica su bajo coste de memoria y su buen rendimiento en CPU. Incorpora un copy-head que cubre tokens de identificadores y numeros, de modo que nombres de fichero, timestamps y tamanos se copian literalmente en lugar de generarse de forma aproximada. El runtime de inferencia es un pequeno programa en C (cr4gen.c) que se compila con make.

El entrenamiento es completamente programatico: se genero una taxonomia amplia de tareas FFmpeg con variaciones de redaccion, erratas, peticiones multi-paso y turnos de seguimiento. Cada script generado se ejecuto sobre medios sinteticos (testsrc/sine) y solo se conservaron los que terminaron con codigo 0 y pasaron una comprobacion con ffprobe (98,3% de los ejecutados). El conjunto final consta de 16.915 ejemplos: 8.901 originales verificados mas 8.368 copias con ficheros renombrados de forma consistente. Se realizaron 10 epocas en una primera ronda y 6 epocas adicionales con las copias renombradas, con cuantizacion-aware training en el ultimo 30% de pasos. Todo el computo se ejecuto en una H200 en unos minutos, con un coste total inferior a 2 dolares.

## Capacidades

- Generacion de scripts Python que invocan FFmpeg paso a paso, con un helper `run(cmd)` y comentarios numerados por paso.
- Cobertura de tareas: recorte, concatenacion, escalado, crop, rotacion/volteo, velocidad, compresion a tamano objetivo, conversion de formatos y codecs, extraccion/reemplazo/mezcla/silencio de audio, denoise, normalizacion de sonoridad, volumen, eliminacion de silencios, subtitulos quemados, marca de agua/overlay, overlay de texto, fundidos, GIFs, miniaturas/fotogramas, secuencia de imagenes a video, imagen fija + audio a video, picture-in-picture, side-by-side/stacked, reencuadre vertical 9:16, cambio de fps, desfase de sincronizacion de audio y stream copy frente a re-encode.
- Manejo de peticiones multi-parte y turnos de seguimiento (por ejemplo, "still too big, get it under 16 MB" produce un bitrate calculado a partir de la duracion y un encode en dos pasadas).
- Copia exacta de nombres de fichero, marcas de tiempo y tamanos gracias al copy-head.
- Ejecucion local en CPU sin salida de datos a la nube.
- Ejecutor seguro (`mcff_exec.py`) que no ejecuta el Python generado: parsea con `ast`, extrae las listas `run([...])`, permite solo un subconjunto minimo de expresiones, restringe a `ffmpeg`/`ffprobe`, rechaza metacaracteres de shell, URLs, rutas absolutas y `..`, y verifica la salida con ffprobe.

## Casos de uso

- Automatizacion de procesado de medios en pipelines locales: el modelo convierte una peticion en lenguaje natural en un script reproducible que se puede revisar antes de ejecutar, con el ejecutor seguro como capa de validacion para evitar comandos peligrosos.
- Compresion a tamano objetivo en flujos de publicacion: ante una peticion como "get it under 16 MB", el modelo calcula el bitrate a partir de la duracion y genera un encode en dos pasadas, util para plataformas con limites de tamano.
- Reframing vertical 9:16 para redes sociales: el modelo genera comandos de crop y escalado para convertir contenido horizontal en vertical, integrable en un proceso por lotes sobre una carpeta de videos.
- Limpieza de audio en grabaciones de clase o reunion: como muestra el ejemplo de la model card, genera un filtro de audio (highpass, lowpass, afftdn) manteniendo el video intacto mediante stream copy.
- Generacion de miniaturas y GIFs a partir de videos: util para catalogos de contenido o previsualizaciones en interfaces web, con scripts que extraen fotogramas o crean GIFs con parametros concretos.
- Asistente de edicion para usuarios no tecnicos: el modelo traduce peticiones coloquiales ("add logo.png bottom-right", "remove silence") en comandos FFmpeg legibles, con la opcion `--dry-run` para mostrar los comandos antes de ejecutarlos.
- Procesado por lotes en servidores sin GPU: al requerir solo unos 74 MB de RAM y ejecutarse en CPU, es adecuado para entornos con recursos limitados donde no se justifica un modelo grande.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto de test retenido de 400 peticiones sinteticas con redacciones, nombres de fichero y combinaciones de tareas no vistas (56 son turnos de seguimiento). Cada script generado se ejecuto sobre medios sinteticos y se comprobo con ffprobe.

| Metrica | Base Python (sin fine-tune), n=40 | Este modelo, n=400 |
|---|---|---|
| Parsea correctamente | 60% | 100% |
| Ejecuta (exit 0) | 0% | 94,0% |
| Salida pasa la comprobacion de propiedad | 0% | 86,8% |
| Copia exacta de nombres/tiempos/tamanos | 0% | 89,5% |

Desglose adicional: turnos de seguimiento 89,3% de aprobados; por numero de operaciones, 1 op 89,0%, 2 ops 78,4%, 3 o mas 67,9%. La coincidencia exacta de cadena con el script de referencia es del 24,5% (muchos scripts distintos son validos).

Rendimiento de inferencia (Intel Xeon, AVX-512): 36 tok/s en 1 hilo, 86 en 2 hilos, 157 en 4 hilos. Un script tipico de unas 190 tokens tarda aproximadamente 1,5 s en 4 hilos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 63,4 MB en disco (int4, group 64) y unos 74 MB de RAM en pico.
- GPU recomendadas: no aplica; esta disenado para CPU. Funciona en cualquier CPU x86 con AVX-512 para el rendimiento indicado.
- Cabe en cualquier equipo consumer: si, incluidos portatiles y equipos de gama baja, al consumir menos de 100 MB de RAM.
- Opciones de despliegue: runtime C propio (`cr4gen.c`, se compila con make) mas CLI en Python (`executor/mcff_cli.py`) y ejecutor seguro (`executor/mcff_exec.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 1,5 s por script tipico en 4 hilos; 157 tok/s en 4 hilos con AVX-512.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. El unico punto de comparacion aportado es el modelo base de Python sin fine-tune (60% de parseo, 0% de ejecucion, 0% de aprobacion de propiedad), frente al 100%, 94,0% y 86,8% de este modelo respectivamente. No hay datos sobre alternativas como CodeLlama, Qwen-Coder u otros modelos de generacion de codigo en esta ficha.

## Limitaciones y advertencias

- El modelo puede omitir pasos en peticiones multi-parte: la model card documenta un caso en el que, ante "cut lecture.mp4 from 0:05 to 0:25, make it 360p and add logo.png in the bottom-right corner", recorto y anadio el logo correctamente pero omitio el paso de 360p.
- La tasa de aprobacion cae con el numero de operaciones: 89,0% con 1 op, 78,4% con 2 ops y 67,9% con 3 o mas.
- Solo soporta ingles; no hay datos de rendimiento en castellano.
- La coincidencia exacta con el script de referencia es baja (24,5%), aunque la model card senala que muchos scripts distintos son validos.
- El generador de datos y el codigo de entrenamiento no forman parte del repositorio, lo que limita la reproducibilidad del fine-tuning.
- El ejecutor seguro no ejecuta el Python generado, sino que parsea las listas de comandos; aun asi, conviene revisar los comandos con `--dry-run` antes de ejecutar en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un especialista acotado a FFmpeg y no debe usarse para tareas generales de generacion de codigo.
- No se dispone de datos sobre longitud de contexto ni sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-ffmpeg-scripts
- Proyecto ModCluster: https://modcluster.com
