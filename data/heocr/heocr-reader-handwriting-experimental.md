# HeOCR/heocr-reader-handwriting-experimental

## Resumen

`heocr-reader-handwriting-experimental` (v0.1) es un modelo OCR experimental desarrollado por HeOCR para el reconocimiento de líneas de escritura manuscrita en hebreo contemporáneo. Se distribuye como un único fichero ONNX de 47,2 MB (47.218.690 bytes) que se ejecuta en CPU mediante ONNX Runtime, por lo que no necesita GPU para inferencia. El modelo sigue el paradigma HTR (handwritten text recognition) con una salida CTC de 54 caracteres más un token en blanco, leída en orden visual.

El entrenamiento combina líneas generadas por ordenador con un conjunto reducido de líneas reales: 219.851 líneas sintéticas durante los primeros 60.000 pasos, y después 4.000 pasos con una mezcla en la que el 35% de cada lote eran 971 líneas reales (557 procedentes de The Pinkas Dataset y 414 aportadas por usuarios a HeOCR). La mayor parte del aprendizaje proviene, por tanto, de datos sintéticos, lo que explica tanto su tamaño reducido como sus limitaciones de robustez.

El modelo es relevante como referencia de hasta dónde llega un enfoque "casi todo sintético" en escritura manuscrita hebrea: frente a `heocr-reader-handwriting v1.4`, mejora en el benchmark público de ivrit.ai (18,52% de errores por carácter frente a 23,30%), pero empeora en registros comunitarios antiguos (18,99% frente a 15,77%). Es una variante experimental, no forma parte del proyecto heocr ni de la aplicación HeOCR, y no sustituye a versiones estables.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto con salida CTC (detalles de capas no disponibles) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de una línea, altura fija 64 px y anchura múltiplo de 4 hasta 2048 px |
| Tipos de cuantización | No disponible; el artefacto publicado es un ONNX de 47.218.690 bytes |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-experimental-v0.1.onnx`), más dos ficheros de decodificador incluidos |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la información disponible: la model card solo indica que es un lector de líneas con salida CTC ("logprobs" CTC para 54 caracteres y un blank, en orden visual), entrada de imagen en escala de grises float32 con forma `[1, 1, 64, width]` y normalización `1 - pixel/255`, y ejecución exclusiva sobre CPU con ONNX Runtime. Comparte formato de entrada y los mismos dos ficheros de decodificador que `heocr-reader-handwriting v1.4`.

El entrenamiento se realizó en dos fases: 60.000 pasos desde pesos aleatorios sobre 219.851 líneas generadas por ordenador, seguidos de 4.000 pasos con líneas generadas mezcladas con 971 líneas reales que constituían el 35% de cada lote (557 de The Pinkas Dataset y 414 líneas contemporáneas aportadas a HeOCR). Los datasets citados en las etiquetas del repositorio son `HeOCR/htext-cc0`, `HeOCR/htext-knesset-plenary` y `HeOCR/htext-pby`. La receta se entrenó más de una vez; la versión publicada es la que se eligió de antemano para la evaluación, y ninguna de las otras se probó en el benchmark. Ni las líneas generadas ni las líneas aportadas se publican con el modelo.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita en hebreo contemporáneo, una línea por imagen.
- Salida CTC de 54 caracteres más blank, en orden visual; el decodificador debe usar el código actual de heocr (`src/heocr/ocr/handwriting_reader.py`), no versiones 0.4.25 o anteriores.
- Entrada de imagen en gris, float32, forma `[1, 1, 64, width]`, anchura múltiplo de 4 y hasta 2048 píxeles.
- Ejecución en CPU con ONNX Runtime, sin requisitos de GPU.
- No detecta ni segmenta líneas dentro de una página: procesa una línea ya recortada.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni audio: es exclusivamente un modelo imagen-texto de línea.

## Casos de uso

- Digitalización de archivos comunitarios y registros en hebreo contemporáneo: se recorta cada línea de la página y se pasa al modelo; requiere revisión humana en nombres, números y fechas por su tasa de error.
- Prototipado e investigación en HTR con datos sintéticos: sirve como punto de partida para experimentos sobre generación de líneas artificiales en escrituras de alfabeto hebreo.
- Evaluación comparativa de lectores de manuscrito hebreo: puede ejecutarse en CPU contra benchmarks como el de ivrit.ai para medir el estado del arte de variantes experimentales.
- Transcripción asistida de formularios y notas manuscritas modernas: útil como primera pasada en procesos donde el coste de verificación humana es aceptable (por ejemplo, líneas con error de palabra del 56,49%).
- Educación e investigación lingüística sobre escritura hebrea: permite extraer texto de líneas para análisis estadísticos, siempre con supervisión.
- Despliegue ligero en portátiles o servidores sin GPU: un artefacto ONNX de 47 MB ejecutado en CPU encaja en entornos sin acelerador o en edge.
- Pruebas de regresión de pipelines de OCR hebreo: al compartir entrada y decodificador con `heocr-reader-handwriting v1.4`, se puede intercambiar fácilmente para comparar resultados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `ivrit.ai's handwriting benchmark` (225 líneas de 10 escritores, una línea por vez; menor es mejor; los rangos son intervalos de confianza del 95%):

