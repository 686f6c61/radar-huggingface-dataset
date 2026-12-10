# ItsCats/band-to-piano-cover

## Resumen

Band to Piano Cover (C1) es un modelo de audio a partitura de piano desarrollado por ItsCats y utilizado en la aplicacion Piano2Vision. Su funcion es convertir una mezcla completa de banda (bateria, bajo, guitarras, teclados y voz) en un arreglo de piano a dos manos: la melodia en la mano derecha y el bajo con los acordes en la izquierda. Ademas, marca cada pulso y cada linea de compas sobre la transcripcion.

El modelo es deliberadamente pequeno: unos 2,5 millones de parametros y un unico archivo ONNX de 6,1 MB con pesos en float16, lo que permite ejecutarlo en el navegador, incluso en telefonos moviles. Internamente combina una red convolucional y recurrente inspirada en el modelo de transcripcion de piano de alta resolucion de Kong et al., con una capa adicional para la deteccion de pulsos y compases.

Se entreno desde cero (sin pesos de otros modelos) sobre Slakh2100-redux y POP909, con arreglos de piano como referencia, y se evaluo en canciones de banda y en voces reales de vocadito. Es relevante para quienes necesitan transcripcion musical ligera y ejecutable en el cliente sin infraestructura de GPU, aunque su calidad esta acotada por el tamano y por las limitaciones descritas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional + recurrente (estilo Kong et al. para transcripcion de piano de alta resolucion), con capa adicional para pulsos y compases |
| Parametros totales | Aproximadamente 2,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 10 s (160.000 muestras a 16 kHz); salida de 1001 frames a 100 fps |
| Tipos de cuantizacion | Pesos en float16 (archivo fp16.onnx); no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (modelo de audio musical); no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (float16, 6,1 MB) |

## Arquitectura y entrenamiento

La red sigue el esquema de transcripcion de piano de alta resolucion de Kong et al.: capas convolucionales para extraer caracteristicas del espectrograma y capas recurrentes para modelar la secuencia temporal, con cabeceras de salida para frame, onset, offset y velocity sobre 88 notas de piano (MIDI 21 a 108) a 100 frames por segundo. Una capa adicional predice la probabilidad de pulso y de primer pulso del compas en cada frame.

El entrenamiento se hizo desde cero en una unica RTX 4090, en dos ejecuciones de unas 10 horas cada una, sin reutilizar pesos de otros modelos. Los datos proceden de Slakh2100-redux (split de entrenamiento excluyendo Track00001 a Track00020, reservados para test) y de POP909 (canciones interpretadas con instrumentos SoundFont y los arreglos humanos de POP909 como referencia), con algunas pistas enriquecidas con una voz sintetizada similar a un cantante. Los pulsos y compases se derivan de los archivos MIDI. No se utilizaron datos no comerciales.

## Capacidades

- Transcripcion de audio de banda a piano-roll de dos manos (frame, onset, offset y velocity por nota).
- Arreglo implicito: melodia en la mano derecha y bajo/acordes en la izquierda, aprendido de los arreglos de referencia.
- Deteccion de pulsos (beat) y de primer pulso del compas (downbeat).
- Procesamiento por ventanas solapadas de 10 s para canciones completas.
- Ejecucion en navegador y en moviles gracias al formato ONNX float16 de 6,1 MB.
- No soporta tool calling, agentes ni capacidades multilingues; es un modelo puramente de audio musical.

## Casos de uso

