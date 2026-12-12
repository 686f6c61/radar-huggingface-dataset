# LibreYOLO/LibreDFINEl-sem

## Resumen

LibreDFINEl-sem es un modelo de segmentación semántica derivado de D-FINE-seg, desarrollado por el proyecto LibreYOLO. Repackagea los pesos Large de D-FINE-seg entrenados sobre Cityscapes (19 clases) para que sean cargables desde la librería LibreYOLO, manteniendo intactos los parámetros aprendidos y el diccionario de estado original. Resuelve el problema de integrar un segmentador semántico de alta calidad en el ecosistema LibreYOLO, que hasta la versión 1.8.0 no soportaba la familia D-FINE-seg.

El modelo emplea una arquitectura D-FINE (detector transformer con decodificación iterativa de cajas) extendida con una cabeza de segmentación semántica sin consultas (query-free). Cuenta con 24,97 millones de parámetros y opera sobre un lienzo de entrada de 1024x2048 píxeles, el tamaño nativo de Cityscapes. La salida es un mapa de máscaras semánticas con los 19 identificadores de entrenamiento de Cityscapes.

Es relevante ahora porque la librería LibreYOLO está ampliando su catálogo de tareas más allá de la detección, y este checkpoint permite a los usuarios de esa librería disponer de un segmentador semántico de referencia con métricas publicadas (83,80 mIoU y 96,93 de precisión por píxel en Cityscapes val). La licencia es mixta: código Apache 2.0, pero los pesos heredan las restricciones no comerciales de Cityscapes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-seg (detector transformer D-FINE con cabeza de segmentacion semantica query-free) |
| Parametros totales | 24,97 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; lienzo de entrada 1024x2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Codigo Apache 2.0; pesos derivados de Cityscapes con uso no comercial |
| Formato de pesos | .pt (checkpoint PyTorch con metadatos de esquema LibreYOLO v1.0) |

## Arquitectura y entrenamiento

D-FINE-seg parte de D-FINE, un detector transformer que sustituye la regresión directa de cajas por una refinación iterativa de distribuciones de probabilidad, y le añade una cabeza de segmentación semántica sin consultas (query-free). LibreDFINEl-sem corresponde a la variante Large de esa familia. El modelo fue entrenado sobre el dataset Cityscapes con 19 clases semánticas y un lienzo de 1024x2048 píxeles; no se dispone de información sobre el número de tokens, la composición exacta del dataset ni el uso de RLHF o DPO (no aplicable a segmentación).

La modificación introducida por LibreYOLO es puramente de empaquetado: envuelve el state dict original en metadatos de esquema v1.0 (`model_family="dfine"`, `size="l"`, `task="semantic"`, `nc=19`, nombres de clase de Cityscapes y lienzo 1024x2048). Los pesos y las claves del state dict no se alteran. La conversión se realiza con `weights/convert_dfine_weights.py` del repositorio de LibreYOLO. La validación en CPU confirma paridad de logits con el código upstream (diferencia absoluta máxima de 0,0) y menos del 1 % de píxeles distintos en marcos de tamaño no nativo, debido a que LibreYOLO redimensiona los logits antes del argmax mientras que upstream redimensiona el mapa de etiquetas.

## Capacidades

- Segmentación semántica de escenas urbanas en 19 clases de Cityscapes (carretera, acera, edificio, vegetación, cielo, persona, vehículo, etc.).
- Generación de máscaras densas por píxel con identificadores de entrenamiento de Cityscapes, listas para evaluación o postproceso.
- Inferencia sobre marcos de cualquier resolución: el modelo redimensiona la entrada al lienzo 1024x2048 y devuelve los logits al tamaño original antes del argmax.
- Integración nativa con la API de LibreYOLO (`LibreYOLO("LibreDFINEl-sem.pt")`), con acceso al resultado mediante `result.semantic_mask.data`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo exclusivamente de visión.
- No dispone de modo thinking, visión-lenguaje, audio ni otras capacidades generativas.

## Casos de uso

