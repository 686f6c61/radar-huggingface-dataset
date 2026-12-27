# lei-qi-233/MicroG-4M-models

## Resumen

MicroG-4M Models es un conjunto de 12 modelos de reconocimiento de acciones humanas (HAR) entrenados específicamente para vídeo en entornos de microgravedad, publicado por el autor `lei-qi-233` junto con un artículo aceptado en ICLR 2026 (arXiv:2506.02845). El problema que aborda es la brecha existente en modelos de visión por computador capaces de interpretar actividades humanas cuando no hay gravedad: los modelos convencionales preentrenados en Kinetics-400 degradan su rendimiento al aplicarse a grabaciones de misiones espaciales reales y simulaciones cinematográficas, donde la biomecánica del movimiento cambia por completo.

El repositorio no contiene un único modelo, sino una familia de arquitecturas clásicas de vídeo —C2D, I3D, SlowOnly, SlowFast, MViTv1, MViTv2 y X3D— con backbones ResNet-50, MViT-B, MViTv2-S y X3D-S/L, que van desde 2,02 M hasta 36,34 M de parámetros. Todas se preentrenan en Kinetics-400 y se ajustan sobre MicroG-4M, un benchmark compuesto por 4.759 clips de tres segundos y 50 categorías de acción.

Su relevancia actual es doble: por un lado, es el primer benchmark y paquete de pesos publicado de forma abierta para reconocimiento de acciones en microgravedad con evaluaciones estandarizadas (mAP, F1, Recall, AUROC); por otro, la licencia CC-BY-4.0 y el tamaño reducido de los pesos (repositorio de 2,9 GB) facilitan su reproducción y su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convolucional 3D y transformers de vídeo (C2D, I3D, SlowOnly, SlowFast, MViTv1, MViTv2, X3D) sobre backbones ResNet-50, MViT-B, MViTv2-S, X3D-S y X3D-L |
| Parametros totales | Entre 2,02 M (X3D-S) y 36,34 M (MViTv1-B-CONV); el resto entre 23,61 M y 34,68 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana temporal fija por configuración: ``TC`` de 8×8, 4×16, 16×4, 13×6 y 16×5 (frames × tasa de muestreo), sobre clips de 3 segundos |
| Tipos de cuantizacion | No disponible; los pesos publicados son ``.pkl`` de PyTorch en precisión nativa |
| Idiomas soportados | Inglés (etiquetas de las 50 categorías de acción) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ``.pkl`` de PyTorch (12 ficheros en ``models/har/``) |

## Arquitectura y entrenamiento

El paquete reúne doce configuraciones de reconocimiento de acciones. La rama convolucional incluye C2D (8×8, ResNet-50, 23,61 M), C2D con capa NLN (30,97 M), I3D (8×8, 27,33 M), I3D con capa NLN (34,68 M), SlowOnly en dos configuraciones temporales (8×8 y 4×16, ambas de 31,74 M) y SlowFast (8×8 y 4×16, ambas de 33,76 M). La rama basada en transformers de vídeo incluye MViTv1 (16×4, backbone B-CONV, 36,34 M), MViTv2 (16×4, backbone S, 34,27 M), X3D-S (13×6, 2,02 M) y X3D-L (16×5, 4,37 M). Las variantes NLN añaden una capa *non-local* sobre la salida de la etapa convolucional para modelar dependencias espacio-temporales de largo alcance.

Todas las variantes se inicializan con pesos preentrenados en Kinetics-400 y se ajustan de forma supervisada sobre MicroG-4M, que combina grabaciones reales de misiones espaciales con simulaciones cinematográficas y cubre 50 categorías de acción. El entrenamiento se realizó con una versión modificada de PySlowFast mantenida por los autores (``PySlowFast_for_HAR``) y los ficheros de configuración están publicados en el repositorio bajo ``configs/AVA/HAR``. No se documenta en la información disponible el uso de RLHF, DPO ni datos de entrenamiento adicionales al propio MicroG-4M. La evaluación emplea mAP a IoU = 0,5 y métricas macro-promediadas por clase (F1, Recall y AUROC).

## Capacidades

- Clasificación de acciones humanas en vídeo (50 categorías, clips de 3 segundos) con salida de etiqueta y puntuación por clase.
- Detección espacio-temporal con métrica mAP a IoU = 0,5, compatible con el formato de evaluación de AVA.
- Reconocimiento robusto en escenarios de microgravedad, donde la orientación, la flotación y la ausencia de apoyo cambian la cinemática de las acciones.
- Modelado de interacciones no locales mediante las variantes NLN de C2D e I3D.
- Segmentación temporal de acciones mediante las configuraciones rápidas y lentas de SlowOnly y SlowFast.
- Cálculo de métricas de detección por clase: mAP, F1-score, Recall y AUROC.
- No soporta tool calling, agentes, generación de texto, matemáticas ni capacidades multimodales (visión-lenguaje): es un modelo puramente de clasificación de vídeo.
- Sin capacidades multilingües: el vocabulario de salida son las 50 etiquetas en inglés del dataset.

