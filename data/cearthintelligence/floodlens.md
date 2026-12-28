# cearthintelligence/FloodLens

## Resumen

FloodLens es un modelo de segmentación de imágenes desarrollado por C-Earth Intelligence Sdn. Bhd. para la detección de agua superficial visible en imágenes RGB de teledetección de resolución submetérica. Su propósito es asistir a cartógrafos humanitarios en la identificación de ríos, estanques y agua acumulada, y por extensión, en la evaluación de inundaciones cuando se compara con imágenes previas al evento.

El modelo se basa en una arquitectura U-Net con encoder ResNet34 inicializado con pesos de ImageNet, con 24.436.514 parámetros en PyTorch. Se distribuye en formato ONNX (opset 18) para inferencia y en un state dictionary de PyTorch para adaptación. El modelo trabaja sobre chips de 256 × 256 píxeles y consume 15,67 GFLOPs por chip.

Su relevancia radica en que ofrece un pipeline de segmentación de agua entrenado sobre 13 eventos reales entre 2022 y 2025, con evaluación reproducible y publicada (IoU de agua del 96,43 % en media por evento en test). La licencia CC BY 4.0 facilita su uso en contextos humanitarios y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder ResNet34 (inicializado en ImageNet) |
| Parametros totales | 24.436.514 (PyTorch); 24.427.010 elementos inicializadores en ONNX |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de segmentación de imagen; entrada de 256 × 256 px) |
| Tipos de cuantizacion | No disponible (se distribuye en FP32; ONNX y PyTorch) |
| Idiomas soportados | Inglés (metadatos y documentación); la tarea es de visión, no lingüística |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 18) y PyTorch state dictionary (.pth) |
| Pipeline | image-segmentation |
| Tamaño del repositorio | 0,2 GB |
| Cómputo estimado | 15,67 GFLOPs por chip de 256 × 256 (MAC = 2 ops) |

## Arquitectura y entrenamiento

FloodLens emplea una U-Net con encoder ResNet34 preentrenado en ImageNet. El checkpoint seleccionado se denomina M1_S2 y contiene 24.436.514 parámetros en PyTorch. El grafo ONNX exportado contiene 24.427.010 elementos inicializadores en coma flotante; las dos cifras difieren porque los formatos cuentan los parámetros de forma distinta. La exportación a ONNX (opset 18) se validó con una diferencia máxima absoluta de logits de 0,00001717 en lotes sintéticos de tamaño 1 y 4, con un 100 % de acuerdo de clase. En una comparación adicional sobre 27 imágenes reales (tres por cada uno de los nueve eventos de entrenamiento), PyTorch y ONNX produjeron predicciones idénticas con una diferencia máxima absoluta de logits de 0,00001955.

Los datos de entrenamiento provienen de una tesela visual de Maxar Open Data por evento, abarcando 13 eventos entre 2022 y 2025. Los rasters RGB tienen un espaciado de rejilla de aproximadamente 0,305 m por píxel, con distancias de muestreo en catálogo de entre 0,32 y 0,58 m. Se exportaron 34.912 pares imagen-máscara, de los cuales 87 no contenían etiquetas. Los 34.825 pares restantes se agruparon por evento: nueve eventos aportaron 23.805 chips de entrenamiento, los huracanes Melissa y Pakistán aportaron 8.395 chips de validación, y España y el ciclón Emnati aportaron 2.625 chips de test final.

La anotación se realizó digitalizando polígonos de agua y no agua en ArcGIS Pro y QGIS. El agua acumulada visible es positiva; el pavimento húmedo sin acumulación es negativo; las áreas fuera de las anotaciones se excluyen de la supervisión y del cálculo. El muestreo combinó un 90 % de ponderación equiparable por evento con un 10 % de muestreo uniforme de chips con etiquetas mixtas. El entrenamiento usó AdamW, tamaño de lote 16 y una pérdida combinada de entropía cruzada y Dice simétrico con pesos iguales. La época 27 fue seleccionada por el IoU medio de agua en validación. Las predicciones de test se generaron en FP32 con argmax, sin ajuste de umbral específico para el test.

## Capacidades

- Segmentación semántica de agua superficial visible en imágenes RGB de teledetección: ríos, estanques y agua acumulada.
- Clasificación por píxel en tres categorías: agua (1), no agua (0) e ignorado (255).
- Procesamiento de chips de 256 × 256 píxeles con inferencia en ONNX Runtime o PyTorch.
- Generación de máscaras binarias de agua a partir de imágenes georreferenciadas de resolución submetérica (~0,305 m/px).
- Evaluación de nuevas inundaciones mediante comparación con imágenes previas al evento.
- Exportación y adaptación mediante state dictionary de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas; es un modelo puramente visual.
- No detecta profundidad, flujo, daños en edificios ni seguridad vial; únicamente agua visible.

## Casos de uso

