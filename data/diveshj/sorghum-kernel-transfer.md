# Diveshj/sorghum-kernel-transfer

## Resumen

`Diveshj/sorghum-kernel-transfer` es un repositorio de investigación publicado en Hugging Face que acompaña a un artículo sobre clasificadores de defectos en granos de sorgo. No es un modelo generativo ni un LLM: contiene los checkpoints de 21 modelos de clasificación de imágenes (familias ViT, ConvNeXt, EfficientNet, entre otras) entrenados sobre el conjunto público GrainSet y evaluados en el conjunto público GrainDet para medir la pérdida de precisión por cambio de dominio y la recuperación tras fine-tuning.

El problema que aborda es el de la adaptación de dominio en inspección agrícola: un clasificador entrenado con imágenes de una fuente (GrainSet) pierde exactitud cuando se aplica a imágenes capturadas con otro protocolo (GrainDet), y el repositorio cuantifica esa caída y cuánto se recupera con una receta única de fine-tuning aplicada a todos los modelos. Es relevante porque proporciona código reproducible, predicciones por imagen, tablas de resultados y auditorías estadísticas (intervalos agrupados por bandeja, test de McNemar, corrección de Holm) sin necesidad de redistribuir las imágenes.

El repositorio ocupa 2,8 GB e incluye código (`src/kernel_transfer/`), scripts de reproducción, listas de partición de 8.640 recortes de GrainDet, predicciones por imagen de los 21 modelos antes y después de fine-tuning, tablas CSV de resultados, figuras y checkpoints. La licencia del código es MIT; las imágenes de GrainSet y GrainDet no se incluyen y mantienen sus términos originales (CC BY 4.0 en figshare).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio con 21 modelos de clasificación de imágenes de familias diversas: ViT-Small, ConvNeXt V2-Tiny, EfficientNet-B0 y otras; arquitectura concreta por checkpoint en `checkpoints/MANIFEST.md`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de visión; etiquetas de clase en inglés) |
| Licencia | MIT (código); imágenes de GrainSet y GrainDet con sus licencias originales (CC BY 4.0) |
| Formato de pesos | Checkpoints PyTorch (`.pt`, según los ejemplos de los scripts) |

## Arquitectura y entrenamiento

El repositorio agrupa 21 clasificadores de imágenes entrenados sobre GrainSet (parte de sorgo, DOI 10.6084/m9.figshare.22988981.v2) y evaluados sobre GrainDet (DOI 10.6084/m9.figshare.24416932.v1), usando los recortes pre-cortados de grano individual `rec_crops/test`: 8.640 recortes procedentes de 47 bandejas, con una carpeta por clase (la clase "F&S" se almacena en la carpeta `FS`). Las familias de modelos incluidas en el código (`models.py`) abarcan ViT-Small, ConvNeXt V2-Tiny, EfficientNet-B0 y variantes adicionales; el manifiesto `checkpoints/MANIFEST.md` indica qué fichero corresponde a cada modelo.

