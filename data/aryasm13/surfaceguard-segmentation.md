# aryasm13/surfaceguard-segmentation

## Resumen

SurfaceGuard AI es un ensemble de ocho redes de segmentación semántica desarrollado por el usuario aryasm13 (roll no 23f3002123) como solución a la competición de Kaggle "SurfaceGuard AI: Industrial Surface Anomaly Detection", enmarcada en el proyecto de Deep Learning y IA Generativa del IITM BS. El modelo aborda la detección y segmentación de defectos superficiales en imágenes industriales de acero, un problema clásico de control de calidad en manufactura. Cada red es una FPN (Feature Pyramid Network) con encoder preentrenado que recibe una imagen en escala de grises de 800 x 128 píxeles, reescalada x2 y replicada a tres canales, y produce cuatro mapas de logits de máscara y cuatro logits de presencia, uno por cada tipo de defecto (defect_a a defect_d).

El sistema combina encoders MiT-B3, MiT-B4 y ConvNeXt-Tiny, con pesos ponderados en el promedio final y post-procesado específico por tipo de defecto (umbrales de máscara y presencia, áreas mínimas y vistas con flip). El autor reporta un public leaderboard score de 0.75733 en la competición. El repositorio ocupa 0.8 GB y los pesos se distribuyen en formato safetensors en float16.

La relevancia actual del modelo es acotada: se trata de una solución de competición con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin idiomas especificados. Es útil como referencia técnica para pipelines de segmentación de defectos industriales con ensemble de FPN y pseudo-etiquetado, pero no debe considerarse un modelo listo para producción sin una revisión de licencia y validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 8 redes FPN (Feature Pyramid Network) con encoders preentrenados MiT-B3, MiT-B4 y ConvNeXt-Tiny; cabeza auxiliar de clasificación de presencia |
| Parametros totales | no disponible (depende de cada encoder; el repo pesa 0.8 GB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 800 x 128 px en gris, reescalada a 256 x 1600 x 3 canales) |
| Tipos de cuantizacion | pesos almacenados en float16; se cargan en una red float32; no se documentan otras cuantizaciones (INT8, GGUF, etc.) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float16), más `ensemble.json` y `configs.json` con la configuración del ensemble y del entrenamiento |

## Arquitectura y entrenamiento

Cada una de las ocho redes es una FPN de `segmentation_models_pytorch` con encoder preentrenado y una cabeza auxiliar (`aux_params`) con pooling max y dropout 0.2 que emite cuatro logits de presencia, uno por tipo de defecto. La entrada es una imagen en escala de grises de 800 x 128 píxeles, reescalada x2, repetida a tres canales y normalizada con media y desviación estándar de ImageNet, resultando en un tensor de 256 x 1600 x 3. La salida son cuatro mapas de logits de máscara y cuatro logits de presencia.

El ensemble combina tres encoders distintos: MiT-B3 (peso 1), ConvNeXt-Tiny (peso 2), MiT-B4 (peso 1) y una segunda MiT-B4 entrenada con semilla 7 (peso 1), todas entrenadas sobre train + val. Además, se incluyen cuatro redes estudiante MiT-B3 (dos de la versión V31 y dos de la V43) entrenadas sobre el split de train (y en el caso de V43, train + val) más una mitad del test con pseudo-etiquetas, con peso 0.5 cada una. En Kaggle cada estudiante predecía solo la mitad del test que no había visto, con doble peso; en la demo se promedian ambos estudiantes de cada par para mantener el peso total de 2. El post-procesado incluye vistas con flip, umbrales de máscara y presencia, y áreas mínimas por tipo de defecto, ajustados sobre validación. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplica en un modelo de visión).

## Capacidades

