# chowderai/Glancelot

## Resumen

Glancelot es un clasificador de imágenes de tamano muy reducido (1,53 millones de parametros) desarrollado por chowderai para una tarea concreta dentro de pipelines de procesamiento de documentos: decidir que paginas merecen pasar por un analisis de layout completo y caro, y cuales pueden saltarse ese paso. Dado un thumbnail de pagina de 224x224 pixeles, el modelo produce una puntuacion de enrutamiento junto con predicciones multi-etiqueta para ocho categorias estructurales (tablas, imagenes, formulas, codigo, indices, checkboxes, formularios y regiones clave/valor).

La arquitectura es una MobileNetV3-Small preentrenada en ImageNet con una cabeza de nueve salidas, exportada a ONNX en FP32 con un peso de aproximadamente 6 MB. Las etiquetas de entrenamiento se derivan de las detecciones de Heron, el modelo de analisis de layout de Docling, sobre un pool de aproximadamente 1,29 millones de thumbnails de paginas. La licencia es Apache 2.0.

Su relevancia practica esta en el coste: al ser un modelo de 1,5 millones de parametros que corre en CPU via onnxruntime, permite filtrar paginas antes de invocar modelos de layout mucho mas pesados, reduciendo el tiempo de proceso en pipelines de extraccion documental a gran escala. No es un modelo de lenguaje ni un VLM: es un componente de enrutamiento especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small preentrenada en ImageNet, cabeza de 9 salidas |
| Parametros totales | 1.527.081 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen fija) |
| Tipos de cuantizacion | no disponible (distribucion en FP32 ONNX) |
| Idiomas soportados | no disponible (clasificacion visual, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32, aproximadamente 6 MB) |

## Arquitectura y entrenamiento

Glancelot parte de una MobileNetV3-Small preentrenada en ImageNet y anade una cabeza de nueve salidas. La entrada es un tensor float32 en formato NCHW de forma `(batch, 3, 224, 224)`; la salida son nueve logits crudos de forma `(batch, 9)`. Los ocho primeros indices corresponden a etiquetas estructurales binarias (tabla, imagen, formula, codigo, indice de documento, checkbox, formulario y region clave/valor) y el noveno es la salida de enrutamiento `needs_layout_analysis`.

El ajuste fino se realizo con entropia cruzada binaria sobre etiquetas derivadas de Heron (modelo de layout de Docling): una etiqueta estructural vale 1 si Heron registra al menos una deteccion de esa estructura en la pagina, y 0 en caso contrario. La etiqueta de enrutamiento vale 1 si cualquiera de las ocho etiquetas estructurales es 1; otras etiquetas de Heron (texto, cabeceras, pies, titulos, listas, notas al pie y leyendas) no contribuyen a la etiqueta de enrutamiento. El pool de origen contiene aproximadamente 1,29 millones de thumbnails de paginas, incluyendo paginas de evaluacion. El preprocesado de entrenamiento renderiza cada pagina con el lado largo a 224 pixeles, redimensiona a 224x224 con remuestreo LANCZOS de Pillow, guarda en JPEG a calidad 85 y recarga el JPEG antes de la inferencia; despues normaliza con media y desviacion estandar de ImageNet registradas en `config.json`.

La salida de enrutamiento es una prediccion aprendida de forma separada, no una combinacion de las ocho predicciones estructurales. En inferencia se aplica sigmoide al logit del indice 8 y se compara con el umbral `tau` de `config.json` (actualmente 0,20900137722492218). El umbral se selecciono de forma conservadora para favorecer el recall.

## Capacidades

- Clasificacion multi-etiqueta de estructuras de pagina: tabla, imagen, formula, codigo, indice de documento, checkbox, formulario y region clave/valor.
- Puntuacion de enrutamiento de layout: un score sigmoide independiente que indica si la pagina debe enviarse a analisis de layout.
- Prediccion multi-etiqueta: varias estructuras pueden coexistir en una pagina; las puntuaciones no suman uno y requieren sigmoide individual.
- Inferencia en CPU mediante onnxruntime, con un modelo de aproximadamente 6 MB.
- Procesamiento por lotes de thumbnails de 224x224.
- No soporta tool calling, agentes, generacion de texto, vision general ni capacidades multilingues: es un clasificador visual especializado.

