# krapshsa/glyphstyle

## Resumen

Glyphstyle es un clasificador compacto de estilos tipograficos exportado a ONNX por el usuario krapshsa. Su proposito es analizar recortes de palabras o lineas procedentes de OCR, tanto en alfabeto latino como en escrituras CJK (chino y japones), y predecir de forma conjunta cuatro atributos de estilo (negrita, cursiva, subrayado y tachado) y cinco categorias de fuente (serif, sans, symbol_or_leader, kai y monospace). El modelo esta pensado para integrarse en pipelines de OCR que necesiten reconstruir el formato del texto detectado, por ejemplo para generar Markdown fiel al original.

Tecnicamente es una red convolucional pequena, denominada `UnifiedStyleNet` en el script de entrenamiento, con 1,90 millones de parametros y una entrada monocroma de altura fija 40 y anchura variable hasta 320 pixeles. Se distribuye como un unico fichero `glyphstyle.onnx` de 7,27 MiB (opset 17, IR version 8), lo que facilita su despliegue en entornos con recursos limitados o en CPU.

Su relevancia actual radica en que cubre una carencia habitual de los motores OCR: la perdida de informacion de formato. Al ser un modelo de muy bajo coste computacional y estar entrenado de forma 100 % sintetica, puede ejecutarse en paralelo al OCR sin convertirse en el cuello de botella del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN `UnifiedStyleNet` (stem `ConvBNAct` + 3 etapas residuales con stride 2, 2, 1; pooling vertical enmascarado; dos cabezas lineales) |
| Parametros totales | 1,90 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de imagen `[batch, 1, 40, width]` con `width` en `[8, 320]` y multiplo de 8 |
| Tipos de cuantizacion | No se distribuyen variantes cuantizadas; el artefacto publicado es FP32 |
| Idiomas soportados | Ingles (`en`), chino (`zh`) y japones (`ja`) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`glyphstyle.onnx`, 7.618.619 bytes, opset 17) con checksum SHA-256 publicado |

## Arquitectura y entrenamiento

La red toma un recorte en escala de grises redimensionado a altura 40 y anchura alineada a multiplos de 8 (hasta 320). El stem `ConvBNAct` va seguido de tres etapas residuales con stride 2, 2 y 1, de modo que la resolucion espacial se reduce a un stride horizontal de 8. Sobre las columnas validas indicadas por la entrada `cols` se aplica un pooling vertical enmascarado (media y maximo), cuyas caracteristicas se concatenan hasta formar un vector de 384 dimensiones. Tras un dropout de 0,15 se conectan dos cabezas lineales: `style_head` (4 logits para bold, italic, underline y strikethrough, con sigmoide) y `cat_head` (5 logits para serif, sans, symbol_or_leader, kai y monospace, con softmax).

El entrenamiento es completamente sintetico, sin etiquetado manual: las muestras se renderizan con Pillow usando fuentes latinas y CJK del sistema (`C:\Windows\Fonts`) sobre un corpus de texto general en chino tradicional, chino simplificado y japones, sin fragmentos de obras protegidas. Las degradaciones aplicadas incluyen inclinacion aleatoria, adelgazamiento gamma, cambios de contraste, gradientes de iluminacion, desenfoque gaussiano, ruido gaussiano, binarizacion 1-bit con sangrado de tinta (restringido a serif regular), motas de polvo y reescalado. Se entrenaron 24 epocas con 48.000 muestras por epoca y 4.000 de validacion determinista (semilla 9999), batch 128, AdamW (`lr=1.5e-3`, `weight_decay=1e-4`) y cosine annealing hasta `1e-5`, en `bfloat16` sobre una RTX 4080. La funcion de perdida combina BCE con logits sobre objetivos suavizados (`0.97 * y + 0.015`) y `0.35 *` entropia cruzada para la categoria de fuente (`label_smoothing=0.02`). El entrenamiento completo requirio 4 minutos y 10 segundos. La paridad entre PyTorch y ONNX Runtime en CPU muestra una diferencia maxima absoluta de logits de `1.91e-06`.

## Capacidades