## Casos de uso

- Monitorización de actividades de tripulación en estaciones espaciales: los modelos I3D NLN y I3D alcanzan los mejores valores de mAP (47,12 % y 46,41 %) sobre MicroG-4M, por lo que son los candidatos naturales para clasificar acciones como maniobras de traslado, uso de herramientas o tareas de mantenimiento sobre grabaciones de 3 segundos.
- Detección de eventos anómalos en vídeo orbital: con AUROC entre 83,49 % y 89,40 % en la mayoría de variantes, los modelos permiten construir un sistema de alerta temprana para caídas, colisiones o manipulaciones incorrectas de equipos.
- Análisis post-misión y etiquetado automático de archivo audiovisual: el conjunto de 12 modelos con distintas configuraciones temporales permite procesar lotes de grabaciones históricas y generar metadatos de acción de forma masiva sin GPU dedicada.
- Investigación en ergonomía y biomecánica espacial: las etiquetas por clase y las métricas por acción permiten cuantificar la frecuencia y duración de cada actividad de la tripulación, útil para estudios de carga de trabajo.
- Entrenamiento y validación de sistemas robóticos asistenciales: un brazo robótico puede consultar el estado de la acción en curso (por ejemplo, si un astronauta está agarrando una herramienta) usando el modelo como módulo de percepción a baja frecuencia.
- Validación de simuladores y material de formación: al mezclar MicroG-4M datos reales y simulaciones cinematográficas, estos modelos pueden usarse para comprobar si una animación sintética se clasifica igual que la acción real equivalente.
- Reproducción y comparación de métodos: las 12 configuraciones sirven como línea base reproducible para investigadores que quieran medir mejoras de nuevas arquitecturas sobre una tarea espacial concreta.

## Benchmarks y rendimiento

Resultados en el conjunto de test de MicroG-4M, preentrenados en Kinetics-400 y ajustados sobre MicroG-4M. ``TC`` es la configuración temporal (longitud de frame × tasa de muestreo). mAP medida a IoU = 0,5; todas las métricas son macro-promediadas por clase.

| Arch | TC | Backbone | #Params (M) | mAP (%) | F1-score (%) | Recall (%) | AUROC (%) |
|---|---|---|---:|---:|---:|---:|---:|
| C2D | 8×8 | R50 | 23,61 | 29,51 | 8,09 | 6,58 | 83,49 |
| C2D NLN | 8×8 | R50 | 30,97 | 44,64 | 28,30 | 24,86 | 89,40 |
| I3D | 8×8 | R50 | 27,33 | 46,41 | 26,37 | 22,25 | 88,79 |
| I3D NLN | 8×8 | R50 | 34,68 | 47,12 | 28,07 | 24,65 | 88,52 |
| Slow | 8×8 | R50 | 31,74 | 45,19 | 26,13 | 22,77 | 88,49 |
| Slow | 4×16 | R50 | 31,74 | 46,37 | 28,72 | 25,38 | 88,30 |
| SlowFast | 8×8 | R50 | 33,76 | 43,02 | 22,63 | 18,98 | 88,51 |
| SlowFast | 4×16 | R50 | 33,76 | 42,09 | 23,69 | 20,18 | 87,54 |
| MViTv1 | 16×4 | B-CONV | 36,34 | 12,86 | 5,54 | 4,66 | 74,63 |
| MViTv2 | 16×4 | S | 34,27 | 15,14 | 8,16 | 7,17 | 78,61 |
| X3D | 13×6 | S | 2,02 | 14,07 | 5,77 | 4,52 | 78,23 |
| X3D | 16×5 | L | 4,37 | 18,70 | 9,15 | 7,47 | 78,27 |

