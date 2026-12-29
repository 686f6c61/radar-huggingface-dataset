# berkimren/colus-conifer-lumen-yolo11s-seg-640-v1

## Resumen
colus-conifer-lumen-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, desarrollado por el usuario berkimren, especializado en segmentar lúmenes celulares de madera de conífera en imágenes de microscopía. El modelo detecta y segmenta una única clase, "lumen", sobre imágenes de hasta 640 píxeles de entrada.

Resuelve el problema del análisis morfométrico automatizado de anatomía de la madera, una tarea tradicionalmente manual en silvicultura y ciencia de la madera. Se entrenó desde pesos preentrenados en COCO durante hasta 100 épocas, en una sola GPU, sobre el conjunto de datos CoLuS (300 imágenes de 1024x1024 px con 141.690 polígonos).

Su relevancia radica en proporcionar una línea base reproducible y ligera ("s", small) que alcanza un 89,5 % de mAP@50 en cajas y un 88,6 % en máscaras, con un despliegue sencillo mediante ultralytics y pesos en formato `.pt`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (ultralytics, segmentación de instancias) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo de visión; entrada de 640 px) |
| Tipos de cuantización | no disponible (pesos `.pt` de Ultralytics; admite exportación a otros formatos vía ultralytics) |
| Idiomas soportados | no disponible (modelo de visión, sin componentes de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics, archivo `best.pt`) |

## Arquitectura y entrenamiento
YOLO11S-SEG es una red de detección y segmentación de instancias en una sola etapa, de la familia Ultralytics YOLO11 en variante "small". Produce máscaras por instancia junto con cajas delimitadoras y puntuaciones de confianza. Se entrenó desde pesos preentrenados en COCO, con tamaño de entrada de 640 píxeles y un máximo de 100 épocas en una sola GPU, según indica el autor.

El conjunto de datos CoLuS contiene 300 imágenes de 1024x1024 px con 141.690 polígonos, convertidas de formato COCO a YOLO. Se descartaron 399 polígonos de menos de 6 píxeles cuadrados y se conservó la parte mayor en 55 etiquetas multiparte. La partición resultante es de 170 imágenes de entrenamiento, 30 de validación y 100 de test (el test original de 100 imágenes se mantuvo). El autor advierte que la fuente no indica qué imágenes provienen de la misma sección, por lo que la validación podría parecerse al entrenamiento.

## Capacidades
- Segmentación de instancias de una sola clase ("lumen") en imágenes de microscopía de madera de conífera.
- Detección con cajas delimitadoras y máscaras por instancia con puntuaciones de confianza.
- Inferencia sobre imágenes a 640 px mediante la librería ultralytics.
- Entrada compatible con el flujo estándar de `model.predict()` de Ultralytics (visualización con `.show()`).
- No dispone de capacidades de texto, razonamiento, código, tool calling, agentes ni multilingüismo (modelo puramente de visión).

## Casos de uso
- Análisis morfométrico automatizado de lúmenes: medir área, diámetro y densidad de lúmenes en secciones de madera para caracterizar anatomía y propiedades de la madera; el modelo entrega máscaras por instancia listas para postprocesado.
- Control de calidad en microscopía: preprocesar lotes de imágenes de microscopía y descartar o marcar campos con segmentación dudosa, usando las puntuaciones de confianza del modelo.
- Investigación forestal y dendrocronología: extraer métricas cuantitativas de cientos de imágenes en minutos en lugar de segmentación manual, como línea base reproducible sobre CoLuS.
- Integración en pipelines académicos de visión: encadenar el modelo con herramientas de análisis de imágenes o scripts de morfometría para estudios de anatomía de la madera.
- Aplicaciones en silvicultura y mejora genética: comparar rasgos anatómicos entre muestras o especies de coníferas usando las máscaras generadas como entrada de modelos estadísticos.
- Prototipado y evaluación rápida: servir de línea base ("baseline") para comparar arquitecturas de segmentación o métodos de aumentación sobre el mismo dataset.
- Automatización de laboratorio: clasificación y conteo preliminar de estructuras celulares en secciones, para priorizar el trabajo manual de un técnico.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados):

| Métrica | Caja (box) | Máscara (mask) |
|---|---|---|
| mAP@50 | 89,5 % | 88,6 % |
| mAP@50-95 | 78,6 % | 64,2 % |
| Precisión | 96,8 % | 95,7 % |
| Recall | 81,2 % | 79,5 % |

Por clase (caja):

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| lumen | 89,6 % | 96,8 % | 81,2 % |

Nota: la model card reporta mAP@50 y mAP@50-95 en máscara además de las cajas; el model-index solo recoge las de cajas (0,89542 y 0,7856). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; por ser un modelo YOLO11S-SEG a 640 px, su huella de memoria es reducida y cabe en GPUs de consumo, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible; el autor entrenó en una sola GPU (modelo concreto no indicado).
- Cabida en GPU de consumo: previsiblemente sí (variante "small", entrada de 640 px), aunque no se especifica.
- Opciones de despliegue: librería `ultralytics` en Python; descarga de pesos con `hf_hub_download`. No se confirman soportes de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, podría compararse con otras variantes de YOLO11-SEG o de otros tamaños (n, m), pero no hay resultados publicados para establecer una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | mAP (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colus-conifer-lumen-yolo11s-seg-640-v1 | no disponible | N/A (visión) | 89,5 % box mAP@50 | AGPL-3.0 | Hugging Face |
| Otras variantes YOLO11-SEG | no disponible | N/A | no disponible | AGPL-3.0 | no disponible |

## Limitaciones y advertencias
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics; hay que revisar la implicación copyleft de la AGPL-3.0 para servicios desplegados.
- Riesgo de alucinación / falsos positivos: recall de cajas del 81,2 % indica que puede omitir lúmenes pequeños o de bajo contraste; precisión del 96,8 % sugiere pocos falsos positivos.
- Sesgo de validación: la fuente no especifica qué imágenes pertenecen a la misma sección, por lo que la validación puede parecerse al entrenamiento y sobreestimar el rendimiento real en muestras nuevas.
- Dominio restringido: entrenado solo con imágenes CoLuS de madera de conífera; no se garantiza su funcionamiento en otras especies, modalidades de microscopía ni resoluciones distintas a 640 px.
- Datos de entrenamiento bajo CC BY 4.0: si se reutiliza, se debe citar a Katzenmaier et al. (2023).
- No soporta texto, diálogo ni tareas generales; es exclusivamente un modelo de segmentación de visión.
- No se han proporcionado métricas de latencia, tamaño real de pesos ni número de parámetros para dimensionar el despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/colus-conifer-lumen-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/colus-conifer-lumen-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.15096567
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/igne-yaprakli-agac-odununda-hucre-boslugu-bol-yolo11s-seg
