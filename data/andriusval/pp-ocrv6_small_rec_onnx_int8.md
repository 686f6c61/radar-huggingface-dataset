# andriusval/PP-OCRv6_small_rec_onnx_int8

## Resumen

PP-OCRv6_small_rec_onnx_int8 es una versión cuantizada a int8 en formato ONNX del modelo de reconocimiento de texto `PaddlePaddle/PP-OCRv6_small_rec_onnx`, publicado por el usuario andriusval (no oficial). El modelo original pertenece a la familia PaddleOCR y su función concreta es leer una línea de texto a partir de una imagen recortada: recibe una imagen de altura 48 en tres canales con valores entre -1 y 1 y devuelve puntuaciones CTC por paso y carácter.

La versión int8 reduce el peso de 21,2 MB a 13,0 MB y acelera la inferencia en CPU entre 1,2 y 1,6 veces (medido en un Intel Core Ultra 7 155U con ONNX Runtime 1.30), a cambio de un ligero aumento de errores en páginas difíciles. Es relevante para despliegues de OCR en CPU sin GPU, pipelines de digitalización de libros o extracción documental embebida, donde el tamaño y la latencia por línea importan. La cuantización se realizó con `quantize_static` de ONNX Runtime sobre 140 imágenes de línea, manteniendo sin cambios la entrada, la salida y el diccionario de caracteres.

La arquitectura concreta del reconocedor (capas, número de parámetros internos) no está detallada en la información proporcionada. El modelo soporta 50 idiomas según el autor original, aunque la ficha solo declara en, zh, ja y lt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de reconocimiento de texto de PaddleOCR (detalle interno no disponible) |
| Parametros totales | no disponible (peso del fichero: 13,0 MB en int8; 21,2 MB el original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una línea de imagen; entrada de ejemplo 48x320 px) |
| Tipos de cuantizacion | int8 (QDQ, QUInt8 para activaciones, QInt8 para pesos, un scale por canal de peso; nodos Conv en int8, resto en float32) |
| Idiomas soportados | en, zh, ja, lt (el original soporta 50 idiomas: chino, inglés, japonés y 46 con alfabeto latino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 13), fichero `inference.onnx`; configuración en `inference.yml` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto por línea basado en PaddleOCR, con salida CTC: la salida tiene forma `(lines, steps, characters)` donde la clase 0 es el blank de CTC, seguida de los caracteres de `character_dict` en `inference.yml`, y la última clase es el espacio. La entrada esperada es una imagen de tres canales, altura 48, valores normalizados en el rango [-1, 1]. El detalle de capas y del entrenamiento original no está disponible en la información proporcionada.

Esta versión concreta se obtiene del `inference.onnx` del commit `b8f84f0b80c529de40b4fbb3544b84fa7233a513` del repositorio base. Los cambios respecto al original son dos: subir el opset ONNX de 11 a 13 y aplicar `quantize_static` de ONNX Runtime para convertir los nodos `Conv` a int8, manteniendo el resto en float32. La calibración se hizo con 140 imágenes de línea procedentes de páginas renderizadas de textos lituanos de dominio público y de una página escaneada de Scientific American (1882). La entrada, la salida y la lista de caracteres son idénticas a las del original, por lo que el fichero puede sustituir directamente al original.

## Capacidades

- Reconocimiento de texto en imágenes de una sola línea (image-to-text), con salida CTC.
- Multilingüe según el modelo base: chino, inglés, japonés y 46 idiomas con alfabeto latino (en esta ficha declarados en, zh, ja y lt).
- Sustitución directa del modelo original en cualquier pipeline que use el mismo formato de entrada y salida.
- Ejecución en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Compatible con aplicaciones de digitalización que necesiten OCR ligero en local.
- No soporta tool calling, agentes, visión general ni modos de razonamiento: es exclusivamente un reconocedor de líneas.

## Casos de uso

- Digitalización de libros escaneados a EPUB/PDF con texto: integrado en herramientas como calibre-pdf-ocr, el modelo reconoce cada línea de la página y el pipeline reconstruye el texto; el tamaño de 13 MB y la aceleración en CPU lo hacen adecuado para procesar lotes grandes en portátiles o servidores sin GPU.
- Extracción de texto en aplicaciones de escritorio: al no requerir GPU ni grandes dependencias, puede empaquetarse en aplicaciones locales de escaneo o gestión documental que corren en el equipo del usuario.
- OCR de documentos históricos o libros de dominio público en lituano: el autor lo validó precisamente con páginas renderizadas de textos lituanos y una página de Scientific American de 1882, así que es el caso de uso mejor cubierto.
- Preprocesado en pipelines de búsqueda documental: reconocer líneas antes de indexar en un motor de búsqueda o RAG documental, donde la latencia por línea y el uso moderado de memoria son críticos.
- Servicio de OCR en contenedores sin GPU: el modelo ONNX se sirve con ONNX Runtime en una imagen Docker pequeña; la cuantización int8 reduce el consumo de CPU y memoria frente al original.
- Lectura de etiquetas, tickets o formularios en sistemas embebidos o de borde (edge): con 13 MB de peso, cabe en dispositivos con recursos limitados si la calidad de imagen es buena.
- Validación deOCR multilingüe en combinación con otros reconocedores: al mantener el diccionario original de 50 idiomas, puede usarse como componente de reconocimiento junto a un detector de texto y, si hace falta, una segunda pasada con Tesseract para palabras desconocidas.

