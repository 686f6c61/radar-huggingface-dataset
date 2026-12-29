# cstr/tesseract-lstm-GGUF

## Resumen

Tesseract LSTM OCR en formato GGUF es una coleccion de modelos de reconocimiento de lineas de texto derivada de los datos de idioma de Tesseract OCR, convertida a formato GGUF por el usuario cstr para su uso con el runtime CrispEmbed. El modelo resuelve la tarea de image-to-text a nivel de linea: recibe una imagen recortada y normalizada de una sola linea de texto y devuelve la transcripcion, sin realizar deteccion de regiones ni reconstruccion de lectura de pagina completa. Se distribuyen variantes para trece idiomas: ingles, aleman, frances, espanol, italiano, portugues, neerlandes, ruso, arabe, chino simplificado, japones, coreano y polaco.

Tecnicamente, se trata de reconocedores de lineas basados en LSTM con decodificacion CTC greedy, con 792.170 parametros de pesos completos segun los metadatos del Hub y un tamano de repositorio de 0,2 GB. Cada idioma dispone de cuatro variantes de precision: F32 como referencia canonica, F16 de despliegue de alta fidelidad, Q8_0 recomendada para despliegue compacto y Q4_K como la mas pequena, sujeta a validacion sobre el corpus objetivo. La relevancia es practica: permite ejecutar OCR multilenguaje en local con un runtime ligero y bajo consumo de recursos, sin depender de servicios en la nube, y con una licencia Apache-2.0 compatible con uso comercial.

No hay reentrenamiento ni ajuste fino: el repositorio realiza unicamente conversion de formato y cuantizacion de los pesos originales de `tessdata_best`. Los autores originales de Tesseract siguen siendo, a efectos del Reglamento (UE) 2024/1689, los proveedores del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM con decodificacion CTC greedy (reconocedor de lineas) |
| Parametros totales | 792.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada en formato de imagen de linea) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q4_K |
| Idiomas soportados | en, de, fr, es, it, pt, nl, ru, ar, zh, ja, ko, pl |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo corresponde a los reconocedores de lineas LSTM de Tesseract OCR, exportados a GGUF. La inferencia nativa del runtime aplica normalizacion de altura sobre la imagen de entrada y decodificacion CTC greedy para obtener la secuencia de caracteres; el espaciado entre palabras y el orden de lectura de la pagina deben gestionarse en el pipeline OCR circundante. En las variantes cuantizadas se mantienen `output.weight` y `output.bias` en la precision de origen (F16 para los modelos derivados de F16; F32 para el aleman regenerado a partir de su `.traineddata` original) y solo se cuantizan las matrices recurrentes, con el objetivo de preservar la frontera de decision de CTC y la estabilidad de los logits criticos de caracteres.

No hubo entrenamiento ni ajuste en este repositorio: la conversion se realizo con el script `convert-tesseract-to-gguf.py` de CrispEmbed a partir de `tessdata_best`. El origen concreto del polaco es `pol.traineddata` con SHA-256 `e80cc4cefbdface06e9223f43f089556b9dcf104020fbc0a200f6863c57d4405`, exportado a F32 por defecto o con `--fp16`. Las pruebas de Q8_0 y Q4_K para polaco se descartaron porque mantenian las matrices en F32. La model card tambien indica que los archivos incluyen las cargas de diccionario originales, pero que la decodificacion CTC greedy no utiliza puntuacion con diccionario. No se documenta en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text) a nivel de linea de texto, con normalizacion de altura integrada en el runtime.
- Reconocimiento de lineas en trece idiomas: ingles, aleman, frances, espanol, italiano, portugues, neerlandes, ruso, arabe, chino simplificado, japones, coreano y polaco.
- Decodificacion CTC greedy con cuatro niveles de precision intercambiables (F32, F16, Q8_0, Q4_K).
- Integracion con detectores de regiones de texto; la model card menciona DBNet como detector con el que emparejar el reconocedor para OCR de pagina completa.
- Ejecucion local mediante el runtime CrispEmbed, con interfaz de linea de comandos (`crispembed -m modelo.gguf --ocr line.png`).
- Sin recorte ni alineacion propios: el preprocesado (normalizar y recortar lineas individuales) debe realizarse antes de la inferencia.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni capacidades de vision entendidas como comprension de escenas; la tarea es estrictamente de transcripcion de lineas.

## Casos de uso