- Segmentación semántica de defectos superficiales en imágenes industriales de acero, con cuatro clases de defecto (defect_a a defect_d).
- Clasificación de presencia por tipo de defecto mediante la cabeza auxiliar (`aux_params`), que emite cuatro logits de presencia.
- Ensemble multi-encoder (MiT-B3, MiT-B4, ConvNeXt-Tiny) con ponderación configurable y vistas con flip.
- Pseudo-etiquetado: las redes estudiante se entrenaron con pseudo-etiquetas sobre una mitad del test, lo que permite reproducir el flujo de semi-supervisión.
- Post-procesado configurable por tipo de defecto (umbrales de máscara, umbrales de presencia, áreas mínimas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la segmentación de imágenes.

## Casos de uso

- Control de calidad en líneas de fabricación de acero: el ensemble segmenta defectos superficiales en imágenes de 800 x 128 px y permite localizar y clasificar cada defecto por tipo, integrándose en un pipeline de inspección automatizada.
- Inspección visual industrial con cámaras lineales: la entrada de 800 x 128 px en gris y reescalado x2 encaja con capturas de cámaras de línea típicas en trenes de laminación, donde se requiere detección por franjas.
- Detección de anomalías con etiquetado escaso: el flujo de pseudo-etiquetado de las redes estudiante sirve como referencia para entrenar con datos no etiquetados de una mitad del conjunto de test.
- Prototipado rápido en investigación: el código de inferencia (`src/demo/inference.py` y `src/inference.py`) y los JSON de configuración permiten reproducir el ensemble y adaptar umbrales por defecto.
- Docencia y reproducibilidad de competiciones: el repositorio documenta los ajustes de entrenamiento (`configs.json`) y la ponderación del ensemble (`ensemble.json`), útil como caso de estudio de ensembles FPN en segmentación.
- Despliegue en demo interactiva: la demo pública en Streamlit permite validar imágenes nuevas y comparar el comportamiento del ensemble frente a redes individuales.
- Base para transferencia a otros dominios de defectos superficiales (textiles, vidrio, metal) reentrenando las cabezas y ajustando umbrales por clase.

## Benchmarks y rendimiento

El autor reporta un public leaderboard score de 0.75733 en la competición de Kaggle "SurfaceGuard AI: Industrial Surface Anomaly Detection" (notebook V45, versión 46). No se han publicado en la información disponible resultados desglosados por métrica (IoU, Dice, precisión/recall por clase) ni comparaciones con otros modelos.

| Metrica | Valor |
|---|---|
| Public leaderboard (Kaggle) | 0.75733 |
| IoU / Dice por clase | no disponible |
| Precisión / recall por defecto | no disponible |
| Comparación con baselines | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0.8 GB en float16 y el ensemble carga ocho redes simultáneamente, por lo que se recomienda al menos 8-16 GB de VRAM para ejecutar el pipeline completo en float32.
- GPU recomendadas: no disponibles en la información; por el tamaño de los encoders (MiT-B3, MiT-B4, ConvNeXt-Tiny) es razonable esperar que quepan en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en A100/H100 para lotes grandes.
- Cabe en GPU consumer: probablemente sí para una sola red; el ensemble completo de ocho redes requiere comprobar memoria según el framework.
- Opciones de despliegue: PyTorch con `segmentation_models_pytorch` y `safetensors`; demo en Streamlit; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede señalar como referencia conceptual el uso de FPN con encoders preentrenados de `segmentation_models_pytorch` (MiT, ConvNeXt) para segmentación semántica, pero no se aportan métricas comparativas verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard AI (este modelo) | no disponible (0.8 GB en float16) | no aplica (visión) | public LB 0.75733 | no disponible | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset específico de defectos de acero, el modelo puede generalizar mal a otros materiales, iluminaciones o cámaras.
- Riesgo de alucinación: en segmentación se traduce en falsos positivos o máscaras espurias; los umbrales y áreas mínimas por defecto están ajustados sobre validación y pueden no transferirse a nuevos dominios.
- Limitaciones de contexto o idioma: la entrada es fija (800 x 128 px en gris, reescalada x2); no admite otras resoluciones ni imágenes en color sin adaptación. No procesa texto ni idiomas.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: el modelo tiene cero descargas y cero likes, sin validación externa; el ensemble de ocho redes incrementa el coste de inferencia y memoria; los pesos en float16 deben cargarse en redes float32; el flujo de pseudo-etiquetado depende de la mitad del test de la competición y no es directamente reutilizable en producción.
- Dependencia de la competición: el rendimiento reportado (0.75733) corresponde al leaderboard público de Kaggle y no a un conjunto de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aryasm13/surfaceguard-segmentation
- Demo en vivo: https://surfaceguard-ai.streamlit.app
- Repositorio GitHub: https://github.com/aryasm13/dl-genai-project-26-t3
- Competición Kaggle: "SurfaceGuard AI: Industrial Surface Anomaly Detection" (no se dispone de URL directa en la información proporcionada)
- Paper, blog o documentación adicional: no disponible
