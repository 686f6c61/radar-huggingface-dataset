# ahmadsy/arabic-ocr-nano

## Resumen
Arabic OCR Nano v0.4 es un sistema de OCR para paginas impresas de libros en arabe desarrollado por el autor ahmadsy. No es un unico modelo, sino un pipeline completo de deteccion y reconocimiento de lineas de texto compuesto por varios modelos pequenos (finder U-Net, dos lectores CRNN-CTC y un modelo de lenguaje de caracteres) que en conjunto suman 7,2 millones de parametros y ocupan unos 29 MB de pesos. El sistema devuelve el texto en orden de lectura, cajas por linea, una puntuacion de duda por palabra y una calificacion de calidad de pagina.

La relevancia del proyecto reside en su enfoque on-device: todos los componentes son lo bastante pequenos para ejecutarse en una CPU convencional y en el navegador, sin subir imagenes a servidores externos. La version 0.4 introduce lectura conjunta por dos lectores sobre cada linea, lineas de mayor altura (48 px frente a 32 px), marcado de palabras dudosas mediante un tercer lector legacy, lectura de notas a pie latinas de izquierda a derecha y preservacion de numeros elevados de nota. Existe una demo web que procesa imagenes individuales, colecciones y libros PDF completos, y exporta TXT, Markdown, Word, JSON o ZIP.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de deteccion y reconocimiento: U-Net para deteccion de lineas, CRNN-CTC (tronco convolucional + BiLSTM) para reconocimiento y GRU de caracteres para el modelo de lenguaje; sistema de duda con lector legacy |
| Parametros totales | 7,2 M (finder 0,93 M; lectores 1,46 M cada uno; LM 1,04 M; sistema de duda 0,93 M + 0,93 M + 0,47 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; las lineas se procesan a 48 px de altura |
| Tipos de cuantizacion | ONNX int8 disponible en los archivos v0.3 (det, rec, lm); pesos completos en safetensors, ONNX y NPZ para los LM |
| Idiomas soportados | Arabe (ar); notas a pie en latin (lectura izquierda a derecha) |
| Licencia | Codigo MIT, pesos CC BY-SA 4.0 (uso comercial permitido) |
| Formato de pesos | Safetensors (PyTorch, tambien para fine-tuning), ONNX y NPZ |

## Arquitectura y entrenamiento
El sistema se compone de cuatro bloques: un line finder basado en U-Net que predice nucleos de linea y genera cajas delimitadoras (0,93 M parametros, archivo `b4_det`); dos lectores CRNN-CTC independientes, cada uno con tronco convolucional y BiLSTM, entrenados con dos semillas distintas y operando sobre lineas de 48 px (1,46 M parametros cada uno, `b4_rec` y `b4_rec2`); y un modelo de lenguaje de dos capas GRU por caracter con 320 unidades embebido en la busqueda por haz CTC (1,04 M, `b4_lm`). El sistema de duda (M1) reutiliza un finder, un lector y un LM mas antiguos (0,93 M + 0,93 M + 0,47 M) para emitir una segunda opinion y marcar palabras con discrepancias o letras inciertas. El orden de lectura (columnas, notas a pie, indices, verso) se resuelve con reglas sobre las cajas de linea.

La version 0.4 anade lectura conjunta linea a linea (cada lector puntua la respuesta del otro), etiquetas corregidas para alinear la transcripcion con lo impreso (hamza y ya final), un mejor detector de lineas en escaneos desgastados y con motas, y lectura de numeros de nota elevados como (1). El entrenamiento se realizo desde cero por el autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los metodos de alineacion o refinamiento posteriores.

## Capacidades
- OCR de texto impreso en arabe: devuelve texto en orden de lectura con cajas por linea.
- Puntuacion de duda por palabra y marcado de palabras inciertas (`⟦word⟧`), con una segunda opinion de un lector legacy.
- Calificacion de calidad de pagina: "looks clean" o "check this page".
- Lectura de notas a pie latinas en direccion izquierda a derecha.
- Conservacion de numeros elevados de nota como (1).
- Lectura de paginas de indice fila a fila (titulo junto a numero de pagina).
- Manejo de escaneos desgastados y con ruido mediante un detector de lineas mejorado.
- Procesamiento por lotes de imagenes y de libros PDF completos con la demo web.
- Exportacion a TXT, Markdown, Word, JSON y ZIP.
- Ejecucion en CPU y en navegador sin subir datos a servidores.
- Modo sin marcado (`Book(marks=False)`) con aproximadamente un cuarto menos de tiempo.

## Casos de uso
- Digitalizacion masiva de libros arabes impresos: el pipeline procesa imagenes de pagina o PDF completos y genera texto en orden de lectura junto con un porcentaje de palabras marcadas como dudosas, lo que permite automatizar la conversion de fondos bibliotecarios con revision humana focalizada solo en las palabras inciertas.
- Revision humana asistida de transcripciones: al marcar unicamente las palabras con puntuacion baja o discrepancias entre lectores, un operador puede concentrarse en un subconjunto pequeno de palabras por pagina en lugar de revisar todo el texto.
- Escaneo de articulos y notas academicas: la lectura separada de notas a pie latinas (izquierda a derecha) y la preservacion de numeros de nota elevados permiten recuperar articulos con citas al pie sin mezclar direcciones de texto.
- Extraccion de indices y tablas de contenidos: la lectura fila a fila de paginas de indice devuelve pares titulo-numero de pagina utilizables para generar indices estructurados en JSON.
- Integracion en aplicaciones web de escritorio o moviles que no pueden enviar contenidos a la nube: los modelos caben en una CPU convencional y se ejecutan con ONNX Runtime y NumPy, lo que permite lectura de documentos confidenciales en el dispositivo.
- Prototipado en entornos sin GPU: el tamano de 29 MB de pesos y la ejecucion en CPU reducen el coste de infraestructura para experimentos de investigacion sobre OCR arabe.
- Automatizacion de flujos bibliotecarios: la exportacion a JSONL con palabras, dudas, marcas, cajas de linea y calificacion de pagina se puede conectar a pipelines internos de catalogacion.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados). Metrica: CER (Character Error Rate, menor es mejor), receta KITAB, con el scorer de Nuqta OCR (arXiv 2612.03484).

