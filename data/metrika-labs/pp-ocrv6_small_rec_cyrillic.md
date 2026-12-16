# metrika-labs/PP-OCRv6_small_rec_cyrillic

## Resumen

PP-OCRv6_small_rec_cyrillic es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto cirilico, desarrollado por Metrika Labs como un ajuste fino del reconocimiento base PP-OCRv6_small_rec de PaddlePaddle. Resuelve el problema de la lectura automatica de texto impreso y manuscrito en alfabetos cirilicos sobre imagenes de baja calidad, con distorsiones y defectos de impresion, un escenario frecuente en digitalizacion de documentos, escaneos historicos y formularios.

Se trata de un modelo de vision de tipo image-to-text ligero, disenado para inferencia rapida en CPU y GPU dentro del ecosistema PaddleOCR, con versiones ONNX para RapidOCR. El modelo fue entrenado sobre 27 millones de ejemplos variados de texto impreso y manuscrito procedentes de escaneos reales e imagenes sinteticas, y cubre 11 idiomas cirilicos declarados (ruso, kazajo, belorruso, uzbeko, tayiko, ucraniano, bulgaro, serbio, tatar, kirguis y mongol), ademas de otros idiomas cirilicos mencionados en la documentacion.

Es relevante ahora porque el OCR cirilico de calidad sigue siendo escaso en herramientas abiertas, y este modelo ofrece una alternativa Apache 2.0 con pesos abiertos, orientada a produccion y ejecutable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR (PP-OCRv6, variante small); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; se distribuye en formato PaddlePaddle y en variante ONNX para CPU |
| Idiomas soportados | ru, kk, be, uz, tg, uk, bg, sr, tt, ky, mn (y otros idiomas cirilicos segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | PaddlePaddle (libreria PaddleOCR); variante ONNX separada para RapidOCR |

## Arquitectura y entrenamiento

El modelo pertenece a la familia PP-OCRv6 de PaddlePaddle, una linea de modelos ligeros de reconocimiento de texto disenados para velocidad de inferencia. La arquitectura concreta (capas, bloques y dimensiones) no se detalla en la informacion disponible; se conoce que es un modelo de reconocimiento de texto (rec) que opera sobre recortes de linea de texto previamente detectados por un modelo de deteccion como PP-OCRv6_small_det.

El ajuste fino fue realizado por Metrika Labs sobre 27 millones de ejemplos variados de texto impreso y manuscrito, combinando escaneos reales de documentos e imagenes sinteticas. La model card indica que el soporte de texto manuscrito se limita actualmente al ruso, con buen rendimiento en escritura clara y posibles errores en cursiva o caligrafia poco legible. No se especifican detalles sobre el uso de RLHF, DPO u otras tecnicas de alineacion, ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de lineas de texto en alfabetos cirilicos.
- Lectura de texto impreso y, con limitaciones, texto manuscrito en ruso.
- Cobertura multilingue de 11 idiomas cirilicos declarados: ruso, kazajo, belorruso, uzbeko, tayiko, ucraniano, bulgaro, serbio, tatar, kirguis y mongol.
- Funcionamiento en condiciones dificiles: imagenes con distorsiones, defectos de impresion y baja calidad.
- Integracion en pipeline completo de OCR junto a un modelo de deteccion (PP-OCRv6_small_det) para localizar y reconocer texto en documentos.
- Devuelve puntuaciones de confianza por linea reconocida (rec_scores).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo puramente perceptivo de image-to-text.

## Casos de uso

- Digitalizacion de archivos y documentos historicos en cirilico: el modelo reconoce lineas de texto en escaneos de baja calidad y documentos con defectos de impresion, lo que permite indexar y buscar contenido en fondos documentales.
- Procesamiento de formularios y documentos administrativos en ruso y otras lenguas cirilicas: integrado en un pipeline con deteccion de texto, extrae campos de formularios escaneados para su volcado a bases de datos.
- Extraccion de texto en aplicaciones moviles o de escritorio sin GPU: al disponer de version ONNX para RapidOCR, puede ejecutarse en CPU con latencia baja en dispositivos de usuario final.
- OCR de documentos multilingues en la region de Asia Central y Europa del Este: cubre kazajo, uzbeko, tayiko, kirguis y mongol, util para administraciones y empresas que operan en varios paises.
- Digitalizacion de manuscritos rusos claros: la model card indica buen rendimiento en escritura manuscrita legible en ruso, aplicable a notas y formularios rellenados a mano.
- Automatizacion de ingesta documental en pipelines de datos: combinado con un detector PP-OCRv6, puede procesar lotes de imagenes y emitir texto con puntuaciones de confianza para filtrar resultados dudosos.
- Sistemas de accesibilidad: lectura en voz alta de texto cirilico presente en imagenes o capturas para usuarios con discapacidad visual.

## Benchmarks y rendimiento

La model card incluye graficas de resultados en benchmarks de OCR cirilico y ruso (benchmark-cyrillic.png y benchmark-russian.png), pero los valores numericos no estan disponibles en la informacion proporcionada. Se menciona el conjunto de evaluacion ru-ocr-benchmark-hard, pero no se publican cifras concretas en el texto disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de reconocimiento ligero de la familia PP-OCRv6 (variante small), el consumo es bajo y cabe en GPUs de gama baja.
- GPU recomendadas: cualquier GPU compatible con PaddlePaddle-GPU; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, dado el caracter ligero de la variante small; no se dispone de cifras exactas.
- Opciones de despliegue: PaddleOCR con PaddlePaddle (GPU recomendada), RapidOCR con la variante ONNX (CPU recomendada), y despliegue via huggingface_hub con snapshot_download.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PP-OCRv6_small_rec_cyrillic (este) | OCR reconocimiento | 11 cirilicos | apache-2.0 | PaddlePaddle / ONNX | Variante small, ajuste cirilico de Metrika Labs |
| PP-OCRv6_medium_rec_cyrillic | OCR reconocimiento | 11 cirilicos | apache-2.0 | PaddlePaddle / ONNX | Variante medium del mismo autor, mayor capacidad |
| PP-OCRv6_tiny_rec_cyrillic | OCR reconocimiento | 11 cirilicos | apache-2.0 | PaddlePaddle / ONNX | Variante tiny, menor coste computacional |
| PaddlePaddle/PP-OCRv6_small_rec | OCR reconocimiento | no disponible | apache-2.0 | PaddlePaddle | Modelo base sin ajuste cirilico |

Los parametros, contexto y rendimiento numerico de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El soporte de texto manuscrito se limita actualmente al ruso; en otros idiomas cirilicos solo se garantiza texto impreso.
- Puede cometer errores con escritura cursiva o caligrafia poco legible, segun advierte la propia model card.
- Riesgo de alucinacion en OCR: en imagenes degradadas o con ruido puede producir transcripciones incorrectas; se recomienda usar las puntuaciones de confianza (rec_scores) para filtrar.
- No es un modelo de lenguaje: no tiene capacidades de razonamiento, generacion libre ni tool calling.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base y datasets empleados en el entrenamiento.
- El pipeline de ejemplo de la model card incluye un parche manual sobre el preprocesado de resize (ReisizeNorm), lo que indica que la integracion por defecto puede requerir ajustes para obtener el rendimiento esperado.
- El repositorio tiene un tamano de 0.0 GB declarado y solo 14 descargas en el momento de la consulta, lo que sugiere un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic
- Repositorio GitHub: https://github.com/metrika-labs/PP-OCRv6_rec_cyrillic
- Coleccion Cyrillic OCR: https://huggingface.co/collections/metrika-labs/cyrillic-ocr
- Variante ONNX small: https://huggingface.co/metrika-labs/PP-OCRv6_small_rec_cyrillic_onnx
- Variante medium: https://huggingface.co/metrika-labs/PP-OCRv6_medium_rec_cyrillic
- Variante tiny: https://huggingface.co/metrika-labs/PP-OCRv6_tiny_rec_cyrillic
- Dataset de benchmark ruso: https://huggingface.co/datasets/metrika-labs/ru-ocr-benchmark-hard
- Dataset HWR200 (ejemplos de manuscrito): https://huggingface.co/datasets/AntiplagiatCompany/HWR200
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
