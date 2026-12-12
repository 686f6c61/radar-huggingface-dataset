# mrx-31415/auto-seek

## Resumen

Auto Seek es un conjunto de modelos de visión por computador publicados por el usuario mrx-31415 en Hugging Face, pensados como motor de inferencia del plugin homónimo para el servidor de medios autoalojado Stash. Su función concreta es localizar el inicio del contenido principal de un vídeo para que el reproductor pueda saltarse la introducción. No es un modelo de lenguaje ni un clasificador de imágenes genérico: es un detector temporal de actos sobre fotogramas sueltos, empaquetado en ONNX y derivado de codificadores de imagen CLIP y PE-Core.

El repositorio contiene tres variantes de pesos (`b32 v2`, `pecb16 v2` y `pecl14 v1`) más cabezas temporales auxiliares, todas con cuantización dinámica int8 selectiva y licencia MIT. Cada modelo puntúa un fotograma con 28 salidas probabilísticas correspondientes a actos concretos, y el plugin combina esas puntuaciones con la posición del fotograma en el vídeo para bisecar y encontrar el primer instante que supera un umbral.

La relevancia es acotada pero clara: demuestra un patrón útil de reutilización de codificadores CLIP con ajuste fino ligero para una tarea de segmentación temporal muy específica, con métricas de acierto publicadas sobre vídeos retenidos y decisiones de cuantización documentadas con correlaciones medidas frente al modelo en coma flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imagen tipo ViT (CLIP ViT-B/32, PE-Core ViT-B/16 y PE-Core ViT-L/14) con cabeza de clasificación de 28 actos y cabeza temporal auxiliar |
| Parametros totales | no disponible (los ficheros ONNX pesan 119 MB, 148 MB y 400 MB respectivamente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por fotograma: 224 × 224 × 3 píxeles más un vector de posición de 3 valores) |
| Tipos de cuantizacion | int8 dinámica en la mayoría de pesos, con capas críticas en float32 (patch embedding y cuatro capas MLP/atención en b32 v2; capa MLP del bloque 6 y capas de salida en pecb16 v2) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (un fichero por modelo más un fichero `-head.onnx` de cabeza temporal) |

## Arquitectura y entrenamiento

Cada variante parte de un codificador de imagen preentrenado: CLIP ViT-B/32 y ViT-B/16 con pesos LAION-2B, y PE-Core ViT-B/16 y ViT-L/14 de Meta. Sobre ese codificador se ajustan los últimos bloques del transformer (tres en la versión v1, seis en v2) y una capa de salida pequeña que produce 28 puntuaciones en el rango 0–1. La entrada es un tensor `pixels` uint8 de forma `N × 224 × 224 × 3` en RGB, recortado al cuadrado central del fotograma con el lado corto escalado a 224, más un tensor `q` float32 de forma `N × 3` con la posición en el vídeo (proporción de la duración, minutos desde el inicio y duración en horas). La normalización propia de cada modelo está incluida en el grafo, de modo que se pueden alimentar directamente bytes crudos de `ffmpeg`.

El entrenamiento se hizo sobre fotogramas de una biblioteca privada, etiquetados a partir de marcadores de capítulo emparejados automáticamente con los fotogramas y con etiquetas suaves procedentes de un modelo profesor. La versión v2 incorpora además fotogramas revisados a mano y respuestas de test verificadas manualmente. El material de entrenamiento no se distribuye. La cuantización se ajustó empíricamente: en v2, aplicar int8 a la MLP del bloque 6 degradaba la correlación con el modelo float a 0,86, por lo que esa capa y las de salida se mantienen en float32, lo que recupera una correlación de 0,994 sin coste de velocidad. El modelo se evaluó con 210 vídeos retenidos con inicios verificados a mano, y la búsqueda del plugin acierta dentro de 60 segundos del inicio real en el 78 % de los casos para la etapa por defecto (oral, manos o sexo), el 76 % para «besos o posterior» y el 65 % para posiciones sexuales con la variante b16 v2.

## Capacidades

