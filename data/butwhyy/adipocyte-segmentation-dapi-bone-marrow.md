# butwhyy/adipocyte-segmentation-dapi-bone-marrow

## Resumen

Adipocyte-segmentation-dapi-bone-marrow es un modelo de segmentación de instancias diseñado para detectar y separar adipocitos en imágenes de inmunofluorescencia DAPI de médula ósea. Lo desarrolla Pavel Kos (usuario butwhyy) y se publica bajo licencia MIT, con pesos en safetensors y ONNX. Resuelve un problema concreto de análisis de imagen biomédica: la separación de células adiposas que aparecen en contacto en muestras de tejido medular, algo que la segmentación semántica simple no puede abordar.

Técnicamente es una U-Net con cuatro niveles de downsampling y cuatro de upsampling, cuello de botella dilatado (dilatación 4) y dos cabezas de salida sobre un decodificador compartido: una predice el mapa de primer plano (logits) y otra la distancia al borde de cada célula. La separación en instancias se realiza a posteriori mediante watershed controlado por marcadores sobre el mapa de distancias suavizado.

El modelo es relevante para el ecosistema de patología computacional porque ofrece un pipeline completo (inferencia en whole-slide, post-procesado y máscara de tejido) reproducible y con pesos abiertos, algo poco frecuente en segmentación de adipocitos con DAPI. Su tamaño es contenido (31,1 millones de parámetros, repo de 0,2 GB) y admite despliegue en CPU o GPU modesta mediante ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con 4 niveles down / 4 up, cuello de botella dilatado (dilatación 4), decodificador compartido y dos cabezas |
| Parametros totales | 31.098.498 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de 512 × 512 píxeles por tile) |
| Tipos de cuantizacion | No disponible (pesos en FP32; exportación ONNX estándar) |
| Idiomas soportados | No aplica (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

La red es una U-Net con cuatro bloques de downsampling y cuatro de upsampling, con un cuello de botella que aplica convoluciones dilatadas (dilatación 4) para ampliar el campo receptivo sin perder resolución. El decodificador es compartido y alimenta dos cabezas: `mask_logits` (B, 1, H, W) para el primer plano y `dist` (B, 1, H, W) para la distancia euclídea al borde celular normalizada a [0, 1] mediante sigmoide. La entrada es monocanal (DAPI) y se entrena sobre tiles de 512 × 512.

El entrenamiento usa tiles de médula ósea adquiridos con CODEX, Visium HD y Xenium (el dataset no se distribuye). Las dianas son una máscara binaria de primer plano y una transformada de distancia por célula. La pérdida combina la función de segmentación de segmentation_models_pytorch para el primer plano más un término SmoothL1 ponderado por λ sobre los píxeles de primer plano para la distancia. El aumento de datos incluye volteos, rotaciones de 90° y, opcionalmente, transformaciones afines aleatorias. La selección de hiperparámetros se hizo con un barrido bayesiano en Weights & Biases; los tres mejores runs se reentrenaron hasta 200 épocas con early stopping y se conservó el checkpoint con mejor IoU de validación (0,8118, a nivel de píxel). El checkpoint publicado es `zuxh1coo`, época 114.

## Capacidades

- Segmentación de instancias de adipocitos en imágenes DAPI de médula ósea.
- Predicción simultánea de mapa de primer plano y mapa de distancia al borde celular.
- Separación de células en contacto mediante watershed controlado por marcadores.
- Inferencia en whole-slide con ventana deslizante de 512 × 512, stride 256 y mezcla con ventana de Hann.
- Post-procesado integrado: suavizado del mapa de distancia, envolvente convexa por instancia y máscara de tejido basada en Otsu.
- Exportación a ONNX para despliegue con ONNX Runtime (CPU o CUDA).
- Integración con PyTorch mediante `UNetTwoHead.from_pretrained` y `PyTorchModelHubMixin`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Análisis cuantitativo de adipocitos en biopsias de médula ósea: el modelo permite contar y medir el área de adipocitos por imagen whole-slide, útil en estudios de celularidad medular y enfermedades hematológicas.
- Investigación en nicho medular: la separación de instancias permite analizar la distribución espacial de adipocitos respecto a otras estructuras tisulares en secciones DAPI.
- Pipeline de patología computacional: integración del ONNX en servidores de inferencia con ONNX Runtime para procesar lotes de slides de forma reproducible.
- Control de calidad de imágenes de inmunofluorescencia: la máscara de tejido basada en Otsu y el mapa de distancias permiten detectar tiles mal enfocados o con intensidades anómalas.
- Docencia y reproducibilidad: al ser MIT y con pipeline completo en el repositorio, sirve como referencia para entrenar segmentadores de instancias en otros marcadores.
- Preprocesado para modelos downstream: las máscaras de instancia generadas pueden alimentar clasificadores o análisis morfológicos posteriores sin necesidad de anotación manual.
- Procesamiento en CPU: gracias a la exportación ONNX y su tamaño contenido, puede ejecutarse en estaciones de trabajo sin GPU dedicada para volúmenes moderados de slides.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta IoU de validación a nivel de píxel de 0,8118, que no mide la separación de células en contacto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para tiles de 512 × 512 (31,1 M de parámetros); en la práctica, el consumo depende del tamaño de lote y del pipeline de whole-slide.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de segmentación de adipocitos o de instancias en imágenes DAPI.

## Limitaciones y advertencias

- Entrenado exclusivamente con DAPI de médula ósea; otros tejidos, tinciones o aumentos no han sido validados.
- El IoU reportado (0,8118) es a nivel de píxel sobre tiles de validación y no mide la calidad de separación de células en contacto.
- La normalización de intensidad es por slide (percentiles 1 y 99,5); slides con rango dinámico muy distinto pueden requerir otros percentiles.
- Riesgo de falsos positivos o fusiones de instancias en regiones con adipocitos muy densos o bordes poco definidos.
- El dataset de entrenamiento no se distribuye, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento clínico; no debe usarse como dispositivo médico sin validación regulatoria.
- No dispone de mecanismos de calibración de incertidumbre ni de detección de dominios fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/butwhyy/adipocyte-segmentation-dapi-bone-marrow
- Repositorio de código: https://github.com/polly-code/adipocyte_segmentation_DAPI_bone_marrow
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25055530
