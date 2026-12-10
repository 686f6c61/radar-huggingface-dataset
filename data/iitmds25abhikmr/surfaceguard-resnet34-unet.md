# iitmds25abhikmr/surfaceguard-resnet34-unet

## Resumen

SurfaceGuard ResNet-34 U-Net es un modelo de segmentación semántica a nivel de píxel desarrollado por el usuario de Hugging Face iitmds25abhikmr en el contexto de la competición académica SurfaceGuard AI (asignatura BSDA2001P, proyecto de Deep Learning y GenAI, término septiembre 2026). El modelo segmenta cuatro tipos de defectos superficiales industriales (`defect_a`, `defect_b`, `defect_c`, `defect_d`) sobre imágenes RGB, empleando una arquitectura U-Net con encoder ResNet-34 construida con la librería `segmentation-models-pytorch`. Es el checkpoint del hito 3 del proyecto y el de mejor rendimiento del autor, con una puntuación de 0,66293 en el leaderboard de Kaggle.

El modelo resuelve una tarea de segmentación multi-etiqueta: la cabeza de salida aplica una activación sigmoide que produce cuatro probabilidades independientes por píxel, una por clase de defecto, en lugar de una softmax mutuamente excluyente. Esta decisión de diseño se mantuvo pese a que el análisis exploratorio de datos (EDA) encontró que las cuatro clases son espacialmente disjuntas en el conjunto de entrenamiento.

Con 24.455.812 parámetros totales y un tamaño de repositorio de 0,1 GB, es un modelo compacto orientado a demostración educativa. El autor declara explícitamente que no está validado para uso en inspección industrial en producción, lo que lo sitúa como una referencia de investigación y no como una herramienta lista para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet-34 (segmentation-models-pytorch) |
| Parámetros totales | 24.455.812 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 3 (RGB) |
| Resolución de entrada | 128 (alto) x 800 (ancho) |
| Clases de salida | 4 (defect_a, defect_b, defect_c, defect_d) |
| Función de activación de salida | sigmoide por clase (multi-etiqueta) |
| Preprocesado | `pixel.astype(float32) / 255.0`, sin normalización ImageNet |

## Arquitectura y entrenamiento

El modelo es una U-Net clásica con encoder ResNet-34, implementada mediante `segmentation_models_pytorch.Unet`. El encoder se entrenó desde inicialización aleatoria (`encoder_weights=None`), es decir, sin pesos preentrenados de ImageNet, lo que implica que todas las características visuales se aprendieron específicamente sobre el conjunto de datos de defectos superficiales. La entrada tiene 3 canales (RGB) y la salida 4 canales, uno por clase de defecto, con activación sigmoide independiente por píxel.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset, ni sobre el uso de técnicas de ajuste fino como RLHF o DPO (no aplicables a un modelo de segmentación). El autor menciona un barrido de umbrales por clase durante la validación (val-proxy sweep) del hito 3, del que se derivaron los umbrales de inferencia: 0,30 para `defect_a`, 0,20 para `defect_b`, 0,30 para `defect_c` y 0,30 para `defect_d`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, por no ser relevantes en este tipo de arquitectura.

## Capacidades

- Segmentación semántica a nivel de píxel de cuatro clases de defectos superficiales industriales sobre imágenes RGB.
- Salida multi-etiqueta: cuatro probabilidades independientes por píxel mediante activación sigmoide, lo que permite en principio detectar varias clases en el mismo píxel.
- Procesamiento de imágenes de resolución 128 x 800, adecuada para tiras o bandas alargadas de superficie industrial.
- Umbrales de decisión por clase preajustados para la inferencia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (modelo puramente visual).
- Sin modo de razonamiento (thinking mode), visión general, audio ni otras capacidades multimodales más allá de la entrada de imagen.

## Casos de uso

