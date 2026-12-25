# mfazrinizar/CoRef-DETR

## Resumen

CoRef-DETR es un sistema de segmentación de instancias para imágenes subacuáticas desarrollado por mfazrinizar. Predice, para cada objeto detectado, una máscara de instancia, una categoría y una puntuación de confianza. Se distribuye en dos variantes: CoRef-DETR, que aplica atención global sobre una entrada de 384 píxeles y decodifica las máscaras a 576 píxeles, y CoRef-DETR-HR, que trabaja a 576 píxeles en todo el pipeline.

El sistema combina tres componentes: un detector basado en DETR, un refinador de fronteras denominado PBR y un módulo CPC (probe lineal sobre características de DINOv2-B) que revisa las predicciones de categoría. El repositorio de Hugging Face ocupa 12,6 GB e incluye 58 archivos de pesos que cubren cinco protocolos de datos (UIIS, UIIS10K, USIS10K, USIS10K multi-clase y USIS16K), una variante con validación retenida de UIIS, modelos base (RF-DETR-Seg) y modelos de comparación reentrenados (WaterMask, Clarity-Former, DiveSeg).

Es relevante porque aborda la segmentación de instancias en un dominio con condiciones adversas (baja visibilidad, distorsión de color, atenuación de la luz) y porque publica un protocolo de validación retenida para UIIS, además de los pesos de los modelos de comparación, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector tipo DETR con atención global, refinador de fronteras PBR y probe lineal CPC sobre DINOv2-B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Resolución de entrada | 384 px (CoRef-DETR); 576 px (CoRef-DETR-HR) |
| Resolución de máscara | 576 px (CoRef-DETR); 576 px (CoRef-DETR-HR) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión sin texto) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth), probes en .npz, hashes SHA256 |
| Tarea (pipeline) | image-segmentation |
| Tamano del repositorio | 12,6 GB (58 archivos de pesos) |
| Protocolos soportados | uiis, uiis10k, usis10k, usis10k_multi, usis16k |

## Arquitectura y entrenamiento

CoRef-DETR se compone de tres módulos encadenados. El detector es una variante de DETR que aplica atención global sobre la imagen de entrada y produce, por objeto, una máscara de instancia, una categoría y una confianza. El refinador PBR (boundary refiner) ajusta los bordes de las máscaras predichas. El módulo CPC (category probe) es un clasificador lineal entrenado sobre características extraídas por DINOv2-B a partir de recortes de los objetos detectados; se usa opcionalmente para revisar la categoría asignada por el detector.