| Conjunto de evaluacion | Tamano | CER (%) | Verificado |
|---|---|---|---|
| SARD (parte regular) | 240 paginas | 0,89 | No |
| KITAB-Bench hindawi | 200 paginas | 2,85 | No |
| Misraj-DocOCR | 400 paginas | 20,56 | No |

Notas del autor: los conjuntos SARD y KITAB ya se usaron para ajustar ajustes en versiones anteriores (R-028), aunque las puntuaciones declaradas son frescas; no se usaron elementos del bench para entrenar ni para elegir ajustes. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: practicamente nula; el sistema completo cabe en CPU con unos 29 MB de pesos.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Para lotes masivos, una GPU consumer de gama baja o media aceleraria el procesamiento.
- Cabe en GPU consumer: si, en cualquier GPU, aunque no es necesario.
- Opciones de despliegue: ONNX Runtime y NumPy (sin PyTorch), PyTorch (safetensors), y ejecucion en el navegador; la demo web usa el camino ONNX.
- Latencia y throughput: no disponible; el autor indica que `Book(marks=False)` reduce el tiempo aproximadamente un cuarto, y que en 57 paginas de comprobacion (73.558 caracteres) el camino ONNX produjo el mismo texto y marcas que `Book()` en todas las paginas.
- Memoria de pesos: 29 MB para el sistema v0.4 completo.

## Comparativa con modelos similares
No disponible. En la informacion proporcionada no se incluyen modelos comparables con sus especificaciones y resultados.

## Limitaciones y advertencias
- Los benchmarks declarados no estan verificados y los conjuntos SARD y KITAB se usaron previamente para ajustar configuraciones, por lo que los resultados pueden no ser completamente independientes.
- El CER de 20,56 % en Misraj-DocOCR indica un rendimiento notablemente peor en documentos con caracteristicas distintas a las de los conjuntos de entrenamiento.
- No se detallan el volumen de datos de entrenamiento, la composicion del dataset ni los procedimientos de limpieza; puede haber solapamiento entre entrenamiento y algunos conjuntos de evaluacion (el autor menciona "overlap" sin detallar).
- El sistema esta orientado a texto impreso en arabe; no se documenta soporte para texto manuscrito.
- ONNX y NumPy redondean distinto que PyTorch, de modo que decisiones ajustadas entre dos lecturas podrian invertirse en casos limite (aunque en 57 paginas de comprobacion coincidio en todas).
- La lectura de orden (columnas, notas a pie, indices, verso) depende de reglas sobre cajas; layouts atipicos pueden producir errores de orden.
- La licencia CC BY-SA 4.0 sobre los pesos exige atribucion y compartir derivados bajo la misma licencia; el codigo MIT es mas permisivo.
- Al ser un proyecto con 0 descargas y 0 likes en el momento de la ficha, la validacion externa es practicamente inexistente.
- El modelo de duda marca palabras inciertas, pero esas marcas no corrigen errores: requieren revision humana.

## Enlaces
- Hugging Face: https://huggingface.co/ahmadsy/arabic-ocr-nano
- Demo en el navegador: https://huggingface.co/spaces/ahmadsy/arabic-ocr-nano-demo
- Repositorio en GitHub: https://github.com/ahmadmhmdsy/arabic-ocr-nano
- Version en arabe del README: https://huggingface.co/ahmadsy/arabic-ocr-nano/blob/main/README.ar.md
- Scorer KITAB de Nuqta OCR (paper citado): arXiv 2612.03484
