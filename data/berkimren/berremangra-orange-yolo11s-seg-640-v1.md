# berkimren/berremangra-orange-yolo11s-seg-640-v1

## Resumen

`berremangra-orange-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11s-seg, ajustado por el usuario berkimren para detectar y segmentar una única clase: naranjas (variedad Valencia) en un huerto de Berremangra. Parte de pesos preentrenados en COCO y se entrena hasta 100 épocas con resolución de entrada de 640 px sobre el conjunto de datos `berkimren/berremangra-orange-yoloseg` (569 imágenes, 5.482 polígonos).

El modelo resuelve un problema concreto de visión por computador en agricultura de precisión: producir máscaras de instancia por fruto para tareas como conteo, estimación de carga y navegación robótica. Su relevancia radica en que está entrenado sobre datos reales de un huerto específico con condiciones controladas de augmentación, lo que permite un rendimiento alto (90,8 % mAP@50 en caja y 90,5 % en máscara) en ese dominio concreto.

Se distribuye con licencia AGPL-3.0 por derivar de Ultralytics YOLO, lo que condiciona su uso comercial. No dispone de capacidades multilingües ni de texto: es un modelo puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s-seg (detector + cabezal de segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada de imagen 640x640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo visual) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Se trata de un YOLO11s-seg de Ultralytics, es decir, un backbone CNN con una cabeza de segmentación de instancias que predice cajas delimitadoras y máscaras por instancia. La variante "s" corresponde al tamaño small de la familia YOLO11. El entrenamiento parte de pesos preentrenados en COCO y se prolonga hasta 100 épocas en una sola GPU, con tamaño de entrada de 640 px.

El conjunto de datos de entrenamiento (`berkimren/berremangra-orange-yoloseg`, DOI 10.5281/zenodo.20481328) contiene 569 imágenes de 640x640 px y 5.482 polígonos, con una división fija de 497/48/24 (entrenamiento/validación/prueba). El conjunto de entrenamiento incluye aproximadamente tres versiones aumentadas (rotación y brillo) por cada foto, generadas por el autor del dataset. Se eliminaron 13 imágenes sin etiquetas porque contenían naranjas visibles. Parte de la fruta lejana o fuertemente ocluida no está etiquetada. El autor no documenta número de tokens, composición de dataset adicional ni técnicas de RLHF/DPO (no aplican en este modelo).

## Capacidades

- Segmentación de instancias de una única clase: identifica y produce máscaras por fruto de naranja.
- Detección de cajas delimitadoras con métricas reportadas (mAP@50, mAP@50-95, precisión, recall).
- Conteo de fruta por imagen gracias a la segmentación por instancia.
- Entrenado sobre escenas de huerto con condiciones de augmentación de rotación y brillo.
- No soporta tool calling, agentes, texto, razonamiento, visión general ni audio.
- No dispone de capacidades multilingües.
- No se documenta soporte de modo "thinking" ni etiquetas think.

## Casos de uso

- Conteo de naranjas en campo: el modelo produce máscaras por instancia que permiten contar frutos por árbol o parcela para estimar carga y producción. Es adecuado porque la segmentación separa frutos contiguos y en racimo.
- Estimación de cosecha: combinando el conteo con el tamaño aparente de las máscaras se puede aproximar la producción por superficie en parcelas de Valencia.
- Robótica agrícola: un brazo robótico de recolección puede usar las máscaras de instancia para localizar el fruto objetivo y planificar la trayectoria de agarre en un huerto de Berremangra.
- Control de calidad en postcosecha: ya entrenado sobre un dominio de naranja, puede adaptarse con fine-tuning a líneas de inspección para detectar fruta visible y clasificar su presencia.
- Sistemas de monitorización con dron: las imágenes aéreas de huerto a 640 px pueden pasar por el modelo para localizar fruta y estimar densidad en parcelas.
- Filtrado de imágenes sin anotar: con un umbral sobre la confianza de detección se puede descartar automáticamente imágenes sin naranjas visibles, como las 13 que se eliminaron del dataset original.
- Base para fine-tuning en otras variedades: al estar preentrenado en COCO y ajustado a un cultivo concreto, sirve como punto de partida para otras frutas en entornos similares.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset de segmentación de naranja en huerto de Valencia, Berremangra, 1 clase):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 90.8 % | 90.5 % |
| mAP@50-95 | 73.4 % | 58.5 % |
| Precision | 79.6 % | 79.7 % |
| Recall | 87.5 % | 87.7 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| orange | 90.3 % | 79.3 % | 86.5 % |

Datos del model-index (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0.90775 |
| box mAP@50-95 | 0.73432 |

No se han publicado resultados adicionales de benchmarks (por ejemplo MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de la arquitectura YOLO11s-seg, la inferencia a 640 px suele ejecutarse en GPUs de consumo de gama media, pero el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizó en una sola GPU según la model card; el tipo concreto no está documentado.
- Cabe en GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: Ultralytics (Python, librería `ultralytics`), exportación estándar de Ultralytics a formatos de inferencia; no se detallan otras opciones como vLLM, llama.cpp u Ollama en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berremangra-orange-yolo11s-seg-640-v1 | no disponible | 640x640 px | box mAP@50 90.8 %, mask 90.5 % | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio estrecho: entrenado para una única clase (naranja) y escenas concretas de un huerto de Berremangra; el rendimiento fuera de ese contexto no está validado.
- Etiquetado incompleto: parte de la fruta lejana o muy ocluida no está anotada en el dataset original, lo que puede introducir falsos negativos.
- Augmentación limitada: el propio dataset incluye versiones aumentadas de rotación y brillo, por lo que puede haber sesgo hacia esas transformaciones.
- Riesgo de alucinación de detecciones fuera de dominio: como todo detector visual, puede generar instancias falsas positivas en imágenes de otras plantas, frutas o condiciones de iluminación no vistas.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 al derivar de Ultralytics YOLO; el uso comercial requiere licencia enterprise de Ultralytics.
- Atribución de datos: si se usa el modelo, se debe citar el dataset (Beldek et al., 2026, Zenodo, CC BY 4.0).
- No dispone de soporte multilingüe ni de texto, por lo que no sirve para tareas de lenguaje.
- No documenta requisitos de hardware ni cuantizaciones, lo que limita la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/berremangra-orange-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/berremangra-orange-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.20481328
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/bahcede-portakal-bolutleme-berremangra-avustr-yolo11s-seg
- Repositorio Ultralytics: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
