# CaiYuanhao/RSN-RTMPose-X

## Resumen

RSN-RTMPose-X es un modelo de estimación de pose 2D multi-persona con enfoque top-down, desarrollado por Yuanhao Cai (CaiYuanhao) y publicado en Hugging Face bajo licencia Apache 2.0. Combina la arquitectura RTMPose-X con los refinadores de paso residual (residual-step refiners) propios de RSN, atención espacial y confianza condicionada por la propuesta de persona. El modelo predice las 17 articulaciones del conjunto COCO a partir del recorte de cada persona detectada previamente.

La relevancia del modelo radica en que integra dos líneas de trabajo consolidadas: RSN, presentado en ECCV 2020 y ganador del COCO Keypoint Challenge 2019, y RTMPose-X, un modelo de pose de alto rendimiento. El resultado es una mejora medible sobre RTMPose-X oficial (79,12 AP frente a 78,82 AP en COCO val2017) a costa de un incremento de latencia por persona (5,401 ms frente a 3,338 ms en una RTX A5000).

El checkpoint ocupa 0,2 GB y se distribuye como fichero `.pth` de PyTorch cargable con `torch.load(..., weights_only=True)`. No es un modelo de lenguaje: es un modelo de visión por computador especializado en keypoint detection, por lo que las métricas, requisitos y casos de uso difieren sustancialmente de los de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RSN + RTMPose-X (top-down, CNN con refinadores de paso residual y atención espacial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 384 × 288 por persona) |
| Tipos de cuantizacion | no disponible (checkpoint en FP32/FP16 para inferencia) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), cargable con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

El modelo sigue un paradigma top-down: un detector de personas (YOLOX-S en el pipeline por defecto) localiza a cada individuo y el modelo de pose estima los 17 keypoints COCO sobre el recorte de 384 × 288 píxeles de cada persona. Sobre la base RTMPose-X se añaden los residual-step refiners de RSN, mecanismos de atención espacial y una predicción de confianza condicionada por la propuesta de persona, lo que permite refinar localizaciones articulares ambiguas.

El entrenamiento se realiza sobre COCO y MPII mediante el script `RTMPose-X/train.py` incluido en el repositorio oficial. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La evaluación reportada emplea las 5.000 imágenes de COCO val2017, 56 propuestas de persona (H56), inferencia con flip y OKS NMS.

## Capacidades

- Estimación de pose 2D multi-persona con 17 keypoints del esqueleto COCO.
- Detección top-down: requiere un detector de personas previo (YOLOX-S en el pipeline de referencia).
- Refinamiento de keypoints mediante residual-step refiners y atención espacial.
- Predicción de confianza por keypoint condicionada por la propuesta de persona.
- Procesamiento de vídeo (MP4) e imágenes (JPG, PNG) con salida anotada.
- Inferencia en FP16 con CUDA Graphs y fusión Conv/BN para reducir latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Análisis deportivo automatizado: el modelo permite extraer el esqueleto de varios atletas por fotograma en vídeo, lo que facilita el cálculo de ángulos articulares y la corrección técnica de gestos en entrenamientos.
- Vigilancia de seguridad y ergonomía en entornos industriales: con un detector de personas previo, se puede monitorizar la postura de operarios y detectar posturas de riesgo o caídas en tiempo real.
- Animación y captura de movimiento sin marcadores: a partir de vídeo monocular se obtienen keypoints 2D que alimentan pipelines de rigging o retargeting hacia personajes 3D.
- Análisis de interacción social y aforo: la combinación con YOLOX-S permite contar personas y analizar su disposición espacial en escenas concurridas, útil en estudios de flujo de personas.
- Rehabilitación y fisioterapia: el modelo puede evaluar la corrección de ejercicios comparando los keypoints estimados con patrones de referencia, gracias a la confianza por articulación.
- Investigación en visión por computador: sirve como baseline reproducible para experimentos de pose estimation, con un checkpoint verificado por SHA-256 y un pipeline de demo listo para ejecutar.
- Prototipado rápido en aplicaciones de realidad aumentada: la estimación por persona a 384 × 288 permite integrar el modelo en demos interactivas desplegadas en Hugging Face Spaces.

