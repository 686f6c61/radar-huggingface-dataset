# htoomyattun/BurVision-SVTR-v0.1

## Resumen

BurVision-SVTR-v0.1 es un modelo de reconocimiento óptico de caracteres (OCR) a nivel de línea para birmano y inglés, desarrollado por el usuario htoomyattun. Se trata de una red SVTR-Small (Scene Text Recognition) entrenada con Guided Training of CTC (GTC) y exportada como grafo de inferencia puro CTC, con una arquitectura compacta de 4,00 millones de parámetros (`SVTRMobileCTC`, `dim=256`, `num_classes=183`).

El modelo resuelve la lectura de líneas de texto en birmano (Unicode de Myanmar, `U+1000–U+109F`) y en inglés, cubriendo dominios como texto estándar, decorativo, manuscrito y formularios. Su interés radica en que demuestra que es posible obtener un reconocimiento sólido de birmano con solo 300.000 líneas sintéticas de entrenamiento y un backbone de inferencia de ~4,0 M de parámetros, con pesos ONNX de 16,0 MB en FP32 y 4,2 MB en INT8, pensados para inferencia en CPU y dispositivos de borde.

Al no emplear decodificador autorregresivo (solo decodificación CTC voraz), el coste de inferencia es bajo y el modelo acepta recortes de línea en escala de grises de 48 px de alto y anchura arbitraria (eje `width` dinámico en ONNX, hasta 960 px).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `SVTRMobileCTC` (SVTR-Small, transformer/CNN ligero para reconocimiento de texto, con rama GTC solo en entrenamiento) |
| Parámetros totales | 4,00 M (`3.995.127`) en inferencia; 5,67 M en entrenamiento (`SVTRWithGTC`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto); anchura de entrada dinámica hasta 960 px, altura fija de 48 px |
| Tipos de cuantización | FP32 y INT8 (cuantización dinámica) |
| Idiomas soportados | birmano (`my`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`burvision_svtr_fp32.onnx`, `burvision_svtr_int8.onnx`) y PyTorch (`best_mobile_svtr.pt`) |

## Arquitectura y entrenamiento

El modelo es un `SVTRMobileCTC` con dimensión interna de 256 y 183 clases de salida. En inferencia se usa únicamente la rama CTC con decodificación voraz (`argmax` sobre los logits, colapso de repeticiones y descarte de identificadores `<= 3`, correspondientes a `<BLANK>`, `<PAD>`, `<BOS>` y `<EOS>`). Durante el entrenamiento se empleó una rama de atención con Guided Training of CTC (GTC), que actúa como supervisión auxiliar pero no se incluye en el grafo exportado. La entrada es un tensor `[batch, 1, 48, width]` en `float32`, en escala de grises, normalizado con `(pixel / 127.5) - 1.0` y con relleno blanco (valor 255 → 1.0); la anchura debe ser divisible por 4.

El entrenamiento se realizó desde cero sobre el subconjunto piloto de 300.000 líneas del dataset `htoomyattun/burvision-burmese-ocr-lines-2m`. Los datos sintéticos proceden de 121 fuentes tipográficas verificadas para renderizado limpio de Unicode y kinzi: 65 fuentes estándar de birmano e inglés, 43 fuentes decorativas o de display y 13 fuentes de estilo manuscrito. Se cubren cuatro subconjuntos (`standard`, `decorative`, `handwritten`, `forms`) y doce dominios textuales: literatura, noticias y comunidad, Wikipedia, Wikisource, educación y ciencia, religión y pali, poesía y letras, conversacional, avisos y formularios, recibos comerciales, índices y cabeceras, e inglés puro. Se entrenó hasta 15 épocas con OneCycleLR y `BATCH_SIZE=64`.

## Capacidades

