# Jens-Duttke/DepthPro2-ONNX

## Resumen

Depth Pro 2 - ONNX (FP16) es una exportación no oficial a formato ONNX del modelo Depth Pro 2 de Apple, un estimador de profundidad monocular (single-image depth estimation). Lo publica Jens-Duttke en Hugging Face para que cualquier consumidor de ONNX Runtime pueda cargarlo, en particular la herramienta Oku3D, que lo usa como modelo de profundidad personalizado. No está afiliado ni respaldado por Apple.

El paquete incluye las cuatro variantes de tamano de Depth Pro 2 (S, B, L y H), con 24M, 97M, 334M y 872M de parámetros respectivamente, exportadas en FP16 con opset 21 de ONNX. El modelo original de Apple es un transformer de estimación de profundidad que predice profundidad inversa normalizada por la distancia focal, lo que permite usarla directamente en warping estéreo sin necesidad de invertirla ni de conocer la focal.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa ligera y desplegable en GPU de consumo para estimación de profundidad; por otro, advierte de una restricción crítica de licencia, ya que los pesos derivan del modelo de Apple bajo la Apple Machine Learning Research Model License, limitada a investigación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de estimación de profundidad monocular (Depth Pro 2 de Apple), exportado a ONNX |
| Parametros totales | 24M (S), 97M (B), 334M (L), 872M (H) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (pesos y cómputo, con frontera FP32); no se documentan otras |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Apple Machine Learning Research Model License (apple-amlr); solo investigación no comercial |
| Formato de pesos | ONNX (opset 21), FP16 |
| Entrada | `pixel_values` float32 [1, 3, height, width], RGB en [0, 1] sin estandarizar |
| Salida | `predicted_depth` float32 [1, 1, height, width], profundidad inversa normalizada por focal |
| Tamano de entrada | Libre, cuadrada o no, desde 64 px; múltiplos de 32 internos |
| Tamano del repo | 2.7 GB |

## Arquitectura y entrenamiento

La red es la de Depth Pro 2 de Apple, descrita en el paper "Depth Pro 2: Sharp and Temporally Consistent Metric Monocular Depth" (arXiv:2611.26603). El export reproduce únicamente el paso de imagen fija del exportador Core ML de Apple (`demo/export/stream.py`, ventana de un fotograma); los modos de vídeo, en los que los fotogramas se atienden entre sí, y el estimador de distancia focal separado no forman parte de estos ficheros. La tabla de posiciones rotatorias y el escalado a múltiplo de 32 se calculan dentro del grafo a partir del tamano de entrada, en lugar de fijarse para un tamano concreto.

El export introduce varios cambios técnicos sobre los pesos originales: pesos y cómputo en FP16 con frontera FP32 usando el ajuste FP16 de Apple (`demo/export/fp16.py`), que divide el flujo residual del encoder por una potencia de dos y lo deshace exactamente al leerlo, y calcula divididos los logits de atención de los bloques que desbordarían FP16; atención fusionada con un nodo `com.microsoft.MultiHeadAttention` en bloques alternos; `allowzero=0` en todos los Reshape para compatibilidad con DirectML; y escalado bilineal en lugar de relleno por replicación de bordes para tamanos no múltiplos de 32. El paso reescrito en PyTorch coincide con `DepthPro2.forward` de Apple con una diferencia relativa inferior a 1e-5 en 384x384, 320x448, 250x250 y 480x640. No se documentan en la información disponible los datos de entrenamiento originales ni si hubo RLHF u otras fases de ajuste.

## Capacidades