- Generacion de videos de piano con notas cayendo: el piano-roll de salida alimenta directamente la representacion visual sincronizada con el audio original, como hace Piano2Vision en el navegador.
- Creacion de partituras simplificadas: a partir del piano-roll y de los pulsos detectados se puede renderizar notacion de dos pentagramas para aficionados que quieren tocar una version reducida de una cancion.
- Herramienta educativa de arreglo: permite comparar el arreglo automatico con el original y estudiar como se reparte melodia y acompanamiento entre manos.
- Prototipado rapido en el cliente: al ejecutarse con onnxruntime en el navegador, sirve para demos web sin backend ni GPU, con una latencia de unos 54 s por minuto de cancion segun el autor.
- Analisis ritmico ligero: las salidas de beat y downbeat permiten segmentar canciones en compases para tareas de sincronizacion, karaoke o visualizacion.
- Investigacion sobre transcripcion y arreglo: modelo pequeno y reproducible (entrenamiento en una sola GPU) util como linea base para experimentos de transcription-to-arrangement.
- Preprocesado en pipelines de musica: generar representaciones MIDI-like de una mezcla para alimentar otros sistemas sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en 20 canciones de banda de test (Slakh Track00001 a Track00020) y 25 canciones de voz real de vocadito sobre banda, medidas en la mitad de las canciones no usadas para ajuste. "Antes" corresponde al modelo de banda previo de la aplicacion con su arreglador basado en reglas.

| Metrica | Antes | C1 |
|---|---|---|
| Dificil: notas de melodia en mano derecha (cualquier octava) | 0,75 | 0,80 |
| Dificil: mano izquierda en la nota de bajo | 0,72 | 0,76 |
| Dificil: notas correctas (F-measure) | 0,75 | 0,78 |
| Facil: reproduce la nota del cantante | 0,44 | 0,58 |
| Primer pulso en su sitio (F-measure de downbeat) | 0,70 | 0,78 |
| Tempo correcto (de 20 canciones) | 15 | 17 |
| Tiempo de proceso por minuto de cancion (en navegador) | 82 s | 54 s |

## Requisitos de hardware

- Inferencia en CPU: el modelo de 6,1 MB en float16 funciona con onnxruntime en CPU sin GPU dedicada.
- VRAM: no requiere GPU; en caso de usarse, el consumo es minimo (por debajo de 1 GB).
- GPU recomendadas: no aplica; cualquier GPU compatible con onnxruntime acelera el proceso, pero no es necesaria.
- Cabe en cualquier dispositivo consumer, incluidos telefonos, al ejecutarse en el navegador.
- Despliegue: onnxruntime (Python, JavaScript/WebAssembly); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 54 s de proceso por minuto de cancion en el navegador, segun las cifras del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| Band to Piano Cover (C1) | ~2,5 M | Audio de banda a piano-roll de dos manos con beat/downbeat | CC BY 4.0 | ONNX en Hugging Face |
| Modelo de transcripcion de piano de Kong et al. | No disponible | Audio de piano a piano-roll | No disponible | Referencia academica |
| Basic Pitch (Spotify) | No disponible | Audio polifonico a notas MIDI | No disponible | Disponible como libreria |
| Modelo de banda previo de Piano2Vision | No disponible | Audio de banda a piano-roll | No disponible | Uso interno en la aplicacion |

No se dispone de datos publicados de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Por si solo no sigue bien a cantantes reales; la aplicacion localiza la melodia cantada por separado y la superpone.
- En versiones faciles de canciones cantadas, la melodia suele aparecer en la octava equivocada.
- El primer pulso del compas sigue fallando en algunas canciones, y unas pocas salen a tempo mitad o doble.
- Entrenado con instrumentos sintetizados; las mezclas muy densas o con distorsion intensa son mas dificiles.
- Riesgo de alucinacion: puede generar notas plausibles pero incorrectas en pasajes ambiguos o ruidosos.
- La licencia CC BY 4.0 permite uso comercial con atribucion ("Band to Piano Cover by Piano2Vision" y enlace a la pagina del modelo).
- POP909 deriva de canciones pop con derechos de autor, aunque el dataset es MIT; conviene revisar implicaciones si se redistribuyen derivados.
- No hay datos sobre sesgos mas alla de los musicales descritos; el modelo no procesa texto ni idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ItsCats/band-to-piano-cover
- Aplicacion Piano2Vision: https://piano2vision.com
- Slakh2100-redux: https://zenodo.org/records/4599666
- POP909: https://github.com/music-x-lab/POP909-Dataset
- vocadito: https://zenodo.org/records/5578807
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
