# LibreYOLO/LibreDFINEm-sem

## Resumen

LibreDFINEm-sem es un modelo de segmentación semántica derivado de D-FINE-seg (variante Medium) y reempaquetado por el proyecto LibreYOLO para su uso dentro de su propia librería. Resuelve la tarea de segmentación semántica densa sobre imágenes urbanas, con 19 clases correspondientes al conjunto de datos Cityscapes. El modelo no introduce arquitectura nueva: es una conversión de pesos del checkpoint original `dfine_sem_m_cityscapes.pt` publicado por ArgoSA, envuelto en el esquema de metadatos de LibreYOLO (schema v1.0) para que pueda cargarse con la API unificada de la librería.

La relevancia de este artefacto es de integración más que de investigación: permite usar un modelo de segmentación semántica de D-FINE dentro del mismo flujo de trabajo que los modelos de detección de LibreYOLO, con una única interfaz `LibreYOLO(...)` y una salida de máscara semántica en identificadores de entrenamiento de Cityscapes. El modelo tiene 15,95 millones de parámetros y opera sobre un lienzo de entrada de 1024x2048 píxeles, que es la resolución con la que fue entrenado.

El checkpoint se publica con fecha de diciembre de 2026, sin descargas ni interacciones registradas en el momento de la consulta. La licencia es mixta: el código es Apache 2.0, pero los pesos son derivados del dataset Cityscapes y heredan sus términos de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-seg (extensión de D-FINE con cabeza de segmentación semántica sin consultas) |
| Parametros totales | 15,95 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; lienzo de entrada 1024x2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Código Apache 2.0; pesos con licencia Cityscapes no comercial (`apache-2.0-code--cityscapes-non-commercial-weights`) |
| Formato de pesos | `.pt` (PyTorch, state dict envuelto en metadatos LibreYOLO schema v1.0) |

## Arquitectura y entrenamiento

D-FINE-seg parte de D-FINE, un detector basado en transformer con refinamiento iterativo de cajas (D-FINE original, autores de 2024, Apache 2.0), y le añade una cabeza de segmentación semántica sin consultas (query-free). El resultado es un modelo que produce directamente un mapa denso de etiquetas por píxel, sin mecanismo de queries tipo Mask2Former. La variante Medium (m) tiene 15,95 M de parámetros y se entrenó sobre Cityscapes con un lienzo de 1024x2048 píxeles, cubriendo las 19 clases de entrenamiento del dataset.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica), la composición exacta del dataset más allá de Cityscapes, ni si hubo etapas de ajuste fino adicionales. La conversión realizada por LibreYOLO no modifica claves del state dict ni parámetros aprendidos: solo envuelve el checkpoint original con metadatos (`model_family="dfine"`, `size="m"`, `task="semantic"`, `nc=19`, nombres de clase y lienzo de entrada). La validación reportada en CPU confirma que los logits coinciden con el código upstream (diferencia absoluta máxima 0,0) y que el mapa de etiquetas end-to-end es idéntico en un fotograma de 1024x2048; en otros tamaños, la diferencia es inferior al 1 % de píxeles porque LibreYOLO redimensiona los logits antes del argmax mientras que upstream redimensiona el mapa de etiquetas.

## Capacidades

- Segmentación semántica densa de imágenes urbanas con 19 clases de Cityscapes (carretera, acera, edificio, vegetación, cielo, persona, vehículos, señales, etc.).
- Salida de máscara semántica en identificadores de entrenamiento de Cityscapes (`semantic_mask.data`, forma HxW).
- Redimensionado automático de la imagen al lienzo 1024x2048 y reescalado de logits al tamaño original antes del argmax.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la imagen de entrada.

## Casos de uso

