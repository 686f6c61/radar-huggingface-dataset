# dronefreak/restormer-rain13k

## Resumen

Restormer entrenado sobre Rain13K es un checkpoint de restauración de imagen especializado en la eliminación de lluvia (deraining) sobre fotografías individuales. Lo desarrolla el grupo de SwinIR/Restormer en la Universidad de Zhejiang y lo publica originalmente en el repositorio oficial swz30/Restormer; este repositorio de Hugging Face es un espejo no oficial de dronefreak que reproduce los pesos sin modificaciones y añade una copia en safetensors, un `config.json` y una evaluación independiente.

El modelo emplea la arquitectura Restormer, un transformer encoder-decoder de cuatro niveles diseñado para operar sobre imágenes a resolución completa. Su innovación principal es el bloque de atención multi-Dconv head transposed attention (MDTA), que calcula la atención a lo largo de los canales de características en lugar de sobre los píxeles, de modo que el coste crece linealmente con el tamaño de la imagen. El feed-forward gated-Dconv (GDFN) combina dos ramas con convoluciones depth-wise y una compuerta.

Con 26,13 millones de parámetros y un peso de repositorio de 0,2 GB, el modelo predice un residuo que se suma a la entrada y está entrenado sobre 13.712 pares sintéticos lluvia/imagen limpia del dataset Rain13K. Es relevante para pipelines de visión por computador que necesitan limpiar imágenes antes de tareas posteriores (detección, segmentación, OCR) y como referencia reproducible de un método clásico de restauración con transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Restormer (transformer encoder-decoder de 4 niveles con MDTA y GDFN) |
| Parametros totales | 26.126.644 (26,13 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); procesa la imagen completa en una pasada |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`deraining.pth`) |

## Arquitectura y entrenamiento

Restormer es un transformer de cuatro niveles con 48 canales base, 4, 6, 6 y 8 bloques por nivel, 4 bloques de refinamiento a resolución completa y cabezas de atención de 1, 2, 4 y 8 por nivel. El bloque MDTA aplica atención sobre la dimensión de canales con proyecciones depth-wise en queries, keys y values, lo que reduce la complejidad de cuadrática a lineal respecto al número de píxeles y permite procesar imágenes de alta resolución en una sola pasada. El bloque GDFN es un par de ramas con convoluciones depth-wise y una compuerta que modula la salida. El modelo predice un residuo que se añade a la imagen de entrada.

El entrenamiento se realizó sobre Rain13K, un conjunto de 13.712 pares sintéticos de imagen con lluvia e imagen limpia. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicó RLHF o DPO (no aplica en restauración de imagen). La innovación técnica destacable es la atención por canales con contexto local depth-wise, que reduce el coste computacional y de memoria frente a la atención espacial estándar.

## Capacidades

- Eliminación de lluvia en imágenes individuales (single image deraining) con salida RGB a la misma resolución que la entrada.
- Restauración de detalle y color en escenas con artefactos de lluvia sintética.
- Procesamiento de imágenes a resolución completa en una sola pasada, con padding reflectante a múltiplos de 8.
- Predicción residual: la salida es la imagen de entrada más la corrección estimada, lo que preserva la estructura original.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Limpieza previa en pipelines de visión: eliminar la lluvia de imágenes de cámaras de tráfico o vigilancia antes de pasarlas a un detector de objetos o un modelo de segmentación, de modo que las tareas posteriores no se vean degradadas por los artefactos.
- Preprocesado para OCR en exteriores: aplicar el modelo a fotografías de matrículas o carteles tomadas bajo lluvia para mejorar la legibilidad antes del reconocimiento de texto.
- Restauración de imágenes de drones y robots: limpiar fotogramas capturados por vehículos aéreos no tripulados en condiciones de lluvia antes de la reconstrucción 3D o el mapeo.
- Mejora de imágenes para datasets de entrenamiento: generar versiones limpias de imágenes lluviosas para aumentar la calidad de conjuntos de datos de percepción.
- Fotografía computacional y postproceso: corregir imágenes de aficionados tomadas con lluvia como paso previo a la edición final.
- Evaluación y reproducción de investigación: servir como checkpoint de referencia para comparar métodos de deraining con las métricas PSNR/SSIM del paper.

## Benchmarks y rendimiento

Resultados medidos por el espejo sobre los cinco conjuntos de test estándar de Rain13K, PSNR (dB) / SSIM en el canal Y:

| Conjunto de test | Imágenes | Medido para este espejo | Reportado en el paper (Tabla 1) |
|---|---|---|---|
| Rain100L | 100 | 38,99 / 0,978 | 38,99 / 0,978 |
| Rain100H | 100 | 31,46 / 0,904 | 31,46 / 0,904 |
| Test100 | 98 | 32,00 / 0,923 | 32,00 / 0,923 |
| Test1200 | 1200 | 33,19 / 0,926 | 33,19 / 0,926 |
| Test2800 | 2800 | 34,18 / 0,944 | 34,18 / 0,944 |
| Media de los cinco | 4298 | 33,96 / 0,935 | 33,96 / 0,935 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5 GB de GPU para una imagen de 1280 x 720 procesada en una sola pasada; el consumo escala con la resolución de la imagen.
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para imágenes grandes; una RTX 3090 o 4080 también puede manejar resoluciones moderadas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para resoluciones moderadas; para imágenes de alta resolución se necesita más memoria.
- Opciones de despliegue: el código oficial (repositorio swz30/Restormer) con PyTorch y `einops`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa con otros modelos de deraining sobre Rain13K, según las métricas medidas por el mismo espejo:

| Repositorio | Modelo | Parámetros | Rain100H (PSNR/SSIM) | Media de los cinco |
|---|---|---|---|---|
| restormer-rain13k | Restormer | 26,13 M | 31,46 / 0,904 | 33,96 / 0,935 |
| convir-l-rain13k | ConvIR-L | 14,83 M | 31,10 / 0,903 | 33,11 / 0,926 |
| sfnet-rain13k | SFNet | 13,27 M | 31,86 / 0,908 | 33,64 / 0,931 |

Restormer obtiene la mejor media de los cinco conjuntos pese a tener más parámetros que ConvIR-L y SFNet; ConvIR-L es la alternativa más ligera y SFNet queda en un punto intermedio.

## Limitaciones y advertencias

- Entrenado sobre datos sintéticos: puede no transferir bien a fotografías reales con lluvia, según advierte la propia model card.
- Riesgo de alucinación: el modelo puede generar detalles inexistentes al reconstruir zonas degradadas.
- Limitaciones de resolución: el consumo de memoria crece con el tamaño de la imagen; imágenes muy grandes pueden requerir troceado o GPU de alta capacidad.
- Limitaciones de idioma: no aplica (modelo de imagen).
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución; conviene conservar el aviso de copyright.
- Es un espejo no oficial: los pesos son idénticos a los del repositorio oficial, pero la procedencia debe verificarse contra la release v1.0 de swz30/Restormer.
- No se documentan variantes cuantizadas ni soporte para despliegue en entornos de inferencia estándar de LLM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/restormer-rain13k
- Dataset Rain13K en el Hub: https://huggingface.co/datasets/dronefreak/Rain13K
- Paper: https://arxiv.org/abs/2111.09881
- Código oficial: https://github.com/swz30/Restormer
- Repositorio ConvIR-L comparado: https://huggingface.co/dronefreak/convir-l-rain13k
- Repositorio SFNet comparado: https://huggingface.co/dronefreak/sfnet-rain13k
