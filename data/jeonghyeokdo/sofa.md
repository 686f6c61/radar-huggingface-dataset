# JeonghyeokDo/SOfA

## Resumen

SOfA (Skeleton One for All) es un modelo fundacional para el aprendizaje de representaciones de esqueletos humanos, desarrollado por JeonghyeokDo, Yun Chen y Munchurl Kim (KAIST-VICLab). La versión publicada en Hugging Face es SOfA-L, el encoder de mayor tamaño de un trabajo presentado en ICLR 2027 titulado "One for All: Generalist Foundation Model for Cross-Sensor Skeleton Representation Learning".

El problema que resuelve es la heterogeneidad entre sensores de captura de movimiento: un mismo encoder procesa esqueletos con distinto número y orden de articulaciones (Kinect v2 con 25, Kinect v1 con 20, Florence y SBU con 15) mediante Canonical Joint Slots, que agrupan las articulaciones disponibles en un número fijo de tokens, y Semantic Joint Embedding, que identifica cada articulación a partir del embedding de texto de su nombre.

Es relevante porque unifica en un único modelo la extracción de características para reconocimiento de acciones y análisis de movimiento humano entre sensores distintos, reduciendo la necesidad de entrenar encoders específicos por dispositivo. SOfA-L es un ViT de 24 capas con dimensión 1024, 16 cabezas y 303,56 millones de parámetros, preentrenado de forma autosupervisada sin etiquetas de acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo ViT (24 capas, D = 1024, 16 cabezas) con Canonical Joint Slots y Semantic Joint Embedding |
| Parametros totales | 303,56 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de entrada de ejemplo: T = 64 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo no lingüístico; usa embeddings de texto de nombres de articulaciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), fp32, 1,21 GB |

## Arquitectura y entrenamiento

SOfA-L es un encoder de tipo Vision Transformer adaptado a coordenadas de esqueleto. La entrada son trayectorias de articulaciones con forma [B, T, J, 3] en metros, con el eje y hacia arriba y las caderas del primer fotograma en el origen. El modelo aplica dos mecanismos propietarios: Canonical Joint Slots, que recoge las articulaciones disponibles en un número fijo de tokens (en el ejemplo, 8 slots de 5 articulaciones), y Semantic Joint Embedding, que asigna a cada articulación el embedding de texto de su nombre, lo que permite procesar layouts arbitrarios de esqueleto, no solo los cuatro sensores predefinidos.

El preentrenamiento fue autosupervisado, sin etiquetas de acción, durante 200 épocas (375.000 iteraciones con batch size 1024). El único dato de NTU empleado fueron las secuencias X-Sub ∩ X-Set de NTU-120; SBU-Inter y Florence quedaron excluidas del preentrenamiento. La model card advierte de que se usó una versión anterior del código del repositorio, con algunos ajustes distintos respecto a la versión publicada actualmente. No se detalla la función de pérdida ni si hubo RLHF/DPO (no aplica a un modelo de representaciones).

## Capacidades

- Extracción de características de secuencias de esqueletos humanos.
- Reconocimiento de acciones basado en esqueleto (skeleton action recognition) mediante evaluación lineal.
- Procesamiento unificado de múltiples sensores y layouts de articulaciones: kinect_v2 (25), kinect_v1 (20), florence (15) y sbu (15).
- Soporte de layouts personalizados a través de los nombres de las articulaciones.
- Representaciones del class token (w_cls) y de los slots canónicos (w_c) combinables en un readout de 2048 dimensiones.
- Aprendizaje autosupervisado, sin depender de etiquetas de acción.
- Generación de texto, código, matemáticas, visión general, tool calling, agentes y capacidades multilingües: no disponibles (modelo especializado en esqueletos).

## Casos de uso

- Reconocimiento de acciones en vídeo de vigilancia: usar el encoder como extractor de características y entrenar un clasificador lineal para acciones como caminar, sentarse o caerse, aprovechando que el modelo procesa directamente coordenadas de articulaciones de Kinect v2.
- Rehabilitación y análisis clínico del movimiento: alimentar el encoder con secuencias de Florence para cuantificar patrones de movimiento; la ventana de 64 fotogramas del ejemplo permite capturar acciones completas.
- Monitorización de personas mayores en el hogar: integrar el encoder con sensores Kinect v1 y v2 en un mismo despliegue, ya que un solo modelo cubre ambos layouts sin reentrenar.
- Investigación en representación de movimiento: usar los embeddings w_cls y el readout de 2048 dimensiones como features congeladas para sondas lineales o para comparar modelos autosupervisados.
- Anonimización y privacidad: al trabajar con esqueletos en lugar de vídeo RGB, se pueden construir pipelines de análisis de actividad sin almacenar imágenes de personas.
- Multi-sensor en un mismo corpus: combinar datos de SBU y NTU-120 en un pipeline de etiquetado automático, aprovechando que el modelo unifica layouts de 15 a 25 articulaciones.
- Prototipado de detección de eventos anómalos: extraer características frame a frame o por secuencia y entrenar clasificadores binarios de anomalías sobre el readout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos fp32 ocupan 1,21 GB, por lo que la memoria mínima ronda los 2-3 GB con activaciones para batches pequeños, aunque no se publican cifras oficiales.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con 4 GB o más de VRAM debería ser suficiente en fp32, y menos en fp16/bf16.
- Cabe en GPU de consumo (por ejemplo, RTX 3060/4060 en adelante) con pesos en fp32; no se confirma ni descarta en el material publicado.
- Opciones de despliegue: el modelo se ejecuta con el código del repositorio de GitHub (PyTorch). vLLM, llama.cpp, Ollama o TGI no son aplicables ni están soportados para un encoder de esqueletos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOfA-L | 303,56 M | no disponible | no disponible | Apache 2.0 | Hugging Face + GitHub (KAIST-VICLab) |
| SOfA (variante pequeña) | no disponible | no disponible | no disponible | Apache 2.0 (según el proyecto) | no disponible |
| Alternativas de skeleton action recognition (PoseC3D, CTR-GCN, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de otros modelos en la información proporcionada; la comparación se limita a señalar que SOfA-L es la variante grande de la familia SOfA.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con NTU-120 (X-Sub ∩ X-Set), puede heredar los sesgos demográficos y de captura de ese dataset.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero los embeddings pueden sobreajustarse a los sensores vistos en preentrenamiento.
- Limitaciones de contexto o idioma: no disponible; el ejemplo usa T = 64 fotogramas y layouts de 15-25 articulaciones, y no se documenta el comportamiento con secuencias más largas.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificación; hay que mantener avisos de atribución.
- El preentrenamiento usó una versión anterior del código del repositorio, con ajustes distintos a la versión publicada; la reproducibilidad exacta no está garantizada.
- Solo se ha liberado el encoder SOfA-L; no se publican cabezas de clasificación ni el modelo pequeño.
- Los datos no incluyen código de ejemplo para layouts personalizados (remiten al README de GitHub).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: aún no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/JeonghyeokDo/SOfA
- arXiv: https://arxiv.org/abs/2609.07078
- OpenReview (ICLR 2027): https://openreview.net/forum?id=ZWMESywrna
- Código: https://github.com/KAIST-VICLab/SOfA
- Página del proyecto: https://kaist-viclab.github.io/SOfA_site/
