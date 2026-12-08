# BUT-FIT/metakat-chapter-title-page-yolo

## Resumen

MetaKat Chapter Title Page YOLO es un detector de objetos basado en YOLO11n, desarrollado por el grupo BUT-FIT, especializado en localizar elementos estructurales en paginas escaneadas: encabezados de capitulo, titulos de seccion, encabezados en el cuerpo del texto y numeros de pagina. El modelo no genera texto ni transcribe contenido: devuelve cajas delimitadoras, identificadores de clase y puntuaciones de confianza que despues se combinan con OCR y heuristicas de maquetacion dentro del sistema MetaKat para proponer paginas de indice y detectar aperturas de capitulo.

Se trata de un checkpoint de deteccion puro, afinado a partir de `yolo11n.pt` de Ultralytics (version 8.4.18), por lo que su tamano es reducido y su inferencia es ligera. Es relevante para pipelines de digitalizacion de libros y documentos escaneados donde la segmentacion estructural previa al OCR mejora la calidad de la reconstruccion del indice y la jerarquia de secciones. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados, ya que la tarea es visual y agnostica al idioma del texto.

La model card advierte de que la cobertura de entrenamiento por clase no pudo verificarse porque el dataset original no estaba disponible, y de que dos de las seis etiquetas definidas (PartNumber y Subtitle) quedan sin verificar. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato `.pt` de Ultralytics; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (la tarea es visual; el texto se lee posteriormente con OCR) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), revision `v2.0.1` |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11n de Ultralytics, es decir, una red convolucional de una etapa disenada para deteccion en tiempo real con un unico pase hacia delante. La salida son cajas delimitadoras con clase asignada entre seis posibles: `PageNumber` (0), `PartNumber` (1), `Level2Title` (2), `Level1Title` (3), `DestinationTitle` (4) y `Subtitle` (5). MetaKat utiliza cuatro de estas etiquetas; `PartNumber` y `Subtitle` figuran como no verificadas.

El checkpoint se afino desde `yolo11n.pt` con Ultralytics 8.4.18. La receta de entrenamiento se recupero de los metadatos del checkpoint, pero el script de entrenamiento original y la preparacion del dataset no estaban disponibles, por lo que no se puede confirmar la composicion ni el volumen de datos de entrenamiento. El repositorio incluye un `training.yaml` para reproducir el ajuste con un dataset YOLO de deteccion que use los identificadores de clase indicados. No se documentan tecnicas de RLHF, DPO ni innovaciones de decodificacion, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de regiones estructurales en paginas escaneadas: numeros de pagina, titulos de nivel 1 y nivel 2, y encabezados impresos en el cuerpo del documento.
- Salida de cajas delimitadoras, identificadores de clase y puntuaciones de confianza, apta para umbrales configurables (por ejemplo, `conf=0.25`).
- Integracion con OCR: el modelo localiza las regiones y el OCR lee su contenido; el detector por si solo no transcribe texto.
- Soporte para heuristicas de maquetacion: las detecciones se combinan con reglas de layout para proponer paginas de indice y detectar aperturas de capitulo.
- Inferencia sobre imagenes individuales a resolucion configurable (`imgsz=640` en el ejemplo de la model card).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- Digitalizacion de libros escaneados: el detector localiza los titulos de capitulo y los numeros de pagina en cada imagen, y el pipeline MetaKat usa esas cajas para reconstruir la jerarquia de secciones del libro antes de aplicar OCR.
- Generacion automatica de indices: combinando las detecciones de `Level1Title`, `Level2Title` y `PageNumber` con OCR, se pueden proponer paginas de indice y enlazar cada entrada con su pagina correspondiente.
- Deteccion de aperturas de capitulo: las cajas de titulos de nivel 1 permiten identificar donde empieza cada capitulo, util para segmentar un PDF escaneado en unidades logicas.
- Preprocesado para OCR selectivo: en lugar de aplicar OCR a la pagina completa, se puede aplicar solo a las regiones detectadas como titulos o numeros de pagina, reduciendo coste computacional y ruido.
- Catalogacion y metadatos de archivos: extraer la estructura de titulos y paginas para enriquecer registros de bibliotecas digitales o repositorios documentales.
- Control de calidad de digitalizaciones: verificar que cada pagina contiene los elementos esperados (numero de pagina, encabezado) y marcar paginas anomalas o faltantes.
- Procesamiento por lotes de colecciones documentales: al ser un modelo YOLO11n ligero, puede ejecutarse sobre grandes volumenes de imagenes con requisitos de hardware modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al derivar de YOLO11n, el consumo esperado es bajo (tipicamente inferior a 2 GB en FP32 a `imgsz=640`), aunque no se confirma en la documentacion.
- GPU recomendadas: cualquier GPU compatible con PyTorch y Ultralytics; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de YOLO11n, aunque no se documenta una lista de GPUs verificadas.
- Opciones de despliegue: Ultralytics 8.4.18 (requerido) con `huggingface_hub` para descargar los pesos; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/metakat-chapter-title-page-yolo | no disponible (YOLO11n) | no aplica | Deteccion de titulos y numeros de pagina | AGPL-3.0 | Hugging Face |
| yolo11n.pt (Ultralytics, base) | no disponible | no aplica | Deteccion de objetos genericos (COCO) | AGPL-3.0 | Ultralytics |
| Otros detectores de layout documental | no disponible | no aplica | Deteccion de regiones de layout | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cobertura de entrenamiento por clase no pudo verificarse: el dataset original no estaba disponible, por lo que el rendimiento real por clase es incierto.
- Las clases `PartNumber` y `Subtitle` figuran como no verificadas; su fiabilidad no esta confirmada.
- El modelo solo localiza regiones: no lee texto. Requiere un paso de OCR posterior para obtener el contenido.
- No se declaran idiomas soportados; al ser un detector visual, la calidad depende de la tipografia y el formato de las paginas, no del idioma, pero no hay evaluacion documentada.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de precision o recall.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede exigir la publicacion del codigo fuente derivado; conviene revisar las obligaciones antes de integrarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validacion externa.
- La receta de entrenamiento se recupero de metadatos; el script original y la preparacion del dataset no estan disponibles, lo que dificulta la reproducibilidad exacta.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos o negativos en la deteccion, especialmente con maquetaciones atipicas.

## Enlaces

- Hugging Face: https://huggingface.co/BUT-FIT/metakat-chapter-title-page-yolo
- Implementacion de inferencia MetaKat (engine YOLO ALTO): https://github.com/DCGM/MetaKat/blob/31b360707b556e680c1d2c183b7895d4858feee9/metakat/chapter/engines/core/chapter_page_analysis/engine_yolo_alto.py
- Ultralytics 8.4.18: https://github.com/ultralytics/ultralytics/tree/v8.4.18
- Licencia AGPL-3.0: https://huggingface.co/BUT-FIT/metakat-chapter-title-page-yolo/blob/main/LICENSE
