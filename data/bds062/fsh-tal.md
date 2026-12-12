# bds062/fsh-tal

## Resumen

FSH-TAL es un modelo de localización temporal de acciones (temporal action localization, TAL) especializado en el análisis automatizado del comportamiento de peces cíclidos. Lo desarrolla el autor bds062 y se presenta como el material de pesos asociado al artículo "Automated Temporal Localization of Behavior in Cichlid Fish with Few-Shot Trajectory Tokens", aceptado en WACV 2027. El modelo resuelve el problema de identificar y delimitar en el tiempo qué comportamiento ejecuta un pez dentro de una grabación de vídeo, a partir de trayectorias extraídas previamente con SAM 3.1.

A diferencia de los modelos de lenguaje, FSH-TAL no procesa texto ni genera respuestas: es un localizador de acciones sobre secuencias de trayectorias. Se compone de un backbone MIL denominado Trokens++ (537 MB) entrenado sobre las 17 grabaciones del conjunto, y de un localizador ligero (63 MB) que produce las predicciones temporales. El repositorio incluye además los cinco localizadores de validación cruzada de 5 folds y los bancos de características asociados, lo que facilita la reproducibilidad del artículo.

Su relevancia actual reside en el enfoque few-shot sobre tokens de trayectoria: en lugar de depender de grandes volúmenes de vídeo anotado, trabaja con representaciones de trayectoria derivadas de un modelo de segmentación (SAM 3.1) y generaliza con pocos ejemplos por comportamiento. El repositorio ocupa 6,0 GB, no registra descargas y la licencia está pendiente de finalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Localizador temporal sobre backbone MIL Trokens++ (tokens de trayectoria) |
| Parametros totales | no disponible (pesos: 63 MB localizador + 537 MB backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencias de trayectoria a 4 fps en sesiones de 24 s) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de vídeo, no de texto) |
| Licencia | other / license-tbd (pendiente de finalizar con la publicación) |
| Formato de pesos | PyTorch `.pt` (checkpoints y backbone) y `.npy` (bancos de características) |

## Arquitectura y entrenamiento

FSH-TAL se apoya en un backbone de Multiple Instance Learning (MIL) llamado Trokens++, que opera sobre tokens de trayectoria en lugar de píxeles de vídeo. Las entradas provienen de seguimientos generados con SAM 3.1 usando el prompt "fish", transmitidos a 4 fps en sesiones de 24 segundos. Sobre esas representaciones, el localizador produce intervalos temporales con puntuación de comportamiento, evaluados mediante mAP a umbrales de IoU entre 0,1 y 0,7.

El entrenamiento se realizó sobre las 17 grabaciones del conjunto de datos `bds062/cichlid-behavior-pairs`. El repositorio publica dos configuraciones: un modelo "release" entrenado con las 17 grabaciones y cinco localizadores de validación cruzada de 5 folds, donde cada fold se entrena con las 13-14 grabaciones restantes y se evalúa con el banco de características de su fold. Cada localizador de validación cruzada se puntúa en su época final, obteniendo 41,0 de mAP medio (IoU 0,1-0,7) sobre las 17 grabaciones retenidas. No se detalla en la información disponible la composición exacta del dataset, el uso de RLHF/DPO (no aplicable a esta tarea) ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Localización temporal de comportamientos de cíclidos en vídeo, delimitando intervalos de inicio y fin.
- Clasificación de comportamientos a partir de trayectorias de seguimiento generadas por SAM 3.1.
- Aprendizaje few-shot: los localizadores de validación cruzada se entrenan con 13-14 grabaciones y generalizan a grabaciones no vistas.
- Procesamiento de secuencias de trayectoria muestreadas a 4 fps en sesiones de 24 segundos.
- Evaluación con métricas estándar de TAL (mAP a IoU 0,1-0,7).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Análisis etológico automatizado: el modelo permite anotar automáticamente intervalos de comportamiento en grabaciones de laboratorio, sustituyendo el etiquetado manual y reduciendo el coste de estudios de conducta en cíclidos.
- Reproducción de experimentos de WACV 2027: los cinco folds y sus bancos de características permiten replicar exactamente las métricas del artículo sin reentrenar el backbone.
- Evaluación de nuevos backbones de seguimiento: al separar el backbone de características del localizador, se puede sustituir SAM 3.1 por otro tracker y medir el impacto en mAP con los mismos folds.
- Detección de eventos de comportamiento en vídeo de larga duración: con sesiones de 24 s a 4 fps, el modelo puede encadenarse sobre grabaciones continuas para generar líneas temporales de actividad.
- Filtrado y curación de datasets de comportamiento animal: el localizador puede preetiquetar candidatos que después revisa un experto, acelerando la construcción de corpus anotados.
- Investigación comparativa entre especies o condiciones: al ser few-shot, permite adaptar el localizador a nuevos conjuntos de grabaciones con pocas muestras y comparar patrones temporales entre grupos experimentales.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| mAP medio (IoU 0,1-0,7) | 41,0 | Media de los 5 localizadores de validación cruzada sobre las 17 grabaciones retenidas |

No se han publicado en la información disponible resultados comparativos con otros modelos de TAL ni desgloses por umbral de IoU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos del localizador (63 MB) y del backbone (537 MB) son ligeros, pero el coste real depende del extractor de trayectorias SAM 3.1.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los pesos, una GPU consumer reciente sería suficiente para el localizador, mientras que SAM 3.1 requiere más memoria.
- Cabe en GPU consumer: probable para el localizador y el backbone por su tamaño en disco, aunque no se confirma en la documentación.
- Opciones de despliegue: no disponible; el repositorio de GitHub del autor es la referencia para el pipeline de uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de localización temporal de acciones ni con sistemas de análisis de comportamiento animal.

## Limitaciones y advertencias

- Licencia pendiente de finalizar (license-tbd): es necesario contactar con los autores antes de cualquier reutilización, incluido el uso comercial.
- Modelo específico de dominio: entrenado únicamente con cíclidos y con el pipeline de seguimiento SAM 3.1; su generalización a otras especies o trackers no está validada.
- Dependencia del extractor de trayectorias: la calidad de las predicciones está condicionada por los seguimientos de SAM 3.1 con el prompt "fish".
- Riesgo de falsos positivos y negativos en la delimitación temporal, con mAP medio de 41,0 que deja margen de mejora.
- Sin datos publicados sobre sesgos, robustez ante oclusiones, cambios de iluminación o variaciones de resolución.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni genera texto explicativo.
- El repositorio no registra descargas y la documentación de uso está fuera de la model card, en el repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bds062/fsh-tal
- Dataset asociado: https://huggingface.co/datasets/bds062/cichlid-behavior-pairs
- Código y pipeline: https://github.com/bds062/FSH-TAL