- Demostración educativa de segmentación de defectos: el modelo sirve como ejemplo funcional de pipeline U-Net con `segmentation-models-pytorch` para cursos y proyectos académicos, dado que su licencia MIT y su tamaño reducido facilitan su estudio y reproducción.
- Prototipado de inspección visual en líneas de producción: se puede emplear para generar máscaras de defectos sobre imágenes de bandas industriales y evaluar la viabilidad de un sistema de control de calidad antes de invertir en un modelo validado en producción.
- Generación de máscaras anotadas para aumentar datasets: las predicciones del modelo, tras revisión humana, pueden servir como preanotaciones que aceleren el etiquetado de nuevos conjuntos de defectos superficiales.
- Investigación en segmentación multi-etiqueta: su cabeza sigmoide con cuatro salidas independientes permite estudiar el comportamiento de umbrales por clase y la calibración en escenarios donde las clases son espacialmente disjuntas.
- Integración en cuadernos de Kaggle y experimentos comparativos: al estar empaquetado como safetensors y usar `segmentation-models-pytorch`, se puede cargar rápidamente en entornos de competición para comparar arquitecturas o estrategias de umbral.
- Evaluación de pipelines de preprocesado: el contrato de entrada explícito (redimensionado a 128x800 y división por 255 sin normalización ImageNet) lo convierte en un banco de pruebas para verificar la coherencia del preprocesado en sistemas de inferencia.
- Pruebas de despliegue en entornos con recursos limitados: con 24,4 millones de parámetros y un repositorio de 0,1 GB, es adecuado para validar flujos de exportación y servicio en CPU o GPU de gama baja antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la puntuación del leaderboard de Kaggle: 0,66293, calculada como `0,70 * ForegroundDice + 0,20 * FalsePositiveScore + 0,10 * EmptyAccuracy`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con otros modelos.

| Métrica | Valor |
|---|---|
| Kaggle leaderboard score (Milestone 3) | 0,66293 |
| Composición de la métrica | 0,70 ForegroundDice + 0,20 FalsePositiveScore + 0,10 EmptyAccuracy |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 24,4 millones de parámetros en precisión FP32 el modelo ocupa aproximadamente 98 MB de pesos, por lo que la VRAM necesaria es muy reducida (del orden de cientos de MB incluyendo activaciones para lotes pequeños).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeño que no aprovecha hardware de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `segmentation-models-pytorch` con PyTorch para carga directa de los pesos safetensors; también es posible exportar a ONNX u otros formatos, aunque no se documenta en la información disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa numérica rigurosa. A modo de contexto estructural, se indican alternativas de la misma categoría (segmentación de defectos con encoder ResNet):

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard ResNet-34 U-Net | U-Net + ResNet-34 | 24,46 M | 128x800 RGB | MIT | Hugging Face |
| U-Net con encoder ResNet-50 (segmentation-models-pytorch) | U-Net + ResNet-50 | no disponible | configurable | según pesos del encoder | PyTorch Hub / smp |
| DeepLabV3+ con ResNet-50 | DeepLabV3+ | no disponible | configurable | según implementación | torchvision / smp |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es una demostración de investigación y educación y que no está validado para inspección industrial en producción.
- Entrenado desde inicialización aleatoria (`encoder_weights=None`), sin pesos preentrenados de ImageNet, lo que limita su capacidad de generalización frente a modelos con transferencia de aprendizaje.
- El análisis exploratorio encontró que las cuatro clases son espacialmente disjuntas en los datos de entrenamiento, pero se mantuvo una cabeza sigmoide multi-etiqueta; esto puede producir solapamientos espurios en inferencia que no se corresponden con la realidad física.
- Los umbrales por clase (0,30, 0,20, 0,30, 0,30) se ajustaron sobre una validación proxy del proyecto y pueden no transferirse a otros dominios o condiciones de iluminación.
- El contrato de entrada es estricto: redimensionado a 128x800 y división por 255 sin normalización ImageNet; cualquier desviación del preprocesado degradará las predicciones.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un dataset específico de defectos, probablemente presente un sesgo hacia las condiciones de captura de ese conjunto.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación, especialmente en píxeles ambiguos o defectos poco representados.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el uso comercial queda bajo responsabilidad del usuario y requiere validación propia.
- Sin información sobre el tamaño ni la composición del dataset de entrenamiento, lo que impide evaluar su representatividad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iitmds25abhikmr/surfaceguard-resnet34-unet
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- Competición SurfaceGuard AI en Kaggle: no disponible en la información proporcionada
- Informe del proyecto (mencionado en la model card): no disponible en la información proporcionada