- Cartografía humanitaria de inundaciones: el modelo identifica agua acumulada visible en imágenes satelitales de resolución submetérica, permitiendo generar máscaras de inundación que los equipos de respuesta pueden revisar y validar antes de su uso operativo.
- Evaluación rápida de eventos de inundación: al comparar la predicción con imágenes previas al evento, los analistas pueden estimar qué áreas presentan nueva acumulación de agua, con un IoU medio por evento del 96,43 % en test.
- Monitorización de cuerpos de agua permanentes: ríos y estanques pueden rastrearse de forma automática en series temporales de imágenes, aprovechando la segmentación consistente del modelo.
- Priorización de zonas para inspección sobre el terreno: las máscaras generadas permiten ordenar áreas candidatas a verificación manual, reduciendo el coste de revisión al concentrar la atención en los píxeles marcados como agua.
- Integración en pipelines de teledetección: al distribuirse en ONNX (opset 18) con 15,67 GFLOPs por chip, el modelo puede desplegarse en entornos de procesamiento por lotes con ONNX Runtime sin necesidad de GPU de gama alta.
- Investigación en segmentación de agua con sensores ópticos: la combinación de licencia CC BY 4.0 y state dictionary de PyTorch permite ajustar el modelo con datos propios para estudiar dominios geográficos específicos.
- Validación de calidad de productos cartográficos: los polígonos de agua generados por el modelo pueden compararse con cartografía existente para detectar discrepancias en zonas anotadas.

## Benchmarks y rendimiento

| Evaluación | Water IoU | Water F1 |
|---|---|---|
| Validación, media por evento | 96,68 % | — |
| Nueve folds leave-one-event-out, media por evento | 82,39 % | 89,73 % |
| España, 752 chips de test | 93,49 % | 96,63 % |
| Ciclón Emnati, 1.873 chips de test | 99,37 % | 99,68 % |
| Test, media por evento | 96,43 % | 98,16 % |
| Test, agrupado | 98,98 % | 99,49 % |
| Test con ambas clases etiquetadas, agrupado | 73,94 % | 85,02 % |

Datos adicionales de evaluación: la precisión media por evento fue del 99,72 % y el recall del 96,70 %. Solo 59.363.298 observaciones de píxel (34,51 % de los píxeles de test) estaban etiquetadas. Únicamente ocho chips de test contenían ambas clases etiquetadas, todos del ciclón Emnati. En los nueve folds de transferencia, el IoU de agua cayó al 61,89 % en Brasil y al 62,05 % en Texas. Un diagnóstico separado sobre 108 chips de test comparó áreas de polígonos y obtuvo un IoU de área del 93,99 % dentro del soporte anotado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en FP32 ocupa aproximadamente 98 MB en disco (97.744.913 bytes en ONNX; 97.921.375 bytes en PyTorch), por lo que el peso en memoria es inferior a 100 MB más las activaciones de la U-Net para chips de 256 × 256.
- GPU recomendadas: no se especifican en la documentación del modelo. Dado su tamaño reducido y sus 15,67 GFLOPs por chip, es ejecutable en GPU de consumo como RTX 4090, RTX 3080 o incluso GPUs de gama media.
- Cabe en GPU de consumo: sí, con gran margen; también es viable la inferencia en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato recomendado y validado con reporte de exportación) y PyTorch para adaptación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FloodLens (M1_S2) | 24,4 M | Chips de 256 × 256 px | Water IoU 96,43 % (media por evento, test); 73,94 % en chips con ambas clases | CC BY 4.0 | Hugging Face (ONNX y PyTorch) |
| U-Net estándar (Ronneberger et al., arXiv:1505.04597) | No disponible | No disponible | No disponible | No disponible | Paper de referencia |
| ResNet34 (He et al., arXiv:1512.03385) | No disponible en esta ficha | No disponible | No disponible | No disponible | Paper de referencia |

No se dispone de tablas comparativas con otros modelos de segmentación de agua en la información proporcionada. Los enlaces a los papers de U-Net y ResNet34 figuran en los tags del repositorio como referencias arquitectónicas.

## Limitaciones y advertencias

- Las predicciones deben revisarse contra la imagen original antes de usarse para cartografía; el modelo no sustituye la verificación humana.
- Una máscara no puede establecer profundidad, flujo, daños en edificaciones ni seguridad de carreteras.
- Las puntuaciones publicadas no permiten establecer el rendimiento a lo largo de líneas de costa completas ni en zonas no etiquetadas.
- Determinados entornos degradan el rendimiento: sombras oscuras, superficies agrícolas, agua con sedimentos, brillos y vegetación. En los folds de transferencia, el IoU cayó al 61,89 % en Brasil y al 62,05 % en Texas.
- Las imágenes RGB tienen evidencia limitada bajo dosel denso, nubes e infraestructura.
- La evaluación de test solo cubrió 34,51 % de los píxeles etiquetados, y solo ocho chips de test contenían ambas clases etiquetadas.
- La métrica de área (93,99 % de IoU) se calculó sobre referencias derivadas de raster y puede repetir terreno en chips solapados; no mide la detección de objetos de inundación individuales.
- El modelo no está diseñado para inferencia multilingüe ni para tareas de texto; su única salida es una máscara de segmentación.
- Licencia CC BY 4.0: permite uso comercial y modificación con atribución, sin restricciones adicionales reseñables.
- Los chips solapados pueden repetir observaciones; tenerlo en cuenta al construir conjuntos de evaluación propios.

## Enlaces

- Hugging Face: https://huggingface.co/cearthintelligence/FloodLens
- Implementación y uso: https://github.com/cearthintelligence/fAIr-models/blob/feat/floodlens/models/floodlens/README.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper U-Net: arXiv:1505.04597
- Paper ResNet: arXiv:1512.03385
- Pesos ONNX (opset 18): https://huggingface.co/cearthintelligence/FloodLens/resolve/8aa0a637cb85ec12c6ed58a48d10014e7af5591b/floodlens.onnx
- Pesos PyTorch: https://huggingface.co/cearthintelligence/FloodLens/resolve/8aa0a637cb85ec12c6ed58a48d10014e7af5591b/floodlens.pth
