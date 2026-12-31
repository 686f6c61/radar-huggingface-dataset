# kobimusic/dettato-grouper

## Resumen

dettato-grouper es el tercer modelo de la coleccion dettato, desarrollada por kobimusic. Su funcion es asignar cada nota detectada en una grabacion a una pista de instrumento y etiquetar cada pista con uno de 73 instrumentos, codificados segun el programa General MIDI. El modelo no transcribe por si mismo: consume las notas, el audio a 16 kHz mono y los estados ocultos del transcriptor dettato, y produce pistas con nombre de instrumento, programa GM y las notas de cada pista con sus velocidades.

Se trata de un transformer de notas de 2,90 millones de parametros (2.896.613), un tamano muy reducido que permite ejecutarlo junto al resto de la cadena dettato en equipos modestos. Su relevancia actual radica en que cubre la fase de agrupacion por instrumento dentro de un pipeline completo de transcripcion musical a MIDI multipista, un problema historicamente resuelto con heuristicas o modelos mucho mas grandes.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, acompanados de un `config.json` con la arquitectura, el diseno de ventanas, los ajustes de decodificacion y la lista de instrumentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de notas con embeddings de tono, taps del transcriptor y tronco de carriles sobre espectrograma; 7 bloques transformer con posiciones rotatorias sobre el tiempo de ataque |
| Parametros totales | 2.896.613 (2,90 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 24 s con desplazamiento de 12 s (solapamiento del 50 %) sobre audio a 16 kHz mono |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El modelo convierte cada nota en un token. Ese token combina un embedding de tono, los numeros de la nota y tres extracciones ("taps") del transcriptor dettato: su ultima capa oculta en el ataque y a lo largo de la nota, y su salida de tallo en los primeros 200 ms. Ademas, la red construye un espectrograma y lo lee de tres formas: a traves de los parciales de la nota, del espectro en el bin de la nota y de un tronco de carriles que opera sobre el espectrograma y las notas de la ventana. A continuacion, 7 bloques transformer con posiciones rotatorias sobre el tiempo de ataque predicen el instrumento de cada nota (73 clases) y un embedding de pista de 32 numeros; una cabeza de pista nombra despues cada pista.

La decodificacion, denominada distinct-tracks decode, agrupa las notas de cada ventana por embedding e instrumento, encadena los grupos entre ventanas contiguas y los fusiona para toda la cancion. Las pistas con menos de 30 notas se pliegan en la pista grande mas similar; las pistas cortas (menos de una cuarta parte de las notas de la pieza) solo se conservan si son claramente de otro instrumento. Cada pista recibe el nombre del instrumento mas probable y las pistas con el mismo nombre se unen. Tambien se fusionan notas del mismo tono dentro de una pista separadas por menos de 30 ms. Antes de este paso, si la grabacion se desvia 10 cents o mas de A440, se remuestrea a A440 y los tiempos se reasignan al final.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre el uso de RLHF o DPO. El autor indica que los ajustes de decodificacion se optimizaron solo sobre canciones de validacion y que una segunda semilla de entrenamiento produjo las mismas puntuaciones.

## Capacidades

- Agrupacion de notas en pistas de instrumento a partir de audio y de las notas producidas por dettato.
- Identificacion de instrumentos con 73 clases codificadas mediante programas General MIDI.
- Salida de notas por pista con velocidades.
- Uso de caracteristicas acusticas propias (parciales armonicos, espectro en el bin de la nota y tronco de carriles sobre espectrograma), ademas de los estados internos del transcriptor.
- Soporte multilingue de texto: no aplica, es un modelo de audio musical.
- Tool calling, agentes y razonamiento multietapa: no disponibles en este modelo.

## Casos de uso

- Transcripcion musical multipista a MIDI: el modelo asigna cada nota a una pista con nombre GM, lo que permite exportar un archivo MIDI con un canal por instrumento para DAWs y editores de partituras.
- Edicion y separacion por pistas en produccion musical: a partir de las pistas devueltas, un productor puede aislar lineas de bajo, piano o viento para rearmar, cuantizar o corregir una interpretacion.
- Generacion de stem MIDI para librerias y bases de datos musicales: catalogar grabaciones con metadatos instrumentales por pista, utiles en buscadores musicales y en analisis musicologico a gran escala.
- Acompanamiento y educacion musical: obtener particiones por instrumento de grabaciones docentes para estudiar arreglos, con la salvedad de que en jazz la separacion entre saxofon o guitarra solista y piano es debil.
- Integracion en pipelines de investigacion sobre analisis musical: el modelo es ligero (2,9 M) y se puede ejecutar en lotes junto al transcriptor sobre corpus de audio a 16 kHz.
- Prototipado de aplicaciones de audio interactivo: usarlo como etapa final de una cadena dettato para mostrar en tiempo casi real las pistas detectadas en una interfaz web o de escritorio.

## Benchmarks y rendimiento

El autor publica un benchmark propio sobre piezas multipista grabadas y sinteticas. La puntuacion es la media de una puntuacion de instrumento y una puntuacion de pista.

| Metodo de decodificacion | Grabaciones reales | Todas las piezas | Pistas sobrantes por pieza real |
|---|---|---|---|
| distinct-tracks decode (el que usa dettato) | 0,659 | – | 0,29 |
| decodificacion ajustada en validacion | 0,660 | 0,636 | 1,27 |

No se han publicado resultados de benchmarks estandar (por ejemplo MMLU o HumanEval) en la informacion disponible, ya que no aplican a un modelo de transcripcion musical.

## Requisitos de hardware

- VRAM estimada: al tener 2,90 M de parametros, los pesos ocupan unos 12 MB en precision de 32 bits y unos 6 MB en 16 bits. La memoria necesaria en inferencia vendra dominada por el espectrograma y por el transcriptor dettato que funciona como entrada; no se publican cifras concretas.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores. No se requiere A100 ni H100.
- Cabida en GPU de consumo: si, en practicamente cualquier GPU moderna; tambien puede ejecutarse en CPU si el transcriptor asociado lo permite.
- Opciones de despliegue: paquete `dettato` (instalable con `pip install git+https://github.com/kobimusic/dettato`), cadena completa desde linea de comandos. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / diseno | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dettato-grouper | 2,90 M | Ventanas de 24 s, desplazamiento 12 s | Agrupacion de notas por instrumento | Apache 2.0 | Hugging Face, paquete dettato |
| dettato | no disponible | no disponible | Transcripcion a notas | no disponible | Hugging Face |
| dettato-evidence | no disponible | no disponible | Edicion de notas transcritas | no disponible | Hugging Face |
| dettato-drums | no disponible | no disponible | Transcripcion de bateria | no disponible | Hugging Face |

Como el resto de modelos de la coleccion dettato son etapas complementarias del mismo pipeline, no existen comparativas publicadas frente a otros sistemas de separacion de pistas por instrumento en la informacion disponible.

## Limitaciones y advertencias

- La separacion de instrumentos es, segun el autor, el paso mas debil de dettato: en grabaciones de jazz hasta una cuarta parte de las notas de saxofon o guitarra solista pueden acabar en la pista de piano.
- Los nombres de instrumento son solo aproximados y empeoran especialmente en musica predominantemente de sintetizador y en bandas de concierto.
- El modelo no procesa bateria; esa tarea corresponde a dettato-drums.
- El benchmark publicado usa las notas del transcriptor dettato, no la cadena completa de produccion con dettato-evidence, por lo que no se ha puntuado la salida final tal como se distribuye.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales ni condiciones sobre los datos de entrenamiento.
- Riesgo de sesgo: no se publica analisis de sesgos; el modelo esta disenado para repertorio musical y depende de la calidad del audio a 16 kHz mono y de la afinacion a A440.
- Limitaciones de cuantizacion y despliegue en otros formatos: no hay informacion sobre cuantizaciones GGUF/ONNX ni sobre exportacion a otros motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kobimusic/dettato-grouper
- Coleccion dettato: https://huggingface.co/collections/kobimusic/dettato
- Modelo dettato (transcriptor): https://huggingface.co/kobimusic/dettato
- Modelo dettato-evidence: https://huggingface.co/kobimusic/dettato-evidence
- Modelo dettato-drums: https://huggingface.co/kobimusic/dettato-drums
- Repositorio de codigo: https://github.com/kobimusic/dettato
- Sitio web del autor: https://kobi.music
