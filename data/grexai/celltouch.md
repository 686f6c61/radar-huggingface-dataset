# grexai/Celltouch

## Resumen

CellTouch es un modelo de segmentación de instancias de núcleos en 3D para cultivos celulares densos y con muestreo anisotrópico, desarrollado por el grupo grexai (I. Grexa, M. Bolf, E. Recsanyi, A. Diosdi y P. Horvath). Resuelve un problema clásico en microscopía de light-sheet: la separación de núcleos que se tocan en volúmenes 3D con resolución desigual entre el eje z y el plano xy. La innovación principal es un canal de predicción adicional, el "contact channel", que marca exclusivamente las superficies donde dos núcleos se tocan; al restar esa superficie del foreground, el modelo separa núcleos en contacto directamente desde la salida de la red, sin depender de post-procesado heurístico tipo watershed.

El modelo se distribuye como pesos PyTorch (`.pt`) empaquetados con su configuración de entrenamiento y los parámetros de decodificación elegidos sobre volúmenes de validación. El repositorio ocupa 0,7 GB e incluye dos familias de checkpoints: `general`, entrenada con datos propios de light-sheet de esferoides más los conjuntos públicos BlastoSPIM 1.0/2.0, NucMM-Z/M y *C. elegans* sobre una rejilla isotrópica remuestreada (un núcleo ocupa unos 24 vóxeles), y `spheroid`, entrenada solo con esferoides propios y ejecutada sobre la rejilla anisotrópica nativa. Cada familia tiene tres folds (`f0`-`f2`) correspondientes a la validación cruzada del artículo, siendo `f0` el fold por defecto.

La relevancia actual es doble: por un lado, ataca un cuello de botella real en pipelines de análisis de organoides y esferoides, donde la segmentación de núcleos densos condiciona todo el análisis posterior (conteo, morfología, tracking); por otro, su licencia MIT y su empaquetado autocontenido facilitan la integración en herramientas existentes. No es un modelo de lenguaje ni un modelo fundacional multimodal: es un modelo de visión 3D especializado, y como tal debe evaluarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional 3D para segmentación de instancias (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada volumétrica 3D; tamaño de parche no disponible) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en precisión de entrenamiento, presumiblemente fp32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), un archivo por fold con pesos, configuración de entrenamiento y ajustes de decodificador |
| Tarea (pipeline) | image-segmentation (instance segmentation 3D) |
| Entrada | Volumen 3D de microscopía (p. ej. TIFF) con tamaño de vóxel en µm (z, y, x) |
| Salida | Máscara de etiquetas de instancias de núcleos |
| Checkpoints | `general_f0/f1/f2.pt`, `spheroid_f0/f1/f2.pt` |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

La model card describe la red como un modelo que predice tres salidas por vóxel: foreground (probabilidad de pertenecer a un núcleo), un campo de flujo (flow field, típicamente usado para agrupar vóxeles de la misma instancia) y el canal de contacto, que marca solo las superficies de contacto entre dos núcleos. La separación de instancias se obtiene "vaciando" esa superficie de contacto del foreground, lo que permite separar núcleos adheridos directamente desde la salida de la red. No se especifican en la información disponible el número de capas, el backbone concreto, el número de parámetros ni la función de pérdida exacta.

En cuanto a datos, los checkpoints `general` se entrenan con esferoides de light-sheet generados internamente más BlastoSPIM 1.0/2.0, NucMM-Z/M y *C. elegans*, sobre una rejilla isotrópica remuestreada para que un núcleo abarque aproximadamente 24 vóxeles. Los checkpoints `spheroid` se entrenan solo con los esferoides propios y operan sobre la rejilla anisotrópica nativa, lo que evita el remuestreo y preserva la resolución original en z. Cada fold (`f0`-`f2`) corresponde a la validación cruzada del artículo asociado, actualmente en preparación. No se indica en la información disponible si hubo aumento de datos específico, número de épocas ni composición exacta del dataset interno.

## Capacidades

- Segmentación de instancias de núcleos en volúmenes 3D de microscopía, incluyendo núcleos en contacto directo.
- Manejo explícito de muestreo anisotrópico: la variante `spheroid` trabaja sobre la rejilla nativa y la `general` remuestrea a isotrópico.
- Predicción de campo de flujo para agrupar vóxeles de una misma instancia.
- Predicción de canal de contacto para separar núcleos adheridos sin post-procesado heurístico.
- Generalización a distintos tipos de muestra (esferoides, embriones de pez cebra vía BlastoSPIM, *C. elegans*, NucMM).
- Interfaz de línea de comandos (`celltouch predict`) y API Python (`CellTouch.from_pretrained`, `segment`).
- Acepta tamaño de vóxel manual o leído de los metadatos del archivo.
- No soporta tool calling, agentes, texto, visión 2D general ni audio: es un modelo puramente de segmentación 3D.

