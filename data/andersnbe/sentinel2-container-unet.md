# AndersNBE/sentinel2-container-unet

## Resumen

sentinel2-container-unet es un modelo de segmentación semántica binaria desarrollado por Anders Baunelin-Eriksen (usuario AndersNBE) que identifica pilas de contenedores en parches de imagen Sentinel-2 de 10 m de resolución en los principales puertos de contenedores del mundo. Forma parte de la infraestructura de medición del artículo "From Orbit to Allocation: A Reproducible Pipeline from Sentinel-2 Port Imagery to Country Equity Portfolios", que propone usar datos satelitales alternativos para construir carteras de renta variable por país. El modelo convierte imágenes RGB de satélite en máscaras de probabilidad de presencia de contenedores, lo que permite cuantificar la actividad portuaria de forma sistemática y reproducible.

Técnicamente es una U-Net de cuatro niveles con 31.037.633 parámetros, entrenada sobre 1.143 pares imagen-máscara anotados manualmente entre 2017 y 2023 en 49 grupos portuarios de los 50 mayores puertos de contenedores del mundo. La entrada es un parche RGB de 512×512 píxeles procedente de Sentinel-2 L1C (bandas B4, B3, B2) con escalado por percentiles 2/98, y la salida es un logit por píxel que, tras sigmoid y umbral τ = 0,4, produce la máscara binaria. Alcanza un Dice de 0,632 en el conjunto de test cronológico.

Su relevancia radica en dos factores: por un lado, demuestra que una arquitectura U-Net convencional con normalización por grupos (GroupNorm) es suficiente para extraer señal útil de imágenes satelitales de resolución moderada; por otro, se publica junto con el dataset, el código de entrenamiento y el pipeline completo de inversión, lo que facilita la replicación y la auditoría. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net, 4 niveles (64, 128, 256, 512 canales), GroupNorm con 8 grupos |
| Parámetros totales | 31.037.633 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 512×512 píxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente FP32/FP16) |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors); checkpoint completo best.pt en el repositorio de código vía Git LFS |

## Arquitectura y entrenamiento

La arquitectura es una U-Net clásica de cuatro niveles con anchos de 64, 128, 256 y 512 canales, normalización por grupos (8 grupos) en lugar de batch normalization, y una única salida logit por píxel. La elección de GroupNorm responde a una ablación del propio artículo: con batch size 1, la normalización independiente del lote (GroupNorm o InstanceNorm) es el factor determinante del rendimiento, más que el término Dice de la función de pérdida. La función de pérdida combina entropía cruzada binaria y Dice suave con pesos 1:1.

El entrenamiento se realizó con Adam, tasa de aprendizaje 1e-4, batch size 1, 100 épocas, semilla 42 y aumentación de datos basada en volteos y rotaciones de ±10°. Se seleccionó el checkpoint de la época 96 por mejor Dice de validación. Los datos de entrenamiento son 1.143 pares imagen-máscara anotados manualmente (2017-2023) de 49 grupos portuarios, divididos cronológicamente en 80/10/10: 914 de entrenamiento, 114 de validación y 115 de test. El test es una retención temporal de observaciones posteriores, no una retención de puertos no vistos, lo que conviene tener en cuenta al interpretar el Dice reportado.

## Capacidades

- Segmentación semántica binaria de pilas de contenedores en imágenes Sentinel-2 RGB de 10 m de resolución.
- Generación de mapas de probabilidad por píxel (logit + sigmoid) que permiten umbralizar a distintos niveles según la tolerancia a falsos positivos.
- Procesamiento de parches de 512×512 píxeles con escalado por percentiles 2/98 por imagen, lo que aporta robustez ante variaciones de contraste entre escenas.
- Integración en pipelines de teledetección: el modelo se carga con safetensors y PyTorch, y se ejecuta en modo eval sin dependencias exóticas.
- Capacidad de medir actividad portuaria de forma sistemática y comparable entre puertos y fechas, como insumo para análisis financiero cuantitativo.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües: es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Monitorización de actividad portuaria: el modelo permite estimar la superficie ocupada por contenedores en los principales puertos del mundo a partir de imágenes Sentinel-2 gratuitas, lo que sirve como indicador adelantado de comercio exterior y actividad económica.
- Construcción de carteras de inversión por país: tal como propone el artículo asociado, las máscaras de contenedores se agregan por país y se usan como señal alternativa para asignación de activos en renta variable, con un pipeline reproducible de extremo a extremo.
- Investigación académica en teledetección: sirve como línea base reproducible para estudiar segmentación de infraestructura portuaria a 10 m, con dataset, código y pesos publicados.
- Análisis de cuellos de botella logísticos: la comparación temporal de máscaras entre fechas permite detectar saturaciones o caídas de actividad en terminales específicas, útil para operadores logísticos y aseguradoras.
- Validación de datos alternativos comerciales: equipos de research pueden usar este modelo open source como referencia para evaluar la calidad de proveedores de datos satelitales de pago.
- Docencia y formación en visión por computador aplicada: el repositorio incluye el script model.py, el dataset y el checkpoint, lo que lo convierte en un caso práctico completo para enseñar segmentación semántica con U-Net en datos reales.

