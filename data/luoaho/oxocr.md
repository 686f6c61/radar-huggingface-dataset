# Luoaho/oxocr

## Resumen

OxOCR es una biblioteca de OCR ligera escrita en Python y ejecutada sobre ONNX Runtime, publicada por el usuario Luoaho en Hugging Face. No se trata de un único modelo de lenguaje, sino de un repositorio que empaqueta 45 modelos de reconocimiento óptico de caracteres procedentes de distintas familias (PaddleOCR, DuGuang OCR, Indra OCR, pix2text_mfr para reconocimiento de fórmulas, entre otras), con una interfaz unificada para descargarlos y ejecutarlos. El problema que resuelve es la fragmentación del ecosistema OCR: en lugar de integrar cada motor por separado, ofrece una API común (`oxocr.readtext`, `oxocr.ocr`) y una CLI con diseño similar a Docker.

La propuesta se centra en la ligereza: las dependencias se limitan a numpy, Pillow y onnxruntime, sin requerir OpenCV, y los pesos no se incluyen en el paquete, sino que se descargan bajo demanda desde ModelScope (fuente preferente) o Hugging Face (alternativa). El repositorio ocupa 1,8 GB e incluye los artefactos de los distintos modelos en formato ONNX. La model card está mayoritariamente en chino e inglés y no proporciona detalles sobre la arquitectura interna de cada modelo, el volumen de datos de entrenamiento ni resultados de benchmarks.

La relevancia actual radica en su enfoque práctico: salida con cuatro modos de maquetación (raw, line, para, layout), visualización de cajas y texto sobre la imagen, y soporte de ejecución offline mediante un directorio local de modelos. La licencia es `other` con nombre `by-model`, lo que implica que cada modelo empaquetado conserva su propia licencia (Apache-2.0, MIT, etc. según la tabla de la model card), un aspecto crítico para uso comercial que debe verificarse modelo a modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos ONNX de terceros: PaddleOCR, DuGuang OCR, Indra OCR, pix2text_mfr) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Variable por modelo; la model card cita khmer, ingles, tailandes, entre otros, sin listado completo |
| Licencia | `other` / `by-model` (cada modelo conserva su licencia: Apache-2.0, MIT, etc.) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de los modelos empaquetados. La biblioteca actúa como capa de orquestación sobre ONNX Runtime: carga los pesos ONNX de cada modelo, ejecuta la inferencia de detección y reconocimiento, y postprocesa los resultados en cuatro modos de maquetación (raw, line, para, layout). Los modelos subyacentes pertenecen a familias conocidas de OCR (PaddleOCR, DuGuang, Indra, pix2text_mfr) y han sido entrenados por sus respectivos autores; la model card no documenta tokens de entrenamiento, composición del dataset ni si hubo ajuste por RLHF o DPO, ya que no es un modelo generativo de lenguaje.

La innovación técnica destacable no está en el entrenamiento, sino en la ingeniería de despliegue: una sesión residente a nivel de proceso para escenarios de lote (`OcrEngine.batch`), coordenadas de cajas siempre en píxeles de la imagen original, y visualización con detección automática de fuentes del sistema (con opción de pasar un TTF/TTC propio para escrituras como tailandés o devanagari). La CLI permite seleccionar la fuente de descarga (`--source modelscope|huggingface`) y un directorio de modelos configurable mediante `OXOCR_MODEL_DIR`.

## Capacidades

- Extracción de texto desde imágenes (image-to-text) mediante 45 modelos OCR integrados.
- Cuatro modos de salida de maquetación: raw, line, para y layout, con posibilidad de cambiar de modo sin reinferir (`result.as_text("layout")`).
- Salida de datos por caja: texto, puntuación de confianza y rectángulo delimitador en coordenadas de la imagen original.
- Visualización: dibujo de cajas y texto sobre la imagen (`oxocr.visual`, `run --vis`), con modos side-by-side y solo cajas.
- Procesamiento por lotes con sesión compartida a nivel de proceso (`OcrEngine.batch`).
- Reconocimiento de fórmulas matemáticas mediante el modelo `pix2text_mfr`.
- Soporte multilingüe dependiente del modelo elegido (la model card cita khmer, inglés y tailandés; el listado completo no está disponible en la información proporcionada).
- Ejecución offline con directorio local de modelos.
- No dispone de tool calling, function calling ni capacidades de agente: es una biblioteca OCR, no un modelo de lenguaje.

