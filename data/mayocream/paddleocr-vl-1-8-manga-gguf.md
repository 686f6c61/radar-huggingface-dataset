# mayocream/PaddleOCR-VL-1.8-manga-GGUF

## Resumen

PaddleOCR-VL-1.8-manga-GGUF es la conversion a formato GGUF de un modelo especializado en OCR de texto de manga en japones, coreano y chino, publicado por el usuario mayocream a partir del fine-tune sorryhyun/paddleocr-vl-1.8-manga-ft, que a su vez deriva de PaddlePaddle/PaddleOCR-VL-1.8. El modelo resuelve la lectura de recortes de texto de manga (bocadillos, onomatopeyas y texto pequeno adyacente) en imagenes, devolviendo el texto reconocido con soporte para furigana. Es relevante porque permite ejecutar un OCR multimodal especializado en manga dentro de llama.cpp, sin depender de infraestructura de servidor ni de GPUs de datacenter, y porque la conversion conserva practicamente la misma precision que el modelo original en BF16.

La arquitectura es de tipo image-text-to-text (un modelo de lenguaje combinado con un codificador de vision y un proyector), con 432.702.464 parametros totales segun los metadatos del Hub. El repositorio ocupa 3,3 GB e incluye dos ficheros GGUF separados: el modelo de lenguaje (868 MB) y el codificador de vision mas proyector (775 MB), ambos obligatorios para llama.cpp. La licencia es Apache 2.0, igual que el fine-tune y el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Image-text-to-text (modelo de lenguaje + codificador de vision y proyector) |
| Parametros totales | 432.702.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa `-c 4096`) |
| Tipos de cuantizacion | BF16 (unica variante publicada en el repo) |
| Idiomas soportados | japones, coreano, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y `mmproj`) |

## Arquitectura y entrenamiento

El modelo es una conversion a GGUF del fine-tune sorryhyun/paddleocr-vl-1.8-manga-ft, que parte de PaddlePaddle/PaddleOCR-VL-1.8. La arquitectura combina un modelo de lenguaje con un codificador de vision y un proyector multimodal, empaquetados en dos ficheros GGUF que llama.cpp debe cargar conjuntamente (`-m` para el modelo de lenguaje y `--mmproj` para el codificador de vision). Los pesos de origen ya estaban en BF16, por lo que las matrices se almacenan sin cambios.

La conversion se realizo con `convert_hf_to_gguf.py` de llama.cpp `b13171` sobre el directorio `v1.1/` del commit `f5dd948` del modelo base. El tokenizador es el `tokenizer.model` del modelo base, con los 742 tokens del fine-tune en los ids 101316 a 102057 registrados como tokens definidos por el usuario. El modelo trabaja con recortes de imagen de entre 28.224 y 1.003.520 pixeles, los mismos tamanos que el fine-tune. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- OCR de texto de manga en japones, coreano y chino a partir de recortes de imagen.
- Distincion entre texto principal (prompt `OCR:`) y texto pequeno adyacente (prompt `OCR2:`).
- Devolucion de lineas separadas por saltos de linea.
- Soporte de furigana en japones, devuelto como etiquetas `<rt>…</rt>` despues del kanji correspondiente.
- Reconocimiento de onomatopeyas (etiqueta `onomatopoeia` en el modelo).
- Entrada multimodal imagen-texto mediante el codificador de vision y el proyector.
- Compatible con endpoints y con llama.cpp (`llama-server`), con decodificacion greedy (`--temp 0`).

## Casos de uso

