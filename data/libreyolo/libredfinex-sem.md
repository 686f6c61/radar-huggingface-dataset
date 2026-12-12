# LibreYOLO/LibreDFINEx-sem

## Resumen

LibreDFINEx-sem es un modelo de segmentación semántica de imágenes derivado de D-FINE-seg X-Large, reempaquetado por el proyecto LibreYOLO para su uso dentro de su propia librería de inferencia. Resuelve el problema de la segmentación semántica densa en escenas urbanas: asigna a cada píxel de la imagen una de las 19 clases de Cityscapes (carretera, peatón, vehículo, señal de tráfico, etc.). Se trata de un modelo de 56,3 millones de parámetros que opera sobre un lienzo de entrada de 1024x2048 píxeles, el formato nativo de las imágenes de Cityscapes.

El modelo no introduce una arquitectura nueva: es una conversión de los pesos oficiales de D-FINE-seg X-Large para Cityscapes (repositorio ArgoSA/D-FINE-seg) al esquema de metadatos v1.0 de LibreYOLO. La innovación de D-FINE-seg sobre D-FINE es una cabeza de segmentación semántica sin consultas (query-free), que evita el mecanismo de queries de los modelos tipo DETR para producir máscaras densas directamente.

Es relevante ahora porque la librería LibreYOLO incorpora soporte de segmentación semántica de D-FINE en su rama `dev`, con entrega prevista en la versión 1.8.0. Las versiones anteriores de PyPI no pueden cargar este archivo, lo que limita su uso a esa rama o a releases posteriores. El modelo está pensado para investigación y evaluación en percepción urbana, no para despliegue comercial, debido a la licencia de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-seg (extensión de D-FINE con cabeza de segmentación semántica sin consultas) |
| Parametros totales | 56,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1024x2048 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Código Apache-2.0; pesos derivados de Cityscapes, solo uso no comercial |
| Formato de pesos | `.pt` (state dict de PyTorch envuelto en metadatos LibreYOLO schema v1.0) |

## Arquitectura y entrenamiento

D-FINE-seg parte de D-FINE, un detector de objetos basado en transformer con refinamiento iterativo de cajas, y le añade una cabeza de segmentación semántica sin consultas que produce logits densos por píxel para las 19 clases de Cityscapes. El modelo X-Large reportado tiene 56,3 M de parámetros y se entrena y evalúa a una resolución de 1024x2048 píxeles. La conversión de LibreYOLO no modifica las claves del state dict ni los parámetros aprendidos: solo envuelve los pesos con metadatos (`model_family="dfine"`, `size="x"`, `task="semantic"`, `nc=19`, nombres de clase y lienzo de entrada).

El entrenamiento se realizó sobre el dataset Cityscapes, del que los pesos son obras derivadas según el publicador original. No se dispone en la información proporcionada del número de tokens, composición exacta del dataset ni del uso de RLHF/DPO, que no aplican a un modelo de segmentación. La validación de la conversión se hizo en CPU: los pesos convertidos producen los mismos logits que el código upstream en la revisión `87169a0` (diferencia absoluta máxima 0.0) y el mismo mapa de etiquetas de extremo a extremo en un fotograma de 1024x2048. En imágenes de otros tamaños, LibreYOLO redimensiona los logits al tamaño original antes del argmax (upstream redimensiona el mapa de etiquetas), con menos del 1 % de píxeles distintos en las pruebas realizadas.

## Capacidades

- Segmentación semántica densa de escenas urbanas con 19 clases de Cityscapes.
- Salida de máscara semántica por píxel (`semantic_mask.data`, forma HxW con train IDs de Cityscapes).
- Procesamiento a resolución nativa de 1024x2048, con redimensionado automático de la entrada y de los logits para imágenes de otros tamaños.
- Integración con la API de LibreYOLO (`LibreYOLO(...).predict(...)`), que devuelve objetos de resultado con la máscara accesible.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- No dispone de capacidades multilingües ni de modo de razonamiento (thinking).

## Casos de uso

- Conducción autónoma y ADAS: segmentar fotogramas de cámara para identificar carretera, acera, peatones y vehículos, aprovechando la resolución 1024x2048 que coincide con la de cámaras de alta definición en vehículos.
- Análisis de vídeo de tráfico urbano: procesar secuencias de cámaras de vigilancia para cuantificar ocupación de carriles y presencia de viandantes, con la máscara por píxel como base de métricas.
- Investigación en percepción urbana: reproducir los resultados publicados (84,84 mIoU, 97,10 de precisión por píxel en Cityscapes `val`) como línea base para comparar nuevos métodos de segmentación semántica.
- Docencia y experimentación: usar la API sencilla de LibreYOLO para demostrar pipelines de segmentación semántica en cursos de visión por computador, con pesos ya empaquetados y validados contra el upstream.
- Etiquetado asistido de datasets: generar máscaras semánticas preliminares sobre imágenes urbanas para acelerar la anotación manual, revisando después las regiones de baja confianza.
- Análisis de accesibilidad urbana: detectar aceras, pasos de peatones y señalización en imágenes de calle para estudios de movilidad, siempre en contextos de investigación no comercial.
- Preprocesado para otros modelos: producir máscaras de región de interés (por ejemplo, cielo o vegetación) que alimenten etapas posteriores de detección o segmentación de instancias.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por la publicación original de D-FINE-seg, citados por LibreYOLO sin remedición propia:

