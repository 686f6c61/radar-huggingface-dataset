# adityabhatkar23/platevision-crnn-ctc-plate-recognizer

## Resumen

PlateVision CRNN-CTC plate recognizer es un modelo de reconocimiento óptico de caracteres (OCR) especializado en recortes de matrículas de vehículos, desarrollado de forma independiente por Aditya Bhatkar. Forma parte del proyecto PlateVision como la segunda etapa de un pipeline ANPR (reconocimiento automático de matrículas): un detector localiza la matrícula y este reconocedor extrae el texto. Sustituye a PaddleOCR, que era el motor original de la aplicación.

El modelo combina una red convolucional (CNN) para extracción de características visuales, dos capas de LSTM bidireccional y una cabeza CTC de 37 clases (10 dígitos, 26 letras mayúsculas y un token blank). Trabaja sobre recortes RGB redimensionados a 128×32 píxeles con interpolación bicúbica, sin normalización de media ni desviación estándar. El checkpoint ocupa 34,9 MB y está pensado para inferencia en CPU.

Es relevante por su enfoque minimalista y reproducible: un único fichero de pesos PyTorch con verificación de hash SHA-256, configuración de inferencia explícita y decodificación CTC voraz documentada. Está entrenado exclusivamente con el dataset público Indian License Plate Images de Kaggle (26.450 muestras), lo que lo hace adecuado para prototipos de ANPR sobre matrículas indias, pero no para despliegues en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + 2 capas BiLSTM + cabeza CTC de 37 clases) |
| Parametros totales | no disponible (checkpoint de 34.924.917 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-text, entrada fija 128×32) |
| Tipos de cuantizacion | no disponible (solo se documenta float32) |
| Idiomas soportados | no disponible (vocabulario limitado a 0-9 y A-Z, sin caracteres específicos de idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch state dictionary (`recognizer.pt`), carga con `weights_only=True` |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR: un extractor convolucional que procesa la imagen de entrada de 128×32 en escala de grises-equivalente (RGB convertido a float32 en rango [0, 1]), seguido de dos capas de LSTM bidireccional que modelan la secuencia horizontal de características, y una cabeza lineal que proyecta a 37 clases. La decodificación es CTC voraz: se colapsan repeticiones adyacentes y se eliminan los tokens blank (índice 0). El vocabulario es `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ`.

El entrenamiento usó 26.450 muestras del dataset Indian License Plate Images (Kaggle, versión 1, publicado por UmAr/umar1103 bajo CC BY 4.0). El autor preparó las particiones con `prepare_synthetic_dataset.py`, reteniendo imágenes de 175×40 (10.000), 512×128 (6.050) y 512×256 (10.400), y excluyendo las de 200×100. Las etiquetas se derivaron de los nombres de fichero (eliminando extensiones y contadores finales, conservando solo ASCII alfanumérico y pasando a mayúsculas). El reparto se hizo con semilla 42: 22.483 train / 2.645 validación / 1.322 test. Las imágenes se redimensionaron al cargar y se aumentaron en memoria. No se documenta uso de RLHF ni DPO, algo esperable en un modelo OCR supervisado.

## Capacidades

- Reconocimiento de texto en recortes de matrículas: extrae cadenas alfanuméricas de imágenes de matrícula de una sola línea.
- OCR de imagen a texto con salida de texto plano sin corrección de formato (no aplica reglas de matrícula ni validaciones regionales).
- Inferencia en CPU: diseñado explícitamente para ejecutarse sin GPU.
- Integración como etapa de un pipeline ANPR junto al detector de PlateVision (comando `platevision predict`).
- Verificación de integridad del checkpoint mediante SHA-256 y carga estricta con `weights_only=True`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el vocabulario está restringido a dígitos y letras latinas mayúsculas.

## Casos de uso

- Prototipado de ANPR sobre matrículas indias: el modelo reconoce recortes de matrícula del dataset de Kaggle con una precisión de secuencia del 90,54%, adecuado para validar pipelines antes de invertir en datos propios.
- Segunda etapa de un pipeline de detección + reconocimiento: se pasa el recorte devuelto por el detector de PlateVision al reconocedor para obtener el texto de la matrícula, tal como documenta el autor.
- Control de acceso en aparcamientos: integrado en un sistema que capture la matrícula al entrar y salir, el modelo extrae el texto para compararlo con una lista de vehículos autorizados, siempre que las matrículas sean de una línea y formato compatible.
- Digitalización de registros de tráfico: procesamiento por lotes de recortes de matrículas almacenados para indexar o buscar por texto, con la salvedad de que la salida es texto bruto sin normalización.
- Experimentación académica en OCR secuencial: sirve como línea base reproducible de CRNN+CTC para comparar con otros reconocedores (PaddleOCR, TrOCR) en tareas de texto corto.
- Verificación de integridad en despliegues: el hash SHA-256 y la carga estricta permiten auditar que el checkpoint no ha sido manipulado, útil en entornos con requisitos de trazabilidad.
- Pruebas de concepto en dispositivos sin GPU: al ejecutarse en CPU con un checkpoint de 34,9 MB, encaja en entornos edge o contenedores ligeros para demos de reconocimiento de matrículas.

## Benchmarks y rendimiento

| Split | Medición | Resultado registrado |
|---|---|---|
| Validación, mejor checkpoint en época 53 | Precisión de secuencia | 89,5652% |
| Test a nivel de recorte, 1.322 muestras | Precisión de secuencia | 90,54% |
| Test a nivel de recorte, 1.322 muestras | Tasa de error de carácter (CER) | 3,62% |

El CER de validación no se registró. Todas las particiones provienen del mismo pool de recortes preparado y se dividieron por imagen; las etiquetas normalizadas se solapan entre particiones, incluidas 190 compartidas entre train y test. El test es un resultado a nivel de recorte sobre la fuente mixta de Kaggle; no mide precisión sobre recortes generados por el detector, sobre un holdout real independiente ni sobre ANPR indio de extremo a extremo. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU. En GPU, el checkpoint de 34,9 MB requeriría menos de 1 GB de VRAM en float32.
- GPU recomendadas: no disponibles; el autor no documenta despliegue en GPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) podría ejecutarlo, pero no está verificado.
- Cabe en GPU consumer: sí, por tamaño, aunque no es el objetivo del autor.
- Opciones de despliegue: el bundle oficial usa un entorno `uv` con Python 3.10.20, el wheel `platevision-0.1.0-py3-none-any.whl` y las librerías de sistema de OpenCV (por ejemplo, `libGL.so.1`) en Linux x86-64. No se ha verificado integración con Transformers ni con inferencia alojada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlateVision CRNN-CTC (este) | CRNN + BiLSTM + CTC | no disponible (checkpoint 34,9 MB) | Imagen 128×32 | AGPL-3.0 | Hugging Face, 0 descargas |
| PaddleOCR (reconocedor) | CNN + CTC/attention | variable según versión | Imagen variable | Apache-2.0 | PaddlePaddle, ampliamente usado |
| TrOCR (Microsoft) | Transformer encoder-decoder | 62M-558M según variante | Imagen 384×384 | MIT | Hugging Face, muy usado |
| EasyOCR | CNN + CTC/attention | variable | Imagen variable | Apache-2.0 | GitHub, ampliamente usado |

