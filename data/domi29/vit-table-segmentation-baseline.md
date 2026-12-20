# domi29/vit-table-segmentation-baseline

## Resumen

`domi29/vit-table-segmentation-baseline` es un modelo de segmentación semántica de imagen basado en un Vision Transformer encoder-decoder (VitED) de 87,6 millones de parámetros, desarrollado por Dominik Hommer y Stefanie Vogl (publicado en *Array* 32, 2026). Su tarea es la segmentación de regiones de celda en tablas de documentos: recibe una imagen en escala de grises de 1120×1120 píxeles y devuelve una máscara binaria con las celdas de la tabla delimitadas.

Se trata del modelo de referencia (*baseline*) del artículo *Geometry-aware losses for structurally consistent table segmentation*. Comparte arquitectura exacta con la variante geometry-aware (mismos pesos, mismo entrenamiento), y difiere únicamente en la función de pérdida: 0,5·BCE + 0,5·Dice, sin los términos geométricos. Por eso su utilidad principal es reproducir la comparativa experimental o servir como punto de partida para experimentos con funciones de pérdida propias; el propio autor recomienda usar la variante geometry-aware para aplicaciones reales.

El modelo se publica bajo licencia MIT, con pesos en safetensors y exportaciones ONNX (fp32, fp16 e int8 dinámico), y está entrenado sobre PubTables-1M, el conjunto de referencia para estructura de tablas en document AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer encoder-decoder (VitED): 12 bloques Transformer de ancho 768 con 12 cabezas, parches de 32×32 (1225 tokens), decoder lineal proyectado a la rejilla de imagen |
| Parametros totales | 87.571.456 (87,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen 1×1120×1120 en escala de grises) |
| Tipos de cuantizacion | ONNX fp32 (350 MB), ONNX fp16 (175 MB), ONNX int8 dinámico (93 MB) |
| Idiomas soportados | No aplica (modelo de visión sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

VitED es un encoder-decoder de Vision Transformer entrenado desde cero. La entrada es una imagen en escala de grises de 1×1120×1120 píxeles, dividida en parches de 32×32 que generan 1225 tokens. El encoder consta de 12 bloques Transformer de anchura 768 con 12 cabezas de atención. Un decoder lineal proyecta las representaciones de vuelta a la rejilla de la imagen para producir los logits de segmentación por píxel.

El entrenamiento se realizó sobre PubTables-1M (splits oficiales, a través de `docling-project/PubTables-1M_OTSL`), rasterizando las cajas delimitadoras de las celdas en máscaras binarias. La función de pérdida es 0,5·BCE (con `pos_weight` estimado) + 0,5·soft Dice. Los términos geométricos implementados en `vited/losses.py` están presentes en el código pero con peso cero: esa es precisamente la diferencia con la variante geometry-aware. En la inferencia, la binarización se realiza en la probabilidad media por imagen y el emparejamiento de regiones es voraz con IoU ≥ 0,5.

## Capacidades

- Segmentación semántica de imagen a nivel de píxel para regiones de celda en tablas de documentos.
- Detección de cajas delimitadoras de celdas a partir de las máscaras segmentadas (salida `boxes`).
- Procesamiento de imágenes de documento en escala de grises a resolución fija de 1120×1120.
- Exportación a ONNX Runtime (fp32, fp16 e int8 dinámico) para despliegue multiplataforma, incluida ejecución en navegador en el Space de demostración.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es un modelo puramente visual de segmentación.

## Casos de uso

- Extracción de estructura de tablas en pipelines de document AI: el modelo genera la máscara de celdas que alimenta etapas posteriores de reconocimiento de texto (OCR) y reconstrucción de la tabla (por ejemplo, en formato OTSL). Su precisión a nivel de píxel (F1 0,98–0,99) garantiza una delimitación fiable de las regiones.
- Reproducción de la comparativa del artículo: es el punto de referencia exacto frente al modelo geometry-aware, por lo que permite verificar los resultados de la Tabla 6 del paper con los mismos datos y métricas.
- Punto de partida para experimentos con funciones de pérdida: al compartir arquitectura y datos con la variante geometry-aware, cualquier cambio en la pérdida (términos geométricos, pesos, etc.) puede compararse directamente contra este baseline.
- Procesamiento de documentos científicos y financieros: PubTables-1M procede de artículos científicos con tablas complejas; el modelo es adecuado para digitalizar tablas de informes, papers y balances con celdas de tamaño variable.
- Despliegue en entornos con recursos limitados mediante ONNX int8: la exportación cuantizada (93 MB) mantiene un Region F1@0.5 de 0,773 en las primeras 100 tablas de test frente a 0,779 en PyTorch, lo que permite ejecutar la segmentación en CPU o en el navegador.
- Integración en herramientas de conversión de documentos a Markdown o HTML: la salida de máscaras y cajas se puede combinar con un motor OCR para reconstruir la estructura tabular completa en pipelines de digitalización masiva.
- Evaluación y benchmarking interno: sirve como línea base para medir mejoras de modelos propios de segmentación de tablas sobre PubTables-1M con las mismas métricas (Pixel F1, Region F1@0.5 en máscara y bbox).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), según Hommer & Vogl, *Array* 32 (2026), Tabla 6. Evaluación sobre subconjuntos de 1000 imágenes de validación y 1000 de test de PubTables-1M, binarización en la probabilidad media por imagen y emparejamiento voraz de regiones con IoU ≥ 0,5.