- Estimación de profundidad monocular a partir de una sola imagen RGB.
- Salida de profundidad inversa normalizada por focal: cerca = valor alto, 0 en el infinito (por ejemplo, el cielo), lista para warping estéreo sin inversión.
- Conversión a profundidad métrica en metros mediante `f_px / (width * predicted_depth)`, con `f_px` la focal horizontal en píxeles.
- Entrada de tamano libre, cuadrada o rectangular, desde 64 píxeles, con escalado interno a múltiplos de 32.
- Estandarización ImageNet aplicada dentro del grafo (la entrada es RGB en [0, 1]).
- Ejecución sobre ONNX Runtime con proveedores CPU y DirectML (GPU).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Estereoscopía y generación de vistas: la salida de profundidad inversa sin necesidad de focal permite warping directo para síntesis de vistas intermedias o realidad virtual.
- Reconstrucción 3D y fotogrametría ligera: integración en Oku3D o pipelines propios para generar nubes de puntos o mallas a partir de fotos individuales.
- Efectos de desenfoque de profundidad (bokeh) en postproducción: la profundidad por píxel permite separar primer plano y fondo en edición de imagen.
- Segmentación por profundidad en robótica o drones: un modelo de 24M a 872M parámetros puede ejecutarse en tiempo real en GPU de consumo para evitar obstáculos.
- Preprocesado para modelos de difusión con control de profundidad: generar mapas de profundidad como condicionamiento en pipelines de generación de imagen.
- Análisis de escenas en investigación académica: uso no comercial para experimentos de percepción 3D, comparación de estimadores o docencia.
- Automatización de captura en dispositivos con DirectML: el pinning de ejes por nombre permite compilar kernels para un tamano fijo en GPUs Windows.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo proporciona la desviación de cada grafo FP16 respecto a su export FP32, como diferencia máxima por píxel relativa al rango de profundidad, sobre el proveedor CPU de ONNX Runtime, en el peor caso entre 250x250 y 1024x1024, incluido un fotograma de 288x512:

| Variante | Desviación FP16 vs FP32 |
|---|---|
| S | 0,91 % |
| B | 1,12 % |
| L | 0,47 % |
| H | 0,27 % |

No hay datos de MMLU, HumanEval, GSM8K ni métricas de profundidad (AbsRel, RMSE) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 2,7 GB; cada variante va de 49 MB (S) a 1,7 GB (H) en FP16, por lo que la VRAM necesaria para inferencia es del orden de 1 a 3 GB según variante y resoluciones altas.
- GPU recomendadas: cualquier GPU compatible con DirectML en Windows; para CPU, ONNX Runtime estándar. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, las cuatro variantes caben en GPUs de consumo con varios GB de VRAM; la S y la B son especialmente ligeras.
- Despliegue: ONNX Runtime (CPU y DirectML); también es cargable por Oku3D como modelo de profundidad personalizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Depth Pro 2 - ONNX (este) | 24M–872M | Imagen libre desde 64 px | Apple AMLR, solo investigación | ONNX en Hugging Face |
| Depth Pro 2 original (Apple) | 24M–872M | Imagen y vídeo, focal estimada | Apple AMLR | Pesos en Hugging Face (apple/DepthPro2-*) |
| Depth Anything V2 | No disponible en la información | No disponible | No disponible | No disponible |
| MiDaS | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos derivan del modelo de Apple bajo la Apple Machine Learning Research Model License, limitada a investigación científica y desarrollo académico no comercial; excluye explícitamente la explotación comercial, el desarrollo de productos y el uso en cualquier producto o servicio comercial.
- Export no oficial: no está afiliado ni respaldado por Apple; los pesos y la red son de Apple, y los cambios son de formato y precisión.
- Solo imagen fija: no incluye los modos de vídeo ni el estimador de distancia focal separado del modelo original.
- Pérdida de precisión por FP16: desviación de hasta el 1,12 % (variante B) respecto al export FP32.
- Sin datos de sesgos, alucinación o rendimiento en benchmarks de profundidad en la información disponible.
- El modelo no procesa lenguaje, por lo que no aplican limitaciones de idioma ni de contexto textual.
- Para uso en producción comercial sería necesario obtener una licencia de Apple o usar un modelo con licencia permisiva.

## Enlaces

- Hugging Face: https://huggingface.co/Jens-Duttke/DepthPro2-ONNX
- Repositorio de Apple: https://github.com/apple-aiml-research/ml-depth-pro-2
- Paper: https://arxiv.org/abs/2611.26603
- Licencia: https://huggingface.co/Jens-Duttke/DepthPro2-ONNX/blob/main/LICENSE
- Modelos base: https://huggingface.co/apple/DepthPro2-S, https://huggingface.co/apple/DepthPro2-B, https://huggingface.co/apple/DepthPro2-L, https://huggingface.co/apple/DepthPro2-H
- Oku3D: https://oku3d.com
