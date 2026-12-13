# Addax-Data-Science/CFD-MEDIUM-1-0

## Resumen

CFD-MEDIUM-1-0 es un paquete de pesos redistribuido por Addax Data Science para su integración directa en la plataforma AddaxAI, una herramienta de análisis automatizado de imágenes de fauna. El modelo subyacente es el Community Fish Detector, un detector de objetos orientado a la localización de peces en imágenes y fotogramas de vídeo, desarrollado originalmente por Filippo Varini, Dan Morris y los colaboradores del proyecto Community Fish Detector. Addax Data Science no es el autor del modelo, sino el redistribuidor: empaqueta los pesos con su licencia original y su atribución para facilitar su uso dentro de AddaxAI.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un detector de objetos de visión por computador especializado en una única categoría (peces). El repositorio ocupa 0,1 GB, lo que es coherente con un detector de tamaño medio (la designación "MEDIUM" del nombre sugiere una variante de compromiso entre precisión y coste computacional dentro de una familia de modelos, aunque el autor no detalla la arquitectura exacta en la información disponible).

No se dispone de información sobre la arquitectura concreta (familia YOLO, Faster R-CNN u otra), el número de parámetros, la resolución de entrada ni los resultados de benchmarks. La model card se limita a declarar la licencia Apache 2.0 del repositorio, listar los enlaces al proyecto original y acreditar las fuentes de las imágenes de ejemplo. Cualquier evaluación rigurosa del modelo requiere consultar el repositorio de GitHub del proyecto Community Fish Detector.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; familia no especificada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión sin componente de texto) |
| Licencia | Apache 2.0 (repositorio); los pesos originales conservan su licencia de origen |
| Formato de pesos | no disponible (repo de 0,1 GB; formato concreto no indicado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del detector en la documentación proporcionada. El nombre del repositorio y la referencia al proyecto Community Fish Detector indican que se trata de un modelo de detección de objetos entrenado para localizar peces en imágenes. El tamaño del repositorio (0,1 GB) es compatible con un detector de pesos moderados, pero no permite inferir la familia arquitectónica ni el número de parámetros.

Respecto a los datos de entrenamiento, la model card acredita cuatro fuentes de imágenes de ejemplo que también forman parte del conjunto de entrenamiento: el dataset Roboflow Fish (CC0), el dataset Deep Vision (CC BY 4.0), el MIT Sea Grant River Herring (CDLA-Permissive) y el Community Fish Detection Dataset distribuido a través de LILA BC. No se especifica el número total de imágenes, la resolución de entrenamiento, el régimen de aumento de datos ni si se aplicaron técnicas de destilación o ajuste fino sobre un detector preentrenado. Tampoco se documentan métricas de validación ni procedimientos de evaluación.

## Capacidades

- Detección de objetos de la clase pez en imágenes estáticas y fotogramas de vídeo.
- Localización con cajas delimitadoras (bounding boxes) sobre cada instancia detectada, según la naturaleza habitual de un detector de objetos.
- Integración nativa con la plataforma AddaxAI para el procesado por lotes de imágenes de cámaras trampa o de vídeo submarino.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multimodales de lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales más allá de la detección visual de peces.

## Casos de uso

- Monitorización de poblaciones piscícolas en ríos y embalses: el detector procesa secuencias de cámaras subacuáticas y genera conteos por fotograma, lo que permite estimar abundancia relativa y patrones de actividad a lo largo del tiempo sin revisión manual exhaustiva.
- Análisis de cámaras trampa en estudios de ecología fluvial: integrado en AddaxAI, permite clasificar automáticamente los fotogramas que contienen peces y descartar los vacíos, reduciendo el volumen de imágenes que el investigador debe revisar.
- Seguimiento de pasos de peces (fishways) en presas y azudes: la detección por fotograma permite cuantificar eventos de paso y estimar caudales migratorios en ventanas temporales concretas.
- Acuicultura y control de biomasa: en piscifactorías con cámaras sumergidas, el modelo puede servir como primer filtro para localizar individuos y apoyar estimaciones de densidad o comportamiento, siempre con validación humana.
- Investigación académica reproducible: al estar los pesos redistribuidos con licencia Apache 2.0 y con atribución explícita, un grupo de investigación puede desplegar el detector en su propia infraestructura y comparar resultados con los del proyecto original.
- Procesado por lotes en pipelines de ciencia ciudadana: integración en flujos que reciben imágenes de voluntarios (por ejemplo, vía LILA BC) para preetiquetar detecciones y acelerar la anotación posterior por expertos.
- Educación y divulgación: demostraciones de visión por computador aplicada a ecología, ejecutables en hardware modesto gracias al tamaño reducido del repositorio (0,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) es plausible que el modelo quepa en GPUs de consumo con 4-8 GB de VRAM, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Para un detector de este tamaño, una RTX 3060, RTX 4060 o superior sería suficiente en la mayoría de escenarios, pero se trata de una estimación no verificada.
- Cabe en GPU de consumo: probablemente sí, en modelos con al menos 4 GB de VRAM, sujeto a confirmación con el formato de pesos real.
- Opciones de despliegue: no documentadas en la información disponible. Al ser un detector de objetos, los runners habituales serían ONNX Runtime, TensorRT, PyTorch o el propio pipeline de AddaxAI; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CFD-MEDIUM-1-0 | Detector de objetos (peces) | no disponible | no aplica | Apache 2.0 (repo) | Hugging Face |
| Community Fish Detector (original) | Detector de objetos (peces) | no disponible | no aplica | Según repo de GitHub | GitHub |
| Alternativas genéricas (YOLOv8/YOLO11, Faster R-CNN) | Detectores de objetos genéricos | 3-70 M típicamente | no aplica | GPL/AGPL o Apache según variante | Amplia |

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas frente a detectores genéricos ajustados a la clase pez. Cualquier comparación cuantitativa requeriría ejecutar ambos modelos sobre el mismo conjunto de validación, algo que la información proporcionada no permite.

## Limitaciones y advertencias

- El repositorio es una redistribución: Addax Data Science no es el autor del modelo y no garantiza su funcionamiento ni su mantenimiento.
- La licencia Apache 2.0 se declara a nivel de repositorio, pero los pesos originales conservan su licencia de origen; es imprescindible revisar los ficheros de licencia incluidos antes de un uso comercial.
- No se documentan sesgos del modelo. Al entrenarse con datasets de peces de procedencia diversa (Roboflow, Deep Vision, MIT Sea Grant), es esperable un sesgo hacia las especies, condiciones de iluminación y calidades de agua representadas en esos conjuntos.
- Riesgo de falsos positivos y falsos negativos en condiciones no representadas: turbidez, baja visibilidad, oclusiones parciales o especies morfológicamente atípicas.
- No hay información sobre resolución de entrada, umbrales de confianza recomendados ni métricas de precisión/recall, lo que dificulta calibrar el modelo para producción.
- El modelo no procesa texto ni lenguaje; no debe confundirse con un modelo de lenguaje pese a la nomenclatura del repositorio.
- Para uso en producción se recomienda validación sobre un conjunto propio y revisión humana de las detecciones, especialmente en aplicaciones con consecuencias regulatorias o de gestión de ecosistemas.

## Enlaces

- Hugging Face: https://huggingface.co/Addax-Data-Science/CFD-MEDIUM-1-0
- AddaxAI: https://addaxdatascience.com/addaxai/
- Addax Data Science: https://addaxdatascience.com/
- Repositorio Community Fish Detector: https://github.com/filippovarini/community-fish-detector
- Citación del proyecto original: https://github.com/filippovarini/community-fish-detector#citing-this-work
- Licencia del proyecto original: https://github.com/filippovarini/community-fish-detector
- LILA BC (distribuidor de datasets de fauna): no disponible en la información proporcionada