Se distribuyen cinco detectores con sus pesos PBR correspondientes por protocolo (UIIS, UIIS10K, USIS10K, USIS10K multi-clase y USIS16K), más una variante de UIIS con validación retenida. En esta última, 394 de las 3.937 imágenes de entrenamiento se reservan para validación y las 3.543 restantes se usan para entrenar, evaluando sobre las mismas 691 imágenes de test que el protocolo publicado. El protocolo `usis10k` es agnóstico de clase (una sola categoría) y no emplea CPC. El número de tokens de entrenamiento, la composición exacta de los datasets y si hubo etapas de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Segmentación de instancias en imágenes subacuáticas: máscara, categoría y confianza por objeto.
- Refinamiento de fronteras de máscara mediante el módulo PBR.
- Revisión opcional de la categoría predicha mediante el probe lineal CPC sobre DINOv2-B.
- Soporte de dos regímenes de resolución: 384 px de entrada con máscaras a 576 px (CoRef-DETR) y 576 px en todo el pipeline (CoRef-DETR-HR).
- Salida en formato COCO mediante la CLI `coref-detr-predict`.
- Cobertura de cinco protocolos de datos subacuáticos, incluido un protocolo agnóstico de clase.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Monitorización de biodiversidad marina: el modelo segmenta instancias individuales de fauna y flora en imágenes de censos subacuáticos, lo que permite contar y clasificar organismos a partir de las máscaras y categorías generadas en formato COCO.
- Inspección de infraestructura sumergida: detección y segmentación de corrosión, fisuras o incrustaciones en estructuras como pilotes, cascos o tuberías, usando la variante HR para preservar detalle en objetos pequeños.
- Robótica submarina y vehículos autónomos: integración de las máscaras de instancia en pipelines de percepción para evitar obstáculos o manipular objetos, aprovechando la salida estructurada por objeto con confianza.
- Análisis de arrecifes y hábitats: cuantificación de cobertura y distribución de especies a partir de segmentaciones por instancia, con la opción de activar CPC para mejorar la clasificación cuando el detector confunde categorías visualmente similares.
- Investigación reproducible en visión subacuática: uso de los checkpoints de validación retenida de UIIS y de los modelos de comparación reentrenados (WaterMask, Clarity-Former, DiveSeg) para replicar experimentos y comparar métodos bajo el mismo protocolo.
- Procesamiento por lotes de archivos de vídeo o campañas fotográficas: la CLI acepta imágenes individuales y escribe predicciones COCO, lo que permite encadenarla en scripts para procesar conjuntos grandes de capturas.
- Evaluación de calidad de imagen subacuática: las máscaras y confianzas por objeto sirven como señal auxiliar para filtrar capturas con detecciones poco fiables antes de análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio completo ocupa 12,6 GB, pero cada ejecución carga únicamente un detector, su refinador PBR y, opcionalmente, el probe CPC y el codificador DINOv2-B.
- GPU recomendadas: no disponible. El modelo es de visión con entradas de 384 o 576 píxeles y un backbone DETR más DINOv2-B, por lo que se espera que quepa en GPU de consumo, aunque no hay cifras publicadas que lo confirmen.
- Cabe en GPU de consumo: no disponible de forma explícita.
- Opciones de despliegue: paquete `coref-detr` con la CLI `coref-detr-predict` y descarga de pesos mediante la CLI de Hugging Face (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoRef-DETR | Detector DETR + refinador PBR + probe CPC | 384 px entrada / 576 px máscara | no disponible | Hugging Face (mfazrinizar/CoRef-DETR) |
| CoRef-DETR-HR | Igual que CoRef-DETR | 576 px en todo el pipeline | no disponible | Hugging Face (mfazrinizar/CoRef-DETR) |
| RF-DETR-Seg (baseline) | Detector DETR de segmentación | 384 px | no disponible | Incluido en el repositorio (carpeta Baseline) |
| WaterMask | Segmentación subacuática | no disponible | no disponible | Reentrenado en el repositorio; enlace al release original |
| Clarity-Former | Segmentación subacuática | no disponible | no disponible | Reentrenado en el repositorio; enlace al release original |
| DiveSeg | Segmentación subacuática | no disponible | no disponible | Reentrenado en el repositorio; enlace al release original |

Los datos de parámetros, contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo ni de los pesos, por lo que el uso comercial no puede asumirse sin consultar al autor.
- Dominio restringido: el modelo está entrenado para imágenes subacuáticas; su comportamiento fuera de ese dominio no está documentado.
- Dependencia de checkpoints por protocolo: el detector, el refinador PBR y el probe CPC deben coincidir con el protocolo seleccionado; mezclarlos produce resultados no válidos.
- El protocolo publicado de UIIS selecciona checkpoints sobre las mismas 691 imágenes de test, lo que puede sobreestimar el rendimiento; para una evaluación más fiable debe usarse la variante con validación retenida.
- El módulo CPC requiere descargar DINOv2-B en el primer uso, lo que añade una dependencia externa y un paso de red.
- Riesgo de alucinación en el sentido de detecciones espurias o categorías incorrectas: no hay métricas publicadas de precisión ni de falsos positivos en la información disponible.
- Los archivos publicados contienen solo pesos de inferencia; reanudar el entrenamiento requiere estado de optimizador y de entrenamiento que no se distribuye.
- No se dispone de información sobre sesgos, rendimiento por idioma (no aplica) ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/mfazrinizar/CoRef-DETR
- Código fuente e instalación: https://github.com/mfazrinizar/CoRef-DETR
- Hashes de checkpoints: https://huggingface.co/mfazrinizar/CoRef-DETR/blob/main/SHA256SUMS
- Hashes de UIIS retenido: https://huggingface.co/mfazrinizar/CoRef-DETR/blob/main/Held-out-UIIS/SHA256SUMS
- Carpeta CoRef-DETR: https://huggingface.co/mfazrinizar/CoRef-DETR/tree/main/CoRef-DETR
- Carpeta CoRef-DETR-HR: https://huggingface.co/mfazrinizar/CoRef-DETR/tree/main/CoRef-DETR-HR
- Carpeta CPC: https://huggingface.co/mfazrinizar/CoRef-DETR/tree/main/CPC
- Carpeta Baseline: https://huggingface.co/mfazrinizar/CoRef-DETR/tree/main/Baseline
- Carpeta Held-out-UIIS: https://huggingface.co/mfazrinizar/CoRef-DETR/tree/main/Held-out-UIIS
- WaterMask (README): https://huggingface.co/mfazrinizar/CoRef-DETR/blob/main/WaterMask/README.txt
- Clarity-Former (README): https://huggingface.co/mfazrinizar/CoRef-DETR/blob/main/Clarity-Former/README.txt
- DiveSeg (README): https://huggingface.co/mfazrinizar/CoRef-DETR/blob/main/DiveSeg/README.txt
- DINOv2-B (encoder de recortes usado por CPC): https://huggingface.co/facebook/dinov2-base/tree/f9e44c814b77203eaa57a6bdbbd535f21ede1415
