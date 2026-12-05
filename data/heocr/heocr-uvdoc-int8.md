# HeOCR/heocr-uvdoc-int8

## Resumen

UVDoc es un modelo neuronal de "deswarping" (correccion de deformaciones) de documentos, publicado originalmente por Floor Verhoeven, Tanguy Magne y Olga Sorkine-Hornung en SIGGRAPH Asia 2023. Su funcion es estimar la deformacion tridimensional de una hoja fotografiada y devolver una rejilla que permite rectificarla a un plano, paso previo habitual en pipelines de OCR sobre documentos capturados con movil. Esta ficha concreta, `heocr-uvdoc-int8`, es una redistribucion del modelo original en formato ONNX con pesos cuantizados a int8, preparada por el proyecto HeOCR.

El repositorio no entrena nada nuevo: empaqueta los pesos de `tanguymagne/UVDoc` (commit `4c9b82b`) en un unico fichero ONNX de 7.966.657 bytes con entrada fija de 712 x 488 pixeles y salida de rejilla 45 x 31. La cuantizacion int8 con una escala por canal reduce el tamano y acelera la inferencia en CPU, lo que lo hace apto para preprocesado ligero en entornos sin GPU.

Es relevante para desarrolladores que construyen pipelines de OCR y necesitan un paso de rectificacion de documentos rapido, portable y con licencia permisiva (MIT), sin depender de frameworks de deep learning completos mas alla del runtime ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en rejilla (grid-based) para deswarping de documentos; exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | int8 con una escala por canal; se desquantiza a coma flotante al cargar |
| Idiomas soportados | no disponible (independiente del idioma del documento) |
| Licencia | MIT |
| Formato de pesos | ONNX (`uvdoc_flat_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo original UVDoc estima, a partir de una imagen de documento, una rejilla 2D que mapea puntos de la hoja plana a sus coordenadas en la fotografia. La exportacion ONNX fija la entrada en `1 x 3 x 712 x 488` (RGB, rango 0 a 1) y produce una salida `grid` de `1 x 2 x 45 x 31` con coordenadas en el rango -1 a 1. Los pesos de mayor tamano se almacenan como int8 con una escala por canal y se convierten a coma flotante al cargar el fichero. El script `make.py` regenera los mismos bytes a partir de un clon del repositorio fuente, con torch y onnx instalados.

El entrenamiento lo realizaron los autores originales sobre dos conjuntos publicados bajo licencia MIT: Doc3D (documentos renderizados, con texturas de Yes! Magazine, articulos de CVF Open Access y libros de Project Gutenberg) y el dataset UVDoc (documentos fotografiados con sus rejillas). Esta copia no aporta entrenamiento adicional ni ajuste fino; solo cambia el formato y la precision de los pesos. No se dispone en la informacion proporcionada de detalles sobre numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Estimacion de la deformacion geometrica de documentos fotografiados y generacion de una rejilla de rectificacion.
- Salida de rejilla 45 x 31 con coordenadas normalizadas (-1 a 1), utilizable para aplicar una transformacion de deswarping sobre la imagen original.
- Inferencia independiente del idioma del documento (procesa geometria, no texto).
- Ejecutable en runtime ONNX, sin dependencia de PyTorch en produccion.
- No realiza OCR ni reconocimiento de texto por si mismo; es un paso de preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Preprocesado en pipelines de OCR: antes de pasar una foto de documento a un motor OCR, se usa UVDoc para rectificar la hoja y reducir errores de reconocimiento por curvatura o perspectiva.
- Digitalizacion de documentos con movil: en aplicaciones de escaneo, el modelo calcula la rejilla para "aplanar" la captura antes de mostrarla o guardarla.
- Procesamiento por lotes en CPU: al ser ONNX int8 de ~8 MB, permite rectificar lotes de imagenes en servidores sin GPU.
- Integracion en servicios edge: el reducido tamano y la licencia MIT facilitan su despliegue en dispositivos con recursos limitados.
- Mejora de calidad en archivos historicos: rectificacion de libros y papeles fotografiados con deformaciones antes de su digitalizacion.
- Componente en herramientas de vision documental: modulo de preprocesado dentro de un sistema mayor de analisis de documentos (deteccion de layout, extraccion de campos) que requiera geometria corregida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el fichero ONNX ocupa unos 8 MB, por lo que el consumo es minimo.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime; no se requiere hardware de gama alta.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integrable en Python, C++ o servicios web.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del runtime.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- La entrada esta fija a 712 x 488 pixeles; imagenes de otras dimensiones requieren redimensionado previo.
- Es un modelo de vision para deswarping, no un modelo de lenguaje: no genera texto, no razona y no realiza OCR.
- La cuantizacion int8 puede introducir una pequena perdida de precision frente a los pesos originales en coma flotante.
- No se dispone de informacion sobre sesgos especificos; al operar sobre geometria, el riesgo de sesgo linguistico no aplica, pero puede fallar en documentos con deformaciones extremas o iluminacion adversa.
- Licencia MIT permite uso comercial, pero los autores originales no respaldan esta copia ni el proyecto HeOCR; debe conservarse el aviso de licencia y el NOTICE.
- No se han publicado metricas de rendimiento para esta version cuantizada; conviene validar la calidad de rectificacion en el dominio de uso antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-uvdoc-int8
- Repositorio del proyecto HeOCR: https://github.com/HeOCR/heocr
- Codigo fuente original UVDoc: https://github.com/tanguymagne/UVDoc
- Pagina del proyecto UVDoc (SIGGRAPH Asia 2023): https://igl.ethz.ch/projects/uvdoc/
- Dataset UVDoc: https://github.com/tanguymagne/UVDoc-Dataset
- Dataset Doc3D: https://github.com/cvlab-stonybrook/doc3D-dataset