- Digitalizacion de documentos multicopia en local: se segmentan las lineas con un detector como DBNet y se pasan las imagenes recortadas a la variante Q8_0 del idioma correspondiente. Adecuado porque el modelo es ligero (repo de 0,2 GB) y no requiere conexion a servicios externos.
- Extraccion de texto en facturas y formularios en produccion: el pipeline recorta lineas por campos y llama al reconocedor en el idioma del documento; el bajo coste computacional permite procesar lotes grandes en CPU o GPU modestas. El espaciado y el orden de lectura deben gestionarse en el codigo que envuelve al modelo.
- Arquitectura de OCR en contenedores ligeros: al ser GGUF y executor de runtime CrispEmbed, puede desplegarse en una imagen de contenedor pequena para microservicios de OCR con baja huella de memoria, con la variante Q8_0 como opcion por defecto y Q4_K para entornos mas restringidos.
- Digitalizacion de archivos historicos o textos en idiomas europeos: el soporte nativo de aleman, frances, espanol, italiano, portugues, neerlandes y polaco permite transcribir lineas de colecciones multilingues eligiendo la variante correspondiente por documento.
- OCR en entornos sin conectividad o con requisitos de privacidad: la ejecucion local evita enviar imagenes de documentos a APIs externas, lo que encaja en entornos con datos sensibles o aislados de red.
- Verificacion y control de calidad de transcripciones: usar la variante F32 como referencia y comparar con la Q8_0/Q4_K sobre el mismo corpus permite medir la degradacion introducida por la cuantizacion y elegir el nivel de precision para produccion.
- Procesamiento de textos en arabe, chino, japones y coreano: el recorte por lineas y la ejecucion con la variante de cada idioma permiten integrar el reconocimiento en pipelines de documentos orientales sin modelos adicionales.
- Validacion de lineas sinteticas como prueba de humo: la model card reporta que la variante polaca F16 y F32 leen correctamente cuatro lineas sinteticas cortas, incluidas Łódź y 2026; util como test basico de instalacion, aunque no establece precision a nivel de pagina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (CER/WER, MMLU, HumanEval o equivalentes) en la informacion proporcionada. La model card solo incluye controles sinteticos del polaco (cuatro lineas leidas exactamente en la prueba nativa de lineas) y advierte expresamente de que esos controles no establecen la precision a nivel de pagina.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 792.170 parametros y el repositorio ocupa 0,2 GB, por lo que la inferencia cabe por completo en memoria RAM o VRAM muy reducidas; los archivos individuales de polaco ocupan 9.704.160 bytes en F32 y 7.825.856 bytes en F16.
- GPU recomendadas: no disponible; por el tamano del modelo, puede ejecutarse en CPU o en GPU de cualquier generacion, pero la informacion no especifica requisitos.
- Cabe en GPU de consumo: si, en principio en cualquier GPU de consumo, dado el pequeno tamano de los pesos; no se aportan datos de rendimiento por GPU concreta.
- Opciones de despliegue: CrispEmbed (runtime nativo documentado, con `crispembed -m modelo.gguf --ocr line.png` y la herramienta `crispembed-quantize` para cuantizar). La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Estado de comparacion |
|---|---|---|---|---|---|
| Tesseract LSTM OCR GGUF (este) | 792.170 | no disponible | Reconocimiento de lineas OCR (13 idiomas) | Apache-2.0 | Referencia de comparacion |
| Tesseract OCR upstream (`tessdata_best`) | no disponible | no disponible | OCR de linea y de pagina | Apache-2.0 | Origen directo del que este repositorio es una conversion GGUF; no se han aportado datos comparativos de rendimiento |
| Detectores de texto como DBNet | no disponible | no disponible | Deteccion de regiones de texto | no disponible | Pieza complementaria, no alternativa: la model card sugiere emparejarlo con el reconocedor para OCR de pagina completa |

No se dispone de datos comparativos de rendimiento ni de otros reconocedores GGUF de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Son reconocedores de lineas: no realizan deteccion de regiones, segmentacion de palabras ni reconstruccion del orden de lectura de la pagina; el pipeline circundante debe normalizar y recortar lineas y gestionar el espaciado y la lectura.
- La conversion no incluye entrenamiento, ajuste ni cambio de arquitectura, vocabulario o capacidad: las limitaciones de los datos de idioma originales de Tesseract se heredan sin cambios.
- La unica validacion reportada es cuatro lineas sinteticas de polaco; no hay evidencia publicada de precision sobre corpus reales a nivel de pagina en la informacion disponible.
- La cuantizacion Q4_K es la variante mas pequena y la model card recomienda validarla sobre el corpus objetivo antes de usarla en produccion; las pruebas Q8_0 y Q4_K de polaco se omitieron por mantener matrices en F32.
- Diccionario: los archivos conservan las cargas de diccionario originales, pero la decodificacion CTC greedy no las puntua, por lo que puede penalizar en palabras fuera de vocabulario que Tesseract con diccionario corregiria.
- Licencia Apache-2.0: se permite uso comercial, pero debe conservarse la atribucion upstream y el checksum del origen al redistribuir derivados.
- Proveedor regulatorio: a efectos del Reglamento (UE) 2024/1689, los autores upstream de Tesseract siguen siendo los proveedores; este repositorio solo cambia la serializacion y no reclama dicha condicion. Las cuestiones de contenido de entrenamiento y politica de derechos de autor corresponden a los autores originales.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; en tareas OCR, el modo de fallo tipico son sustituciones de caracteres, pero no hay datos cuantificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/tesseract-lstm-GGUF
- Runtime CrispEmbed y script de conversion: https://github.com/CrispStrobe/CrispEmbed/blob/236b6348cfd7bfd1e0cecdea4152f7850f1776bc/models/convert-tesseract-to-gguf.py
- Origen polaco en `tessdata_best`: https://github.com/tesseract-ocr/tessdata_best/blob/e12c65a915945e4c28e237a9b52bc4a8f39a0cec/pol.traineddata
- Proyecto Tesseract OCR: https://github.com/tesseract-ocr/tessdata
