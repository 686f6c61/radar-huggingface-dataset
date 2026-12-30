# berkimren/simulated-auv-pool-objects-yolo26s-640-v1

## Resumen

`simulated-auv-pool-objects-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, publicado por el usuario `berkimren`, entrenado para detectar siete clases de objetos relevantes en el entorno de competición RoboSub: `carp`, `koi`, `yellow_buoy`, `green_buoy`, `red_buoy`, `gate` y `log`. El modelo parte de pesos preentrenados en COCO y se ha ajustado (fine-tuning) a 640 px durante un máximo de 100 épocas en una sola GPU.

El problema que aborda es la percepción visual de un vehículo submarino autónomo (AUV) que debe localizar boyas, puertas y obstáculos en escenarios de simulación. Tiene interés para equipos que participan en RoboSub o en robótica subacuática porque proporciona una referencia reproducible y código abierto (AGPL-3.0) de un detector específico de dominio. Hay que destacar que los datos de entrenamiento son sintéticos y muy parecidos entre sí, por lo que los resultados de validación deben leerse como optimistas.

No se proporcionan detalles de arquitectura interna más allá de su base YOLO26S; el tamaño de parámetros, la longitud de contexto y los idiomas no son aplicables en un modelo de detección de objetos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de detección de imágenes) |
| Tamano de entrada | 640 px (configuración de entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, `best.pt`) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Clases | 7: carp, koi, yellow_buoy, green_buoy, red_buoy, gate, log |
| Dataset de entrenamiento | berkimren/simulated-auv-pool-objects-yolo (CC BY 4.0) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura YOLO26S de Ultralytics, un detector de objetos de una etapa, y se ha inicializado desde pesos preentrenados en COCO. El ajuste se ha realizado a 640 px durante un máximo de 100 épocas en una única GPU. La información proporcionada no detalla la composición interna (backbone, cuello, cabeza), ni técnicas de aumento de datos, ni funciones de pérdida específicas más allá de las propias de Ultralytics.

El conjunto de datos de entrenamiento contiene 8 003 imágenes simuladas de piscina y estanque con 9 517 cajas: `gate` (2 331), `koi` (1 423), `carp` (1 338), `yellow_buoy` (1 229), `log` (1 119), `green_buoy` (1 075) y `red_buoy` (1 002). Se fusionaron dos conjuntos fuente y se creó una división de 5 613 / 1 195 / 1 195 manteniendo juntas las secuencias de 25 fotogramas consecutivos. El autor advierte explícitamente que las escenas son muy homogéneas y que algunas imágenes de test son muy próximas a las de entrenamiento, por lo que la generalización real puede ser inferior a la que sugieren las métricas. El entrenamiento se ejecutó en la plataforma EVREN.

## Capacidades

- Detección de objetos en imágenes simuladas de entornos subacuáticos de 640×640 px.
- Reconocimiento de 7 clases específicas de RoboSub: peces (carp, koi), boyas (amarilla, verde, roja), puertas (gate) y troncos (log).
- Inferencia directa con la librería `ultralytics` mediante `YOLO.predict(..., imgsz=640)`.
- Generación de cajas delimitadoras (y, según el flujo estándar de Ultralytics, puntuaciones de confianza y etiquetas de clase).
- No ofrece tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Percepción para AUV en simulación: el modelo se ejecuta a 640 px y puede integrarse en un bucle de control para detectar boyas y puertas en tiempo cuasi real. Es adecuado porque está entrenado directamente sobre escenas sintéticas de RoboSub con las mismas clases del reglamento.
- Validación de pipelines de navegación: sirve como oráculo de percepción antes de pasar a un entorno real, dado que su salida de cajas y clases puede compararse con la verdad de referencia.
- Prototipado rápido de tareas de seguimiento: al devolver detecciones por fotograma, permite construir trackers sencillos (por ejemplo, seguimiento de boyas a lo largo de secuencias) con herramientas estándar de Ultralytics.
- Generación de conjuntos aumentados en simulación: combinado con los datos originales, puede emplearse para producir anotaciones automáticas en escenas sintéticas adicionales.
- Referencia base para comparativas: los valores publicados (mAP50 de 97,9 %) permiten contrastar rápidamente otras variantes YOLO o configuraciones de entrenamiento sobre el mismo dataset.
- Educación y tutoriales: útil en entornos docentes de visión artificial y robótica subacuática donde se busque un ejemplo reproducible con licencia AGPL y librería ultralytics.
- Despliegue en sistemas embebidos de simulación: al tratarse de una variante `s` y con entrada 640, es plausible ejecutarlo en GPU de sobremesa o en placas con aceleración; sin embargo, no se han publicado mediciones de latencia ni de tamaño en memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros) sobre el split de validación del dataset `berkimren/simulated-auv-pool-objects-yolo`:

| Modelo | Dataset | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|---|
| simulated-auv-pool-objects-yolo26s-640-v1 | Simulated AUV pool objects (RoboSub, 7 clases) | 97,9 % (0,97909) | 95,7 % (0,95692) | 98,1 % | 95,8 % |

Rendimiento por clase (mAP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| carp | 99,5 % | 100,0 % | 98,9 % |
| yellow_buoy | 99,5 % | 99,9 % | 99,2 % |
| green_buoy | 99,5 % | 98,1 % | 100,0 % |
| koi | 99,4 % | 98,8 % | 100,0 % |
| gate | 98,5 % | 99,0 % | 93,0 % |
| red_buoy | 98,3 % | 98,8 % | 96,3 % |
| log | 90,8 % | 92,4 % | 83,5 % |

Advertencia del autor: los datos son sintéticos y las escenas muy parecidas; parte del test está muy próxima al entrenamiento, de modo que estos números deben interpretarse como optimistas.

## Requisitos de hardware

- No se han publicado mediciones de VRAM, latencia ni throughput en la información disponible.
- El entrenamiento se realizó en una sola GPU (modelo no especificado en la documentación) durante hasta 100 épocas a 640 px.
- Por su tamaño (`s`), la inferencia en GPU de consumo (por ejemplo, RTX 3060/4060 o superiores) es habitual en modelos YOLO de esta familia, aunque no hay cifras confirmadas para este checkpoint.
- Despliegue mediante la librería `ultralytics` (PyTorch); las exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) no están documentadas en la información proporcionada.
- No se indica soporte para llama.cpp, vLLM, Ollama ni TGI, que no son herramientas aplicables a detectores de objetos.

## Comparativa con modelos similares

No se han incluido en la información proporcionada modelos comparables con datos objetivos. Como referencia estructural, este modelo se posiciona dentro de la familia YOLO26 de Ultralytics (variante `s`, entrada 640), por lo que cualquier comparación razonable debería hacerse frente a otras variantes de YOLO26 o a modelos YOLO previos entrenados sobre el mismo dataset; sin embargo, los datos concretos de esas alternativas no están disponibles en la información recibida.

| Modelo | Parametros | Contexto / entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simulated-auv-pool-objects-yolo26s-640-v1 | no disponible | 640 px | 97,9 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO26 / YOLO sobre el mismo dataset | no disponible | 640 px | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente con imágenes sintéticas de simulador; el rendimiento en video real subacuático (luz, turbidez, reflejos, refracción) no está medido y probablemente sea inferior.
- Evaluación optimista: el propio autor advierte que las escenas son muy similares entre sí y que algunas imágenes de test están muy próximas a las de entrenamiento.
- Clase más débil: `log` obtiene 90,8 % de AP@50 y 83,5 % de recall, con falsos negativos apreciables en comparación con el resto de clases.
- Sin datos de arquitectura interna, número de parámetros, cuantización ni rendimiento temporal; la planificación de hardware y latencia requiere mediciones propias.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial por parte de terceros requiere licencia empresarial de Ultralytics según indica el propio autor; el dataset de entrenamiento es CC BY 4.0 y obliga a citar a sus autores.
- Repositorio sin descargas ni likes en el momento de redactar la ficha, lo que limita la validación comunitaria del modelo.
- No apto para tareas fuera de la detección de objetos de las 7 clases definidas.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/berkimren/simulated-auv-pool-objects-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/simulated-auv-pool-objects-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.15185449
- Plataforma de entrenamiento: https://evren.ssyz.org.tr/models/u9f8927a84422/benzetim-ortaminda-su-alti-araci-icin-nesne-t-yolo26s
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- Cita del dataset: Morgan, P. F., White, L. G., Jensen, D. H., & Whitaker, B. M. (2025). *Dataset for Simulated Object Detection in Underwater Environments*. Zenodo.
