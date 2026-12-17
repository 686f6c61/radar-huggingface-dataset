# gatheluck/raev2-k7-ucf101-probes

## Resumen

`gatheluck/raev2-k7-ucf101-probes` es un conjunto de sondas de clasificación de vídeo publicadas por el usuario gatheluck sobre el modelo base `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3 ViT-L/16, preentrenado por Meta con el dataset LVD-1689M). El repositorio se etiqueta como `vision-model-baselines`, `ucf101` y `video-classification`, lo que indica que contiene cabezales de clasificación (probes) entrenados sobre características extraídas del backbone DINOv3 para la tarea de reconocimiento de acciones en vídeo del benchmark UCF101.

El nombre "raev2-k7" sugiere una variante de evaluación concreto (posiblemente k=7 fotogramas o clips por muestra) dentro de una familia de experimentos "rae" versión 2, pero la información disponible no detalla la configuración exacta. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con un conjunto de pesos de sondas ligeras (cabezales lineales o MLP) más que con un modelo completo.

Su relevancia es metodológica: sirve como referencia reproducible para evaluar la calidad de las representaciones de DINOv3 en tareas de vídeo, y permite comparar cabezales de clasificación sobre un backbone congelado sin necesidad de reentrenar el ViT-L/16. El acceso está restringido (gated) y requiere aceptar las condiciones de la licencia DINOv3 en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ViT-L/16 (DINOv3) con cabezales de sonda para clasificación de vídeo (detalles de los cabezales no disponibles) |
| Parametros totales | No disponible (el repo ocupa 0,0 GB; el backbone DINOv3 ViT-L/16 tiene del orden de 300 M de parámetros, pero no se confirma en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; depende del número de fotogramas y resolución de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea visual, sin componente lingüístico) |
| Licencia | DINOv3 (`license: other`, acceso restringido/gated) |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov3-vitl16-pretrain-lvd1689m`, un Vision Transformer de DINOv3 con parches de 16x16 y escala "large" (ViT-L), preentrenado de forma autosupervisada sobre el corpus de imágenes LVD-1689M. DINOv3 produce representaciones densas de alta calidad que se reutilizan habitualmente como extractor congelado para tareas downstream, incluidas tareas de vídeo donde cada fotograma se codifica por separado y se agrega la información temporal.

El repositorio `raev2-k7-ucf101-probes` corresponde a sondas entrenadas sobre esas representaciones para clasificar las 101 clases de acciones de UCF101. No se dispone de información sobre el número de tokens de entrenamiento de las sondas, la composición del dataset de sondas, si se aplicó agregación temporal (pooling, atención temporal o concatenación de k fotogramas), ni si hubo ajuste fino del backbone. Tampoco se documenta ninguna innovación técnica específica más allá del uso de DINOv3 como extractor.

## Capacidades

- Clasificación de acciones en vídeo sobre las 101 clases del benchmark UCF101.
- Extracción de características visuales por fotograma mediante el backbone DINOv3 ViT-L/16.
- Evaluación de representaciones congeladas (linear probing o probes similares) para tareas de vídeo.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta capacidad multilingüe ni de generación de texto.
- No se documenta modo de razonamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Evaluación de representaciones de DINOv3 en vídeo: usar las sondas como línea base reproducible para medir cuánta información de acción captura el backbone congelado en UCF101, comparando configuraciones de agregación temporal (k fotogramas).
- Selección de backbone para pipelines de vídeo: comparar el rendimiento de DINOv3 ViT-L/16 frente a otros extractores (CLIP, SigLIP, ViT preentrenados) antes de invertir en ajuste fino completo.
- Prototipado de clasificación de acciones: servir como punto de partida para sistemas de etiquetado automático de clips en dominios cercanos a UCF101 (deportes, actividades humanas) antes de reentrenar con datos propios.
- Investigación en video understanding: reproducir experimentos de probing sobre UCF101 para estudiar la transferibilidad de características de imagen a vídeo.
- Benchmarking interno: incluir las sondas en una batería de evaluación de modelos de visión para detectar regresiones al actualizar el backbone o el preprocesado.
- Docencia y experimentación: ejemplo ligero de cómo entrenar cabezales de clasificación sobre características congeladas sin requerir GPUs de gran memoria para el backbone completo en cada iteración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia, el backbone DINOv3 ViT-L/16 en precisión FP16 requiere del orden de 1-2 GB de VRAM para un lote pequeño de imágenes, más el coste de procesar k fotogramas por clip; las sondas añaden una cantidad despreciable.
- GPU recomendadas: no disponible. Por el tamaño del backbone, cabría en GPUs de consumo como RTX 3090/4090 para inferencia con lotes moderados.
- Cabe en consumer GPU: previsiblemente sí para el backbone ViT-L/16 en FP16/BF16, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: no disponible. Al ser un modelo de visión con backbone tipo transformer, sería desplegable con PyTorch/TorchScript o exportación a ONNX, pero no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-ucf101-probes | No disponible (sondas sobre ViT-L/16) | No disponible | No disponible | DINOv3 (gated) | Hugging Face, acceso restringido |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300 M (ViT-L/16) | Imagen (parches 16x16) | No disponible en esta ficha | DINOv3 | Hugging Face |
| Otros baselines UCF101 (p. ej. VideoMAE, TimeSformer) | No disponible | Clips de vídeo | No disponible en esta ficha | Variable | Repositorios académicos |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones de la licencia DINOv3 en Hugging Face antes de descargar el repositorio.
- Licencia DINOv3 con términos específicos (`license: other`): conviene revisar las restricciones de uso comercial antes de integrar el modelo en productos.
- El repositorio tiene 0 descargas y 0 likes, y no incluye documentación visible sobre el procedimiento de entrenamiento de las sondas; la reproducibilidad no está garantizada.
- Al ser sondas específicas de UCF101, su rendimiento fuera de ese dominio (otras acciones, otros datasets, vídeo no humano) es incierto.
- No se documenta el número de fotogramas (k) ni la estrategia de agregación temporal, lo que dificulta replicar exactamente la evaluación.
- Riesgo de sobreajuste a UCF101 si las sondas se entrenaron con el conjunto de entrenamiento estándar; no se indica si se usó validación cruzada.
- No apto para tareas generativas, de razonamiento textual ni multilingües.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no debe asumirse ninguna cifra de precisión.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-ucf101-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