- Segmentación de escenas urbanas para conducción autónoma o asistencia a la conducción: el modelo genera máscaras densas por clase sobre fotogramas de cámara, útiles para identificar carretera, acera, peatones y vehículos en pipelines de percepción.
- Análisis de imágenes de videovigilancia urbana: permite separar regiones de calzada, zonas peatonales y obstáculos en flujos de vídeo, con un coste computacional bajo gracias a sus 15,95 M de parámetros.
- Etiquetado asistido de datasets: el modelo puede preanotar máscaras semánticas sobre imágenes de ciudad y reducir el trabajo manual en la creación de nuevos conjuntos de datos.
- Investigación en percepción visual: sirve como baseline reproducible de D-FINE-seg Medium dentro de la API de LibreYOLO, facilitando comparaciones con otros modelos de la misma familia.
- Prototipado de sistemas de mapeo urbano: la máscara por clase permite extraer capas de edificios, vegetación y vías para generar mapas temáticos a partir de imágenes aéreas o de street-level.
- Integración en aplicaciones de robótica móvil en entornos urbanos: la segmentación de acera y calzada alimenta módulos de planificación de trayectorias en robots de reparto o vehículos de interior/exterior.
- Demostraciones y docencia: al ser un checkpoint pequeño y con licencia de código permisiva, es adecuado para prácticas de segmentación semántica en cursos de visión por computador.

## Benchmarks y rendimiento

Los datos proceden de la release original de D-FINE-seg y no han sido re-medidos por LibreYOLO.

| Benchmark | Métrica | Valor |
|---|---|---|
| Cityscapes val (1024x2048) | mIoU | 81,41 |
| Cityscapes val (1024x2048) | Pixel accuracy | 96,55 |

No se han publicado en la información disponible resultados de latencia, throughput ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 15,95 M de parámetros y entrada 1024x2048, el modelo es ligero y cabe holgadamente en GPUs de consumo, aunque no se han medido cifras.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente en FP32; no confirmado.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros, aunque la resolución de entrada 1024x2048 incrementa el uso de memoria de activaciones.
- Opciones de despliegue: la librería `libreyolo` (rama `dev` o versión 1.8.0 en adelante). Las versiones anteriores de PyPI no pueden cargar este archivo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no medidos por LibreYOLO; la validación reportada es en CPU y no incluye tiempos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | mIoU Cityscapes | Licencia |
|---|---|---|---|---|---|
| LibreDFINEm-sem | 15,95 M | Segmentación semántica | 1024x2048 | 81,41 (reportado upstream) | Código Apache 2.0, pesos no comerciales |
| D-FINE-seg Medium (upstream) | 15,95 M | Segmentación semántica | 1024x2048 | 81,41 | Código Apache 2.0, pesos no comerciales |
| LibrePIDNets-sem | no disponible | Segmentación semántica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas como Mask2Former, SegFormer o DeepLabv3+ en las mismas condiciones; la información proporcionada no incluye sus resultados ni configuraciones equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente con Cityscapes, el modelo está sesgado hacia escenas urbanas de ciudades europeas y puede degradarse en entornos rurales, interiores o países con distinta morfología viaria.
- Riesgo de alucinación: como todo modelo de segmentación, puede producir máscaras plausibles pero incorrectas en píxeles ambiguos u ocluidos; no hay evaluación de calibración.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje ni multilingüe; la entrada es una imagen y la salida es una máscara de 19 clases.
- Restricciones de licencia: los pesos son derivados de Cityscapes y heredan sus términos de uso, que permiten distribución para investigación académica, docencia, publicaciones científicas y experimentación personal, pero no para fines comerciales. El código es Apache 2.0, pero eso no cubre los pesos.
- Caveat de producción: requiere LibreYOLO 1.8.0 o la rama `dev`; las versiones anteriores de PyPI no cargan el archivo. La paridad en CUDA y la latencia en GPU no han sido verificadas por LibreYOLO.
- Diferencias menores en el etiquetado: los nombres de clase `traffic light` y `traffic sign` se escriben con espacio en LibreYOLO, mientras que el mapa upstream usa guion.
- En imágenes de tamaño distinto a 1024x2048, la estrategia de redimensionado difiere de upstream y puede producir diferencias inferiores al 1 % de píxeles en la máscara final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreDFINEm-sem
- Repositorio de código D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg/tree/87169a0170aefc81f26d06251759692cc84daee2
- Checkpoint original publicado: https://huggingface.co/ArgoSA/D-FINE-seg/blob/79572c466448db97aa2b2f029c907d8e6b2a42fc/dfine_sem_m_cityscapes.pt
- D-FINE original: https://github.com/Peterande/D-FINE
- Repositorio de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Licencia de Cityscapes: https://www.cityscapes-dataset.com/license/
- Listado de modelos LibreYOLO en Hugging Face: https://huggingface.co/models?library=libreyolo&p=4&sort=trending