## Casos de uso

- Digitalización de documentos escaneados: usar `oxocr.readtext` con el modo `para` para extraer texto corrido de facturas, contratos o informes, aprovechando el postprocesado de maquetación para reconstruir párrafos sin reinferir.
- Extracción de datos estructurados de capturas de pantalla: el modo `layout` y los datos por caja (`item.box.as_rect()`) permiten mapear cada fragmento de texto a su posición, útil para automatizar la lectura de tableros o interfaces.
- Procesamiento por lotes en pipelines de ingesta: `OcrEngine.batch` reutiliza una sesión residente, lo que reduce la sobrecarga de carga de modelo en flujos que procesan miles de imágenes.
- Reconocimiento de fórmulas en documentación técnica o académica: el modelo `pix2text_mfr` cubre la conversión de expresiones matemáticas presentes en imágenes a texto.
- OCR en entornos con recursos limitados o sin OpenCV: al depender solo de numpy, Pillow y onnxruntime, encaja en contenedores mínimos o dispositivos donde instalar OpenCV es problemático.
- Verificación visual de resultados: `draw_items` y `draw_ocr` generan una imagen lado a lado con cajas y texto reconocido, útil para auditar la calidad del OCR antes de enviar datos a producción.
- Despliegue en redes restringidas: la descarga manual de pesos desde ModelScope o Hugging Face y el uso de `model_dir` permiten operar sin acceso a Internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los modelos son ligeros (la tabla de la model card cita tamaños desde 4,0 MB para `openthai2.0_ocr` hasta 90,4 MB para `anaksor_ocr`), por lo que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no disponible. Al usar ONNX Runtime, puede aprovechar aceleración por GPU si se configura el proveedor de ejecución correspondiente, pero la información proporcionada no detalla proveedores ni requisitos.
- GPU de consumo: previsiblemente sí, dado el tamaño reducido de los modelos individuales, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: biblioteca Python (`pip install oxocr`), CLI (`oxocr run`, `oxocr download`), ONNX Runtime como motor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OxOCR | Biblioteca OCR multi-modelo sobre ONNX | Repo de 1,8 GB; modelos individuales de 4 a 90 MB | Variable por modelo | `by-model` (mixta) | ONNX |
| PaddleOCR | Suite OCR de referencia | No disponible | Multilingue amplio | Apache-2.0 | Paddle / exportable |
| Tesseract | Motor OCR clasico | No disponible | Multilingue amplio | Apache-2.0 | Propio |
| EasyOCR | Biblioteca OCR sobre PyTorch | No disponible | Multilingue | Apache-2.0 | PyTorch |

OxOCR se diferencia de PaddleOCR y EasyOCR en que no entrena modelos propios, sino que empaqueta y unifica el acceso a modelos de terceros con una capa ONNX ligera. Frente a Tesseract, ofrece salida de maquetación y visualización integradas, pero carece de la madurez y el soporte de una comunidad amplia. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La licencia `by-model` implica que cada modelo empaquetado tiene su propia licencia; es imprescindible revisar la tabla de la model card y el archivo `LICENSE` antes de un uso comercial, ya que algunas entradas pueden no ser permisivas.
- La model card no documenta sesgos, tasas de error ni cobertura lingüística completa; no hay garantías de calidad por idioma.
- Riesgo de errores de reconocimiento en escrituras no latinas si la fuente del sistema no las cubre; la model card recomienda pasar `font_path` para tailandés o devanagari.
- Los pesos no se incluyen en el paquete y deben descargarse; en redes restringidas es necesario un proceso manual de descarga y colocación en `OXOCR_MODEL_DIR`.
- El repositorio tiene 77 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy baja y ausencia de validación comunitaria.
- No es un modelo de lenguaje: no soporta generación de texto libre, razonamiento, tool calling ni agentes; cualquier expectativa en ese sentido es un error de categoría.
- La información sobre arquitectura, entrenamiento y benchmarks es inexistente en la documentación disponible, lo que dificulta evaluar su idoneidad frente a alternativas consolidadas.

## Enlaces

- Hugging Face: https://huggingface.co/Luoaho/oxocr
- GitHub: https://github.com/luckycucu/oxocr
- ModelScope: https://modelscope.cn/models/mscoder/oxocr
