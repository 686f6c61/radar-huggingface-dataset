# cmseibold/chextra

## Resumen

CheXtra es un modelo de propuesta de regiones (region proposals) para radiografías de tórax, orientado a la detección de objetos extraños y dispositivos de soporte: líneas, tubos, cables, implantes, objetos ingeridos y objetos externos. Lo desarrolla Constantin Seibold junto con David Vinu y Matthias A. Fink, y se presenta en el workshop DCA-MI de ECCV 2026. El modelo es agnóstico a la clase: cada propuesta es una máscara con una puntuación de confianza, pensada para ser revisada y refinada por una persona, no para decidir de forma autónoma.

Técnicamente es un Mask2Former con un encoder DINOv3 ViT-S/16, entrenado exclusivamente con objetos extraños sintéticos compuestos sobre radiografías reales. Esta decisión de diseño evita depender de anotaciones clínicas de objetos foráneos, que son escasas y costosas, y permite generar un volumen de entrenamiento controlado. El repositorio pesa 0,2 GB y se distribuye con código de inferencia en PyTorch y `transformers` a través del paquete `cxas`.

Es relevante ahora porque aborda una tarea de seguridad clínica (detección de material no deseado en radiología) con un enfoque de propuesta asistida en lugar de clasificación cerrada, y porque demuestra que el entrenamiento puramente sintético puede producir localizadores útiles. No obstante, es una herramienta de investigación: el propio autor la marca como no apta para decisiones clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask2Former con encoder DINOv3 ViT-S/16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada redimensionada a 512 px en el lado corto, máximo 1024 px en el largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | encoder bajo licencia DINOv3; `proposals.py` bajo MIT; licencia global del bundle no disponible |
| Formato de pesos | safetensors (`model.safetensors` y encoder en `chextra/backbone/`) |

## Arquitectura y entrenamiento

El modelo sigue la familia Mask2Former, un transformer de segmentación que formula la detección de instancias como un conjunto de consultas (queries) que predicen máscaras y cajas de forma directa, sin necesidad de anchors ni de supresión no máxima. El encoder es un DINOv3 ViT-S/16, un Vision Transformer pequeño (variante S) con parches de 16×16, preentrenado por Meta y afinado para esta tarea. La salida son 119 tipos sintéticos de objeto, aunque el autor advierte que la etiqueta `type` debe tomarse solo como pista, ya que el modelo es agnóstico a la clase.

El entrenamiento se realizó únicamente con objetos extraños sintéticos compuestos sobre radiografías reales. No se especifican en la información disponible el número de imágenes de entrenamiento, la composición exacta del dataset ni si hubo etapas de refinamiento con datos reales. La innovación principal es precisamente ese enfoque sintético: el modelo aprende a localizar material foráneo sin depender de anotaciones clínicas de objetos reales, lo que reduce el coste de anotación y evita sesgos de prevalencia clínica. El paper reporta que, sobre las imágenes de test del artículo, el modelo reproduce sus resultados con un margen de 0,004.

## Capacidades

- Propuesta de regiones con máscara y caja delimitadora para objetos extraños y dispositivos de soporte en radiografías de tórax.
- Salida agnóstica a la clase: cada propuesta incluye una puntuación en (0, 1], una caja en píxeles de la imagen de entrada y una máscara en RLE de COCO a la resolución original.
- Clasificación aproximada en 119 tipos sintéticos de objeto, utilizable como pista, no como etiqueta fiable.
- Procesamiento por lotes de imágenes en PNG, JPEG o cualquier formato que abra PIL, incluidas imágenes en escala de grises.
- Inferencia en GPU cuando está disponible y también en CPU.
- Generación de visualizaciones superpuestas con las 10 mejores propuestas numeradas por rango.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual de una sola pasada.

## Casos de uso

