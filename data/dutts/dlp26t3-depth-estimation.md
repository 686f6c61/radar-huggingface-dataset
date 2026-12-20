# dutts/dlp26t3-depth-estimation

## Resumen

El modelo `dutts/dlp26t3-depth-estimation` es una red neuronal convolucional de tipo residual U-Net entrenada para estimar mapas de profundidad monoculares a partir de imágenes RGB degradadas por condiciones de baja iluminación y ruido. Lo desarrolla el usuario `dutts` en el contexto de una competición de deep learning (identificada como DLP 26T3, semana 11) y se publica en Hugging Face con licencia MIT.

La arquitectura es un U-Net residual de 4 niveles con normalización por lotes, conexiones de salto y sobremuestreo bilineal, con aproximadamente 8,3 millones de parámetros. Trabaja sobre entradas de 128x128 píxeles y produce mapas de profundidad normalizados en el rango [0, 1]. Su interés radica en que está específicamente diseñada para escenarios adversos (baja luz y ruido), lo que la diferencia de estimadores de profundidad genéricos entrenados sobre imágenes limpias.

El modelo se distribuye como un checkpoint PyTorch (`best.pt`) acompañado de los scripts de definición e inferencia, y reporta un RMSE de validación de 16,17 en escala 0-255 sobre 836 imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Residual U-Net de 4 niveles con batch normalization, sobremuestreo bilineal y conexiones de salto |
| Parametros totales | ~8,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija 128x128 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`), tamaño del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un U-Net residual de 4 niveles con normalización por lotes, conexiones de salto y sobremuestreo bilineal. La entrada es una imagen RGB de 128x128 píxeles que se normaliza por imagen usando el percentil 99 de brillo y se recorta al rango [0, 1]. La salida es un mapa de profundidad de 128x128 en [0, 1], almacenado como PNG uint8 en [0, 255].

El entrenamiento utiliza una pérdida combinada de smooth L1 más L1 sobre gradientes con peso 0,5. Las técnicas de aumento de datos incluyen ganancia aleatoria de brillo, variación de gamma, ruido gaussiano y volteos horizontales, orientadas a robustecer el modelo frente a degradaciones de baja luz y ruido. El conjunto de entrenamiento consta de 6.686 pares imagen/profundidad degradados procedentes del split de entrenamiento de la competición. El checkpoint publicado corresponde a la época 29, seleccionada por mejor RMSE de validación (16,17 sobre 836 imágenes en escala 0-255).

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Robustez frente a condiciones de baja iluminación y ruido, gracias al entrenamiento con datos degradados y aumentos específicos.
- Procesamiento de imágenes de entrada de 128x128 píxeles con normalización por imagen del percentil 99 de brillo.
- Generación de mapas de profundidad normalizados en [0, 1] exportables como PNG uint8.
- Conversión de predicciones al formato CSV de la competición mediante el script `imgs2csv.py`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente de visión.

## Casos de uso

- Percepción en robótica con iluminación deficiente: el modelo puede estimar profundidad en cámaras de robots que operan en entornos nocturnos o con poca luz, donde los estimadores entrenados con imágenes limpias degradan su precisión.
- Sistemas de asistencia a la conducción nocturna: integrado en pipelines de visión a bordo, permite obtener mapas de profundidad aproximados a partir de cámaras RGB con ruido de sensor, como entrada para detección de obstáculos.
- Reconstrucción 3D en interiores con poca luz: útil para escaneo de espacios domésticos o almacenes mal iluminados, donde la cámara captura imágenes con ruido y la profundidad debe estimarse igualmente.
- Vigilancia y seguridad: análisis de escenas nocturnas captadas por cámaras de CCTV con bajo nivel de señal, generando mapas de profundidad para segmentación de personas u objetos.
- Procesamiento de imágenes submarinas o de baja visibilidad: escenarios con turbidez o atenuación de la luz donde el modelo mantiene cierta robustez gracias al entrenamiento con degradaciones.
- Investigación en visión por computador robusta: servir como baseline reproductible (licencia MIT, scripts incluidos) para estudiar estimación de profundidad bajo degradaciones controladas.
- Participación en competiciones de deep learning: el pipeline de inferencia y conversión a CSV incluido facilita la generación de envíos en el formato oficial de la competición.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| RMSE (escala 0-255) | 16,17 | Validación, 836 imágenes |

No se han publicado resultados de benchmarks adicionales (como NYUv2, KITTI o similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, por debajo de 1 GB, dado que el modelo tiene ~8,3 millones de parámetros y procesa entradas de 128x128.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100, H100 ni similares. Funciona sin problema en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y también en CPU.
- Opciones de despliegue: PyTorch nativo mediante `model.py` e `inference.py`; no se han publicado pesos en formatos GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dutts/dlp26t3-depth-estimation | ~8,3M | 128x128 RGB | RMSE 16,17 (val. propia) | MIT | Hugging Face |
| Depth Anything V2 (Small) | ~24M | Resolución variable | Benchmarks públicos en NYUv2/KITTI | Apache 2.0 / CC-BY-NC (según variante) | Hugging Face |
| MiDaS (DPT-Hybrid) | ~123M | Resolución variable | Benchmarks públicos en NYUv2/KITTI | MIT | Hugging Face / GitHub |
| ZoeDepth | ~345M | Resolución variable | Benchmarks públicos en NYUv2/KITTI | MIT | Hugging Face / GitHub |

Nota: los modelos comparables están entrenados sobre imágenes limpias y resoluciones mayores; la ventaja específica de este modelo es su robustez frente a baja luz y ruido, aunque no se han publicado comparativas directas en la información disponible.

## Limitaciones y advertencias

- Resolución de entrada fija de 128x128 píxeles, lo que limita el detalle espacial de los mapas de profundidad generados.
- Entrenado con solo 6.686 pares de imágenes procedentes de una competición concreta; la generalización a otros dominios (interiores, exteriores, conducción) no está verificada.
- El RMSE de 16,17 se reporta únicamente sobre el conjunto de validación propio, sin benchmarks públicos comparables.
- No se han publicado datos sobre sesgos, comportamiento en escenas con objetos reflectantes o transparentes, ni sobre dominios fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Al ser un modelo de visión sin capacidades lingüísticas, no aplica el riesgo de alucinación textual, pero sí puede producir mapas de profundidad incorrectos en escenas fuera de su dominio de entrenamiento.
- No se distribuyen pesos en formatos optimizados (ONNX, TensorRT, GGUF), por lo que el despliegue requiere PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/dutts/dlp26t3-depth-estimation
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