Todos los modelos se entrenan con una única receta (misma tasa de aprendizaje, mismo número de épocas y misma aumentación de datos), de modo que las diferencias observadas entre modelos no se atribuyen a diferencias de receta. La incertidumbre se calcula agrupando por bandeja, no por recorte, porque los granos de una bandeja se fotografiaron juntos; se aplican intervalos de confianza con remuestreo de bandejas dentro de cada clase, test de McNemar y corrección de Holm. El repositorio advierte de solapamientos entre clase y sesión de captura: tres clases se fotografiaron en fechas propias y cinco comparten una misma fecha, dato que el código extrae del nombre de fichero. No se publican detalles sobre número de tokens ni sobre el uso de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Clasificación de imágenes de granos de sorgo en clases de defecto (etiquetas definidas por los conjuntos GrainSet y GrainDet).
- Evaluación de transferencia de dominio entre dos conjuntos públicos con protocolos de captura distintos.
- Fine-tuning supervisado sobre GrainDet con una receta común para todos los modelos.
- Reproducción de resultados sin imágenes ni GPU: los scripts `tests/test_rebuild_numbers.py`, `scripts/02_rebuild_table5.py` y `scripts/03_rebuild_audit_and_session.py` reconstruyen las tablas principales, la auditoría por bandeja y la comprobación de sesión de captura a partir de los ficheros de predicciones.
- Auditoría estadística: intervalos agrupados por bandeja, test de McNemar y corrección de Holm implementados en `src/kernel_transfer/stats.py`.
- Ejecución de un smoke test en CPU con `scripts/01_finetune.py --smoke`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Inspección automatizada de calidad de grano de sorgo: los checkpoints clasifican recortes de grano individual en clases de defecto, lo que permite sustituir la revisión manual en líneas de clasificación agrícola.
- Evaluación de robustez ante cambio de dominio: el repositorio permite medir cuánta precisión se pierde al pasar de GrainSet a GrainDet y cuánta se recupera con fine-tuning, útil para decidir si un clasificador entrenado en un laboratorio es desplegable en campo.
- Selección de arquitectura para producción agrícola: la comparación de 21 modelos con una receta idéntica permite elegir el compromiso entre exactitud y coste computacional (por ejemplo, EfficientNet-B0 frente a ViT-Small) sin sesgo de receta.
- Reproducción y auditoría de resultados científicos: los ficheros de predicciones por imagen y los scripts permiten recalcular las tablas del artículo sin acceso a las imágenes ni a GPU, lo que facilita la revisión por pares.
- Análisis estadístico con dependencia por bandeja: los intervalos agrupados por bandeja y el test de McNemar sirven como plantilla para evaluar modelos en conjuntos donde las muestras no son independientes.
- Integración en pipelines de control de calidad: los checkpoints en PyTorch pueden cargarse en un servicio de inferencia de imágenes para clasificar lotes de grano y emitir alertas por clase de defecto.
- Estudio de eficiencia de etiquetado: las ejecuciones de eficiencia de etiquetas y de semillas incluidas en `all_results/` permiten estimar cuántas imágenes etiquetadas hacen falta para alcanzar un nivel de macro-F1 objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye tablas CSV en `all_results/` y las tablas del artículo (Tabla 1 y Tabla Suplementaria S5) que pueden reconstruirse con `scripts/02_rebuild_table5.py`, pero los valores numéricos concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 2,8 GB, lo que incluye 21 checkpoints, predicciones, figuras y código.
- GPU recomendadas: no disponible. El repositorio indica que la reconstrucción de tablas y la auditoría no requieren GPU, y que el smoke test de fine-tuning funciona en CPU.
- Cabe en GPU de consumo: no disponible; los modelos de la familia ViT-Small, ConvNeXt V2-Tiny y EfficientNet-B0 son de tamaño reducido y suelen caber en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: scripts Python propios (`scripts/01_finetune.py`, `scripts/02_rebuild_table5.py`, `scripts/03_rebuild_audit_and_session.py`) con dependencias en `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a clasificación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables ni referencias a alternativas concretas de clasificación de defectos en granos de sorgo.

## Limitaciones y advertencias

- Las imágenes de GrainSet y GrainDet no se redistribuyen; para ejecutar el fine-tuning hay que descargarlas de figshare y respetar sus licencias (CC BY 4.0).
- El código que entrenó las variantes adversariales y de normalización de instancia del lado GrainSet no forma parte de la publicación; los checkpoints resultantes sí se incluyen, pero esas variantes no pueden reentrenarse con los scripts del repositorio.
- Solapamiento entre clase y sesión de captura: tres clases se fotografiaron en fechas propias y cinco comparten una misma fecha, lo que puede introducir sesgos en la evaluación si no se controla.
- La incertidumbre debe calcularse agrupando por bandeja, no por recorte; ignorar esta dependencia infravalora los intervalos de confianza.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso externo ni de validación independiente.
- No se proporcionan datos de sesgo, alucinación ni limitaciones de idioma porque el modelo no es generativo; las etiquetas de clase están en inglés y la clase "F&S" se almacena como `FS`, lo que exige mapeo explícito.
- Licencia MIT para el código, pero el uso comercial de los checkpoints derivados debe verificarse frente a los términos de las imágenes originales de GrainSet y GrainDet.

## Enlaces

- Hugging Face: https://huggingface.co/Diveshj/sorghum-kernel-transfer
- GrainSet (Fan et al., Scientific Data 2023), parte de sorgo en figshare: https://doi.org/10.6084/m9.figshare.22988981.v2
- GrainDet (Fan et al., IEEE Robotics and Automation Letters 2024), sorgo en bruto en figshare: https://doi.org/10.6084/m9.figshare.24416932.v1
- Página del proyecto GrainDet: https://github.com/hellodfan/GrainDet
