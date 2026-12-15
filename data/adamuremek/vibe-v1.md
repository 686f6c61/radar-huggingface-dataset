# adamuremek/vibe-v1

## Resumen

VIBE (Voicing and Instrumentation-Based Embedding) es una red neuronal convolucional pequena, entrenada desde cero por el usuario adamuremek, que convierte el audio de una cancion en un vector de 72 numeros que describe como suena. El modelo no es un generador de texto ni un LLM: es un extractor de embeddings de audio orientado a sistemas de recomendacion musical, disenado para alimentar un reproductor que se mueve hacia el sonido de las canciones que el oyente escucha y se aleja del de las que salta, sin necesidad de valoraciones, playlists ni datos de otros usuarios.

La version principal, `vibe-small-v1`, tiene 0,62 millones de parametros y funciona en CPU (unos 3 ms de red por pista en un nucleo, unos 0,36 s incluyendo la decodificacion). Existe tambien una version grande de 2,44 millones de parametros que actua como modelo profesor. El vector se divide en nueve facetas de ocho numeros cada una: intensidad, pesadez, espacio, paleta instrumental, voz, estado de animo, ritmo, forma de la cancion y genero. Cada pista produce dos vectores: uno de los primeros 12 segundos y otro del cuerpo de la cancion.

Es relevante ahora porque demuestra que un modelo de representacion musical muy pequeno, entrenado sobre una biblioteca privada y con etiquetas generadas por modelos preentrenados (CLAP y EffNet), puede igualar en rendimiento practico a extractores mucho mayores como CLAP en una tarea concreta de recomendacion, a una fraccion del coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional sobre espectrograma mel (64 bandas, 22,05 kHz, 256 frames por fragmento de 12 s) |
| Parametros totales | 0,62 millones (`vibe-small-v1`); 2,44 millones (`vibe-large-v1`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 12 segundos de audio (256 frames) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de audio); no disponible como dato de idioma |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Ambos modelos son redes convolucionales que operan sobre un espectrograma mel de 64 bandas a 22,05 kHz, con 256 frames por fragmento de 12 segundos. La salida es un vector de 72 dimensiones dividido en nueve bloques de ocho numeros (una faceta por bloque). El modelo pequeno se entrena para imitar los vectores del modelo grande (destilacion), y este ultimo se entrena directamente sobre las etiquetas.

Los datos de entrenamiento son 12.189 pistas de una biblioteca privada (unas 447 horas): 4.928 pistas etiquetadas completas y 7.261 pistas sin etiquetar de aproximadamente un minuto. El audio no se distribuye. Las etiquetas son hasta 277 por pista etiquetada, cada una asignada a una faceta: 219 proceden de modelos de audio preentrenados (CLAP y EffNet) mediante un pipeline de etiquetado, y 58 de un detector de voz, transcripciones de letras, etiquetas de archivo y tempo medido del audio. Ninguna red preentrenada forma parte de VIBE ni es necesaria para ejecutarlo.

El entrenamiento usa tres senales: cada bloque de faceta aprende sus propias etiquetas, dos fragmentos de la misma pista se atraen entre si, y una penalizacion mantiene las facetas separadas. El codigo de entrenamiento esta en `training/`, pero depende de la base de datos de etiquetas y de la cache de espectrogramas de la biblioteca privada, por lo que no se ejecuta tal cual.

## Capacidades

- Extraccion de embeddings de audio musical: genera un vector de 72 numeros por pista, dividido en nueve facetas interpretables (intensidad, pesadez, espacio, paleta instrumental, voz, estado de animo, ritmo, forma de la cancion y genero).
- Dos representaciones por pista: una del inicio (primeros 12 segundos) y otra del cuerpo (media de cuatro fragmentos de 12 segundos a partir del segundo 30).
- Similitud entre pistas mediante distancia coseno tras restar el vector medio de la biblioteca.
- Indexado de bibliotecas completas en CPU con `index_library.py` (procesamiento paralelo con `--workers`), generando `vectors.npz` y `vibe-embeddings.json`.
- Ejecucion en navegador mediante la version ONNX (`vibe-small-v1.onnx`), sin subir el audio a ningun servidor.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues; es exclusivamente un extractor de representaciones de audio.

## Casos de uso

- Reproductor musical con aprendizaje por escucha y salto: el reproductor usa los vectores para acercarse al sonido de las canciones escuchadas y alejarse del de las saltadas, sin valoraciones ni datos de otros usuarios. Es el caso de uso para el que se diseno el modelo.
- Recomendacion local sin nube: indexar la biblioteca musical de un usuario en CPU con `index_library.py` y calcular vecinos mas cercanos por similitud coseno, todo en local y sin enviar audio a terceros.
- Generacion automatica de playlists por similitud sonora: agrupar pistas cercanas en el espacio de embeddings para crear listas coherentes en timbre, energia y ritmo, sin depender de metadatos ni de servicios externos.
- Deteccion de cambios de estilo dentro de una misma cancion: comparar el vector de apertura con el vector del cuerpo para identificar pistas cuyo inicio no representa el resto del tema, util en sistemas de previsualizacion y en la logica de saltos tempranos.
- Clasificacion aproximada de atributos musicales: usar facetas concretas (intensidad, pesadez, ritmo, presencia de voz) como senales para filtrar o etiquetar catalogos, por ejemplo separar temas instrumentales de temas cantados o distinguir entregas densas de rap.
- Integracion en aplicaciones web del lado del cliente: la version ONNX permite embeber canciones en el navegador, habilitando demos, prototipos y herramientas de exploracion musical sin backend.
- Analisis de colecciones privadas de DJ o productores: indexar un catalogo propio y consultar por similitud para encontrar pistas con un perfil sonoro concreto antes de una sesion.