- Clasificacion multi-etiqueta de estilo: negrita, cursiva, subrayado y tachado, con una probabilidad independiente por atributo tras aplicar sigmoide.
- Clasificacion en cinco categorias de fuente: serif, sans, symbol_or_leader, kai y monospace, mediante softmax.
- Procesamiento de recortes OCR de palabras o lineas completas en alfabeto latino y en caracteres CJK (chino y japones).
- Manejo de entradas de anchura variable dentro del rango de 8 a 320 pixeles, gracias a la entrada auxiliar `cols` que enmascara el relleno.
- Robustez frente a degradaciones tipicas de escaneo: inclinacion, ruido, desenfoque, binarizacion 1-bit y cambios de iluminacion.
- Inferencia en CPU o en GPU via ONNX Runtime, con interfaz de tensores documentada (`img`, `cols` a la entrada; `style`, `cat` a la salida).
- No dispone de generacion de texto, tool calling ni capacidades de agente: es un clasificador puro.

## Casos de uso

- Reconstruccion de formato en pipelines OCR: tras detectar palabras o lineas, el modelo etiqueta negrita, cursiva, subrayado y categoria de fuente para emitir Markdown o HTML fiel al documento original. Encaja porque procesa exactamente el tipo de recorte que producen los motores OCR.
- Digitalizacion de articulos academicos: permite distinguir texto en negrita de encabezados, identificar serif frente a sans y detectar cursivas usadas en terminos tecnicos, mejorando la estructura de salida sin coste apreciable en el total del pipeline.
- Procesamiento de libros escaneados en chino o japones: el modelo reconoce las familias kai (caligrafica) y serif (Songti o Mincho) ademas de Heiti sans, lo que permite etiquetar jerarquia visual en paginas de libros antiguos o modernos.
- Deteccion de lineas tachadas o subrayadas en formularios y documentos administrativos: los atributos underline y strikethrough permiten marcar campos rellenados o anulados manualmente sin post-procesado adicional.
- Clasificacion de codigo fuente en capturas de pantalla: la categoria monospace aisla fragmentos de codigo frente a prosa, util en herramientas de indexacion de documentacion tecnica escaneada.
- Normalizacion de estilo en corpus para entrenamiento: permite filtrar o agrupar documentos por estilo de fuente antes de alimentar modelos de lenguaje o sistemas de busqueda documental.
- Integracion en suites de evaluacion OCR: el propio autor lo ejecuta dentro de la herramienta `myocr` con DirectML, de modo que puede servir como modulo de estilo en tests automatizados de calidad de OCR.

## Benchmarks y rendimiento

Resultados de validacion del propio autor al finalizar la epoca 24 (perdida total `0.1497`):

| Split | Metrica | F1 |
|---|---|---|
| Latin (EN) | Bold (B) | 0.946 |
| Latin (EN) | Italic (I) | 1.000 |
| Latin (EN) | Underline (U) | 1.000 |
| Latin (EN) | Monospace (M, p >= 0.65) | 0.976 |
| CJK | Bold (B) | 0.973 |
| CJK | Italic (I) | 0.995 |
| CJK | Underline (U) | 0.999 |
| Media de las 7 metricas | avg | 0.9842 |

Pruebas integradas en `myocr` con DirectML en Windows (`--include-extra --run-name glyphstyle_clean`, modelo `mineru-2.5-pro-q8`, layout `PP-DocLayoutV4`):

| Categoria | Aprobadas | Tasa |
|---|---|---|
| `toc` | 13/13 | 100,0 % |
| `headings` | 34/34 | 100,0 % |
| `academic` | 23/23 | 100,0 % |
| `multi_column` | 5/5 | 100,0 % |
| `figures` | 26/26 | 100,0 % |
| `tables` | 18/18 | 100,0 % |
| `code` | 11/11 | 100,0 % |
| `blank` | 2/2 | 100,0 % |
| `extra_raster_cjk` | 10/10 | 100,0 % |
| `extra_raster_en` | 23/23 | 100,0 % |

