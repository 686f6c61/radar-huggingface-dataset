# docling-project/docling-form-field-detector

## Resumen

Docling form field detector es un modelo de deteccion de objetos especializado en localizar los campos de un formulario sobre la imagen de una pagina: cajas de texto, casillas de verificacion (botones de opcion) y cajas de firma. Lo desarrolla el proyecto docling-project (el ecosistema Docling, originalmente impulsado por IBM Research) y se distribuye como un modelo ONNX de proposito especifico que Docling utiliza internamente para extraer campos de formularios en paginas PDF que carecen de widgets AcroForm, es decir, formularios aplanados o que nunca fueron interactivos.

El modelo deriva de FFDNet-L (`jbarrow/FFDNet-L`), un detector YOLO11-L entrenado sobre el dataset CommonForms, que ha sido afinado durante 5 epocas a 1216 px sobre 115.966 paginas renderizadas de formularios AcroForm, usando los propios widgets como etiquetas. El resultado es un detector ligero (repo de 0,1 GB en fp32) que se ejecuta con onnxruntime en CPU, sin necesidad de framework de entrenamiento ni GPU.

Su relevancia actual es practica: cierra una brecha clasica en la extraccion documental, ya que muchos PDFs reales llegan con formularios aplanados donde no existe estructura AcroForm que leer. El detector permite recuperar esa estructura a partir de la imagen de la pagina y encadenarla con el keying de campos de formulario de Docling (`extract_form_fields`, `form_field_slot_source="auto"`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-L (detector de objetos), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen, altura y anchura dinamicas) |
| Tipos de cuantizacion | fp32 (unico formato publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo visual, independiente del idioma del texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), fp32, altura y anchura dinamicas |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11-L adaptado a formularios. La entrada es un tensor `images` de forma (1, 3, H, W) en RGB normalizado a [0, 1], con letterbox a 1216 px en el lado largo y padding hasta un multiplo de 32 (valor de relleno 114). La salida es un tensor (1, 7, N): centro de caja, anchura y altura en pixeles de entrada, seguidos de una puntuacion por clase. Las clases son 0 (caja de texto), 1 (casilla de verificacion o boton de opcion) y 2 (firma).

El entrenamiento parte de FFDNet-L, afinado durante 5 epocas a 1216 px sobre 115.966 paginas renderizadas de formularios AcroForm, cuyos widgets actuan como etiquetas. Un cuarto de las paginas se aporta tambien en version rellenada y otro cuarto en version escaneada, lo que explica el comportamiento diferencial frente a paginas nativas y escaneadas. El post-procesado (letterbox, NMS consciente de clase con IoU 0,1, mapeo de cajas y umbral de puntuacion 0,25) lo implementa Docling en `docling/models/stages/form_field/detector.py` y reproduce uno a uno el predictor del framework de entrenamiento: sobre 2.472 imagenes de pagina las cajas coinciden una a una. El sha256 de `model.onnx` es `0390864b477e2b2a5ab659c111ac548d6580176aa99832ba80aa1a11d80cec95`.

## Capacidades