| Benchmark | Metrica | Valor |
|---|---|---|
| Cityscapes `val` (1024x2048) | mIoU | 84,84 |
| Cityscapes `val` (1024x2048) | Precisión por píxel | 97,10 |

No se han publicado en la información disponible resultados de latencia, throughput ni comparativas con otros modelos de segmentación semántica medidos por LibreYOLO. La paridad CUDA y la latencia en GPU no fueron remedidas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 0,2 GB, lo que sugiere un peso en disco pequeño, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponible. La validación documentada se realizó en CPU; no se han publicado mediciones en GPU.
- Cabe en GPU de consumo: probablemente sí por el tamaño del modelo (56,3 M de parámetros), pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: la vía documentada es la librería LibreYOLO (rama `dev` o versión 1.8.0 en adelante) con la API `LibreYOLO("LibreDFINEx-sem.pt")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU Cityscapes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreDFINEx-sem | 56,3 M | 1024x2048 px | 84,84 (reportado por upstream) | Pesos no comerciales (Cityscapes) | Hugging Face, librería LibreYOLO |
| D-FINE-seg X-Large (upstream) | 56,3 M | 1024x2048 px | 84,84 | Pesos no comerciales (Cityscapes) | Hugging Face (ArgoSA/D-FINE-seg) |
| LibrePIDNets-sem | no disponible | no disponible | no disponible | no disponible | Hugging Face (LibreYOLO) |
| LibreDFINEx-seg | no disponible | no disponible | no disponible | no disponible | Hugging Face (LibreYOLO) |

Las dos alternativas de la misma familia (LibrePIDNets-sem y LibreDFINEx-seg) aparecen en el catálogo de LibreYOLO, pero no se dispone de sus especificaciones ni resultados en la información proporcionada. No se han identificado en la búsqueda otros modelos de segmentación semántica comparables con datos verificables.

## Limitaciones y advertencias

- Licencia de pesos restrictiva: los pesos son obras derivadas de Cityscapes y solo pueden distribuirse para uso no comercial (investigación, docencia, publicaciones científicas o experimentación personal). El uso comercial está prohibido por los términos de Cityscapes; el código, en cambio, es Apache-2.0.
- Compatibilidad de versión: solo la rama `dev` de LibreYOLO o la versión 1.8.0 en adelante pueden cargar el archivo; las releases anteriores de PyPI fallan.
- Dominio limitado: entrenado exclusivamente en Cityscapes (escenas urbanas europeas, 19 clases); el rendimiento en otros dominios (interiores, imágenes aéreas, otros países) no está caracterizado.
- Diferencias de preprocesado: en imágenes que no son de 1024x2048, LibreYOLO redimensiona los logits antes del argmax, mientras que upstream redimensiona el mapa de etiquetas; se observó menos del 1 % de píxeles distintos en las pruebas, pero es una diferencia a tener en cuenta en evaluaciones estrictas.
- Nombres de clase: dos clases se escriben `traffic light` y `traffic sign` en LibreYOLO, mientras que el mapa de etiquetas upstream usa `traffic-light` y `traffic-sign`; hay que ajustar el mapeo si se comparan salidas.
- Métricas no remedidas: mIoU, paridad CUDA y latencia en GPU no han sido verificadas por LibreYOLO; los valores de benchmark proceden de la publicación original.
- Riesgo de error en clases minoritarias: la precisión por píxel de 97,10 puede ocultar un rendimiento bajo en clases poco frecuentes (por ejemplo, motoristas o señales), típico en datasets desbalanceados como Cityscapes.
- Sin información sobre sesgos: no se han publicado análisis de sesgo demográfico, geográfico o de condiciones meteorológicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreDFINEx-sem
- Repositorio fuente D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg/tree/87169a0170aefc81f26d06251759692cc84daee2
- Checkpoint publicado upstream: https://huggingface.co/ArgoSA/D-FINE-seg/blob/79572c466448db97aa2b2f029c907d8e6b2a42fc/dfine_sem_x_cityscapes.pt
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- D-FINE original: https://github.com/Peterande/D-FINE
- Licencia de Cityscapes: https://www.cityscapes-dataset.com/license/
- Licencia del código D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg#license
- Catálogo de modelos LibreYOLO en Hugging Face: https://huggingface.co/models?library=libreyolo
