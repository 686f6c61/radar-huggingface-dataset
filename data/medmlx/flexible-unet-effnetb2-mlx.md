# MedMLX/flexible-unet-effnetb2-mlx

## Resumen

FlexibleUNet con encoder EfficientNet-B2 es un modelo de segmentación de imágenes médicas para la detección de instrumental quirúrgico en fotogramas de endoscopia RGB. El modelo original y los pesos provienen del bundle `endoscopic_tool_segmentation` del MONAI Consortium, construido sobre la arquitectura U-Net de Ronneberger et al. (2015) y el encoder EfficientNet de Tan y Le (2019). Este repositorio concreto es un repackaging del autor MedMLX para ejecutar el modelo de forma nativa en Apple Silicon mediante el framework MLX.

La relevancia de esta ficha no está en el modelo en sí, sino en el formato de despliegue: permite ejecutar un modelo de segmentación médica en hardware de consumo de Apple (chips M-series) sin depender de CUDA ni de infraestructura cloud. El modelo recibe un fotograma de endoscopia y devuelve una máscara de segmentación a resolución completa con la silueta del instrumento quirúrgico.

Se trata de un modelo de visión por computador, no de un modelo de lenguaje: no genera texto, no tiene ventana de contexto y no soporta tool calling. Su único cometido es la segmentación semántica binaria de instrumental en imágenes endoscópicas, con fines de investigación y educación, y no está validado para uso clínico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net (decoder) + EfficientNet-B2 (encoder), FlexibleUNet |
| Parámetros totales | no disponible (no publicado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés; etiquetas y documentación) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos descargados desde el repositorio en una revisión fijada) |

## Arquitectura y entrenamiento

La arquitectura es un FlexibleUNet de MONAI: un decoder tipo U-Net con conexiones skip que reconstruye la máscara a resolución completa, acoplado a un encoder EfficientNet-B2 preentrenado. EfficientNet-B2 emplea escalado compuesto de profundidad, anchura y resolución, lo que aporta un buen equilibrio entre precisión y coste computacional para un backbone de segmentación. La entrada es un fotograma RGB de endoscopia y la salida es una máscara binaria del instrumental quirúrgico.

El entrenamiento corresponde al bundle original `endoscopic_tool_segmentation` del MONAI Model Zoo; este repositorio no entrena ni ajusta el modelo, solo repackagea los pesos publicados para MLX. No se dispone en la información proporcionada de detalles sobre el número de imágenes de entrenamiento, la composición del dataset, el número de épocas ni si hubo aumentación de datos o validación cruzada. Tampoco se documenta ninguna innovación técnica adicional más allá de la conversión a MLX para ejecución nativa en Metal.

## Capacidades

- Segmentación semántica binaria de instrumental quirúrgico en fotogramas de endoscopia RGB.
- Salida de máscara a resolución completa de la imagen de entrada.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Integración con la CLI `medmlx` y su servidor MCP para flujos automatizados.
- Uso como librería Python (`flexible_unet_mlx.run`) para pipelines propios.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión general: está especializado en endoscopia.

## Casos de uso

- Investigación en segmentación de instrumental quirúrgico: el modelo permite reproducir experimentos de segmentación endoscópica en un portátil con chip Apple M-series, sin necesidad de GPU NVIDIA ni de entorno cloud.
- Prototipado rápido de pipelines de visión médica: un investigador puede cargar el modelo con `flexible_unet_mlx.run` y obtener máscaras sobre un directorio de fotogramas para evaluar cualitativamente la calidad de la segmentación antes de escalar a un entorno de entrenamiento.
- Docencia y formación: sirve para ilustrar en clase cómo funciona una U-Net con encoder EfficientNet sobre datos médicos reales, ejecutándose en el propio ordenador del alumno.
- Automatización de anotación asistida: las máscaras predichas pueden usarse como preanotaciones que un experto revisa y corrige, acelerando la creación de datasets de segmentación endoscópica.
- Integración en herramientas de análisis offline: mediante el servidor MCP de MedMLX, el modelo puede invocarse desde asistentes o scripts que procesen lotes de fotogramas de vídeo endoscópico en local.
- Evaluación comparativa de backbones: al ser un repackaging fiel del bundle de MONAI, permite comparar el rendimiento de EfficientNet-B2 frente a otros encoders en la misma tarea sin cambiar de framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (chips M-series) con Metal; el modelo está empaquetado específicamente para MLX.
- VRAM estimada: no disponible; al ejecutarse en memoria unificada de Apple Silicon, el consumo depende del chip y de la resolución de entrada.
- GPU recomendadas: cualquier chip Apple M-series; no se documentan requisitos mínimos concretos.
- Cabe en GPU de consumo: sí, en el sentido de que está diseñado para hardware de consumo Apple; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: CLI `medmlx`, servidor MCP de MedMLX, paquete Python `flexible-unet-mlx` (>=0.4.1), Python 3.13.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Framework | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/flexible-unet-effnetb2-mlx | U-Net + EfficientNet-B2 | Segmentación de instrumental endoscópico | MLX (Apple Silicon) | Apache-2.0 | Hugging Face |
| MONAI/endoscopic_tool_segmentation | U-Net + EfficientNet-B2 | Segmentación de instrumental endoscópico | PyTorch (MONAI) | Según bundle original | Hugging Face / MONAI Model Zoo |
| Otros bundles de MONAI Model Zoo | Varias (U-Net, UNETR, etc.) | Segmentación médica diversa | PyTorch (MONAI) | Según bundle | MONAI Model Zoo |

La comparación directa más relevante es con el bundle original de MONAI, del que este repositorio deriva: mismos pesos y misma arquitectura, pero distinto runtime (MLX frente a PyTorch). No se dispone de datos de rendimiento comparativo entre ambas versiones en la información proporcionada.

## Limitaciones y advertencias

- No validado para uso clínico: el propio autor indica que es para investigación y educación.
- Especializado exclusivamente en endoscopia: no generaliza a otras modalidades de imagen médica ni a visión general.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos demográficos, de equipamiento o de iluminación.
- Riesgo de fallo en dominios distintos: cambios de endoscopio, iluminación, tipo de tejido o resolución pueden degradar la segmentación sin aviso.
- Restricciones de plataforma: depende de MLX y Apple Silicon; no es portable a CUDA sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero la advertencia de no validación clínica debe respetarse en cualquier despliegue en producción sanitaria.
- Sin datos de benchmarks: no hay métricas publicadas (Dice, IoU) en la información disponible para estimar su calidad objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx
- Página del modelo: https://medmlx.org/models/flexible-unet-mlx/
- GitHub del repackaging: https://github.com/MedMLX/flexible-unet-mlx
- CLI y servidor MCP: https://github.com/MedMLX/medmlx
- Modelo original (MONAI): https://huggingface.co/MONAI/endoscopic_tool_segmentation
- Repositorio original: https://github.com/Project-MONAI/model-zoo
- Paper U-Net: https://arxiv.org/abs/1505.04597
- Paper EfficientNet: https://arxiv.org/abs/1905.11946
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Licencia: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/LICENSE
- Notices: https://huggingface.co/MedMLX/flexible-unet-effnetb2-mlx/blob/main/NOTICE
