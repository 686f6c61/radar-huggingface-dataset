# 24f3003969/surface-anomaly-detection

## Resumen

Surface-anomaly-detection es un modelo de segmentación de defectos superficiales industriales publicado en Hugging Face por el usuario 24f3003969 bajo licencia MIT. Se trata de un ensemble de tres arquitecturas de segmentación semántica (FPN con backbone ResNet34, U-Net con backbone ResNet50 y FPN con SE-ResNeXt50) orientado a la detección a nivel de píxel de cuatro tipos de defectos en superficies industriales. El repositorio ocupa 0,7 GB e incluye una aplicación Gradio (`app.py`) que sirve como demo de inferencia.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un pipeline de visión por computador para control de calidad industrial. Resuelve el problema de inspección visual automatizada, sustituyendo o asistiendo la revisión manual de superficies en líneas de producción. Su relevancia radica en el uso de un ensemble multi-arquitectura con test-time augmentation de cuatro vistas, umbrales por tipo de defecto y filtrado por área mínima, técnicas que mejoran la robustez frente a defectos pequeños y variabilidad de iluminación.

La información disponible es escasa: la model card es prácticamente el README de una Space de Gradio y no detalla composición del dataset, métricas ni hiperparámetros. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de segmentación semántica: FPN-ResNet34 + U-Net-ResNet50 + FPN-SE-ResNeXt50 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos referenciados en `app.py`, no incluidos en el repo) |

## Arquitectura y entrenamiento

El sistema es un ensemble de tres redes de segmentación entrenadas de forma independiente y combinadas en inferencia. FPN (Feature Pyramid Network) con backbone ResNet34 aporta detección multi-escala eficiente; U-Net con backbone ResNet50 proporciona contexto global mediante skip connections; y FPN con SE-ResNeXt50 incorpora bloques Squeeze-and-Excitation para recalibración de canales y un backbone más profundo con grupos. La combinación busca cubrir tanto defectos finos como regiones extensas.

En inferencia se aplica test-time augmentation de cuatro vistas, umbrales de decisión específicos por cada tipo de defecto y filtrado por área mínima para eliminar falsos positivos de píxeles aislados. No se dispone de información sobre el número de imágenes de entrenamiento, la composición del dataset, la función de pérdida, el régimen de aumento de datos ni si hubo ajuste fino posterior. Tampoco se detalla el esquema de ponderación del ensemble (media de probabilidades, voto mayoritario o stacking).

## Capacidades

- Segmentación semántica a nivel de píxel de cuatro tipos de defectos superficiales industriales.
- Detección multi-escala gracias a la combinación de FPN y U-Net con distintos backbones.
- Test-time augmentation de cuatro vistas para mejorar la estabilidad de las predicciones.
- Umbrales de decisión independientes por tipo de defecto.
- Filtrado por área mínima para suprimir regiones espurias.
- Interfaz de demostración Gradio incluida en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Inspección de calidad en línea de producción: el ensemble segmenta defectos en imágenes de cámaras industriales y permite clasificar y localizar cada anomalía a nivel de píxel para descartar piezas automáticamente.
- Control de superficies metálicas: la combinación de FPN y U-Net con backbones profundos permite detectar rayones finos y abolladuras extensas en una misma pasada, algo útil en chapa y mecanizado.
- Inspección de tejidos y materiales textiles: los umbrales por tipo de defecto y el filtrado por área mínima reducen falsos positivos por textura de fondo, adecuado para telas con patrones.
- Verificación de recubrimientos y pintura: la segmentación a nivel de píxel permite medir el área afectada por defectos y decidir si la pieza es reparable o debe desecharse.
- Análisis retrospectivo de lotes: el modelo puede procesarse por lotes sobre imágenes archivadas para identificar patrones de defectos y correlacionarlos con parámetros de proceso.
- Prototipado rápido de sistemas de visión: al incluir una app Gradio y licencia MIT, sirve como base para validar un pipeline de inspección antes de invertir en un modelo propio.
- Asistencia a operarios: la salida de segmentación puede superponerse en la imagen para que el operario confirme o descarte la anomalía, reduciendo fatiga visual en turnos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,7 GB, lo que sugiere que los pesos caben en GPUs de consumo, pero el ensemble de tres redes y el TTA de cuatro vistas multiplican el coste por aproximadamente 12 pasadas por imagen.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del ensemble, una GPU con al menos 8-12 GB de VRAM es un punto de partida razonable, aunque no confirmado por el autor.
- Cabe en GPU de consumo: probablemente sí en modelos como RTX 3060 12 GB o superiores, si bien no hay confirmación oficial.
- Opciones de despliegue: la app Gradio incluida; para producción sería necesario exportar los pesos a ONNX o TorchScript y servirlos con un runtime propio, ya que no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|
| surface-anomaly-detection (este) | Ensemble FPN + U-Net + FPN-SE | ResNet34 / ResNet50 / SE-ResNeXt50 | MIT | Hugging Face, pesos referenciados en `app.py` |
| Segment Anything (SAM) | Segmentación promptable | ViT | Apache 2.0 | Hugging Face, pesos públicos |
| Mask R-CNN (torchvision) | Detección + segmentación de instancias | ResNet50-FPN | BSD-3 | torchvision |
| YOLOv8-seg | Segmentación de instancias | CSPDarknet | AGPL-3.0 | Ultralytics |

La comparación es orientativa: SAM es un modelo generalista promptable, mientras que este ensemble está especializado en defectos superficiales y no admite prompts. Mask R-CNN y YOLOv8-seg segmentan instancias, no regiones de defecto por clase. No se dispone de métricas para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta dataset, métricas, hiperparámetros ni procedimiento de entrenamiento, lo que impide evaluar su calidad de forma independiente.
- Sesgos desconocidos: al no publicarse la composición del dataset, no puede descartarse un sesgo hacia condiciones de iluminación, materiales o tipos de cámara concretos.
- Riesgo de sobreajuste al dominio: un ensemble entrenado para cuatro tipos de defecto puede generalizar mal a defectos no vistos o a nuevas líneas de producción.
- Riesgo de falsos positivos y negativos: el filtrado por área mínima y los umbrales por defecto pueden descartar anomalías pequeñas o generar detecciones espurias según la resolución de entrada.
- Coste computacional elevado en inferencia: tres redes más TTA de cuatro vistas implican múltiples pasadas por imagen, lo que puede limitar su uso en tiempo real.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los pesos y de los datos de entrenamiento, no documentada.
- Sin soporte de texto ni multilingüe: no es adecuado para tareas de NLP ni para pipelines que requieran razonamiento simbólico.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/24f3003969/surface-anomaly-detection
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