- Triaje de radiografías en investigación: el modelo genera propuestas de posibles objetos foráneos que un radiólogo revisa después, actuando como filtro previo en estudios retrospectivos de detección de material no deseado.
- Auditoría de calidad de imágenes: en un pipeline de control de calidad se pueden marcar automáticamente radiografías con dispositivos de soporte (líneas, tubos, cables) para clasificarlas o priorizarlas antes de la revisión manual.
- Detección de objetos ingeridos: como generador de candidatos en estudios sobre cuerpos extraños ingeridos, el modelo propone regiones que el especialista confirma, sin sustituir el diagnóstico.
- Investigación en aprendizaje sintético: sirve como caso de estudio reproducible de entrenamiento puramente sintético para localización en imagen médica, con métricas de referencia en las tablas 1 y 3 del paper.
- Preetiquetado para anotación: las propuestas con máscara y caja pueden exportarse a un formato COCO para acelerar el etiquetado humano de nuevos datasets de objetos foráneos.
- Integración en herramientas de visualización: el script `proposals.py` permite generar overlays numerados por rango para revisión en visores o cuadernos de investigación.
- Prototipado de sistemas de alerta: en entornos de I+D se puede usar para experimentar con umbrales de puntuación y estudiar la relación entre confianza y precisión antes de plantear cualquier validación clínica.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre las imágenes de test del paper, cada una redimensionada a su marco de 512 px de ground truth. El modelo reproduce las filas de CheXtra de las tablas 1 y 3 del paper con un margen de 0,004.

| Conjunto | Métrica | AR@10 | AR@50 | AR@100 |
|---|---|---|---|---|
| object-CXR dev (500 imágenes) | recall de caja, IoU 0,3 | 0,377 | 0,488 | 0,504 |
| RANZCR held-out (1.000 imágenes) | recall de máscara, IoU 0,1 | 0,436 | 0,549 | 0,577 |

No se han publicado en la información disponible resultados comparativos con otros modelos en formato de tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con un encoder ViT-S/16 y entrada de 512 px en el lado corto, la huella es moderada; el repositorio completo pesa 0,2 GB.
- GPU recomendadas: no especificadas. Cualquier GPU con suficiente memoria para un ViT-S a 512–1024 px debería ser suficiente; el autor indica que se usa GPU cuando está disponible.
- GPU de consumo: previsiblemente cabe en tarjetas consumer modernas (por ejemplo, RTX 3060 en adelante), aunque no se confirma en la información disponible.
- CPU: soportada explícitamente, con velocidad no especificada.
- Despliegue: el paquete `cxas>=0.1.2` con PyTorch y `transformers`, más `pycocotools` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables de propuesta de objetos foráneos en radiografías de tórax, ni de resultados de CheXtra frente a alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Uso exclusivo en investigación: el autor declara explícitamente que no es un dispositivo médico y que no debe usarse para decisiones clínicas.
- Entrenado solo con objetos sintéticos: el rendimiento sobre objetos reales puede degradarse respecto al dominio sintético; los benchmarks reportados son de recall a umbrales bajos de IoU (0,3 para cajas, 0,1 para máscaras), lo que refleja propuestas aproximadas, no localizaciones precisas.
- Etiqueta `type` poco fiable: el propio autor la describe como pista, no como clasificación.
- Riesgo de falsos positivos y negativos en el cribado; las propuestas requieren revisión humana obligatoria.
- Licencia del encoder sujeta a los términos de DINOv3, lo que puede condicionar el uso comercial; la licencia global del bundle no está disponible.
- Sin datos sobre sesgos demográficos, de adquisición o de equipo en el entrenamiento.
- Sin información sobre cuantización, lo que limita el despliegue en entornos con restricciones de memoria.
- Resolución de entrada fija (512 px en el lado corto, 1024 px máximo en el largo), lo que puede afectar a objetos muy pequeños.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cmseibold/chextra
- Paper (OpenReview): https://openreview.net/forum?id=RoWwewngwy
- Paquete `cxas` (instalación vía pip): https://pypi.org/project/cxas/
- DINOv3 (encoder base, Meta): no disponible en la información proporcionada
- Mask2Former (arquitectura base): no disponible en la información proporcionada