El total fue 165/165 con 0 errores sobre 27 casos, 54.370 caracteres y 14 figuras, en 87,49 s. Entre los casos de estilo, los tres escaneos chinos y tres de los cuatro casos en ingles coincidieron textualmente con la salida previa; en el cuarto cambió el tramo en negrita de una linea. Fuera de los casos `extra_*` se observaron pequenos cambios: negrita anadida en lineas de capitulo de indice, eliminacion de una etiqueta de negrita espuria y adicion de cortas etiquetas de codigo o cursiva en dos documentos.

## Requisitos de hardware

- El artefacto publicado pesa 7,27 MiB en FP32 y tiene 1,90 M de parametros, por lo que la huella de memoria en inferencia es minima; el coste dominante es el almacenamiento de los mapas de activacion de la CNN, no los pesos.
- Cabe holgadamente en cualquier GPU de consumo: NVIDIA RTX 4090, RTX 4080 o gamas inferiores, y en iGPU via DirectML.
- Ejecutable en CPU sin GPU; ONNX Runtime en CPU es el entorno de referencia medido para la paridad de exportacion.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) y cualquier runtime compatible con ONNX (por ejemplo, integracion dentro de `myocr`). No se distribuye variante GGUF ni version para llama.cpp u Ollama, porque no es un modelo de lenguaje.
- No hay cifras publicadas de latencia ni de throughput por recorte; el unico dato de tiempo global es el propio benchmark de `myocr` (87,49 s para todo el conjunto de 27 casos, incluyendo OCR y layout, no solo el clasificador).

## Comparativa con modelos similares

No se dispone de comparativa con modelos de la misma categoria en la informacion proporcionada. Se trata de un clasificador de estilo tipografico especifico, y no se listan alternativas equivalentes con datos de parametros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glyphstyle | 1,90 M | No aplica (imagen) | F1 medio 0,9842 en validacion | No disponible | Hugging Face (ONNX, FP32) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el corpus de entrenamiento es 100 % sintetico y renderizado con fuentes instaladas en Windows (`C:\Windows\Fonts`), de modo que la clasificacion de categorias de fuente puede degradarse ante tipografias no representadas en ese conjunto o en documentos reales con fuentes personalizadas.
- Alucinacion: el modelo es un clasificador; no genera texto, pero puede producir falsos positivos de bold, italic o underline en recortes con ruido de tinta, binarizacion 1-bit agresiva o simbolos decorativos. Las pruebas del autor muestran cambios de etiquetado en tokens cortos (`*7.2*`, `` `It` ``, `` `in` ``).
- Ambito de idiomas limitado a latin, chino y japones; no hay soporte documentado para otras escrituras CJK (coreano) ni alfabetos no representados.
- La dimension de entrada esta acotada: altura fija a 40 pixeles y anchura maxima de 320 pixeles tras el reescalado, por lo que recortes mas grandes deben dividirse o reescalarse.
- La licencia no esta declarada en la ficha de Hugging Face, lo que impide confirmar los terminos de uso comercial. Conviene contactar con el autor antes de emplearlo en produccion.
- Los numeros de validacion (F1 0,9842) proceden de datos sinteticos generados por el mismo proceso que el entrenamiento, por lo que pueden sobreestimar el rendimiento en escaneos reales.
- El modelo no presta servicio de OCR: requiere un motor OCR previo que aporte los recortes de texto en escala de grises.
- Version muy reciente y sin adopcion publica (0 descargas, 0 likes en el momento de redactar esta ficha), lo que implica ausencia de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krapshsa/glyphstyle
- Fichero ONNX: https://huggingface.co/krapshsa/glyphstyle/blob/main/glyphstyle.onnx
- Checksum SHA-256: https://huggingface.co/krapshsa/glyphstyle/blob/main/glyphstyle.onnx.sha256
- Script de entrenamiento: https://huggingface.co/krapshsa/glyphstyle/blob/main/train_style.py
- Generador de muestras de evaluacion: https://huggingface.co/krapshsa/glyphstyle/blob/main/generate_eval_samples.py
- Muestras de evaluacion: https://huggingface.co/krapshsa/glyphstyle/tree/main/eval_samples