| Split | Metrica | Baseline (este modelo) | Geometry-aware |
|---|---|---:|---:|
| Validation | Pixel F1 | 0,99 | 0,99 |
| Validation | Region F1@0.5 (mask) | 0,85 | 0,93 |
| Validation | Region F1@0.5 (bbox) | 0,85 | 0,93 |
| Test | Pixel F1 | 0,98 | 0,99 |
| Test | Region F1@0.5 (mask) | 0,83 | 0,92 |
| Test | Region F1@0.5 (bbox) | 0,82 | 0,92 |

El autor señala que el Pixel F1 es casi idéntico entre ambos modelos, pero el baseline pierde a nivel de región por agujeros, celdas fragmentadas y puentes finos entre celdas vecinas: su ratio mediano de relleno contorno-caja en el subconjunto de test es 0,978 frente a 0,993 del modelo geometry-aware.

Rendimiento de las exportaciones ONNX en las primeras 100 tablas de test (Region F1@0.5 en máscara): 0,779 para fp32, 0,779 para fp16 y 0,773 para int8 dinámico, frente a 0,779 en PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch fp32: aproximadamente 350 MB para los pesos más el coste de activaciones de una entrada 1×1120×1120 (1225 tokens en 12 bloques); el repo completo ocupa 1,0 GB.
- Exportaciones ONNX: 350 MB (fp32), 175 MB (fp16) y 93 MB (int8 dinámico).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090. Para lotes grandes se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales, y la versión int8 puede ejecutarse en CPU.
- Opciones de despliegue: PyTorch (script `scripts/predict.py`), ONNX Runtime (fp32, fp16, int8), y ejecución en navegador mediante el Space de demostración.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Region F1@0.5 (test, mask) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit-table-segmentation-baseline (este) | 87,6 M | Segmentación de celdas de tabla | 0,83 | MIT | Hugging Face |
| vit-table-segmentation-geometry-aware | 87,6 M | Segmentación de celdas de tabla | 0,92 | MIT | Hugging Face |
| Otros modelos de segmentación de tablas | No disponible | Segmentación de tablas | No disponible | No disponible | No disponible |

La única alternativa directamente comparable documentada en la información disponible es la variante geometry-aware del mismo autor, que comparte arquitectura y datos y mejora el Region F1@0.5 en 9-10 puntos con la misma licencia MIT. No se dispone de datos de otros modelos de segmentación de tablas en la información proporcionada.

## Limitaciones y advertencias

- El baseline pierde precisión a nivel de región frente al modelo geometry-aware (0,83 frente a 0,92 en test): genera agujeros, celdas fragmentadas y puentes finos entre celdas vecinas. El propio autor recomienda usar la variante geometry-aware para aplicaciones.
- La entrada está restringida a imágenes en escala de grises de 1120×1120 píxeles; las tablas de otras resoluciones o proporciones requieren preprocesado (reescalado) que puede afectar a la precisión.
- Entrenado exclusivamente sobre PubTables-1M (tablas de artículos científicos): el rendimiento en tablas de otros dominios (formularios, facturas, tablas manuscritas) no está documentado y puede degradarse.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados en el model-index.
- No dispone de capacidades de texto, OCR ni reconstrucción de la estructura lógica de la tabla: solo produce máscaras y cajas; necesita etapas adicionales para extraer contenido.
- Licencia MIT: permite uso comercial sin restricciones, pero no se documentan garantías ni soporte.
- No se documentan sesgos específicos ni riesgos de alucinación (el modelo no genera texto), aunque la segmentación errónea de celdas puede propagar errores a los pipelines posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/domi29/vit-table-segmentation-baseline
- Modelo geometry-aware recomendado: https://huggingface.co/domi29/vit-table-segmentation-geometry-aware
- Demo en navegador (Space): https://huggingface.co/spaces/domi29/vit-table-segmentation-demo
- Artículo (DOI): https://doi.org/10.1016/j.array.2026.101347
- Dataset PubTables-1M (OTSL): https://huggingface.co/datasets/docling-project/PubTables-1M_OTSL
- Dataset PubTables-1M (original): https://huggingface.co/datasets/bsmock/pubtables-1m