## Benchmarks y rendimiento

El autor publica resultados de conversión de escaneos lituanos a EPUB con calibre-pdf-ocr, sustituyendo únicamente este modelo. El plugin relee palabras desconocidas con Tesseract, por lo que las cifras no miden solo el modelo.

| Prueba | CER original | CER int8 | WER original | WER int8 |
|---|---|---|---|---|
| 70 páginas difíciles de varios libros | 4,69 % | 4,81 % | 11,16 % | 11,59 % |
| Libro 1 | 1,22 % | 1,24 % | 4,77 % | 4,92 % |
| Libro 2 | 0,80 % | 0,81 % | 1,55 % | 1,42 % |
| Libro 3 | 1,23 % | 1,23 % | 2,04 % | 1,96 % |

Rendimiento: las conversiones completas fueron 1,2 a 1,6 veces más rápidas en un Intel Core Ultra 7 155U con ONNX Runtime 1.30 (valor aproximado, con otros programas ejecutándose en paralelo). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; el fichero pesa 13,0 MB en int8 frente a 21,2 MB del original. No se proporcionan cifras de memoria RAM en ejecución.
- GPU recomendadas: no se ha probado GPU según el autor; el modelo está pensado para `CPUExecutionProvider` de ONNX Runtime.
- Cabe en cualquier equipo con CPU y muy poca memoria, incluidos portátiles y dispositivos de borde; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (CPU), integración en aplicaciones Python con `onnxruntime`, y en pipelines de OCR como calibre-pdf-ocr. No es un GGUF, por lo que no se usa con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles de forma absoluta; la única medida es la aceleración relativa de 1,2 a 1,6 veces en Intel Core Ultra 7 155U con AVX-VNNI. El rendimiento puede variar en CPU sin VNNI (no probado).

## Comparativa con modelos similares

| Modelo | Formato y tamaño | Idiomas | Licencia | Estado |
|---|---|---|---|---|
| andriusval/PP-OCRv6_small_rec_onnx_int8 | ONNX int8, 13,0 MB | 50 en el original; declarados en, zh, ja, lt | Apache 2.0 | Versión no oficial de la comunidad |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | ONNX float32, 21,2 MB | 50 (chino, inglés, japonés y 46 latinos) | Apache 2.0 | Original oficial |
| Otros modelos OCR de PaddleOCR | no disponible en la información | no disponible | Apache 2.0 en el proyecto PaddleOCR | no disponible |

La comparación principal es entre esta versión int8 y el modelo base float32: mismo diccionario, misma interfaz y errores ligeramente mayores (CER de 4,81 % frente a 4,69 % en páginas difíciles), con una reducción de tamaño del 38,7 % y una aceleración de 1,2 a 1,6 veces en CPU. No hay datos de benchmarks frente a otros reconocedores (Tesseract, TrOCR, etc.) en la información proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial: los autores de PaddlePaddle no lo han creado ni revisado. Aparece en un repositorio de la comunidad con 0 descargas y 0 likes, lo que implica ausencia de validación externa.
- La precisión solo se ha medido en páginas en lituano. El comportamiento en chino, japonés, inglés u otros idiomas latinos no está verificado para esta cuantización.
- La lista de caracteres del original no incluye la mayoría de letras vietnamitas con dos marcas (por ejemplo, "ế"), por lo que esos idiomas no están cubiertos correctamente.
- El rendimiento y la precisión dependen de las instrucciones AVX-VNNI: en CPU sin VNNI pueden variar y no se han probado.
- No se ha probado en GPU.
- La cuantización int8 introduce más errores en páginas difíciles (CER 4,81 % frente a 4,69 %; WER 11,59 % frente a 11,16 %), por lo que para documentos de alta exigencia conviene usar el modelo original float32.
- Las métricas publicadas incluyen una segunda pasada de corrección con Tesseract, así que sobreestiman la calidad del modelo aislado.
- Licencia Apache 2.0: uso comercial permitido, pero conviene conservar el aviso de copyright de PaddlePaddle Authors incluido en `LICENSE`.
- Al ser un reconocedor de una sola línea, no detecta ni segmenta texto en una imagen completa: requiere un detector previo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/andriusval/PP-OCRv6_small_rec_onnx_int8
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Herramienta de conversión del autor: https://github.com/andriusval/calibre-pdf-ocr
- Paper del modelo original: https://arxiv.org/abs/2606.13108