| Lector | Errores por carácter | Errores por palabra |
|---|---|---|
| Este modelo | 18,52% [14,02; 21,74] | 56,49% [45,75; 64,12] |
| heocr-reader-handwriting v1.4 | 23,30% [17,89; 28,49] | 65,93% [55,90; 74,48] |

En el conjunto interno de desarrollo (cinco páginas de registros comunitarios antiguos), este modelo obtuvo un 18,99% de errores por carácter, frente al 15,77% de v1.4.

## Requisitos de hardware

- Inferencia en CPU: el modelo se ejecuta con ONNX Runtime sobre CPU; la model card no publica requisitos mínimos de memoria RAM ni número de hilos.
- VRAM: no requiere GPU, por lo que la VRAM necesaria es cero en el despliegue documentado.
- GPU recomendadas: no disponible (no se documenta uso en GPU).
- ¿Cabe en GPU consumer? Irrelevante en el uso documentado; al ser un ONNX de 47 MB cabe en cualquier GPU con ONNX Runtime si se habilitara el proveedor correspondiente, aunque no está probado en la información disponible.
- Opciones de despliegue: ONNX Runtime (único documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-handwriting-experimental v0.1 | No disponible | Línea 64 px de alto, hasta 2048 px de ancho | 18,52% CER, 56,49% WER en benchmark ivrit.ai | Apache 2.0 | ONNX en Hugging Face |
| heocr-reader-handwriting v1.4 | No disponible | Misma entrada | 23,30% CER, 65,93% WER en benchmark ivrit.ai; 15,77% CER en registros antiguos | No disponible en la información dada | ONNX/ONNX Runtime |
| Otros lectores HTR en hebreo contemporáneo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Peor rendimiento en escritura antigua: 18,99% de errores por carácter en registros comunitarios viejos frente al 15,77% de v1.4.
- Parte de la ganancia en el benchmark puede deberse a un ajuste de las condiciones de las líneas generadas (teléfono o escaneo, tinta, papel con líneas) elegidas a partir de una descripción de las páginas del benchmark; no se usó ninguna página ni texto del mismo, pero no se puede medir cuánto ayudó.
- El resultado se apoya en diez escritores y una única ejecución de entrenamiento, por lo que generaliza poco.
- Datos de entrenamiento defectuosos: 91.422 líneas generadas provienen de un generador que falló la comprobación de líneas (al menos 19 de cada 100 eran malas, con límite de 2); se eliminaron las de fallos conocidos pero no se repitió la comprobación. Además, al menos cinco etiquetas reales tienen las palabras en orden inverso.
- Confunde letras similares y comete muchos más errores que una persona; hay que verificar nombres, números y fechas contra la imagen.
- Solo lee una línea; no localiza líneas en una página.
- Prueba de memorización fallida según el criterio del propio proyecto: con 971 líneas reales (913 evaluables), quedaron 9 palabras distintas en 8 líneas que no estaban en la imagen, con límite de cero. El proyecto lo aceptó como excepción; la prueba solo cubre la continuación de una línea desde su inicio.
- No publica las líneas generadas ni las aportadas por usuarios, por lo que el entrenamiento no es completamente reproducible.
- Licencia Apache 2.0 para pesos y decodificadores; las fuentes de entrenamiento y sus créditos están en `NOTICE`.
- No usar versiones de heocr 0.4.25 o anteriores: colocan la puntuación y los números del final de la línea al principio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-experimental
- Repositorio heocr: https://github.com/HeOCR/heocr
- Código del decodificador de escritura a mano: https://github.com/HeOCR/heocr/blob/main/src/heocr/ocr/handwriting_reader.py
- Versión previa: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Artículo del proyecto sobre escritura sintética: https://heocr.org/en/synthetic-handwriting.html
- Benchmark de escritura manuscrita de ivrit.ai: https://huggingface.co/datasets/ivrit-ai/hebrew-handwriting-ocr-benchmark
- The Pinkas Dataset: https://zenodo.org/records/3569694