## Benchmarks y rendimiento

Evaluado sobre artistas no vistos en entrenamiento (los artistas se dividieron en dos mitades; cada version se entreno con una mitad y se puntuo con la otra). Las puntuaciones van de 0 (azar) a 1 (perfecto).

| Modelo | Cualidades principales (13) | Tempo | Bloque de su propia faceta | Otros bloques |
|---|---|---|---|---|
| VIBE small (diseno, modelo mitad) | 0,56 | 0,58 | 0,52 | 0,21 |
| VIBE large (modelo mitad) | 0,58 | 0,58 | 0,53 | 0,20 |
| Red sin entrenar | 0,31 | 0,10 | 0,24 | 0,24 |
| CLAP (preentrenado, 512 numeros) | 0,64 | 0,09 | – | – |

Con oyentes simulados con un gusto oculto, un reproductor basado en vectores VIBE sirve una cancion gustada el 68 % de las veces tras las diez primeras canciones (31 % por azar; CLAP obtiene el 69 %). Las cifras se recalculan en el notebook a partir de los vectores guardados en el dataset de etiquetas.

## Requisitos de hardware

- Inferencia en CPU: el modelo pequeno tarda unos 3 ms de red por pista en un nucleo y unos 0,36 s por pista incluyendo la decodificacion del audio.
- VRAM: no requiere GPU; con 0,62 millones de parametros el modelo cabe holgadamente en memoria de CPU.
- GPU recomendadas: no aplica; el modelo esta pensado para ejecutarse en CPU. Cualquier GPU moderna aceleraria el procesamiento por lotes, pero no es necesaria.
- Ejecucion en navegador: la version ONNX (`vibe-small-v1.onnx`) permite embeber canciones en el cliente.
- Despliegue: script `vibe.py` con dependencias `numpy`, `scipy`, `torch`, `safetensors` y `soundfile` (mas `ffmpeg` para formatos que soundfile no lee); indexado por lotes con `index_library.py MUSIC_FOLDER OUT_FOLDER --workers 4`.
- No se proporcionan datos de latencia o throughput en GPU ni soporte documentado para servidores de inferencia tipo vLLM o TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del vector | Licencia | Rendimiento (cualidades principales) | Disponibilidad |
|---|---|---|---|---|---|
| VIBE small v1 | 0,62 M | 72 | AGPL-3.0 | 0,56 | Hugging Face, safetensors y ONNX |
| VIBE large v1 | 2,44 M | 72 | AGPL-3.0 | 0,58 | Hugging Face, safetensors |
| CLAP (preentrenado) | No disponible | 512 | No disponible | 0,64 | Modelo preentrenado de terceros |

CLAP obtiene mejor puntuacion en cualidades principales, pero su rendimiento en tempo es muy inferior (0,09 frente a 0,58 de VIBE), y parte de las etiquetas de entrenamiento de VIBE se generaron con CLAP, lo que favorece a CLAP en la comparacion. VIBE ofrece ademas facetas interpretables y un coste computacional muy inferior.

## Limitaciones y advertencias

- Dos facetas no funcionan: el bloque de genero (0,15) y el de forma de la cancion (0,17) leen poco por si solos.
- Solo hay una ejecucion de entrenamiento por version; las diferencias inferiores a 0,03 son ruido.
- CLAP genero muchas de las etiquetas, lo que ayuda al entrenamiento de VIBE pero tambien favorece a CLAP en la comparativa.
- Los vecinos son solo medio estables: dos copias entrenadas por separado comparten aproximadamente la mitad de los diez vecinos mas cercanos de una pista.
- Los modelos publicados se entrenaron con todos los artistas, por lo que no tienen puntuacion propia sobre datos reservados; las cifras de la tabla provienen del mismo diseno entrenado con la mitad de los artistas.
- Entrenado con una sola biblioteca (mayoritariamente hip hop, jazz, rock, pop y electronica); musica alejada de ese dominio puede quedar mal situada en el espacio de embeddings.
- Las reglas de escucha del reproductor se ajustaron principalmente con oyentes simulados.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y servicios en red; conviene revisar su compatibilidad antes de un uso comercial.
- El codigo de entrenamiento no se ejecuta tal cual porque depende de datos privados no distribuidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adamuremek/vibe-v1
- Demo en vivo: https://huggingface.co/spaces/adamuremek/vibe-v1-demo
- Dataset de evaluacion y etiquetas: https://huggingface.co/datasets/adamuremek/vibe-v1-labels
- Notebook de exploracion y creacion: `vibe_exploration_and_creation.ipynb` (en el repositorio del modelo)