- Digitalizacion de mangas en japones: el modelo lee recortes de bocadillos y devuelve el texto con furigana marcado, lo que permite generar transcripciones limpias eliminando las etiquetas `<rt>` con una expresion regular.
- Traduccion asistida de comics: integrado en un pipeline previo a un traductor automatico, el OCR extrae el texto japones, coreano o chino de cada bocadillo para alimentar el motor de traduccion.
- Reconocimiento de onomatopeyas: el modelo identifica efectos de sonido dibujados (categoria presente en el fine-tune), utiles en proyectos de edicion o localizacion de manga.
- Lectura de texto pequeno adyacente: con el prompt `OCR2:` se extraen anotaciones y texto secundario que otros OCR generalistas suelen omitir.
- Herramientas de escritorio para lectura de manga: el proyecto Koharu (koharu-rs/koharu) ejecuta esta conversion, lo que permite incrustar el OCR en aplicaciones locales sin servidor.
- Procesamiento por lotes en local: al caber en una GPU de consumo en BF16 y ejecutarse con llama.cpp, se pueden procesar cientos de recortes por lotes en una estacion de trabajo.
- Investigacion en OCR multilingue de comics: el modelo sirve como linea base reproducible para comparar estrategias de reconocimiento de texto en japones, coreano y chino.

## Benchmarks y rendimiento

El autor de la conversion publica una comparacion entre el GGUF y el modelo original en BF16, con los mismos recortes leidos uno a uno con decodificacion greedy por llama.cpp `b13171` en CUDA y por Transformers 5.6.2:

| Recortes | Mismo texto | Aciertos GGUF | Aciertos original |
|---|---|---|---|
| 200 textos de dialogo de Manga109 | 196 | 188 | 189 |
| 100 efectos de sonido de COO | 97 | 87 | 89 |
| 140 textos de comic coreano (mas de la mitad dibujados a mano) | 112 | 93 | 92 |

Criterio de acierto: en Manga109 y COO se considera correcto si coincide con la etiqueta sin ruby, espacios, puntos ni marcas de alargamiento; en coreano, si coincide letra a letra. El propio autor advierte que Manga109 forma parte de los datos de entrenamiento, por lo que esas dos filas demuestran que la conversion conserva el comportamiento, no el rendimiento en paginas nuevas.

## Requisitos de hardware

- El modelo de lenguaje en BF16 ocupa 868 MB y el codificador de vision mas proyector 775 MB, aproximadamente 1,64 GB en total de pesos.
- VRAM estimada para inferencia: alrededor de 2 a 3 GB en BF16, segun el tamano de los recortes de imagen y la longitud de contexto (la configuracion de ejemplo usa `-c 4096`).
- Cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090; tambien puede ejecutarse en CPU, aunque con mayor latencia.
- Despliegue con llama.cpp (`llama-server`), usando `-m` para el modelo de lenguaje, `--mmproj` para el codificador de vision, `--jinja`, `-ngl 99` y `--temp 0`.
- No se dispone de datos de latencia o throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-manga-GGUF (este) | 432.702.464 | no disponible | ja, ko, zh | Apache 2.0 | GGUF |
| sorryhyun/paddleocr-vl-1.8-manga-ft | no disponible | no disponible | ja, ko, zh | Apache 2.0 | safetensors (Transformers) |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

El fine-tune y el modelo base son las alternativas directas; la diferencia principal de esta version es el formato GGUF y la ejecucion con llama.cpp. No se dispone de datos de parametros, contexto ni rendimiento del fine-tune ni del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en recortes de texto de manga; no es un OCR generalista ni un modelo de proposito general.
- Solo soporta japones, coreano y chino; no se indica soporte para otros idiomas.
- La evaluacion publicada se realizo sobre recortes de conjuntos de datos, y Manga109 y COO tienen relacion con los datos de entrenamiento, por lo que no refleja el rendimiento en paginas nuevas.
- En textos coreanos dibujados a mano la precision baja de forma notable (93 de 140 aciertos en el GGUF), lo que indica dificultad con trazos manuales.
- El furigana se devuelve como etiquetas `<rt>…</rt>`; es necesario eliminarlo con una expresion regular si se quiere texto plano.
- Requiere cargar dos ficheros GGUF (modelo de lenguaje y `mmproj`); usar solo uno produce errores.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0.
- La decodificacion recomendada es greedy (`--temp 0`); no se documenta el comportamiento con muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mayocream/PaddleOCR-VL-1.8-manga-GGUF
- Modelo base (fine-tune): https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Modelo original: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Commit del fine-tune usado en la conversion: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft/tree/f5dd948d65cc616b2f19ceb039a4b7a0c7bfa049/v1.1
- Proyecto Koharu: https://github.com/koharu-rs/koharu
