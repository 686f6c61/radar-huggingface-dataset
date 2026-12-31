# HeOCR/heocr-reader-handwriting

## Resumen

heocr-reader-handwriting v1.4 es un modelo de reconocimiento de texto manuscrito (HTR) en líneas individuales de escritura hebrea, desarrollado por HeOCR. Convierte una imagen en escala de grises de una línea de texto manuscrito en una secuencia de caracteres hebreos, resolviendo el problema del reconocimiento de escritura manual en hebreo, un idioma con escasez de modelos OCR/HTR abiertos de calidad. El modelo se distribuye en formato ONNX con cuantización int8 dinámica, con un peso de 47.218.690 bytes (unos 47 MB) y un repositorio de 0,2 GB. Es relevante porque ofrece una alternativa ligera, ejecutable en CPU y con licencia Apache 2.0 a soluciones propietarias de HTR hebreo. La arquitectura es HTR-VT (transformador de visión para reconocimiento de texto) con decodificación CTC y salida de probabilidades logarítmicas sobre 54 caracteres más un carácter en blanco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HTR-VT con CTC (transformador de visión para reconocimiento de texto en líneas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por línea de imagen; ancho divisible por 4 hasta 2048 píxeles, altura fija de 64) |
| Tipos de cuantización | int8 dinámica en pesos matriciales |
| Idiomas soportados | hebreo (he), yiddish (yi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-v1.4.onnx`) |
| Entrada | tensor float32 `pixels` de forma `[1, 1, 64, width]`, escala `1 - pixel/255`, ancho divisible por 4 hasta 2048 |
| Salida | `logprobs`: probabilidades logarítmicas CTC para 54 caracteres y un en blanco, en orden visual |
| Decodificador | decodificador propio de HeOCR (`handwriting_reader.py`) para lectura multi-anchura y conversión a orden lógico |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura HTR-VT (transformador de visión de reconocimiento de texto) con entrenamiento mediante CTC, cuantizado dinámicamente a int8 en las matrices de pesos. La entrada es una línea en escala de grises normalizada a float32 con altura fija de 64 píxeles y ancho variable divisible por 4 hasta 2048. La salida contiene log-probabilidades CTC sobre un alfabeto de 54 caracteres más un carácter en blanco, en orden visual, que el decodificador de HeOCR convierte a orden lógico.

El modelo base se entrenó desde inicialización aleatoria. La versión v1.4 se afinó con una mezcla de datos sintéticos y reales: 45 % de líneas sintéticas de tercera generación, 20 % de líneas sintéticas conectadas y 35 % de escritura manuscrita real, incluyendo capturas alternativas. No se mencionan técnicas de RLHF ni DPO; el entrenamiento supervisado se basa en el conjunto de datos HeOCR/htext-cc0 y en el archivo NOTICE que detalla fuentes, modificaciones y licencias. No se indica el número de tokens ni de imágenes de entrenamiento.

## Capacidades

- Reconocimiento de líneas individuales de escritura manuscrita en hebreo (y, según la etiqueta de idioma del repositorio, yiddish).
- Conversión de imagen (escala de grises) a texto mediante decodificación CTC.
- Procesamiento de líneas de ancho variable (múltiplo de 4, hasta 2048 píxeles) con lectura multi-anchura mediante el decodificador de HeOCR.
- Ejecución en CPU gracias a la cuantización int8 dinámica y al formato ONNX Runtime.
- Salida en orden visual convertida a orden lógico por el decodificador.
- No incluye funciones de segmentación de página, identificación de escritor ni detección de maquetación.

## Casos de uso

- Digitalización de archivos manuscritos hebreos: para una página completa, se segmenta primero en líneas y se pasa un recorte cada vez al modelo, con la ventana de ancho de hasta 2048 píxeles que permite capturar líneas largas sin reescalado agresivo.
- Extracción de campos en formularios manuscritos: el modelo puede leer cada campo segmentado por separado, aunque el author recomienda verificar campos críticos contra la imagen original por el riesgo de confusión de letras.
- Reconocimiento de correspondencia epistolar y documentos históricos en yiddish y hebreo: útil para proyectos de humanidades digitales con licencia Apache 2.0 que permite uso comercial y modificación.
- Pipelines de OCR en servidores sin GPU: la cuantización int8 y el formato ONNX permiten integrar el modelo con ONNX Runtime en entornos de CPU con un peso de 47 MB.
- Transcripción asistida para investigadores: combinando el modelo con el decodificador de HeOCR, se obtiene texto en orden lógico listo para revisión humana posterior.
- Integración en aplicaciones móviles o embebidas: el tamaño reducido (0,2 GB de repositorio, 47 MB el modelo) facilita su despliegue en dispositivos con recursos limitados.
- Sistemas de autenticación de documentos: se puede usar como primer paso de extracción de texto manuscrito, con revisión obligatoria de números y letras similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para CPU (`CPU model`). En GPU, el uso de memoria es marginal dada la cuantización int8 y el tamaño de 47 MB.
- GPU recomendadas: no aplica específicamente; cualquier GPU es suficiente si se ejecuta en ONNX Runtime con proveedor CUDA, aunque el modelo está pensado para CPU.
- Cabe en GPU consumer: sí, en cualquiera, dado el tamaño reducido del modelo.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), decodificador de HeOCR, integración en heocr 0.4.25 (que usa v1.2) o en clientes cifrados con otras versiones del archivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| heocr-reader-handwriting v1.4 (HeOCR) | no disponible (peso ONNX 47 MB) | Línea de imagen, ancho hasta 2048 px, altura 64 | Apache 2.0 | Hugging Face, formato ONNX |
| heocr-reader-handwriting v1.2 (HeOCR) | no disponible | no disponible | Apache 2.0 | En el mismo repositorio, usado por heocr 0.4.25 |
| Modelos HTR hebreo propietarios | no disponible | no disponible | Propietaria | No disponible en abierto |

No dispongo de datos publicados de modelos comparables de HTR hebreo en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Puede confundir letras similares y leer mal números o escrituras no familiares; se recomienda verificar campos críticos contra la imagen original.
- No identifica escritores ni detecta maquetación de página; requiere segmentación previa línea a línea.
- La lectura de páginas completas no está soportada directamente: hay que recortar cada línea.
- La salida en orden visual requiere el decodificador de HeOCR para obtener orden lógico; no usar el output CTC directamente como texto.
- El idioma principal es hebreo, con etiqueta de yiddish; no se documenta rendimiento en otros idiomas.
- El modelo usa v1.4 en este repositorio, pero heocr 0.4.25 usa v1.2; hay que alinear versiones en clientes fijados.
- No se han publicado benchmarks; el rendimiento real en dominios concretos es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el autor requiere revisión humana en campos críticos.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Repositorio de heocr: https://github.com/HeOCR/heocr
- Decodificador: https://github.com/HeOCR/heocr/blob/main/src/heocr/ocr/handwriting_reader.py
- Dataset: https://huggingface.co/datasets/HeOCR/htext-cc0
- Licencia: https://huggingface.co/HeOCR/heocr-reader-handwriting/blob/main/LICENSE
- Aviso NOTICE: https://huggingface.co/HeOCR/heocr-reader-handwriting/blob/main/NOTICE