La comparación es orientativa: PaddleOCR, TrOCR y EasyOCR son reconocedores OCR generales, no específicos de matrículas, y sus cifras de rendimiento en matrículas indias no están disponibles en esta información. PlateVision se distingue por su licencia AGPL-3.0 (más restrictiva para uso comercial que Apache-2.0 o MIT) y por estar entrenado solo con un dataset indio.

## Limitaciones y advertencias

- Sesgos de dominio: entrenado exclusivamente con el dataset Indian License Plate Images; el rendimiento en matrículas de otros países o formatos no está medido.
- Riesgo de alucinación: como todo modelo CTC, puede producir texto plausible pero incorrecto; el autor advierte que el texto bruto no establece la autenticidad de una matrícula.
- Limitación de vocabulario: solo reconoce 0-9 y A-Z; no maneja caracteres fuera de ese conjunto, matrículas de dos líneas ni diseños no estándar.
- Fuga de datos: 190 etiquetas normalizadas se comparten entre train y test, y todas las particiones provienen del mismo pool, por lo que la precisión reportada puede estar sobreestimada.
- Sin validación en producción: el test no mide recortes generados por el detector ni ANPR de extremo a extremo; el propio autor lo señala.
- Licencia AGPL-3.0: el uso comercial o la integración en servicios en red puede obligar a liberar el código fuente derivado; revisar LICENSE y NOTICE antes de desplegar.
- Atribución de datos: el dataset subyacente es CC BY 4.0 y sus fuentes individuales no están documentadas, lo que añade incertidumbre sobre los derechos de las imágenes.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento.
- Integración no verificada con Transformers ni con inferencia alojada; el bundle excluye el dataset, las imágenes originales, las etiquetas y los manifiestos de partición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityabhatkar23/platevision-crnn-ctc-plate-recognizer
- Licencia: https://huggingface.co/adityabhatkar23/platevision-crnn-ctc-plate-recognizer/blob/main/LICENSE
- NOTICE: https://huggingface.co/adityabhatkar23/platevision-crnn-ctc-plate-recognizer/blob/main/NOTICE
- Índice de código fuente: https://huggingface.co/adityabhatkar23/platevision-crnn-ctc-plate-recognizer/blob/main/source/README.md
- Dataset Indian License Plate Images (Kaggle): https://www.kaggle.com/datasets/umar1103/final-licence/versions/1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
