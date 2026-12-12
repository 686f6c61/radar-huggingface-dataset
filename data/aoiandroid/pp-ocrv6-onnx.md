# aoiandroid/pp-ocrv6-onnx

## Resumen

`aoiandroid/pp-ocrv6-onnx` no es un modelo entrenado por su autor, sino un espejo (mirror) de dos repositorios oficiales de PaddlePaddle: el detector de texto `PP-OCRv6_medium_det_onnx` y el reconocedor `PP-OCRv6_medium_rec_onnx`. El autor lo publica como copia de seguridad de los ficheros que utiliza su proyecto TranslateBlue, por si el repositorio original se mueve o deja de estar disponible. Todo el mérito del entrenamiento corresponde a PaddlePaddle.

Se trata de un pipeline OCR clasico en dos etapas: un modelo de deteccion de cajas de texto y un modelo de reconocimiento de caracteres, ambos exportados a formato ONNX para inferencia sin depender del framework PaddlePaddle. El repo ocupa unos 0,1 GB e incluye los dos ficheros `.onnx`, el YAML de inferencia del reconocedor y el diccionario de caracteres (`ppocrv6_dict.txt`).

Su relevancia es practica: permite ejecutar OCR de la familia PP-OCRv6 (version "medium") desde cualquier runtime compatible con ONNX (ONNX Runtime, OpenVINO, etc.) sin instalar Paddle. Al ser un espejo, la model card no aporta informacion tecnica propia: remite a los repositorios upstream para detalles, uso previsto y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR en dos etapas: detector de texto + reconocedor de texto (familia PP-OCRv6, PaddleOCR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen) |
| Tipos de cuantizacion | no disponible (el tag `base_model:quantized` sugiere cuantizacion del modelo base, sin detalle) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (PaddlePaddle) |
| Formato de pesos | ONNX (`PP-OCRv6_medium_det_infer.onnx`, `PP-OCRv6_medium_rec_infer.onnx`) + YAML de inferencia + diccionario de caracteres |

## Arquitectura y entrenamiento

El paquete contiene dos redes independientes: un modelo de deteccion (`det`) que localiza las regiones de texto en la imagen y un modelo de reconocimiento (`rec`) que transcribe cada region recortada. Es la arquitectura habitual de PaddleOCR (detector tipo DB y reconocedor CTC/attention segun version), aunque la model card no detalla la topologia exacta de esta variante "medium".

No hay informacion sobre datos de entrenamiento, numero de tokens o imagenes, ni sobre tecnicas de alineacion o refinamiento. El autor solo indica que los ficheros son renombrados respecto a los originales (`inference.onnx` -> `PP-OCRv6_medium_*_infer.onnx`) y que el diccionario se extrajo del YAML de reconocimiento. Para detalles de arquitectura y entrenamiento hay que consultar la model card upstream de PaddlePaddle.

## Capacidades

- Deteccion de regiones de texto en imagenes (modelo `det`).
- Reconocimiento de texto a partir de recortes de imagen (modelo `rec`).
- Ejecucion en runtime ONNX, sin dependencia de PaddlePaddle.
- Pipeline OCR completo combinando ambos modelos en secuencia (detectar cajas y reconocer cada una).
- Uso offline y en entornos embebidos o de servidor con ONNX Runtime.
- Capacidades multilingues, tool calling, agentes o generacion de texto: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Digitalizacion de documentos escaneados: se aplica el detector para localizar lineas y el reconocedor para extraer el texto, integrable en un pipeline de gestion documental.
- Extraccion de texto en aplicaciones moviles o de escritorio: al ser ONNX, se puede embeber con ONNX Runtime en apps sin servidor y con huella reducida (repo de 0,1 GB).
- Procesamiento por lotes de facturas o formularios: el par det+rec permite trocear la imagen por regiones y transcribir cada campo de forma independiente.
- OCR en entornos aislados o sin conexion: al ser un espejo local de los pesos, sirve como respaldo cuando el repositorio upstream no es accesible.
- Traduccion automatica de capturas o imagenes (caso declarado por el autor, TranslateBlue): el texto reconocido se pasa a un motor de traduccion posterior.
- Indexacion y busqueda de contenido en imagenes: extraer texto de capturas o PDFs rasterizados para alimentar un indice de busqueda.
- Automatizacion de lectura de matriculas, carteles o etiquetas en pipelines de vision: combinando deteccion y reconocimiento sobre recortes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo completo ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en GPU de consumo e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 3060 en adelante es mas que suficiente); tambien funciona en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier modelo; el cuello de botella sera el preprocesado de imagen, no la memoria.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), OpenVINO, TensorRT, o cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| `aoiandroid/pp-ocrv6-onnx` | OCR det+rec (espejo) | ONNX | Apache 2.0 | Copia de seguridad de PP-OCRv6 medium |
| `PaddlePaddle/PP-OCRv6_medium_det_onnx` | Detector OCR (upstream) | ONNX | Apache 2.0 | Repositorio original del detector |
| `PaddlePaddle/PP-OCRv6_medium_rec_onnx` | Reconocedor OCR (upstream) | ONNX | Apache 2.0 | Repositorio original del reconocedor |
| Tesseract / EasyOCR | OCR alternativo | varios | Apache 2.0 / MIT | No disponibles datos comparativos en esta ficha |

No se dispone de datos de rendimiento para comparar numericamente con alternativas.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: la responsabilidad tecnica y el mantenimiento recaen en PaddlePaddle; el autor no garantiza actualizaciones.
- No hay informacion sobre sesgos, idiomas cubiertos ni calidad por tipo de documento; hay que consultar la model card upstream.
- Riesgo de errores de reconocimiento en imagenes de baja resolucion, rotadas o con tipografias poco comunes (comportamiento tipico de OCR, sin datos especificos en esta ficha).
- El tag `base_model:quantized` sugiere que los pesos pueden estar cuantizados; conviene verificar precision frente al modelo original antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del repositorio upstream y citar a PaddlePaddle como autor.
- Al no incluir pipeline declarado ni idiomas, no se puede asumir soporte multilingue sin comprobacion empirica.

## Enlaces

- Repositorio espejo: https://huggingface.co/aoiandroid/pp-ocrv6-onnx
- Modelo base (detector): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx
- Modelo base (reconocedor): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Proyecto PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
