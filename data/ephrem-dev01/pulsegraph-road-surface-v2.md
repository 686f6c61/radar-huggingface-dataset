# Ephrem-dev01/pulsegraph-road-surface-v2

## Resumen

pulsegraph-road-surface-v2 es un repositorio de Hugging Face publicado por Ephrem-dev01 que contiene los componentes de visión del sistema PulseGraph, orientado a la observación de seguridad vial y la detección de daños en la superficie de la carretera. No es un modelo único, sino un paquete de checkpoints: un YOLO11s ajustado para detectar una clase personalizada (`pothole_damage`) y un YOLO11n genérico entrenado sobre COCO para detectar personas, bicicletas, coches, motocicletas, autobuses y camiones. El objetivo declarado es servir de base a un componente de optimización de rutas que combina grafos viarios con observaciones visuales para evitar retrasos y peligros, con foco geográfico en Abiyán (Costa de Marfil).

El repositorio no codifica el optimizador de rutas, el modelo de velocidad del tráfico ni el servicio API: esos elementos residen en el repositorio de código fuente vinculado. Tampoco se trata de un checkpoint entrenado de extremo a extremo sobre grafos y visión. El observador devuelve evidencias para revisión humana (cajas delimitadoras, etiquetas, confianzas, recuentos e imagen anotada) y fija explícitamente `route_change_allowed` a `False`.

Su relevancia actual es limitada como artefacto aislado: el repositorio tiene 0 descargas, 1 like, tamaño de 0.0 GB en la ficha de Hugging Face y fue creado el 27 de diciembre de 2026 con actualización el mismo día. Los datos de parámetros, contexto e idiomas no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics); dos checkpoints: YOLO11s ajustado y YOLO11n COCO |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de detección de objetos, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (`road_surface_v2.pt`, `yolo11n.pt`) |

## Arquitectura y entrenamiento

El componente principal es un YOLO11s ajustado (*fine-tuned*) con una única clase personalizada, `pothole_damage`, que devuelve cajas delimitadoras y valores de confianza. Se acompaña de un YOLO11n genérico entrenado sobre COCO, sin ajuste específico para Abiyán, que detecta las clases `person`, `bicycle`, `car`, `motorcycle`, `bus` y `truck`. Adicionalmente, el módulo de imagen aplica una heurística basada en una máscara de color en espacio HSV de OpenCV sobre la parte inferior del fotograma: un candidato debe ocupar al menos el 25 % de esa región para considerarse posible zona con agua.

No se han publicado datos sobre el volumen de entrenamiento, la composición del dataset, el número de épocas ni si hubo etapas de ajuste con RLHF o DPO (irrelevante en un detector, pero no documentado). La heurística de agua no tiene confianza aprendida y puede activarse por colores o reflejos ajenos al agua. El propio autor advierte de que el detector COCO no estima prioridad de paso, trayectoria, distancia ni riesgo de colisión.

## Capacidades