La mejor configuración en mAP es I3D NLN (47,12 %), seguida de I3D (46,41 %) y SlowOnly 4×16 (46,37 %). La mejor AUROC corresponde a C2D NLN (89,40 %). Las arquitecturas transformer de vídeo (MViTv1, MViTv2) y X3D quedan muy por debajo en mAP (entre 12,86 % y 18,70 %), aunque mantienen AUROC entre 74,63 % y 78,61 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada en la información disponible. Con 2,02 M a 36,34 M de parámetros, los pesos en precisión nativa ocupan aproximadamente entre 8 MB y 145 MB, a los que se suma la memoria de las activaciones de vídeo, que depende del número de frames por clip (8, 16 o 32 según ``TC``) y de la resolución de entrada.
- GPU recomendadas: no disponibles. El rango de parámetros es compatible con GPU de consumo, pero los requisitos exactos de memoria de activaciones no están documentados.
- Cabe en GPU de consumo: previsiblemente sí para todas las variantes, incluidas X3D-S y X3D-L por tamaño de parámetros; sin confirmación explícita en la documentación disponible.
- Opciones de despliegue: PySlowFast (versión modificada ``PySlowFast_for_HAR``), que es el entorno con el que se entrenaron y evaluaron. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Rendimiento en MicroG-4M | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| I3D NLN (este repo) | Conv 3D + NLN | 34,68 M | 8×8, clip de 3 s | mAP 47,12 %, AUROC 88,52 % | CC-BY-4.0 | Hugging Face, pesos ``.pkl`` |
| SlowOnly 4×16 (este repo) | Conv 3D | 31,74 M | 4×16, clip de 3 s | mAP 46,37 %, AUROC 88,30 % | CC-BY-4.0 | Hugging Face, pesos ``.pkl`` |
| X3D-S (este repo) | Conv 3D eficiente | 2,02 M | 13×6, clip de 3 s | mAP 14,07 %, AUROC 78,23 % | CC-BY-4.0 | Hugging Face, pesos ``.pkl`` |
| MViTv2-S (este repo) | Transformer de vídeo | 34,27 M | 16×4, clip de 3 s | mAP 15,14 %, AUROC 78,61 % | CC-BY-4.0 | Hugging Face, pesos ``.pkl`` |
| Otras alternativas de HAR en microgravedad | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha proporcionado información sobre modelos externos comparables en reconocimiento de acciones en microgravedad. La comparación realizable se limita a las 12 configuraciones incluidas en este mismo repositorio.

## Limitaciones y advertencias

- Rendimiento moderado en mAP: incluso la mejor variante alcanza un 47,12 % de mAP a IoU = 0,5 y un F1-score de 28,07 %, lo que indica una detección espacio-temporal aún lejos de ser fiable para aplicaciones críticas.
- Fuerte brecha entre familias: las arquitecturas transformer de vídeo y X3D obtienen mAP por debajo del 19 %, muy inferiores a las convolucionales 3D (I3D, SlowOnly). Elegir la arquitectura equivocada degrada el resultado drásticamente.
- Cobertura limitada a 50 categorías de acción y clips de 3 segundos: no es un modelo generalista de vídeo y no puede aplicarse sin ajuste a categorías o duraciones distintas.
- Sesgo de dominio: el ajuste se realiza sobre MicroG-4M, que mezcla grabaciones reales y simulaciones cinematográficas; el comportamiento sobre vídeo en gravedad normal no está evaluado en la información disponible.
- Sesgos de datos no documentados: no se describe la composición demográfica de la tripulación ni el equilibrio de las 50 clases.
- Riesgo de alucinación en el sentido de falsos positivos: con Recall entre 4,52 % y 25,38 % en la mayoría de variantes, el modelo tiende a omitir acciones más que a inventarlas, pero sigue sin garantías de precisión en producción.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial y modificación, pero exige atribución y la inclusión de la licencia en redistribuciones; conviene revisar las condiciones de las datasets ``LEI-QI-233/MicroG-4M`` y ``LEI-QI-233/MicroG-HAR-train-ready`` para los datos subyacentes.
- Formato de pesos ``.pkl``: aunque la extensión es ``.pkl``, el contenido son pesos de PyTorch cargados por PySlowFast; el fichero puede deserializarse con ``pickle``, por lo que se recomienda aplicar las precauciones de seguridad habituales al cargar pesos de terceros.
- Repositorio con un número muy bajo de descargas y likes (0 descargas, 1 like en el momento de la consulta): no existe aún validación externa de la comunidad sobre la reproducibilidad del ajuste.
- Idioma único: las etiquetas están en inglés y no hay versión multilingüe del conjunto de categorías.

## Enlaces

- Repositorio de modelos en Hugging Face: https://huggingface.co/lei-qi-233/MicroG-4M-models
- Dataset MicroG-4M: https://huggingface.co/datasets/lei-qi-233/MicroG-4M
- Dataset MicroG-HAR-train-ready: https://huggingface.co/datasets/lei-qi-233/MicroG-HAR-train-ready
- Artículo en arXiv: https://arxiv.org/abs/2506.02845
- Código en GitHub (incluye ``PySlowFast_for_HAR`` y las configuraciones ``configs/AVA/HAR``): https://github.com/lei-qi-233/MicroG-4M
- Página de ICLR 2026: https://iclr.cc/virtual/2026/poster/10008098
