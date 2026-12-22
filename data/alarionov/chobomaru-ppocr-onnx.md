# alarionov/chobomaru-ppocr-onnx

## Resumen

`alarionov/chobomaru-ppocr-onnx` es un espejo sin modificaciones de cuatro exportaciones ONNX publicadas por PaddlePaddle, junto con el diccionario de caracteres del reconocedor. No es un modelo entrenado por el autor: el repositorio empaqueta los ficheros `inference.onnx` de los repositorios oficiales de PP-OCRv6 y PP-LCNet, renombrados, con los bytes intactos y sus SHA-256 fijados por el script de descarga de la aplicación.

El conjunto resuelve un pipeline OCR completo para dispositivos: detección de texto (`PP-OCRv6_small_det`), reconocimiento (`PP-OCRv6_small_rec`), orientación de página (`PP-LCNet_x1_0_doc_ori`) y orientación de línea de texto (`PP-LCNet_x0_25_textline_ori`). Se usa en Chobomaru Kakeibo, una aplicación de contabilidad doméstica offline para iPhone que ejecuta los modelos con ONNX Runtime en el propio teléfono para leer fotos de recibos.

Su relevancia es de integración y reproducibilidad más que de investigación: permite obtener en un único repositorio los artefactos exactos, con hashes verificables, que necesita una aplicación móvil de OCR sin conexión, con un total de unos 38,9 MB de pesos. La licencia es Apache 2.0 y los idiomas declarados son japonés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de texto (PP-OCRv6 small det), CNN de reconocimiento (PP-OCRv6 small rec) y clasificadores ligeros PP-LCNet para orientacion de pagina y de linea |
| Parametros totales | No disponible de forma explicita; el paper asociado titula "From 1.5M to 34.5M Parameters". Los pesos suman 38,9 MB (9.880.512 + 21.159.378 + 6.788.069 + 1.019.454 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los ficheros se distribuyen en ONNX sin cuantizar |
| Idiomas soportados | ja, en |
| Licencia | Apache 2.0 (Copyright (c) PaddlePaddle Authors) |
| Formato de pesos | ONNX (`.onnx`); diccionario de caracteres en `.txt` |

## Arquitectura y entrenamiento

El pipeline combina cuatro redes convolucionales independientes. `PP-OCRv6_small_det.onnx` (9,88 MB) localiza las cajas de texto; `PP-OCRv6_small_rec.onnx` (21,16 MB) transcribe cada recorte y produce índices sobre un diccionario de 18.708 entradas (`PP-OCRv6_small_rec.chars.txt`, extraído de `PostProcess.character_dict` del `inference.yml` del reconocedor). Los dos clasificadores PP-LCNet corrigen la orientación de la página completa y de cada línea de texto antes de la inferencia.

No hay datos de entrenamiento propios: el repositorio es un espejo de artefactos ya entrenados por PaddlePaddle. La información disponible no detalla número de tokens, composición del dataset ni si hubo ajuste con RLHF o DPO, algo que tampoco aplica a un modelo OCR. La referencia técnica citada por las model cards originales es el artículo "PP-OCRv6: From 1.5M to 34.5M Parameters, Surpassing Billion-Scale VLMs on OCR Tasks" (Zhang et al., arXiv:2606.13108), que describe la familia PP-OCRv6 y su comparación con modelos visión-lenguaje de escala miles de millones de parámetros.

## Capacidades

- Detección de regiones de texto en imágenes de documentos y recibos.
- Reconocimiento de texto sobre recortes, con un vocabulario de 18.708 clases (japonés e inglés).
- Corrección de orientación de página (0, 90, 180 y 270 grados, según el rol declarado del clasificador).
- Corrección de orientación de línea de texto.
- Inferencia en dispositivo con ONNX Runtime, sin dependencia de red.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre: es un pipeline de visión a texto.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Digitalización de recibos en móvil: la aplicación Chobomaru Kakeibo ejecuta los cuatro ONNX en el iPhone para extraer el texto de una foto de recibo completamente offline, lo que evita enviar imágenes financieras a un servidor.
- Extracción de texto en documentos escaneados con orientación variable: los clasificadores PP-LCNet permiten normalizar páginas y líneas giradas antes del reconocimiento, sin pasos manuales de preprocesado.
- OCR embebido en aplicaciones de escritorio o web con ONNX Runtime: los 38,9 MB de pesos caben en el paquete de una aplicación y no requieren GPU.
- Procesamiento por lotes de archivos en servidores sin acelerador: al ser modelos pequeños de tipo CNN, la inferencia en CPU es viable para volúmenes moderados de imágenes.
- Pipeline de dos etapas con un LLM: el texto reconocido se pasa a un modelo posterior (el autor publica `chobomaru-receipt-lora` y variantes GGUF de Gemma para convertir el texto en un registro estructurado de recibo).
- Indexación de archivo documental japonés o inglés: digitalización de facturas, albaranes y notas para búsqueda posterior, aprovechando el vocabulario de 18.708 clases del reconocedor.
- Verificación de integridad de despliegues: los SHA-256 publicados en la model card permiten fijar los artefactos exactos en scripts de descarga y comprobar que no han cambiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye métricas; el artículo citado (arXiv:2606.13108) compara la familia PP-OCRv6 con modelos visión-lenguaje, pero sus cifras no se reproducen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 38,9 MB de pesos en ONNX el consumo de memoria es del orden de decenas de megabytes, muy por debajo de cualquier GPU dedicada.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU en iPhone mediante ONNX Runtime.
- Cabe en cualquier GPU de consumo e incluso en CPU y dispositivos móviles; no requiere acelerador.
- Opciones de despliegue: ONNX Runtime (escritorio, móvil y servidor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alarionov/chobomaru-ppocr-onnx | Espejo ONNX de PP-OCRv6 + PP-LCNet | 38,9 MB (4 ficheros) | ja, en | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| PaddlePaddle/PP-OCRv6_small_det_onnx | Deteccion de texto ONNX | 9,88 MB | no disponible | Apache 2.0 (segun el espejo) | Hugging Face (upstream) |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | Reconocimiento de texto ONNX | 21,16 MB | ja, en (segun el diccionario) | Apache 2.0 (segun el espejo) | Hugging Face (upstream) |
| PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx | Orientacion de pagina ONNX | 6,79 MB | no aplica | Apache 2.0 (segun el espejo) | Hugging Face (upstream) |
| PaddlePaddle/PP-LCNet_x0_25_textline_ori_onnx | Orientacion de linea ONNX | 1,02 MB | no aplica | Apache 2.0 (segun el espejo) | Hugging Face (upstream) |

La comparativa con alternativas de otros proveedores (por ejemplo, Tesseract o modelos OCR basados en visión-lenguaje) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: PaddlePaddle no ha revisado ni respalda este repositorio; para producción conviene usar los repositorios upstream como fuente.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día (2026-12-22), por lo que no hay evidencia de uso comunitario.
- El reconocedor está limitado al vocabulario de 18.708 clases y a los idiomas declarados (japonés e inglés); el rendimiento en otros alfabetos o sistemas de escritura no está documentado.
- Riesgo de error de reconocimiento en imágenes de baja calidad, recibos térmicos desgastados o texto manuscrito; no se publican tasas de error en la información disponible.
- No es un modelo generativo: no corrige ni interpreta el texto reconocido, solo lo transcribe; cualquier estructuración posterior requiere otro modelo.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de copyright de PaddlePaddle y el fichero `NOTICE`.
- El uso del modelo en trabajos publicados debe citar el artículo de PP-OCRv6 según la petición de las model cards originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alarionov/chobomaru-ppocr-onnx
- Aplicación Chobomaru Kakeibo: https://chobomaru.kmgn.ai
- Código fuente de la aplicación: https://github.com/alarionov/chobomaru
- Upstream deteccion: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Upstream reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Upstream orientacion de pagina: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_doc_ori_onnx
- Upstream orientacion de linea: https://huggingface.co/PaddlePaddle/PP-LCNet_x0_25_textline_ori_onnx
- Repositorio relacionado (LoRA de recibos): https://huggingface.co/alarionov/chobomaru-receipt-lora
- Repositorios relacionados (LLM GGUF): https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-w5-gguf y https://huggingface.co/alarionov/chobomaru-gemma-4-e2b-it-q4km-gguf
- Articulo citado: Yubo Zhang et al., "PP-OCRv6: From 1.5M to 34.5M Parameters, Surpassing Billion-Scale VLMs on OCR Tasks", arXiv:2606.13108
