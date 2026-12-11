# FabianAimodel/brain-tumor-segresnet

## Resumen

SegResNet brain tumor segmentation es un modelo de segmentación semántica 3D para sub-regiones de tumores cerebrales sobre resonancia magnética multimodal. Lo desarrolla FabianHaxhiaj22 como artefacto de investigación y portfolio, y se publica en Hugging Face bajo el identificador `FabianAimodel/brain-tumor-segresnet`. Resuelve la tarea de delimitar volumétricamente tres regiones anidadas (tumor completo, núcleo tumoral y tumor realzado) a partir de cuatro secuencias de MRI co-registradas.

Se trata de una implementación de la arquitectura SegResNet (MONAI 1.6), un encoder-decoder residual 3D con GroupNorm y dropout 0.2, de tan solo 4,7 millones de parámetros y 19 MB de pesos en float32. Fue entrenado sobre la partición de entrenamiento del Medical Segmentation Decathlon Task01_BrainTumour (484 casos derivados de BraTS 2016/2017) y evaluado con una partición a nivel de paciente.

Su relevancia es doble: por un lado, sirve como línea base reproducible y honesta (con evaluación held-out real y análisis por caso) para comparar métodos de segmentación de tumores cerebrales; por otro, demuestra un flujo completo de segmentación médica 3D con un tamaño lo bastante pequeño como para ejecutarse en CPU. El autor advierte explícitamente que no es un dispositivo médico y que no debe usarse en contexto clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegResNet (encoder-decoder residual 3D, MONAI 1.6) |
| Parametros totales | 4,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión 3D; ventana deslizante de parches de 128³ con solapamiento 0.5) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de imagen médica) |
| Licencia | CC BY-SA 4.0 (pesos y casos de ejemplo); código MIT |
| Formato de pesos | `model.pt` (checkpoint PyTorch con tensores y ajustes de preprocesado, 19 MB) |

## Arquitectura y entrenamiento

SegResNet es una red neuronal convolucional 3D con estructura encoder-decoder y conexiones residuales, diseñada originalmente para segmentación de imágenes médicas. La configuración concreta usa 16 filtros iniciales, bloques de encoder con profundidades 1-2-2-4, bloques de decoder 1-1-1, normalización GroupNorm y dropout de 0,2. La entrada son cuatro secuencias de MRI (FLAIR, T1, T1c, T2) co-registradas y con cráneo eliminado, remuestreadas a 1 mm, recortadas al cerebro y normalizadas z-score por secuencia sobre los vóxeles cerebrales. La salida son tres canales sigmoideos independientes (tumor completo WT, núcleo tumoral TC y tumor realzado ET) umbralizados a 0,5.

El entrenamiento se realizó sobre el Medical Segmentation Decathlon Task01_BrainTumour (484 casos etiquetados derivados de BraTS 2016/2017, gliomas adultos de alto y bajo grado, multi-institucionales, 240×240×155 vóxeles a 1 mm). El checkpoint publicado corresponde a `best.pt` de la ejecución `segresnet_baseline_v2`: época 190 de 200, seleccionado por el mayor Dice medio de validación (0,854). La inferencia usa ventana deslizante con parches de 128³, solapamiento de 0,5 y mezcla gaussiana, sin test-time augmentation ni post-procesado. La versión v1 (con partición con fuga de datos) fue sustituida; la v2 usa partición a nivel de paciente. No se documenta en la información disponible el número de tokens ni detalles de composición del dataset más allá de la fuente MSD.

## Capacidades

- Segmentación semántica 3D de sub-regiones tumorales en MRI cerebral: WT, TC y ET, con regiones anidadas predichas de forma independiente.
- Procesamiento de entrada multimodal: requiere las cuatro secuencias FLAIR, T1, T1c y T2 co-registradas y con cráneo eliminado.
- Inferencia con ventana deslizante sobre volúmenes completos (parches de 128³, solapamiento 0,5, mezcla gaussiana).
- Cálculo de volúmenes en mililitros por región (`volumes_ml()`) y devolución de máscaras 3×D×H×W.
- Ejecución en CPU por defecto, con soporte opcional de GPU NVIDIA (CUDA) mediante el extra `cu134`.
- Carga segura del checkpoint con `torch.load(..., weights_only=True)` al contener solo tensores y ajustes planos.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión natural, audio ni capacidades multilingües: es un modelo puramente de segmentación de imagen médica.

## Casos de uso