- Conducción autónoma y ADAS: el modelo segmenta la escena urbana en 19 clases a resolución nativa de Cityscapes, lo que permite identificar carretera, acera, peatones y vehículos para planificación de trayectorias y sistemas de asistencia.
- Análisis de vídeo urbano: al procesar marcos de 1024x2048 con precisión por píxel del 96,93 %, resulta adecuado para estudios de ocupación de vía, conteo de peatones y monitorización de infraestructura viaria.
- Etiquetado asistido de datasets: las máscaras semánticas generadas pueden servir como preetiquetas para anotación humana en proyectos de percepción, reduciendo el coste de anotación densa.
- Investigación en segmentación semántica: sirve como baseline reproducible con métricas publicadas (83,80 mIoU) para comparar nuevas arquitecturas sobre Cityscapes val.
- Docencia y experimentación: al estar empaquetado en LibreYOLO y ejecutarse en CPU con paridad verificada, permite experimentar con segmentación semántica sin infraestructura GPU dedicada.
- Integración en pipelines de robótica móvil: la máscara semántica por píxel alimenta módulos de navegación y evitación de obstáculos en entornos urbanos estructurados.
- Prototipado de sistemas de realidad aumentada urbana: la segmentación de cielo, edificios y vegetación facilita la composición de capas virtuales sobre vídeo en directo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| Cityscapes val (1024x2048) | mIoU | 83,80 |
| Cityscapes val (1024x2048) | Precision por pixel | 96,93 |

Los valores proceden de la release original de D-FINE-seg y no han sido re-medidos por LibreYOLO. No se dispone de latencia en GPU ni de comparación con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 24,97 M de parámetros el peso en FP32 ronda los 100 MB, por lo que la memoria vendrá dominada por las activaciones del lienzo 1024x2048.
- GPU recomendadas: no disponibles; por el tamaño del modelo, una GPU consumer con suficiente memoria para activaciones a 1024x2048 debería ser suficiente, pero no se confirma en la documentación.
- Cabe en GPU consumer: previsiblemente sí, aunque no hay medición oficial de VRAM ni de latencia.
- Opciones de despliegue: librería LibreYOLO (rama `dev` o versión 1.8.0 en adelante); las versiones anteriores de PyPI no pueden cargar este archivo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no medidos; la model card indica explícitamente que la latencia en GPU no se ha re-evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mIoU Cityscapes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreDFINEl-sem | 24,97 M | 1024x2048 | 83,80 | Codigo Apache 2.0; pesos no comerciales | Hugging Face (LibreYOLO) |
| LibrePIDNets-sem | no disponible | no disponible | 83 (segun listado de HF) | no disponible | Hugging Face (LibreYOLO) |
| LibreSegformerb2-sem | no disponible | no disponible | no disponible | no disponible | Hugging Face (LibreYOLO) |

La información disponible sobre los modelos alternativos del ecosistema LibreYOLO es limitada; no se dispone de parámetros, contexto ni licencia detallados para LibrePIDNets-sem ni LibreSegformerb2-sem más allá de su existencia en el catálogo.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse exclusivamente sobre Cityscapes (ciudades alemanas), el modelo puede degradarse en escenas de otras regiones geográficas, condiciones meteorológicas extremas o iluminación nocturna no representadas en el dataset.
- Riesgo de alucinación: en segmentación semántica se traduce en asignación errónea de clases en píxeles ambiguos u ocluidos; no hay estimación de calibración publicada.
- Limitaciones de contexto o idioma: no procesa lenguaje; su dominio es la imagen urbana. No se documentan idiomas soportados porque no aplica.
- Restricciones de licencia: los pesos son obras derivadas de Cityscapes y heredan sus términos de uso; solo pueden distribuirse para fines no comerciales (investigación académica, docencia, publicaciones científicas o experimentación personal). El uso comercial requiere licencia separada de Cityscapes.
- Caveat de producción: requiere LibreYOLO 1.8.0 o la rama `dev`; las versiones anteriores de PyPI no cargan el archivo. La paridad con upstream solo se verificó en CPU; no se ha medido paridad en CUDA ni latencia en GPU.
- Diferencia menor en marcos de tamaño no nativo: LibreYOLO redimensiona los logits antes del argmax y upstream redimensiona el mapa de etiquetas, lo que produce diferencias en menos del 1 % de píxeles en los marcos probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreDFINEl-sem
- Repositorio D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg
- Revisión de código D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg/tree/87169a0170aefc81f26d06251759692cc84daee2
- Checkpoint original D-FINE-seg: https://huggingface.co/ArgoSA/D-FINE-seg/blob/79572c466448db97aa2b2f029c907d8e6b2a42fc/dfine_sem_l_cityscapes.pt
- Repositorio D-FINE: https://github.com/Peterande/D-FINE
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Documentación LibreYOLO v1.4.0: https://www.libreyolo.com/docs/v1.4.0
- Documentación LibreYOLO v1.3.0: https://www.libreyolo.com/docs/v1.3.0
- Modelos compatibles con LibreYOLO en Hugging Face: https://huggingface.co/models?library=libreyolo
- Licencia de Cityscapes: https://www.cityscapes-dataset.com/license/
- Términos de uso de Cityscapes: https://www.cityscapes-dataset.com/
