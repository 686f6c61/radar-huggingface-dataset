# berkimren/sanskrit-manuscript-word-regions-yolo11s-obb-1280-v1

## Resumen

`berkimren/sanskrit-manuscript-word-regions-yolo11s-obb-1280-v1` es un detector de objetos basado en Ultralytics YOLO11S-OBB (orientación de caja delimitadora arbitraria) entrenado por el usuario berkimren para localizar regiones de palabra en páginas de manuscritos y documentos impresos en sánscrito, en escrituras devanagari y sharada. El modelo pertenece al pipeline `object-detection`, una única clase (`word`) y resolución de entrada de 1280 px.

El modelo parte de pesos preentrenados en COCO y se ha afinado hasta 200 épocas sobre el corpus `berkimren/sanskrit-manuscript-word-regions-yoloseg`, con 403 / 86 / 86 páginas en los splits de entrenamiento, validación y test y 69.533 polígonos de región de palabra. Su interés radica en que las cajas orientadas (OBB) se adaptan mejor que las cajas alineadas a los ejes en páginas con línea inclinada, perspectiva o texto que sigue trazos curvos, frecuentes en material manuscrito.

La relevancia práctica es acotada pero clara: sirve como etapa previa de segmentación de palabras para pipelines de OCR/HTC de patrimonio cultural, donde el documento no está en un español o inglés estándar ni en una tipografía limpia. No es un modelo de lenguaje: no genera texto ni reconoce caracteres, solo delimita regiones de palabra que después deben ser recortadas y procesadas por un OCR específico de devanagari o sharada. La licencia AGPL-3.0 condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11S-OBB (Ultralytics), detector de cajas orientadas con backbone CSP y cabeza de detección |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión por computador, entrada de imagen a 1280 px) |
| Tipos de cuantización | no disponible (pesos PyTorch `best.pt`; no se publican variantes GGUF, ONNX o TensorRT) |
| Idiomas soportados | no aplica como idioma natural; escrituras objetivo: devanagari y sharada sobre sánscrito |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), librería `ultralytics` |
| Resolución de entrenamiento | 1280 px |
| Clases detectadas | 1 (`word`) |
| IDs de autor / repo | `berkimren/sanskrit-manuscript-word-regions-yolo11s-obb-1280-v1` |
| Repo size | 0.0 GB reportado en Hugging Face |
| Descargas / likes | 0 descargas, 1 like en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-OBB de Ultralytics: un backbone convolucional con módulos CSP y agregación de características tipo PAN-FPN, más una cabeza de detección que predice cajas rotadas (parámetros de centro, dimensiones y ángulo) en lugar de cajas alineadas a los ejes. En documentos inclinados o con texto curvado, las cajas orientadas reducen la solapamiento entre palabras y mejoran el recorte posterior para OCR. La variante “S” (small) busca un compromiso entre latencia y precisión en una única GPU.