- Reconocimiento de texto a nivel de línea en birmano e inglés, con vocabulario de 183 caracteres que cubre Unicode de Myanmar (`U+1000–U+109F`), alfanumérico ASCII y puntuación.
- Manejo de múltiples estilos de escritura: texto estándar, decorativo, manuscrito y formularios.
- Entrada de imagen en escala de grises con altura fija de 48 px y anchura dinámica (hasta 960 px en la configuración documentada).
- Inferencia sin decodificador autorregresivo: decodificación CTC voraz, con latencia baja y sin bucle secuencial.
- Ejecución en CPU y dispositivos de borde mediante ONNX Runtime, con variante INT8 de 4,2 MB.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un modelo especializado de OCR de línea.
- No procesa audio ni vídeo; la entrada es exclusivamente imagen de línea.

## Casos de uso

- Digitalización de libros y publicaciones birmanas: el modelo reconoce líneas de texto en birmano con estilos estándar y decorativos, adecuado para pipelines de escaneo de páginas completas tras un detector de líneas. La demo del autor sobre una página de Internet Archive ilustra este flujo.
- Procesamiento de documentos históricos y de archivo: al cubrir dominios de literatura, religión y pali y poesía, permite extraer texto de colecciones digitalizadas con tipografías variadas.
- Lectura de formularios y avisos: el subconjunto `forms` y los dominios de avisos y recibos comerciales lo hacen útil para extraer campos de documentos administrativos en birmano e inglés.
- OCR en dispositivos móviles o de borde: la variante INT8 de 4,2 MB y la ausencia de decodificador autorregresivo permiten ejecutar el reconocimiento en teléfonos o equipos con recursos limitados mediante ONNX Runtime.
- Extracción de texto en aplicaciones de accesibilidad: conversión de recortes de línea a texto para lectores de pantalla o asistentes de lectura en birmano.
- Pipelines de búsqueda documental: indexación de texto extraído de escaneos para motores de búsqueda internos o sistemas de recuperación de información en birmano.
- Reconocimiento de texto manuscrito en contextos acotados: el entrenamiento incluye 13 fuentes de estilo manuscrito, por lo que puede emplearse en la lectura de notas o anotaciones con caligrafía relativamente regular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (16,0 MB en FP32 y 4,2 MB en INT8) y la arquitectura de 4,00 M de parámetros, el consumo de memoria es muy reducido y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo está diseñado para inferencia en CPU y dispositivos de borde, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, con margen amplio, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (proveedor `CPUExecutionProvider` en el ejemplo del autor) y PyTorch con el checkpoint `best_mobile_svtr.pt` y el módulo `svtr_model.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, los modelos OCR de línea habituales (por ejemplo, familias CRNN o SVTR de mayor tamaño) suelen superar los 10 M de parámetros y no incluyen birmano de forma nativa; BurVision-SVTR-v0.1 se distingue por su tamaño de 4,00 M de parámetros, su soporte bilingüe birmano-inglés y su exportación a ONNX con cuantización INT8. No se dispone de cifras de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente con datos sintéticos (300.000 líneas generadas con 121 fuentes); el rendimiento sobre imágenes reales de escaneo, fotografía o caligrafía no verificada puede degradarse respecto al dominio sintético.
- El reconocimiento es a nivel de línea: requiere un detector de líneas previo y no realiza detección ni segmentación de página por sí mismo.
- Vocabulario limitado a 183 caracteres (birmano, ASCII y puntuación); caracteres fuera de ese conjunto no pueden reconocerse.
- La anchura de entrada está limitada a 960 px en la configuración documentada; líneas muy largas deben redimensionarse, con la consiguiente pérdida de detalle.
- Riesgo de alucinación en OCR: la decodificación CTC voraz puede producir caracteres espurios en regiones de baja calidad o ruido, sin mecanismo de confianza expuesto en la documentación.
- No se han publicado métricas de precisión (CER/WER) ni evaluaciones independientes; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de notificación de cambios.
- El modelo no incluye capacidades de razonamiento, tool calling ni agentes; su uso en producción debe limitarse a la tarea de OCR de línea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/htoomyattun/BurVision-SVTR-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/htoomyattun/burvision-burmese-ocr-lines-2m
- Imagen de ejemplo (Internet Archive, Books in Burmese): https://archive.org/details/booksinburmese/MahathatipatthanaThoteAhnit-choteaggamahapanditaAshinNandamalabhivamsa/page/%E1%81%85/mode/2up