- Clasificación de fotogramas en 28 categorías de actos, con puntuaciones independientes por categoría (varias pueden activarse a la vez).
- Detección del inicio del contenido principal de un vídeo mediante bisección sobre la curva de puntuación a lo largo del tiempo.
- Etapas configurables por el usuario: «besos o posterior», «oral, manos o sexo» (por defecto) y «posiciones sexuales».
- Entrada de posición temporal (`q`) que permite a la cabeza temporal contextualizar el fotograma dentro de la duración del vídeo.
- Procesamiento directo de bytes RGB crudos de `ffmpeg` sin preprocesado externo, gracias a la normalización incluida en el grafo ONNX.
- Tres puntos de equilibrio precisión/velocidad: b32 v2 (unos 0,02 s por fotograma en dos hilos de CPU de escritorio), pecb16 v2 (unas cuatro veces más lento) y pecl14 v1 (el más preciso y el más lento).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni diálogo; es exclusivamente un clasificador visual por fotograma.

## Casos de uso

- Saltar introducciones en un servidor Stash: el plugin muestrea un fragmento del vídeo, localiza la zona donde cambia la puntuación de la etapa elegida y biseca hasta el primer fotograma que supera el umbral, comprobándolo junto con otro fotograma diez segundos posterior. Es el caso de uso nativo y el único documentado por el autor.
- Indexación automática de bibliotecas multimedia: las 28 puntuaciones por fotograma permiten generar metadatos temporales y marcar segmentos sin intervención manual, reutilizando el mismo pipeline de muestreo del plugin.
- Preetiquetado para revisión humana: las salidas probabilísticas sirven como propuesta inicial que un revisor corrige, reduciendo el coste de anotar manualmente marcas de capítulo o inicios de escena.
- Filtrado y moderación de contenido: al ser un clasificador de actos explícitos, puede emplearse para detectar y separar material para adultos en flujos de ingesta, aunque el autor lo etiqueta como `not-for-all-audiences`.
- Investigación en segmentación temporal débilmente supervisada: el enfoque de ajustar solo los últimos bloques de un CLIP congelado y una cabeza temporal pequeña es un patrón reproducible para tareas de localización de eventos con pocos datos etiquetados.
- Despliegue en CPU sin GPU: con 119 MB en int8 y 0,02 s por fotograma en dos hilos, la variante b32 v2 puede ejecutarse en servidores domésticos de bajo consumo donde no hay acelerador disponible.
- Integración en pipelines ONNX Runtime: al incluir la normalización en el grafo y aceptar bytes crudos, encaja en etapas de preprocesado ya existentes basadas en `ffmpeg` sin dependencias adicionales de Python.

## Benchmarks y rendimiento

El autor publica métricas de acierto del plugin (no benchmarks estándar de clasificación) sobre vídeos retenidos con inicios verificados a mano. La tabla siguiente recoge el porcentaje de casos en que la búsqueda cae dentro de 60 segundos del inicio real, con umbral 0,8 y comprobación de cada fotograma junto con otro diez segundos después:

| Etapa | b32 v1 | b16 v1 | b16 v2 |
|---|---|---|---|
| Oral, manos o sexo (por defecto) | 77 % | 77 % | 78 % |
| Besos o posterior | 76 % | 76 % | 76 % |
| Posiciones sexuales | 38 % | 42 % | 65 % |

Métricas adicionales publicadas por el autor:

| Métrica | Valor |
|---|---|
| AUC media por acto, b32 v2 (int8) | 0,785 |
| AUC media por acto, b32 v1 | 0,763 |
| AUC media por acto, pecb16 v2 (int8) | 0,817 |
| Acierto dentro de 60 s, pecb16 v2, 396 vídeos retenidos | 89,6 % |
| Acierto dentro de 60 s, ronda anterior, mismos vídeos | 88,9 % |
| Correlación con el modelo float, con MLP del bloque 6 en int8 | 0,86 |
| Correlación con el modelo float, con esa capa en float32 | 0,994 |
| Llamadas de fingering dentro de sexo u oral en ella, pecb16 v2 → v3d | 66 → 24 |
| Porcentaje de oral en fotogramas solo de handjob, pecb16 v1 → v2 | 0,77 → 0,58 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de fichero, entre aproximadamente 0,2 GB y 0,6 GB en memoria al cargar cada variante ONNX.
- GPU recomendadas: no especificadas por el autor; cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) puede ejecutar los modelos, y las variantes pequeñas no necesitan acelerador.
- Cabe en GPU de consumo: sí, con margen amplio; los tres ficheros (119 MB, 148 MB y 400 MB) caben en cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración directa en el plugin de Stash y cualquier runtime compatible con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 0,02 s por fotograma con la variante b32 v2 en dos hilos de CPU de escritorio; la variante pecb16 v2 es unas cuatro veces más lenta y la pecl14 v1 la más lenta de las tres. El autor recomienda puntuar un fotograma por llamada porque la cuantización dinámica hace que los resultados dependan del tamaño del lote.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auto Seek (b32 v2) | Clasificador temporal de actos sobre CLIP ViT-B/32 | no disponible (119 MB ONNX) | 224 × 224 × 3 por fotograma + vector de posición | MIT | Hugging Face, ONNX |
| Auto Seek (pecb16 v2) | Clasificador temporal sobre PE-Core ViT-B/16 | no disponible (148 MB ONNX) | 224 × 224 × 3 por fotograma + vector de posición | MIT | Hugging Face, ONNX |
| Auto Seek (pecl14 v1) | Clasificador temporal sobre PE-Core ViT-L/14 | no disponible (400 MB ONNX) | 224 × 224 × 3 por fotograma + vector de posición | MIT | Hugging Face, ONNX |
| CLIP ViT-B/32 LAION-2B (modelo base) | Codificador imagen-texto | no disponible | 224 × 224 × 3 | MIT (según el repositorio base) | Hugging Face |
| PE-Core B16-224 (modelo base) | Codificador imagen-texto | no disponible | 224 × 224 × 3 | no disponible en la información proporcionada | Hugging Face |

No se dispone de datos de benchmarks comparables con otros detectores de escenas o clasificadores de contenido para adultos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para detectar actos explícitos; las etiquetas incluyen `not-for-all-audiences` y su uso previsto es el filtrado y la navegación en bibliotecas privadas de contenido para adultos.
- Puntos débiles documentados por el autor: los finales (en el cuerpo, en la boca) suelen detectarse demasiado pronto y el `creampie` casi nunca se encuentra.
- La salida `started` está sin entrenar y debe ignorarse.
- El rendimiento en la etapa de posiciones sexuales es bajo en las variantes v1 (38–42 %) y mejora solo hasta el 65 % en b16 v2.
- La cuantización dinámica hace que las puntuaciones dependan del tamaño del lote; hay que puntuar un fotograma por llamada para obtener resultados reproducibles.
- El material de entrenamiento es privado y no se distribuye, lo que impide auditar la composición del dataset y los sesgos asociados.
- La licencia MIT permite uso comercial, pero el contenido y el dominio de aplicación conllevan obligaciones legales y de moderación que el autor no cubre.
- No procesa texto ni audio, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de las métricas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrx-31415/auto-seek
- Repositorio del plugin Auto Seek para Stash: https://github.com/mrx-31415/stash-auto-seek
- Servidor de medios Stash: https://stashapp.cc
- Modelo base CLIP ViT-B/32 LAION-2B: https://huggingface.co/laion/CLIP-ViT-B-32-laion2B-s34B-b79K
- Modelo base CLIP ViT-B/16 LAION-2B: https://huggingface.co/laion/CLIP-ViT-B-16-laion2B-s34B-b88K
- Modelo base SigLIP2 SO400M: https://huggingface.co/google/siglip2-so400m-patch14-224
- Modelo base PE-Core B16-224: https://huggingface.co/facebook/PE-Core-B16-224
- Modelo base PE-Core L14-336: https://huggingface.co/facebook/PE-Core-L14-336