## Benchmarks y rendimiento

| Split | Dice |
|---|---|
| Test (retención cronológica, τ = 0,4) | 0,632 |
| Test con filtro ROI de terminal | 0,635 |

No se han publicado resultados comparativos con otros modelos de segmentación en la información disponible. El único dato de rendimiento reportado por el autor es el Dice sobre el conjunto de test cronológico.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 31 M de parámetros, el modelo en FP32 ocupa aproximadamente 124 MB de pesos, y un parche de 512×512×3 en FP32 requiere unos pocos MB adicionales. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en CPU para inferencia por lotes sin problema, aunque la latencia será mayor.
- Cabe en GPU consumer: sí, en cualquier modelo desde una GTX 1050 en adelante; también en GPUs integradas para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (carga directa con safetensors), TorchServe, ONNX Runtime tras exportación, o integración en pipelines de procesamiento por lotes con rasterio/GDAL para teselas Sentinel-2.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo pequeño, se espera un throughput alto en GPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentinel2-container-unet | 31,0 M | 512×512 RGB | Dice 0,632 (test) | CC-BY-4.0 | Hugging Face |
| SAM (Segment Anything) | 632 M (ViT-H) | 1024×1024 | no comparable directamente (segmentación general) | Apache-2.0 | Meta AI |
| U-Net estándar (ResNet-34) | ~24 M | variable | no disponible para esta tarea | variable | múltiples |

No se dispone de comparativas publicadas frente a otros modelos específicos de segmentación de contenedores en Sentinel-2 en la información proporcionada. La comparación con SAM es solo orientativa: SAM es un modelo de segmentación generalista de propósito distinto, y no se ha evaluado en este dataset.

## Limitaciones y advertencias

- A 10 m de resolución, el modelo detecta textura similar a contenedores, no contenedores individuales, altura de apilamiento ni throughput real del puerto.
- Las máscaras de referencia son una verdad terreno práctica con bordes ambiguos y sin estudio de acuerdo entre anotadores, lo que introduce incertidumbre en las métricas.
- El rendimiento varía entre puertos; las terminales de bajo contraste (por ejemplo, Tanjung Perak) son un caso de fallo conocido.
- El modelo se entrenó con imágenes de 2017-2023; aplicarlo al mismo período solapa con los datos de entrenamiento y puede inflar las métricas si no se respeta la separación temporal.
- El conjunto de test es una retención temporal, no una retención de puertos no vistos: la generalización a puertos fuera de los 50 mayores no está validada.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar la fuente de datos Copernicus Sentinel modificados y el artículo asociado.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso debe enmarcarse en un pipeline de visión por computador.
- Riesgo de alucinación en sentido figurado: el modelo puede producir falsos positivos en zonas con texturas similares (por ejemplo, cubiertas de naves industriales) y falsos negativos en terminales de bajo contraste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndersNBE/sentinel2-container-unet
- Dataset: https://huggingface.co/datasets/AndersNBE/sentinel2-container-ports
- Código del proyecto: https://gitlab.com/AndersNBE/Alternative-data-portfolio-optimization-bachelor
- Artículo asociado (preprint, pendiente de arXiv): Baunelin-Eriksen, A., Kristensen, B. J., Lindhardtsen, K. (2026). "From Orbit to Allocation: A Reproducible Pipeline from Sentinel-2 Port Imagery to Country Equity Portfolios". Enviado a arXiv (q-fin.PM).
- Datos Copernicus Sentinel: https://www.copernicus.eu/