## Benchmarks y rendimiento

| Modelo | COCO val2017 AP | Latencia de pose por persona |
|---|---|---|
| RTMPose-X oficial | 78,818237 | 3,338 ms |
| RSN + RTMPose-X | 79,124422 | 5,401 ms |

Las métricas se obtuvieron sobre las 5.000 imágenes de COCO val2017 con 56 propuestas de persona (H56), inferencia con flip y OKS NMS. La latencia se midió en una RTX A5000 con ejecuciones emparejadas en FP16 con CUDA Graphs, batch 1, Conv/BN fusionadas y un forward de 384 × 288 por persona. El pipeline interactivo completo depende del detector YOLOX-S y del número de personas en cada fotograma, por lo que su tiempo extremo a extremo no es directamente comparable con estas cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint de 0,2 GB sugiere un consumo moderado, adecuado para GPUs de gama media.
- GPU recomendadas: RTX A5000 (usada en la medición oficial), así como A100, H100 o RTX 4090 para mayor throughput.
- GPU de consumo: previsiblemente cabe en tarjetas consumer con suficiente VRAM (RTX 3060 en adelante), aunque no se publican cifras oficiales de memoria.
- Opciones de despliegue: PyTorch nativo con CUDA Graphs y FP16; el pipeline de referencia usa YOLOX-S para detección de personas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia: 5,401 ms por persona en RTX A5000 con FP16 y CUDA Graphs; el throughput agregado depende del número de personas por fotograma y del detector previo.

## Comparativa con modelos similares

| Modelo | Tipo | COCO val2017 AP | Latencia por persona | Licencia |
|---|---|---|---|---|
| RSN + RTMPose-X | Top-down CNN | 79,12 | 5,401 ms | Apache 2.0 |
| RTMPose-X oficial | Top-down CNN | 78,82 | 3,338 ms | Apache 2.0 |
| RSN (ECCV 2020) | Top-down CNN | no disponible en la información | no disponible | Apache 2.0 (repositorio original) |

La comparativa se limita a las variantes documentadas en la model card. No se dispone de datos de otros modelos de pose (por ejemplo, ViTPose o HRNet) en la información proporcionada, por lo que no se incluyen cifras que no estén respaldadas por la fuente.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni mantiene conversaciones; las etiquetas de idioma (`en`) de la model card no implican capacidades lingüísticas.
- Dependencia del detector de personas: la calidad de la pose está condicionada por las propuestas de YOLOX-S; oclusiones o detecciones erróneas degradan el resultado.
- Rendimiento medido únicamente en COCO val2017 y MPII; el comportamiento en dominios distintos (escenas nocturnas, cámaras cenitales, deportes extremos) no está documentado.
- Mayor latencia que RTMPose-X oficial (5,401 ms frente a 3,338 ms), lo que puede ser relevante en aplicaciones de tiempo real con muchos individuos por fotograma.
- Riesgo de sesgos heredados de los datasets de entrenamiento (COCO y MPII), con posible menor precisión en determinados grupos demográficos, posturas o condiciones de iluminación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datasets subyacentes y del detector YOLOX-S si se redistribuye el pipeline completo.
- El checkpoint se distribuye como `.pth`; debe cargarse con `weights_only=True` y verificarse el SHA-256 (`942d0be0bf9779c2bbef88d2a91cccb6ba6e122ec5bd7c12b81ff26ce958de04`) para garantizar integridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CaiYuanhao/RSN-RTMPose-X
- Checkpoint y configuración: https://huggingface.co/CaiYuanhao/RSN
- Repositorio de código: https://github.com/caiyuanhao1998/RSN
- Página del proyecto: https://caiyuanhao1998.github.io/RSN-Project/
- Demo interactiva: https://huggingface.co/spaces/CaiYuanhao/RSN
- Paper (arXiv 2003.04030): https://arxiv.org/abs/2003.04030
- Instrucciones de entrenamiento: https://github.com/caiyuanhao1998/RSN/blob/master/RTMPose-X/TRAINING.md
