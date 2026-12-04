# BlurCue/rfdetr-medium-576-face-plate-onnx

## Resumen

RF-DETR Medium para BlurCue es un modelo de detección de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer), exportado a formato ONNX para inferencia en producción. Lo desarrolla el usuario BlurCue y se distribuye con licencia Apache 2.0. El modelo detecta cinco clases específicas: bicicleta, rostro, persona, matrícula y vehículo, lo que lo orienta a tareas de videovigilancia, análisis de tráfico y desanonimización de imágenes.

El checkpoint publicado corresponde a una ejecución de 100 épocas denominada `rfdetr-medium-v5-576-box-e100`, entrenada con resolución nominal de 576 píxeles y aumento de escala múltiple (multi-scale training). El grafo ONNX exportado acepta una única imagen RGB de 576 × 576 píxeles como entrada.

La relevancia de este modelo reside en su especialización: no es un detector genérico de propósito general, sino un modelo afinado para un conjunto cerrado de cinco clases con interés en privacidad y tráfico. Su formato ONNX y su tamaño de repositorio (0,3 GB) lo hacen desplegable en entornos con infraestructura estándar de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (exportación ONNX en precisión original) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`pack/rfdetr-medium.onnx`) y checkpoint PyTorch (`checkpoint_best_total.pth`) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer, derivado del enfoque DETR (Detection Transformer) con optimizaciones orientadas a tiempo real. La variante "medium" se entrenó durante 100 épocas con resolución nominal de 576 y entrenamiento multi-escala, lo que aporta robustez frente a variaciones de tamaño de los objetos en la imagen.

El modelo está afinado para cinco clases en el siguiente orden: `bicycle`, `face`, `person`, `plate` y `vehicle`. No se dispone de información sobre el volumen del dataset de entrenamiento, su composición, el número de tokens (no aplica) ni sobre el uso de técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio pipeline RF-DETR y la exportación ONNX con entrada fija de 576 × 576.

## Capacidades

- Detección de objetos en imágenes RGB de 576 × 576 píxeles para cinco clases: bicicleta, rostro, persona, matrícula y vehículo.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase (formato estándar de detección de objetos).
- Inferencia en tiempo real gracias a la arquitectura RF-DETR y al formato ONNX optimizado.
- Integración en pipelines de visión por computador mediante ONNX Runtime u otros motores compatibles.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de procesamiento de texto.
- No incluye modo de razonamiento (thinking mode), visión adicional ni audio.

## Casos de uso

- Difuminado automático de rostros y matrículas: el modelo detecta las clases `face` y `plate` en imágenes o fotogramas de vídeo, permitiendo aplicar desenfoque previo a la publicación de contenido y cumplir con normativas de protección de datos.
- Análisis de tráfico urbano: detección de vehículos, bicicletas y personas en secuencias de cámaras de vigilancia para generar estadísticas de ocupación o flujo.
- Moderación de contenido en plataformas: identificación de personas y vehículos en imágenes subidas por usuarios para aplicar políticas de privacidad o revisión automática.
- Sistemas de control de acceso o aforo: conteo de personas en entornos controlados mediante detección sobre fotogramas capturados a 576 × 576.
- Preprocesado para pipelines de OCR de matrículas: el detector localiza la región de la matrícula (`plate`) y la recorta para pasarla a un modelo de reconocimiento de caracteres.
- Anonimización en datasets de investigación: procesamiento por lotes de imágenes para eliminar rostros y matrículas antes de compartir conjuntos de datos.
- Automatización de auditorías de imágenes en entornos de movilidad: detección conjunta de bicicletas, vehículos y personas para analizar escenas de tráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que el modelo ONNX es ligero y probablemente quepa en GPUs de gama media, pero no se confirma el consumo exacto.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, es plausible su ejecución en GPUs consumer (RTX 3060 o superiores), aunque no se documenta.
- ¿Cabe en GPU consumer? Probablemente sí, dado el tamaño del repositorio, pero no se dispone de confirmación oficial.
- Opciones de despliegue: ONNX Runtime, TensorRT (previa conversión), OpenVINO y otros motores compatibles con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones de modelos comparables en la información suministrada.

## Limitaciones y advertencias

- Modelo especializado en cinco clases concretas; no detecta otras categorías fuera de `bicycle`, `face`, `person`, `plate` y `vehicle`.
- Entrada fija de 576 × 576 píxeles; imágenes de otras resoluciones requieren redimensionado previo, lo que puede afectar a la precisión en objetos pequeños.
- No se documentan sesgos del dataset de entrenamiento, pero al tratarse de un modelo afinado para vigilancia y tráfico, puede heredar sesgos demográficos o de contexto urbano.
- Riesgo de alucinación inherente a los detectores: pueden aparecer falsos positivos en escenas con oclusiones, poca luz o ángulos no representados en entrenamiento.
- No se especifican limitaciones idiomáticas (no aplica) ni de contexto textual.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento por posibles restricciones adicionales no declaradas.
- Ausencia de benchmarks publicados dificulta la evaluación objetiva de su precisión frente a alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- [Hugging Face: BlurCue/rfdetr-medium-576-face-plate-onnx](https://huggingface.co/BlurCue/rfdetr-medium-576-face-plate-onnx)
