# foliokestrel/folio-page-layout

## Resumen

Folio Page Layout es un clasificador de imagenes de documentos disenado para decidir, a partir de una unica fotografia o escaneo, si una imagen debe conservarse entera, dividirse en dos paginas enfrentadas o enviarse a revision manual. Lo desarrolla el autor independiente foliokestrel y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema concreto de los flujos de digitalizacion de libros y documentos encuadernados: automatizar la decision de recorte antes de procesar cada pagina.

El modelo parte del encoder de vision facebook/dinov2-small y anade una cabeza de clasificacion entrenada especificamente para esta tarea. Se exporta a ONNX y esta pensado para ejecutarse en CPU, sin GPU, lo que facilita su integracion en herramientas locales de digitalizacion. Proporciona una puntuacion de "split" continua y una accion de tres niveles (whole, split, review) basada en umbrales de 0.20 y 0.80.

La relevancia actual reside en su enfoque practico: un modelo pequeno (44.5 MB en version compacta, 88.4 MB en precision completa), con verificacion empirica de que la cuantizacion a media precision no altera las decisiones binarias ni las de tres vias en el conjunto de prueba. Incluye utilidades para procesar PDFs completos y generar inventarios de paginas en CSV, lo que lo hace directamente utilizable en pipelines de digitalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (DINOv2-small) con cabeza de clasificacion |
| Parametros totales | no disponible (el repo ocupa 0.1 GB; el grafo compacto 44.5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, una decision por fotograma) |
| Tipos de cuantizacion | Media precision (float16) en 74 arrays del grafo compacto, con cast a float32 en evaluacion; grafo completo en float32 |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, compact/model.onnx) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de facebook/dinov2-small, un vision transformer auto-supervisado, y le anade una cabeza de clasificacion binaria que produce una puntuacion de "split". Segun la model card, la cabeza por defecto se entreno sobre 147 imagenes completas y dobles paginas del Cleveland Museum of Art. Existe una segunda cabeza entrenada sobre las mismas imagenes con relleno horizontal y vertical anadido, que comparte el mismo encoder congelado.

La innovacion tecnica principal es la version compacta: almacena 74 arrays de pesos grandes en media precision y los convierte a float32 durante la evaluacion, reduciendo la descarga un 49.7%. La verificacion reportada cubre 1.032 vistas de 344 imagenes en CPU, con coincidencia en todas las propuestas binarias y decisiones de tres vias respecto a la referencia congelada, y una diferencia absoluta maxima de puntuacion de 0.000662. En Chromium, sobre 46 imagenes originales de Chicago, se obtuvieron las mismas decisiones con una diferencia maxima de 0.000449. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO, ya que no aplica a un clasificador de este tipo.

## Capacidades

- Clasificacion de layout de pagina: decide entre conservar entera (whole), dividir (split) o revisar (review) una imagen de documento.
- Puntuacion continua de "split" (por ejemplo, 0.859 en la imagen de ejemplo) con umbrales documentados: <=0.20 whole, >=0.80 split, intermedio review.
- Campo binario `proposal` con umbral de 0.5.
- Ejecucion local en CPU mediante ONNX Runtime, sin GPU.
- Procesamiento de imagenes individuales con aplicacion de orientacion EXIF y composicion de transparencia sobre blanco.
- Procesamiento de PDFs completos en orden de pagina, generando inventarios en CSV o JSONL con numero de pagina, accion y puntuacion.
- Seleccion de fotograma en TIFF multifotograma por parte del usuario antes de clasificar.
- Dos variantes de clasificador (original y con relleno) comparables mediante `--compare`.
- No soporta tool calling, agentes, vision general, audio ni generacion de texto; es exclusivamente un clasificador de imagen.

## Casos de uso

- Digitalizacion de libros encuadernados: antes de recortar cada escaneo, el modelo indica si la imagen contiene una doble pagina que debe dividirse, evitando cortes erroneos en cubiertas o paginas simples. Es adecuado por su decision de tres niveles con umbral de revision.
- Generacion de inventarios de paginas en PDFs escaneados: `layout_pdf.py` recorre el PDF en orden y produce un CSV con la accion sugerida por pagina, permitiendo filtrar las que requieren revision manual antes de un recorte masivo.
- Control de calidad en lotes de escaneos: procesando un directorio de PNG con una sesion reutilizada de `LayoutProbe`, se obtiene un registro JSON por imagen para auditar decisiones y detectar casos dudosos.
- Preprocesado en pipelines de OCR: identificar y separar dobles paginas antes de pasar cada pagina a un motor de OCR mejora la calidad del reconocimiento al evitar texto de dos paginas en una sola imagen.
- Herramientas de escritorio para bibliotecas y archivos: al ejecutarse en CPU y ocupar 44.5 MB en version compacta, puede integrarse en aplicaciones locales sin dependencias de GPU ni conexion a internet tras la descarga inicial.
- Revision asistida en visores web: el ejemplo del visor de dobles paginas permite inspeccionar el corte propuesto antes de aplicarlo, util para flujos interactivos de digitalizacion.
- Filtrado previo en proyectos de patrimonio cultural: el modelo se entreno con imagenes de museos (Cleveland Museum of Art) y se evalua con libros de Smithsonian y Harvard, lo que lo hace adecuado para colecciones de libros ilustrados y material de archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, ya que se trata de un clasificador de imagen y no de un modelo de lenguaje. La model card reporta verificaciones de equivalencia entre el grafo completo y el compacto:

| Prueba | Muestra | Resultado |
|---|---|---|
| Equivalencia compacto vs. referencia (CPU) | 1.032 vistas de 344 imagenes | Coincidencia en todas las propuestas binarias y decisiones de tres vias; diferencia maxima absoluta 0.000662 |
| Equivalencia en Chromium | 46 imagenes originales de Chicago | Mismas decisiones; diferencia maxima 0.000449 |
| Ejemplo incluido (libro ilustrado del Met) | 1 imagen | Puntuacion de split ~0.859, accion split |
| Muestra PDF Hokusai | 2 paginas | Cubierta whole (0.096); prefacio split (0.901) |

## Requisitos de hardware

- VRAM: no requiere GPU; pensado para ejecucion en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en cualquier equipo consumer: el grafo compacto ocupa 44.5 MB y el completo 88.4 MB, por lo que funciona en portatiles convencionales.
- Despliegue: ONNX Runtime (Python), con scripts `layout.py` y `layout_pdf.py`; tambien se menciona ejecucion en Chromium para el visor web.
- Dependencias: `huggingface_hub`, `onnxruntime`, `numpy`, `Pillow`; para PDFs, `pypdfium2>=5,<6`.
- Latencia y throughput: no disponibles de forma numerica; la model card indica que procesa un fotograma cada vez y que se puede reutilizar una sesion (`LayoutProbe`) para varios escaneos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede senalar que su modelo base es facebook/dinov2-small, del que hereda el encoder, pero no se aportan datos de rendimiento frente a alternativas de clasificacion de layout de documentos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Folio Page Layout | no disponible (repo 0.1 GB) | no aplica | Apache 2.0 | Hugging Face, ONNX |
| facebook/dinov2-small (base) | no disponible en la informacion | no aplica | no disponible en la informacion | Hugging Face |
| Alternativas de layout | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las puntuaciones son no calibradas; cambios pequenos cerca de los umbrales (0.20 y 0.80) pueden alterar la decision, especialmente con la version compacta.
- La decision depende de margenes, rotacion y resolucion de renderizado; PDFium escala el lado mas largo a 1.280 pixeles, lo que puede afectar al resultado.
- Los numeros de pagina del inventario PDF incluyen cubiertas y se refieren a posiciones en el PDF, no a la numeracion impresa.
- Un PDF cifrado con contrasena debe abrirse y guardarse como copia legible antes de procesarlo.
- En TIFF multifotograma hay que seleccionar el fotograma manualmente antes de clasificar.
- El modelo solo emite una decision por fotograma; localizar la encuadernacion y elegir la posicion de corte son pasos separados (se menciona Folio Fold binding locator).
- Entrenado con 147 imagenes de un unico museo (Cleveland Museum of Art); puede generalizar peor en dominios muy distintos, aunque se evalua con libros de Smithsonian y Harvard.
- No se documentan sesgos especificos ni tasas de alucinacion (no genera texto), pero al ser un clasificador puede producir falsos positivos o negativos en casos limite.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de exactitud en produccion; se recomienda verificar los cortes propuestos contra la fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-page-layout
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Visor de dobles paginas: https://foliokestrel-folio-straighten.static.hf.space/spread.html
- Imagen de ejemplo (libro ilustrado del Met): https://huggingface.co/foliokestrel/folio-page-layout/resolve/main/example.png?download=true
- Localizador de encuadernacion Folio Fold: https://huggingface.co/foliokestrel/folio-fold
- Verificacion de la version compacta: compact/verification.json (en el repositorio)
- Script de conversion: compact/convert.py (en el repositorio)
- Evaluacion PDF por libro: pdf-evaluation/README.md (en el repositorio)
- Registro del museo (Hokusai): https://www.metmuseum.org/art/collection/search/57685
