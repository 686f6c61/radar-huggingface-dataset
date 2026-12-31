# de-Medeiros-insect-lab/mothwingmasker

## Resumen

mothwingmasker es un modelo de segmentación de instancias basado en RF-DETR Seg Large, desarrollado por el Field Museum (de-Medeiros-insect-lab), especializado en polillas montadas en alfiler. A partir de fotografías dorsales, delimita y separa el cuerpo, la cabeza, las alas anteriores, las alas posteriores y el alfiler, eliminando el fondo. Funciona tanto con especímenes extendidos como plegados. El modelo resuelve un problema concreto de digitalización de colecciones entomológicas: obtener máscaras por pieza anatómica de forma automática para medir y analizar alas sin anotación manual.

La versión publicada es la 6 (30 de junio de 2026). Se entrenó con 245 imágenes anotadas de polillas de las familias Crambidae, Erebidae, Noctuidae y Tineidae, procedentes de una colección del centro de Ohio (2023-2024), fotografiadas con el sistema GigaMacro Magnify2 del FMNH. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0, con el conjunto de imágenes y anotaciones asociado publicado en Roboflow Universe bajo CC BY 4.0.

Su relevancia práctica reside en que cubre una tarea de nicho con métricas publicadas muy altas (mAP@50 de 97,6 % en el conjunto de test) y un flujo de uso reproducible mediante la librería rfdetr, integrable en pipelines de digitalización masiva de colecciones. El modelo está pensado para lotes controlados (una polilla por imagen, fondo ya eliminado), no para escenas naturales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Seg Large (DETR con backbone y cabecera de segmentación) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por imagen; entrada redimensionada a 850 x 850) |
| Tipos de cuantización | no disponible (pesos .pt; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (modelo); CC BY 4.0 (imágenes y anotaciones en Roboflow) |
| Formato de pesos | PyTorch (.pt), archivo `mothwingmasker_v6.pt` |
| Clases | 5: body (1), forewing (2), head (3), hindwing (4), pin (5) |
| Pipeline HF | image-segmentation |
| Librería | rfdetr |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Seg Large, una arquitectura de detección y segmentación basada en transformer (familia DETR), aquí configurada con `num_classes=5` y una cabecera que produce una máscara por detección. La inferencia devuelve `class_id`, `mask` y cajas por instancia, con un umbral de confianza recomendado de 0,44 en el ejemplo de la model card.

Los datos de entrenamiento son 245 imágenes de polillas anotadas: 172 de entrenamiento (que pasan a 860 tras la aumentación), 47 de validación y 26 de test. Todas las imágenes se redimensionan para encajar en 850 x 850 con relleno blanco, y se aumentan cinco veces por imagen con rotaciones de 90°, rotación de ±25°, cizalladura de ±10°, matiz de ±15°, saturación de ±25°, brillo de ±10 % y exposición de ±10 %. Las imágenes se generaron con la herramienta DrawerDissect, descrita en Postema et al. (PeerJ 2026). No hay indicaciones de refinement por RLHF/DPO ni de fases adicionales de reentrenamiento en la model card.

## Capacidades

- Segmentación de instancias por pieza anatómica: distingue cuerpo, cabeza, ala anterior, ala posterior y alfiler en una misma polilla.
- Eliminación del fondo en la máscara resultante, con recorte del espécimen.
- Funciona con especímenes extendidos y plegados (así lo declara la model card).
- Devuelve una máscara, un `class_id` y una detección independiente por instancia, apto para medición de alas.
- Procesamiento orientado a lotes de imágenes de colección (scripts de recorte y medición en el repositorio mothmasker-plus).
- No es un modelo multimodal: no genera texto, no hace función/tool calling, no razona y no soporta agentes.
- No tiene capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Digitalización de colecciones entomológicas: procesar lotes de fotografías de cajas de polillas, segmentando cada pieza anatómica y separando el fondo para generar recortes estandarizados y máscaras reutilizables en catálogos digitales.
- Medición morfológica de alas: a partir de las máscaras de forewing e hindwing, calcular longitud, anchura, área y proporciones para estudios de variación o fenotipificación; el repositorio mothmasker-plus incluye scripts de recorte y medición.
- Análisis de homogenización fenotípica urbana: el propio grupo desarrollador lo utiliza para comparar patrones de las alas entre comunidades de polillas urbanas (estudio en preparación), por lo que sirve como base reproducible para análisis de rasgo y color.
- Extracción de especímenes para entrenamiento de modelos posteriores: generar máscaras limpias de cuerpo y alas que alimenten clasificadores de especie o identificadores de patrones, reduciendo el ruido del fondo y del alfiler.
- Control de calidad en escaneos de museo: detectar automáticamente la posición del alfiler y la orientación de las alas, marcando especímenes mal extendidos o con oclusiones para revisión manual.
- Automatización de pipelines de imagen: integrar la inferencia (rfdetr + supervision) en scripts por lotes sobre carpetas de imágenes, produciendo recortes normalizados 850 x 850 compatibles con el resto del flujo de digitalización.
- Generación de datasets etiquetados: usar las salidas para preanotar nuevas imágenes y agilizar el etiquetado humano en campañas de ampliación del corpus.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (26 imágenes), según Roboflow (Industry Standard):

| Métrica | Valor |
|---|---|
| mAP@50 | 97,6 % |
| Precision | 96,2 % |
| Recall | 97,0 % |
| F1 | 96,5 % |

No se han publicado resultados de benchmarks frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card no aporta cifras; el repositorio pesa 0,1 GB, pero los pesos del archivo `mothwingmasker_v6.pt` no se detallan.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible; no se documenta. El backend RF-DETR con entrada de 850 x 850 suele necesitar GPU dedicada en la práctica, pero el dato no está publicado.
- Opciones de despliegue: librería `rfdetr` (con `RFDETRSegLarge`) y visualización/postproceso con `supervision`; dependencias versionadas torch 2.12.1, torchvision 0.27.1 y transformers 5.12.1. No se documenta disponibilidad de GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.
- Scripts auxiliares de recorte y medición en el repositorio mothmasker-plus.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| mothwingmasker (v6) | Segmentación de instancias en polillas | no disponible | 850 x 850 px | mAP@50 97,6 % (test, 26 imgs) | Apache 2.0 |
| RF-DETR Seg Large (base sin ajuste) | Segmentación genérica de objetos | no disponible | no disponible | no disponible | no disponible |
| Modelos comparables de segmentación animal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas publicadas con otros modelos de segmentación de insectos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo geográfico y de colección: entrenado solo con polillas del centro de Ohio (2023-2024), recolectadas por Lucy D. Guarnieri. El rendimiento fuera de esa colección y de esas familias (Crambidae, Erebidae, Noctuidae, Tineidae) no está validado.
- Sesgo de captura: todas las imágenes se tomaron con el sistema GigaMacro Magnify2 del FMNH y por un conjunto reducido de fotógrafos; cambios de iluminación, fondo o cámara pueden degradar el resultado.
- Restricción de entrada: espera una sola polilla por imagen y con el fondo ya eliminado. No está diseñado para escenas naturales ni para múltiples especímenes.
- Conjunto de test muy pequeño (26 imágenes), por lo que las métricas tienen márgenes de confianza amplios.
- Riesgo de alucinación de máscaras: al ser un detector, podría generar detecciones espurias de alas o alfiler en especímenes deformes; se recomienda aplicar el umbral de confianza y revisión muestral.
- Umbral recomendado de 0,44 en el ejemplo; no se publica una curva de precisión-recall para otras configuraciones.
- Licencia del modelo Apache 2.0, permisiva para uso comercial; las imágenes y anotaciones en Roboflow Universe están bajo CC BY 4.0 y exigen atribución al Field Museum.
- Dependencias fijadas (torch 2.12.1, torchvision 0.27.1, transformers 5.12.1, rfdetr 1.8.3, supervision 0.29.1): mezclar versiones puede romper la carga de pesos.
- No se documentan cuantizaciones ni formatos portables para inferencia en CPU o dispositivos de borde.

## Enlaces

- Hugging Face: https://huggingface.co/de-Medeiros-insect-lab/mothwingmasker
- Repositorio de código (mothmasker-plus): https://github.com/EGPostema/mothmasker-plus
- Dataset en Roboflow Universe: https://universe.roboflow.com/field-museum/mothwingmasker
- Herramienta de imágenes de entrenamiento (DrawerDissect): https://github.com/EGPostema/DrawerDissect
- Paper DrawerDissect (PeerJ): https://doi.org/10.7717/peerj.21794
- Cita del estudio en preparación: Guarnieri, L.D., Postema, E.G., Eisel, T., de Medeiros, B.A.S., Gardiner, M.M. "Darker and more richly patterned: evidence for phenotypic homogenization in urban moth communities". In prep. DOI TBD.