## Casos de uso

- Enrutamiento en pipelines de extraccion documental: dado un PDF renderizado a thumbnails, Glancelot decide que paginas requieren analisis de layout completo con Heron y cuales pueden procesarse con extraccion simple, reduciendo el coste computacional del pipeline.
- Filtrado previo en digitalizacion masiva: en lotes de millones de paginas, el modelo descarta paginas sin estructuras relevantes antes de invocar modelos de layout mas pesados, con inferencia en CPU y un modelo de 6 MB.
- Deteccion de paginas con tablas para priorizacion: las paginas marcadas con `has_table` pueden dirigirse a extractores de tablas especializados o a revision manual.
- Identificacion de paginas con formularios y checkboxes: util en pipelines de procesamiento de documentos administrativos donde las paginas con `has_form` o `has_checkbox` requieren extraccion estructurada.
- Localizacion de paginas con formulas o codigo: permite enrutar esas paginas a modelos de OCR o de reconocimiento de formulas especificos.
- Deteccion de indices de documento: las paginas con `has_doc_index` pueden usarse para construir la estructura del documento o para navegacion.
- Control de calidad en pipelines existentes: comparar las decisiones de enrutamiento con la extraccion posterior para detectar paginas mal procesadas y ajustar el umbral `tau` en el dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ONNX FP32 de aproximadamente 6 MB puede ejecutarse en CPU mediante `CPUExecutionProvider` de onnxruntime.
- GPU recomendadas: no necesarias; cualquier GPU compatible con onnxruntime puede usarse, pero no aporta ventajas significativas dado el tamano del modelo.
- Cabe en cualquier hardware consumer: CPU de portatil, Raspberry Pi y entornos sin GPU.
- Opciones de despliegue: onnxruntime (CPU o GPU), con descarga via `huggingface_hub`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor recomienda medir el ahorro de tiempo incluyendo el renderizado de thumbnails, la inferencia de Glancelot y la extraccion posterior.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glancelot | 1.527.081 | Enrutamiento de layout y clasificacion estructural | Thumbnail 224x224 | Apache 2.0 | Hugging Face (repo privado segun model card) |
| Heron (docling-project) | no disponible | Analisis de layout completo | Imagen de pagina | no disponible | Hugging Face |
| MobileNetV3-Small (ImageNet) | aproximadamente 2,5 M | Clasificacion de imagenes generica | Imagen 224x224 | no disponible | Ampliamente disponible |

La comparacion directa con Heron no es equivalente: Heron realiza deteccion de layout con localizacion, mientras que Glancelot solo clasifica presencia de estructuras y decide enrutamiento. Frente a MobileNetV3-Small estandar, Glancelot anade la cabeza de nueve salidas y el ajuste especifico sobre etiquetas de layout documental.

## Limitaciones y advertencias

- Las predicciones estructurales indican tipos de contenido, no localizacion en la pagina; no sustituyen a un modelo de deteccion de layout.
- La salida de enrutamiento es una prediccion aprendida por separado y puede no coincidir con una combinacion logica de las ocho predicciones estructurales.
- Diferentes renderizados o preprocesados pueden alterar las puntuaciones, especialmente cerca del umbral de enrutamiento; se recomienda validar `tau` en documentos representativos del dominio objetivo.
- El modelo depende de la calidad de las etiquetas derivadas de Heron; errores o sesgos de Heron se propagan a Glancelot.
- El pool de entrenamiento incluye paginas de evaluacion, lo que puede inflar las metricas si se evalua sobre ese mismo pool.
- La model card indica que el repositorio es privado actualmente, lo que requiere autenticacion con una cuenta con acceso; para despliegues reproducibles debe pasarse el mismo commit SHA como `revision` en ambas descargas.
- No se han publicado benchmarks ni datos de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chowderai/Glancelot
- Heron (Docling layout): https://huggingface.co/docling-project/docling-layout-heron
- Documentacion de definiciones de objetivos y entrenamiento: docs/TRAINING_AND_EVALUATION.md (referenciada en la model card, dentro del repositorio)