## Casos de uso

- Análisis de organoides y esferoides en drug discovery: conteo y caracterización morfológica de núcleos en volúmenes de light-sheet donde los núcleos se apiñan en el centro del esferoide; la variante `spheroid` evita el remuestreo y preserva la resolución z original.
- Cuantificación de proliferación y densidad celular: la separación fiable de núcleos en contacto permite obtener recuentos por volumen y mapas de densidad, insumo directo para estudios de crecimiento.
- Segmentación de embriones en desarrollo (pez cebra, *C. elegans*): el checkpoint `general` se entrenó con BlastoSPIM y NucMM, por lo que cubre muestras de developmental biology con núcleos densos.
- Pipeline de citometría de imagen 3D: integración de la máscara de instancias como paso previo a la extracción de features por núcleo (volumen, elongación, intensidad de marcadores).
- Control de calidad de adquisiciones de microscopía: detectar volúmenes con segmentación anómala (núcleos fusionados o fragmentados) como señal de problemas de muestreo o de tinción.
- Análisis de imágenes de alto contenido en placas multi-well: ejecución por lotes vía CLI sobre stacks TIFF con tamaños de vóxel heterogéneos, leyendo los metadatos del archivo cuando estén disponibles.
- Investigación en métodos de segmentación: los tres folds permiten reproducir la validación cruzada del artículo y comparar contra watershed clásico u otros modelos 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo "CellTouch: Learning to separate touching nuclei in anisotropic 3D cell cultures" (en preparación) y al repositorio de GitHub para métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 0,7 GB, lo que sugiere que un solo checkpoint cabe holgadamente en GPUs de consumo, pero el consumo real depende del tamaño de parche y del volumen de entrada.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del repositorio, una GPU consumer con 8-12 GB de VRAM debería ser suficiente para inferencia por parches; para volúmenes completos de light-sheet conviene una GPU con 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU consumer: probablemente sí, en función del tamaño de parche; no confirmado por el autor.
- Opciones de despliegue: paquete Python instalable desde GitHub (`pip install git+https://github.com/grexai/CellTouch`), CLI `celltouch predict` y API Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| CellTouch | Segmentación de instancias 3D de núcleos con canal de contacto | Volumen 3D anisotrópico o isotrópico | MIT | Hugging Face + GitHub |
| Cellpose 3D | Segmentación de instancias celulares 2D/3D (flujo) | Volumen 3D | BSD-3 (versiones públicas) | GitHub + pesos públicos |
| StarDist 3D | Detección y segmentación de objetos con formas convexas | Volumen 3D | BSD-3 | GitHub + pesos públicos |
| BlastoSPIM (baseline) | Segmentación de núcleos en embriones | Volumen 3D | no disponible en esta ficha | Dataset y métodos publicados |

La comparación cuantitativa con Cellpose o StarDist 3D no está disponible en la información proporcionada; el artículo de CellTouch está en preparación y no se han publicado métricas comparativas.

## Limitaciones y advertencias

- Modelo especializado en núcleos celulares en microscopía 3D; no es un modelo de propósito general y no debe usarse fuera de ese dominio.
- No hay datos publicados de benchmarks ni de comparación con baselines en la información disponible; el artículo está en preparación, por lo que la evidencia de rendimiento es preliminar.
- El checkpoint `spheroid` se entrenó solo con datos internos de light-sheet de esferoides; puede generalizar mal a otras modalidades (confocal, expansion microscopy) o a otras especies.
- El checkpoint `general` depende de un remuestreo isotrópico a ~24 vóxeles por núcleo; un tamaño de vóxel mal estimado o metadatos incorrectos degradarán la segmentación.
- Riesgo de fusión de núcleos en regiones extremadamente densas o de fragmentación en núcleos con tinción débil; no se documentan umbrales de confianza ni métricas de calibración.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con un conjunto limitado de muestras, puede estar sesgado hacia morfologías y condiciones de imagen presentes en el dataset.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la licencia de los datasets de entrenamiento (BlastoSPIM, NucMM) si se redistribuyen pesos derivados.
- No se especifican requisitos de memoria ni límites de tamaño de volumen; volúmenes grandes requerirán estrategia de parcheo manual.
- La fecha de creación del repositorio (2026) y el estado "en preparación" del artículo aconsejan tratar el modelo como trabajo de investigación, no como herramienta validada en producción clínica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grexai/Celltouch
- Código y documentación: https://github.com/grexai/CellTouch
- Artículo (en preparación): I. Grexa, M. Bolf, E. Recsanyi, A. Diosdi, P. Horvath. "CellTouch: Learning to separate touching nuclei in anisotropic 3D cell cultures."
- BlastoSPIM (dataset de entrenamiento): no disponible en la información proporcionada
- NucMM (dataset de entrenamiento): no disponible en la información proporcionada
