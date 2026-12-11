# 24f3003969/surface-anomaly-detection

## Resumen

Surface Defect Segmentation Ensemble es un conjunto de tres redes de segmentación semántica desarrollado por el usuario 24f3003969 como proyecto de curso para la asignatura *Introduction to DL and GenAI (BSDA2001P)*. El modelo realiza segmentación a nivel de píxel de cuatro tipos de defectos industriales (`defect_a` a `defect_d`) sobre imágenes en escala de grises de 128 x 800 píxeles. No es un modelo generativo ni un LLM: es un ensemble de segmentación de imágenes orientado a inspección industrial.

Técnicamente, combina las predicciones de tres arquitecturas de `segmentation_models_pytorch` (FPN con encoder ResNet34, U-Net con ResNet50 y FPN con SE-ResNeXt50 32x4d) mediante un promedio ponderado de probabilidades con pesos 1:2:3. Todos los encoders parten de pesos preentrenados en ImageNet, y el modelo de mayor peso fue ajustado con pseudo-etiquetas. La inferencia aplica normalización ImageNet, test-time augmentation con cuatro vistas volteadas, umbrales por tipo de defecto y un filtro de área mínima configurables.

Su relevancia es limitada y acotada: se trata de una demostración de investigación con descargas muy bajas (90) y sin likes, publicada bajo licencia MIT. El propio autor advierte que no es apto para control de calidad en producción. Resulta útil como referencia educativa de ensembles de segmentación y como punto de partida reproducible para tareas de detección de defectos en superficies.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de FPN (ResNet34), U-Net (ResNet50) y FPN (SE-ResNeXt50 32x4d) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 128 x 800 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch): `fpn_resnet34.pth`, `unet_resnet50.pth`, `fpn_seresnext50.pth` |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres segmentadores supervisados construidos con `segmentation_models_pytorch`. Cada red emplea un encoder preentrenado en ImageNet y una cabeza de segmentación con 4 clases de salida (una por tipo de defecto). La combinación se realiza mediante un promedio ponderado de las probabilidades de salida con pesos 1:2:3, otorgando mayor influencia al FPN con encoder SE-ResNeXt50. En inferencia se aplica normalización con media y desviación estándar de ImageNet, test-time augmentation de cuatro vistas con volteo, umbrales específicos por defecto y un filtro de área mínima; tanto los umbrales como el filtro se definen en un fichero `config.json`.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni el uso de técnicas de refuerzo o preferencias (no aplicables en este contexto). El autor indica que el conjunto de datos proviene de una competición y consiste en tiras industriales en escala de grises de 800 x 128 píxeles, y que el modelo de mayor peso fue ajustado con pseudo-etiquetas. No se documentan innovaciones técnicas adicionales más allá del ensemble ponderado y el TTA.

## Capacidades

- Segmentación semántica a nivel de píxel de cuatro clases de defectos (`defect_a` a `defect_d`) en imágenes industriales en escala de grises.
- Procesamiento de imágenes de resolución fija 128 x 800 píxeles.
- Ensemble ponderado de tres arquitecturas para mejorar la robustez frente a un único modelo.
- Test-time augmentation con cuatro vistas volteadas para estabilizar las predicciones.
- Umbrales de decisión por clase y filtrado de área mínima configurables para reducir falsos positivos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Detección de defectos en tiras de superficie industrial: el modelo segmenta píxeles defectuosos en imágenes de 128 x 800, adecuado para líneas de inspección con ese formato y resolución concretos.
- Prototipado educativo de ensembles de segmentación: sirve como ejemplo reproducible de combinación ponderada de FPN y U-Net con encoders preentrenados para cursos y prácticas.
- Comparación de arquitecturas de segmentación: permite evaluar el efecto de distintos encoders (ResNet34, ResNet50, SE-ResNeXt50) sobre la misma tarea de defectos.
- Generación de máscaras de anotación asistida: las predicciones pueden usarse como pseudo-etiquetas para preanotar nuevos lotes de imágenes similares, tal como se hizo en el propio entrenamiento.
- Investigación en post-procesado: los umbrales por clase y el filtro de área mínima del `config.json` permiten estudiar el impacto del post-procesado en métricas de segmentación.
- Demostración interactiva en Hugging Face Spaces: el Space asociado permite probar el modelo sobre imágenes de ejemplo sin infraestructura propia.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validación (ajustada) | 0,743 |
| Leaderboard de Kaggle | 0,699 |

El autor señala que las puntuaciones de validación eran optimistas en aproximadamente 0,05 respecto al leaderboard. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,7 GB, por lo que los pesos caben holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia a 128 x 800; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la documentación.
- Opciones de despliegue: PyTorch con `segmentation_models_pytorch`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Surface Defect Segmentation Ensemble | Ensemble FPN/U-Net | 128 x 800 gris | MIT | Hugging Face |
| U-Net con encoder ResNet (individual) | Segmentador único | Variable | MIT (según implementación) | Amplia |
| FPN con encoder SE-ResNeXt50 (individual) | Segmentador único | Variable | MIT (según implementación) | Amplia |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado únicamente con tiras industriales en escala de grises de 800 x 128 píxeles de un dataset de competición; no generaliza a otras superficies ni resoluciones.
- Las puntuaciones de validación eran optimistas en aproximadamente 0,05 respecto al leaderboard de Kaggle (0,743 frente a 0,699).
- El propio autor lo califica como demostración de investigación, no apto para control de calidad en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la segmentación, especialmente fuera del dominio de entrenamiento.
- Sin información sobre sesgos del dataset ni sobre su composición demográfica o industrial.
- Licencia MIT: permite uso comercial, pero sin garantías; conviene verificar la procedencia del dataset de competición antes de un uso comercial.
- No soporta otras modalidades ni tareas distintas a la segmentación de defectos en el formato especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/24f3003969/surface-anomaly-detection
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/24f3003969/surface-defect-segmentation
- Librería segmentation_models_pytorch: https://github.com/qubvel/segmentation_models.pytorch