- Línea base para investigación en segmentación de tumores cerebrales: permite comparar nuevos métodos sobre la misma partición a nivel de paciente, con una evaluación held-out documentada y análisis por caso en RESULTS.md.
- Docencia y formación en segmentación médica 3D: el tamaño reducido (4,7 M de parámetros, 19 MB) y la ejecución en CPU facilitan demostraciones reproducibles en aula o laboratorio sin infraestructura GPU.
- Validación de pipelines de preprocesado: al exigir secuencias co-registradas, con cráneo eliminado, remuestreadas a 1 mm y normalizadas por secuencia, sirve para verificar que un pipeline de MRI produce entradas correctas antes de entrenar modelos mayores.
- Prototipado de herramientas de análisis volumétrico: el método `volumes_ml()` devuelve volúmenes en mL por región, útil para construir visores o informes de investigación sobre volúmenes tumorales (nunca con fin clínico).
- Benchmarking de infraestructura de inferencia 3D: la ventana deslizante con parches de 128³ y solapamiento 0,5 permite medir latencia y throughput de despliegues en CPU frente a GPU para volúmenes de 240×240×155.
- Reproducción de flujos de publicación de modelos médicos: el repositorio incluye model card estructurada, licencia con atribución de datos y casos de ejemplo (BRATS_131, BRATS_459), lo que lo convierte en un ejemplo de buenas prácticas de documentación para otros proyectos.
- Análisis de sensibilidad a la partición de datos: la comparación entre v1 (con fuga) y v2 (partición por paciente) documentada por el autor sirve para estudiar el impacto de fugas de datos en métricas de segmentación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dice medio de validación (mejor checkpoint, época 190) | 0,854 |
| Dice por región (WT, TC, ET) en test held-out | no disponible en la información proporcionada |
| Comparación con otros modelos | no disponible en la información proporcionada |

No se han publicado en la información disponible resultados desglosados de benchmarks (Dice por región, Hausdorff, etc.) ni comparaciones numéricas con modelos similares. El autor remite a RESULTS.md del repositorio para las cifras y el análisis por caso.

## Requisitos de hardware

- VRAM estimada: muy baja; con 4,7 M de parámetros en float32 los pesos ocupan unos 19 MB. La memoria dominante es la del volumen de entrada y los parches de inferencia (128³ por parche), no los pesos.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; una RTX 4090 o superior acelera el barrido de ventana deslizante, pero no es necesaria. A100/H100 no aportan ventaja significativa para este tamaño.
- Cabe en CPU: sí, es el modo por defecto (`uv sync --extra cpu`), y también en cualquier GPU de consumo (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: el propio paquete `brats_seg` (módulos `hub`, `app` e `inference.Segmenter`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SegResNet brain tumor (este modelo) | 4,7 M | parches 128³, 4 secuencias MRI | Dice val. 0,854 | CC BY-SA 4.0 (pesos), MIT (código) | Hugging Face, público |
| nnU-Net (BraTS) | no disponible | parches 3D adaptativos | no disponible | no disponible | código abierto (referencia habitual en BraTS) |
| Swin UNETR (BraTS) | no disponible | parches 3D con transformer | no disponible | no disponible | disponible en MONAI |

No se dispone en la información proporcionada de cifras comparativas verificadas frente a nnU-Net o Swin UNETR sobre la misma partición; la comparativa anterior es meramente cualitativa y no debe interpretarse como una evaluación de rendimiento relativo.

## Limitaciones y advertencias

- No es un dispositivo médico: no ha sido validado clínicamente ni aprobado por ningún regulador; queda prohibido su uso para diagnóstico, tratamiento, planificación de radioterapia, planificación quirúrgica, seguimiento de volumen tumoral, triaje o segunda lectura.
- Fuera de alcance: exploraciones no recortadas de cráneo, no co-registradas, con secuencias faltantes, de patología no glioma, pediátricas o postoperatorias; el modelo no fue entrenado ni probado en ellas.
- Riesgo de alucinación equivalente a falsos positivos o negativos en la segmentación: las tres regiones se predicen de forma independiente y pueden no ser coherentes entre sí pese a ser anidadas.
- Sesgos potenciales: el entrenamiento usa gliomas adultos de BraTS 2016/2017, multi-institucionales pero limitados en diversidad demográfica y de protocolos de adquisición; el rendimiento puede degradarse en poblaciones o escáneres distintos.
- Licencia CC BY-SA 4.0 en los pesos: obliga a mantener atribución y compartir bajo la misma licencia cualquier adaptación o fine-tuning que se publique; el código es MIT, pero los pesos no.
- El autor no respalda ni los creadores del dataset ni los organizadores de BraTS respaldan este modelo; se ofrece "tal cual", sin garantía.
- Tamaño del repositorio de 0,0 GB en Hugging Face y 0 descargas: no hay evidencia de uso comunitario ni de validación externa.
- No hay información sobre cuantizaciones, latencias ni despliegue en producción más allá del paquete de demostración.

## Enlaces

- Hugging Face: https://huggingface.co/FabianAimodel/brain-tumor-segresnet
- Repositorio de código (MIT): https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation
- Resultados y análisis por caso: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/blob/main/docs/RESULTS.md
- Configuración de entrenamiento: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/blob/main/configs/segresnet_baseline.yaml
- Código fuente: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/tree/main/src/brats_seg
- Notas sobre licencia y publicación: https://github.com/FabianHaxhiaj22/BrainTumor-Segmentation/blob/main/docs/DEMO.md#license-what-publishing-the-weights-and-an-example-case-means
- Paper SegResNet: https://arxiv.org/abs/1810.11654
- Paper relacionado (MONAI): https://arxiv.org/abs/1902.09063
- Medical Segmentation Decathlon: http://medicaldecathlon.com/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