El entrenamiento se realizó desde pesos preentrenados en COCO, hasta 200 épocas, con imágenes de 1280 px, en una sola GPU sobre la plataforma EVREN. Los datos provienen del dataset `berkimren/sanskrit-manuscript-word-regions-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.25291470), con el split canónico agrupado por página: 403 páginas de entrenamiento, 86 de validación y 86 de test, con 69.533 polígonos de región de palabra. La auditoría del dataset descartó 913 anotaciones, por lo que algunas palabras quedan sin etiquetar. El corpus cubre páginas manuscritas e impresas en devanagari y sharada, lo que introduce variabilidad en tipografía, degradación de soporte y orientación de línea.

No se documentan en la información disponible etapas de aumento de datos, técnicas de regularización ni procedimientos de post-procesado específicos más allá del ajuste de resolución y el uso de cajas orientadas.

## Capacidades

- Detección de regiones de palabra (clase única `word`) mediante cajas delimitadoras orientadas.
- Adecuado para documentos con texto inclinado o curvado gracias a la representación OBB.
- Entrada a 1280 px, útil para páginas densas con muchas líneas de texto.
- Etapa previa de segmentación para pipelines de OCR de piezas manuscritas e impresas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de texto ni multilingüe en sentido de NLP: no genera descripciones ni transcribe caracteres.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión general (VQA, captioning).
- Naturaleza puramente de visión por computador (detección en imagen), no de audio ni texto.

## Casos de uso

- Segmentación previa a OCR en digitalización de manuscritos sánscritos: el modelo delimita regiones de palabra con cajas orientadas que después se enderezan y se pasan a un motor OCR específico de devanagari o sharada.
- Recuperación de contenido en archivos de patrimonio cultural: ordenar y numerar regiones de palabra en miles de páginas para construir índices buscables y colecciones digitales navegables.
- Limpieza y filtrado de páginas deterioradas: distinguir zonas con texto de márgenes, sellos o ilustraciones antes de aplicar transcripción, evitando enviar ruido al OCR.
- Análisis cuantitativo de corpus: contar palabras, medir densidad de línea o comparar composición de páginas entre documentos (por ejemplo, comparando copias manuscritas con ediciones impresas).
- Control de calidad en proyectos de digitalización masiva: detectar páginas con segmentación fallida (muchas cajas superpuestas o sin palabras detectadas) y marcarlas para revisión humana.
- Aplicaciones de búsqueda visual de fragmentos: recortar regiones de palabra para compararlas con manuscritos ya transcritos en estudios filológicos o generación de concordancias.
- Integración en tuberías de clasificación documental: al conocer la disposición de palabras, se pueden agrupar en líneas y bloques para inferir tipo de página (folleto, manuscrito, fragmento) antes de decidir la estrategia de OCR o de almacenamiento.
- Prototipado de sistemas OCR para lenguas clase baja de recursos: su entrenamiento sobre un corpus abierto de 69.533 polígonos ofrece una línea base reutilizable sin necesidad de anotar desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el modelo (no verificados):

| Métrica | Valor |
|---|---|
| box mAP@50 | 0,91979 (92,0 %) |
| box mAP@50-95 | 0,71996 (72,0 %) |
| Precisión (box) | 86,6 % |
| Recall (box) | 86,5 % |
| AP@50 clase `word` | 91,4 % |
| Precisión clase `word` | 85,8 % |
| Recall clase `word` | 85,7 % |

Dataset de evaluación: `berkimren/sanskrit-manuscript-word-regions-yoloseg` (split de validación). Las métricas figuran como `verified: false` en el model-index, es decir, no han sido verificadas de forma independiente. No se proporcionan resultados comparativos frente a otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un YOLO11S-OBB a 1280 px se espera un consumo modesto (varios cientos de MB a pocos GB según batch y precisión), aunque el dato no está publicado.
- GPU recomendadas: cualquier GPU con memoria suficiente para un backbone small a 1280 px; la información no indica GPU concretas ni en entrenamiento ni en inferencia.
- Cabe en GPU de consumo: probable a 1280 px dado el tamaño “small”, pero no hay confirmación publicada ni modelo de GPU indicado.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict(..., imgsz=1280)`) con pesos `best.pt`; no se ofrece GGUF, ONNX ni TensorRT en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencias del mismo ecosistema cabría comparar con detectores YOLO11 en variantes sin orientación (S/M/L) y con modelos de detección de página completa (Layout analysis de Kraken o Detectron2), pero no hay datos propios ni cifras de otros modelos en la fuente para hacer la tabla de forma honesta.

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanskrit-manuscript-word-regions-yolo11s-obb-1280-v1` | No disponible (YOLO11S-OBB) | Imagen a 1280 px | mAP@50 91,98 %; mAP@50-95 71,996 % | AGPL-3.0 | PyTorch `best.pt` en Hugging Face |
| Alternativas (YOLO11-OBB de mayor tamaño, Kraken, Detectron2) | No disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics; es un freno relevante para producto propietario.
- Dataset de entrenamiento citable como CC BY 4.0: si se usa el modelo conviene citar a Rajarapu, Yeturu y Bobade (2026), DOI 10.5281/zenodo.25291470.
- Una única clase (`word`): no distingue líneas, columnas, letras o puntuación.
- El propio autor señala que 913 anotaciones rechazadas en la auditoría del dataset provocan que algunas palabras queden sin etiqueta; esto puede inflar las métricas de precisión o penalizar visualmente en páginas concretas.
- Entrenado en una sola GPU, hasta 200 épocas: no hay garantía de que la convergencia sea óptima ni de calibración en dominios distintos al corpus original.
- Sesgo de dominio: devanagari y sharada en sánscrito, páginas manuscritas e impresas; no hay evidencia de generalización a otros idiomas, escrituras o documentos modernos.
- Riesgo de falsos positivos o cajas superpuestas en páginas con tinta degradada, manchas o ilustraciones; no hay métricas de error por tipo de página publicadas.
- Métricas declaradas como no verificadas (`verified: false`) en el model-index.
- No se informa de número de parámetros, cuantizaciones ni requisitos de memoria; el despliegue en producción exige una medición propia.
- Al no generar texto, el modelo no sustituye a un OCR: debe combinarse con un motor de reconocimiento entrenado en las propias escrituras.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/sanskrit-manuscript-word-regions-yolo11s-obb-1280-v1
- Dataset: https://huggingface.co/datasets/berkimren/sanskrit-manuscript-word-regions-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.25291470
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/sanskrit-el-yazmasi-kelime-bolgesi-bolutleme-yolo11s-obb
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
