# microsoft/moge-2-vits-normal

## Resumen

MoGe-2 (vits-normal) es un modelo de estimación de profundidad (depth estimation) desarrollado por Microsoft, publicado en Hugging Face bajo licencia MIT. Se trata de un modelo derivado por ajuste fino (fine-tuning) del backbone de visión facebook/dinov2-small, y su tarea principal es predecir mapas de profundidad a partir de una imagen de entrada. El identificador del repositorio indica una variante "vits" (probablemente asociada a un tamaño pequeño de Vision Transformer) y un ajuste "normal", aunque la model card pública no detalla estas variantes.

La relevancia del modelo radica en su carácter abierto (licencia MIT, pesos descargables) y en su pipeline declarado de depth-estimation, lo que lo hace apto para integrarse en flujos de trabajo de visión por computador como reconstrucción 3D, robótica o generación de efectos de desenfoque. Al estar construido sobre DINOv2-small, hereda un backbone de visión preentrenado de forma autosupervisada, lo que suele facilitar una buena generalización con un coste computacional contenido.

No obstante, la información pública disponible es muy limitada: la model card no incluye arquitectura detallada, número de parámetros, longitud de contexto (no aplica a un modelo de visión), datos de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente lo verificable a partir de los metadatos y advierte explícitamente de los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone facebook/dinov2-small; tarea de estimacion de profundidad) |
| Parametros totales | No disponible (repo de 0.1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino (finetune) de facebook/dinov2-small, un Vision Transformer (ViT) preentrenado de forma autosupervisada por Meta. Sobre ese backbone, Microsoft ha entrenado una cabeza de estimación de profundidad para producir mapas de profundidad densos a partir de imágenes. El sufijo "vits" sugiere una variante de tamaño pequeño del ViT, coherente con el tamaño del repositorio (0.1 GB), aunque no se confirma en la documentación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable a esta tarea) ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card pública no aporta estos detalles.

## Capacidades

- Estimación de profundidad monocular a partir de una imagen RGB de entrada (pipeline depth-estimation).
- Generación de mapas de profundidad densos, útiles como base para reconstrucción 3D o segmentación guiada por geometría.
- Aprovechamiento del backbone DINOv2-small, que aporta representaciones visuales robustas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües (el modelo no procesa texto).
- No se documentan capacidades especiales como modo thinking, visión multimodal, audio u otras.

## Casos de uso

- Reconstrucción 3D y nubes de puntos: el modelo proporciona un mapa de profundidad por píxel que puede convertirse en una nube de puntos 3D combinándolo con la imagen RGB y los parámetros intrínsecos de la cámara; es adecuado por su salida densa y su coste contenido.
- Robótica y navegación: estimar la distancia a obstáculos a partir de una única cámara RGB permite a robots móviles o drones evitar colisiones sin depender de sensores LiDAR.
- Generación de efectos de desenfoque (bokeh) y postproceso fotográfico: el mapa de profundidad permite aplicar desenfoque selectivo por distancia, simulando profundidad de campo.
- Realidad aumentada: ubicar objetos virtuales de forma coherente con la geometría de la escena estimando la profundidad de la imagen de la cámara.
- Segmentación y edición guiada por profundidad: usar el mapa de profundidad como señal auxiliar para separar primer plano y fondo en tareas de edición o matting.
- Análisis de escenas en visión por computador: como característica geométrica adicional en pipelines de detección, seguimiento o comprensión de escena.
- Prototipado rápido en investigación: al ser un modelo de 0.1 GB con licencia MIT, es fácil de desplegar en entornos de experimentación con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del repositorio (0.1 GB) y el backbone DINOv2-small, se espera un consumo moderado, apto para GPU de gama media, aunque no se confirma.
- GPU recomendadas: no disponible; por tamaño, probablemente ejecutable en GPU consumer (p. ej. RTX 3060 o superiores), sin confirmación oficial.
- ¿Cabe en GPU consumer? No confirmado, pero el tamaño del checkpoint sugiere que sí.
- Opciones de despliegue: no documentadas en la model card; al ser un modelo de visión con pesos estándar, podría integrarse en frameworks como PyTorch, ONNX o similares, sin confirmación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no detalla arquitectura, entrenamiento ni evaluación, lo que dificulta valorar su calidad frente a alternativas.
- Riesgo de sesgos y errores en la estimación de profundidad en escenas con iluminación adversa, superficies reflectantes o texturas repetitivas, comportamiento habitual en modelos de profundidad monocular (no confirmado para este modelo).
- No se documentan limitaciones de idioma (no aplica) ni de contexto (modelo de visión).
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar los términos del modelo base (facebook/dinov2-small) por si imponen condiciones adicionales.
- Al ser un modelo recién publicado (fecha de creación 2026-12-11) con 0 descargas y 0 likes, no hay evidencia de uso en producción ni validación por la comunidad.
- No se dispone de información sobre calibración de la profundidad (métrica vs. relativa), dato crítico para aplicaciones de medición.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/moge-2-vits-normal
- Modelo base: https://huggingface.co/facebook/dinov2-small