- Detección de daños en la superficie de la carretera mediante la clase `pothole_damage` con cajas y confianza.
- Detección de objetos de tráfico genéricos: persona, bicicleta, coche, motocicleta, autobús y camión.
- Heurística de candidato a agua (máscara HSV, umbral del 25 % de la región inferior).
- Recuento por clase (`counts`) y confianza máxima de bache (`pothole_max_confidence`).
- Banderas de revisión (`review_required`) y de cambio de ruta (`route_change_allowed`, siempre `False`).
- Generación de imagen anotada en RGB (`annotated_rgb`) para inspección visual.
- Inferencia sobre fichero de imagen o array NumPy en orden de canales BGR.
- Capacidad de asociar observaciones geolocalizadas a aristas del grafo mediante `match_observation_to_edge(...)`, siempre que las coordenadas provengan de una fuente GPS externa; no deriva GPS ni distancia de la imagen.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Inventario de baches en barrido de carretera: procesar fotogramas capturados con cámara y GPS para registrar cajas de `pothole_damage` con su confianza y recuento por fotograma, usando `analyze_frame` con un umbral de confianza configurable (por ejemplo 0.45) y revisión humana de los candidatos.
- Auditoría de calidad de vías urbanas: ejecutar el observador sobre lotes de imágenes de un distrito y volcar `counts` y `pothole_max_confidence` a una tabla para priorizar tramos con mayor densidad de daños.
- Señalización previa a obra o mantenimiento: usar las detecciones como evidencia para que un operador confirme la existencia de un bache antes de planificar una intervención, dado que el modelo no autoriza cambios de ruta por sí solo.
- Monitoreo de tráfico en escenas viales: contar personas, bicicletas, coches, motocicletas, autobuses y camiones con YOLO11n para obtener estadísticas de composición del tráfico por imagen.
- Detección preliminar de encharcamientos: la heurística HSV marca posibles zonas con agua en la parte inferior del fotograma, útil como bandera de revisión (`review_required`) en inspecciones visuales, asumiendo falsos positivos por reflejos.
- Integración en una aplicación de rutas con tramos penalizados: un servicio anfitrión puede enviar detecciones geolocalizadas y con marca temporal al endpoint `POST /api/route/vision-aware`, donde se aplican penalizaciones acotadas y ponderadas por antigüedad sobre aristas del grafo.
- Procesamiento en dispositivo sin GPU: al ejecutarse en CPU por defecto, permite analizar imágenes en equipos modestos o en campo, reutilizando la instancia de `PulseRoadObserver` entre fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la familia YOLO11 (variantes s y n) la inferencia en CPU es viable, y con CUDA se activa mediante la variable de entorno `PULSEGRAPH_VISION_DEVICE=0` en un entorno con PyTorch compatible con CUDA.
- GPU recomendadas: no disponible; el autor no indica GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: el autor indica que la inferencia se ejecuta en CPU por defecto, lo que sugiere que también funciona en hardware modesto; no se detallan modelos concretos.
- Opciones de despliegue: el repositorio utiliza cargas directas de los checkpoints `.pt` por `PulseRoadObserver` y un servicio FastAPI en el repositorio de código fuente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector YOLO).
- Latencia y throughput: no disponibles. El autor recomienda reutilizar la instancia de `PulseRoadObserver` entre fotogramas en lugar de reconstruirla para cada imagen, dado que los checkpoints se cargan en la inicialización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pulsegraph-road-surface-v2 | no disponible | no disponible | no disponible | AGPL-3.0 | 0 descargas, 1 like en Hugging Face |
| YOLO11 estándar (Ultralytics) | no disponible | no disponible | benchmarks públicos no incluidos aquí | AGPL-3.0 | ampliamente disponible |
| YOLOv8 COCO | no disponible | no disponible | benchmarks públicos no incluidos aquí | AGPL-3.0 | ampliamente disponible |
| Detectores de grietas/baches específicos | no disponible | no disponible | no disponible | variable | disponibles en Hugging Face y GitHub |

No se dispone de datos de benchmarks proporcionados por el autor para comparar cuantitativamente con alternativas como YOLOv8 o YOLO11 preentrenados. La comparativa es, por tanto, cualitativa: los modelos preentrenados de Ultralytics ofrecen detección COCO genérica sin ajuste de baches, mientras que este repositorio añade una clase personalizada `pothole_damage` son entrenada sobre datos propios y una heurística de agua, con una comunidad de uso aún muy reducida.

## Limitaciones y advertencias

- Sesgos conocidos: el detector COCO no está ajustado para Abiyán; las detecciones identifican clases genéricas y pueden reflejar los sesgos del dataset COCO subyacente.
- Riesgo de alucinación: la heurística HSV de agua no tiene confianza aprendida y puede activarse por colores o reflejos no relacionados con agua, generando falsos positivos.
- Limitaciones de contexto o idioma: no aplica como modelo de texto; los idiomas no están disponibles porque el sistema no procesa lenguaje.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que obliga a liberar las modificaciones si el modelo se distribuye o se usa mediante red, con implicaciones importantes para uso comercial cerrado.
- El observador no infiere GPS ni distancia física a partir de una imagen fija sin geolocalización: el llamante debe aportar coordenadas y marca temporal a través de cámara o dispositivo.
- `route_change_allowed` es siempre `False` en el módulo de imagen: una detección candidata no crea automáticamente un peligro ni modifica una ruta.
- La Streamlit map del proyecto no carga estos pesos de visión; no es un resultado end-to-end.
- El repositorio no contiene el optimizador de rutas, el modelo de velocidad de tráfico ni el servicio API, que viven en el repositorio de código fuente.
- El sistema no es un modelo local de retardo de aristas entrenado para Abiyán; la fusión se realiza mediante reglas explícitas con penalizaciones acotadas y ponderadas por antigüedad.
- El observador no estima prioridad de paso, trayectoria, distancia ni riesgo de colisión a partir de las detecciones COCO.
- Repositorio recién creado (27 de diciembre de 2026) con 0 descargas: no hay evidencia de uso o validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Ephrem-dev01/pulsegraph-road-surface-v2
- Repositorio de código fuente PulseGraph: https://github.com/ephremkadja01-coder/PulseGraph
- Ultralytics (arquitectura YOLO11): https://www.ultralytics.com/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Tarea de detección de objetos en Hugging Face: https://huggingface.co/tasks/object-detection