- Deteccion de campos de formulario sobre imagen de pagina en tres clases: caja de texto, casilla de verificacion y caja de firma.
- Entrada con altura y anchura dinamicas, lo que permite procesar paginas de proporciones distintas sin reescalado fijo previo.
- Ejecucion en CPU con onnxruntime, sin dependencia de GPU ni de framework de entrenamiento.
- Integracion nativa con Docling: activacion mediante `PdfPipelineOptions(extract_form_fields=True)` y keying automatico de campos (`form_field_slot_source="auto"`).
- Descarga gestionada por Docling (`docling-tools models download form_field_detector`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.

## Casos de uso

- Extraccion de datos de formularios PDF aplanados: cuando un PDF no contiene widgets AcroForm, el detector localiza las cajas de texto y casillas sobre la imagen de la pagina y Docling les asigna claves de campo, habilitando la extraccion estructurada que de otro modo seria imposible.
- Digitalizacion de formularios escaneados: en paginas escaneadas y rellenadas obtiene F1 de 80,0, muy por encima del modelo base (8,0), lo que lo hace util para lotes de documentos fisicos digitalizados.
- Procesamiento masivo de expedientes administrativos: al ejecutarse en CPU con onnxruntime, puede desplegarse en flotas de servidores sin GPU para procesar grandes volumenes de PDFs por lotes.
- Automatizacion de entrada de datos en back office: deteccion de cajas de firma y casillas para verificar la completitud de un formulario antes de enrutarlo a revision humana.
- Construccion de pipelines RAG sobre documentos con formularios: Docling preserva la estructura y la procedencia, de modo que los campos detectados pueden indexarse junto al resto del contenido para su consulta posterior.
- Preprocesado para OCR dirigido: las cajas de texto detectadas permiten recortar regiones concretas y enviar solo esas zonas a un motor OCR, reduciendo coste y ruido frente al OCR de pagina completa.
- Control de calidad documental: comparar los campos detectados con los esperados segun la plantilla para detectar formularios incompletos o mal escaneados.

## Benchmarks y rendimiento

Deteccion sobre 600 paginas de formulario no usadas en el entrenamiento de este modelo (recall / precision / F1 con umbral de puntuacion 0,25; una deteccion coincide con un widget si lo cubre al menos a la mitad):

| Pagina | Este modelo | FFDNet-L |
|---|---|---|
| En blanco | 90,8 / 91,3 / 91,1 | 92,3 / 91,6 / 91,9 (visto en su entrenamiento) |
| Rellenada | 93,6 / 93,7 / 93,6 | 70,7 / 85,5 / 77,4 |
| Escaneada | 68,7 / 77,2 / 72,7 | 32,4 / 87,9 / 47,3 |
| Escaneada y rellenada | 81,0 / 79,1 / 80,0 | 4,2 / 83,5 / 8,0 |

FFDNet-L se muestra en su propio mejor umbral (0,10). El modelo esta entrenado sobre paginas nativas (born-digital); las escaneadas se detectan peor, especialmente las escaneadas en blanco.

## Requisitos de hardware

- Inferencia en CPU con onnxruntime; no requiere GPU.
- VRAM estimada: no aplica en el despliegue de referencia (CPU). En GPU, el repo de 0,1 GB en fp32 implica un consumo de memoria muy bajo, aunque no se publican cifras.
- GPU recomendadas: no disponibles; el modelo no las necesita.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: onnxruntime (referencia), integrado en Docling mediante `PdfPipelineOptions(extract_form_fields=True)`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| docling-form-field-detector | YOLO11-L afinado | 3 (texto, casilla, firma) | ONNX fp32 | MIT | Afinado sobre 115.966 paginas; mejor en rellenadas y escaneadas |
| jbarrow/FFDNet-L | YOLO11-L base | deteccion de campos de formulario | framework original | no disponible | Modelo de partida; mejor en paginas en blanco, mucho peor en escaneadas |
| Detectores genericos de objetos (p. ej. YOLO11 estandar) | YOLO generico | clases COCO | varios | AGPL/GPL segun variante | No especializados en formularios; requeririan reentrenamiento |

No se dispone de datos publicados de otros detectores especificos de campos de formulario en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en paginas escaneadas: F1 de 72,7 en escaneadas en blanco frente a 91,1 en nativas; el modelo esta entrenado principalmente sobre paginas born-digital.
- El umbral de 0,25 y el NMS con IoU 0,1 forman parte del comportamiento esperado; alterarlos puede degradar la correspondencia uno a uno con el predictor de entrenamiento.
- Solo detecta tres clases (caja de texto, casilla de verificacion, firma); no reconoce otros tipos de campo ni el contenido o la etiqueta semantica de cada campo por si mismo.
- Modelo puramente visual: no procesa texto, no soporta multilinguismo ni razonamiento; depende de Docling para el keying y la extraccion posterior.
- No se documentan sesgos especificos, pero al entrenarse sobre formularios AcroForm reales puede heredar sesgos de ese corpus (tipos de formulario, idiomas y maquetaciones sobrerrepresentados).
- Riesgo de falsos positivos y negativos en maquetaciones atipicas o de baja calidad; se recomienda validacion en el dominio de destino.
- Licencia MIT, que permite uso comercial sin restricciones adicionales conocidas; conviene verificar las licencias de los componentes de Docling con los que se integra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/docling-project/docling-form-field-detector
- Modelo base FFDNet-L: https://huggingface.co/jbarrow/FFDNet-L
- Dataset CommonForms: https://huggingface.co/datasets/jbarrow/CommonForms
- Docling (web oficial): https://docling.ai/
- Docling (GitHub): https://github.com/docling-project/docling
- Docling (documentacion): https://docling-project.github.io/docling/
- Docling (PyPI): https://pypi.org/project/docling/
- Guia de Docling: https://docling.org/
