# ariadgolf/golf-course-segmentation

## Resumen

Ariad Golf Course Segmentation es un modelo de segmentación semántica de seis clases diseñado para identificar elementos de campos de golf (fondo, greenes, tees, calles, búnkeres y agua) en imágenes aéreas multiespectrales de cuatro bandas. Lo desarrolla Ariad, un proyecto que genera mapas gratuitos de campos de golf y libros de distancias, y corresponde a su versión v4 de una U-Net con codificador ResNet-34, exportada desde un checkpoint archivado en Supabase al formato nativo de Hugging Face y Segmentation Models PyTorch.

El modelo resuelve un problema muy concreto: extraer automáticamente la geometría de las principales superficies de juego de un campo de golf a partir de ortofotografías de 0,6 metros por píxel, para luego proponer contornos vectoriales de greenes, búnkeres y calles. Con 24,46 millones de parámetros, es un modelo ligero que se ejecuta en CPU o en GPU de consumo, y su interés radica en que demuestra un caso de uso vertical muy específico de teledetección aplicada al deporte, con métricas de evaluación publicadas sobre conjuntos de validación geográficamente separados.

La relevancia actual del modelo no está en su tamaño ni en su arquitectura, sino en la disponibilidad de pesos abiertos bajo licencia Apache 2.0, herramientas de inferencia incluidas y una documentación inusualmente honesta sobre sus limitaciones, en particular la escasa fiabilidad de la clase agua. Es un ejemplo útil de modelo de segmentación de dominio restringido, entrenado con 4.665 teselas de 790 campos y evaluado contra contornos de OpenStreetMap.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con codificador ResNet-34 |
| Parametros totales | 24.459.238 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 512 × 512 píxeles con 4 bandas) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 Safetensors; el autor indica conversión a FP32 para inferencia en CPU) |
| Idiomas soportados | en (etiquetas y documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16), cargable mediante segmentation-models-pytorch |

## Arquitectura y entrenamiento

El modelo es una U-Net clásica con codificador ResNet-34, implementada con la librería segmentation-models-pytorch. La entrada son teselas de 512 × 512 píxeles con cuatro bandas en orden rojo, verde, azul e infrarrojo cercano, con valores uint8 de 0 a 255 y una resolución de 0,6 metros de suelo por píxel. La salida son seis logits no normalizados por píxel, uno por clase (fondo, green, tee, calle, búnker y agua). Los pesos se almacenan en Safetensors en FP16 y se convierten a FP32 para la inferencia en CPU descrita en la model card.

El entrenamiento utilizó 4.665 teselas procedentes de 790 campos de golf, con 573 teselas de validación, en una ejecución de 14 épocas programadas de la que se seleccionó el checkpoint de la época 13 (contando desde uno). La model card no detalla la composición exacta del dataset, el número de tokens (no aplica) ni si hubo ajuste fino con RLHF o DPO, algo que no tiene sentido en un modelo de segmentación. La normalización empleada es `(píxel - media) / desviación`, con medias `[108.314, 118.389, 97.68, 158.925]` y desviaciones `[42.693, 38.205, 33.022, 51.632]`; el autor advierte explícitamente de que no debe dividirse por 255 antes ni sustituirse por la normalización estándar de ImageNet.

Como innovaciones técnicas destacables, la model card menciona el uso de test-time augmentation (promedio de las probabilidades de la identidad, el volteo horizontal y el volteo vertical) en el CLI incluido, y una estrategia de postprocesado que suma la probabilidad de la clase agua a la de fondo antes del argmax, porque de lo contrario la mayoría del terreno no marcado de un campo se etiquetaría como agua. También se documenta un pipeline de teselado con solapamiento y mezcla de probabilidades para rásteres mayores que una tesela.

## Capacidades

- Segmentación semántica por píxel de seis clases sobre imágenes aéreas de cuatro bandas (RGB + infrarrojo cercano).
- Detección de greenes, tees, calles y búnkeres con calidad desigual: los greenes son la clase más fiable, el agua es explícitamente poco fiable.
- Inferencia sobre teselas de 512 × 512 píxeles a 0,6 m/píxel, con preservación de la georreferenciación de entrada y escritura de un ráster de clases de banda única con valor nodata 255.
- Soporte de test-time augmentation configurable y de ejecución en CPU, GPU CUDA o Apple Silicon (MPS).
- Carga directa desde el Hub mediante `smp.from_pretrained`, sin necesidad de `trust_remote_code`.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión general, audio ni modo de pensamiento; es un modelo puramente discriminativo de segmentación.
- Capacidades multilingües no aplicables: el modelo no genera texto y sus etiquetas están en inglés.

## Casos de uso

- Cartografía automática de campos de golf: generar propuestas de contornos de greenes, búnkeres y calles que luego se revisan y vectorizan para producir mapas y libros de distancias, que es exactamente el uso que Ariad hace de esta familia de modelos en su atlas de campos.
- Planificación de mantenimiento de campos: a partir de ortofotografías periódicas, segmentar las superficies de juego para medir la superficie de greenes y calles, detectar cambios en la extensión de búnkeres o estimar áreas de riego; el modelo es adecuado porque devuelve máscaras por clase con georreferenciación conservada.
- Análisis de cobertura y cambio temporal: comparar máscaras de la misma zona en fechas distintas para detectar remodelaciones o crecimiento de vegetación, usando el ráster de clases con nodata 255 como entrada de un SIG.
- Investigación en teledetección aplicada al deporte: servir como línea base reproducible para experimentos de segmentación multiespectral con U-Net y ResNet-34, ya que los pesos están abiertos y la configuración de normalización y el pipeline de evaluación están documentados.
- Generación de capas auxiliares para visores web o aplicaciones móviles de golf: el modelo es lo bastante ligero (24,46 M de parámetros) para ejecutarse en CPU y producir máscaras de teselas bajo demanda, que luego se convierten en polígonos para el visor.
- Preetiquetado para anotación humana: usar las predicciones como propuesta inicial en una herramienta de anotación de imágenes aéreas, reduciendo el coste de etiquetar greenes y calles, con la advertencia de que la clase agua debe descartarse o revisarse manualmente.
- Filtrado de zonas candidatas: el modelo se evaluó también sobre 133 sitios sin campo de golf y no devolvió candidatos de green, lo que permite usarlo como filtro para descartar teselas que no contienen campos antes de pasarlas a un pipeline más costoso.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint original v4 y no a una reevaluación del modelo exportado en FP16; la mayoría de las referencias de evaluación son contornos de OpenStreetMap, por lo que miden la concordancia con OSM y no la precisión topográfica. Las métricas de objeto incluyen el pipeline completo de teselado, aumento, cosido y filtrado de polígonos, que el uso simple con argmax no reproduce.

| Evaluación de greenes como objeto | Campos | Greenes de referencia | Recall con IoU ≥ 0,5 | Precisión con IoU ≥ 0,5 | IoU medio sobre referencias |
|---|---:|---:|---:|---:|---:|
| Campos retenidos emparejados | 99 | 1.552 | 88,27 % | 79,24 % | 0,7283 |
| Estados retenidos | 40 | 805 | 90,31 % | 83,47 % | 0,7616 |
| Validación OSM | 27 | 528 | 87,88 % | 86,41 % | 0,7303 |

| Reevaluación de noviembre de 2026 | Valor |
|---|---|
| Conjunto | 60 campos en AZ, CO, GA, IA y OR, nunca vistos en entrenamiento |
| Greenes de referencia OSM | 1.181 |
| Recall con IoU ≥ 0,5 | 84,5 % |
| Precisión con IoU ≥ 0,5 | 80,4 % |
| Recall con IoU ≥ 0,25 | 86,2 % |
| IoU medio de greenes emparejados | 0,82 |
| Sitios sin campo con candidatos de green | 0 sobre 133 |

En 148 teselas negativas, el pipeline original devolvió dos candidatos de green, es decir, 0,14 candidatos por km². En el checkpoint seleccionado, los IoU de píxel registrados en validación fueron: green 0,693, tee 0,331, calle 0,636, búnker 0,563 y agua 0,034. Estas métricas de píxel usan un procedimiento de evaluación distinto del de las métricas de objeto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,46 M de parámetros en FP32 el modelo ocupa del orden de 100 MB de pesos, y las activaciones de una tesela de 512 × 512 con 4 canales son modestas. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor documenta ejecución en CPU y en Apple Silicon mediante `--device mps`. Para lotes grandes, una RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier modelo actual (GTX 1650, RTX 3050, RTX 4090, etc.), y también en CPU para inferencia por teselas.
- Opciones de despliegue: segmentation-models-pytorch con `smp.from_pretrained`, el CLI `inference.py` incluido en el repositorio, y exportación a TorchScript u ONNX no documentada por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El coste dominante en producción será el teselado con solapamiento y la mezcla de probabilidades, no el forward pass.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ariadgolf/golf-course-segmentation | U-Net + ResNet-34 | 24,46 M | Teselas 512 × 512, 4 bandas | Apache 2.0 | Hugging Face |
| ariadgolf/golf-tee-box-detector | Ajuste fino del anterior a 0,3 m para localizar tees | no disponible | Teselas a 0,3 m/píxel | no disponible en la información | Hugging Face |
| Segment Anything (SAM) | Transformer de prompts | no disponible en la información | Imágenes RGB, sin clases semánticas fijas | no disponible en la información | Público |
| U-Net genérica de segmentation-models-pytorch | U-Net + ResNet-34 | ~24 M | Configurable | Apache 2.0 (librería) | PyPI |

La comparación con modelos de propósito general como SAM no es directa: SAM segmenta objetos sin asignarles clases de dominio, mientras que este modelo predice directamente las seis clases de un campo de golf y requiere la banda de infrarrojo cercano. Frente a una U-Net genérica de la misma librería, la diferencia está en el entrenamiento específico con 4.665 teselas de 790 campos y en la configuración de normalización documentada. No se dispone de datos de benchmarks comparativos con otros modelos de segmentación de campos de golf en la información proporcionada.

## Limitaciones y advertencias

- La clase agua es explícitamente poco fiable (IoU de píxel 0,034); el propio autor recomienda sumar su probabilidad a la de fondo antes del argmax. Un argmax directo sobre las seis clases etiqueta como agua la mayor parte del terreno no marcado.
- Los greenes son la clase más fiable; tees (IoU 0,331) y, en menor medida, calles y búnkeres, tienen calidad notablemente inferior.
- Las métricas de objeto se miden contra contornos de OpenStreetMap, no contra levantamientos topográficos, por lo que reflejan concordancia con OSM y no precisión real sobre el terreno.
- El modelo espera obligatoriamente cuatro bandas con infrarrojo cercano en la cuarta posición; las imágenes RGB ordinarias no son suficientes y no debe usarse la normalización de ImageNet ni dividir por 255.
- La resolución de entrada debe ser de 0,6 m/píxel; los rásteres mayores requieren teselado con solapamiento y mezcla de probabilidades, y la resolución en metros de mapa no siempre coincide con metros de suelo por distorsión de proyección.
- Riesgo de alucinación en el sentido de falsos positivos: en 148 teselas negativas el pipeline original devolvió dos candidatos de green, aunque en la reevaluación de noviembre de 2026 no devolvió ninguno en 133 sitios sin campo.
- Sesgos geográficos: el entrenamiento cubre 790 campos cuya distribución geográfica no se detalla; la reevaluación se hizo en Arizona, Colorado, Georgia, Iowa y Oregón, por lo que el rendimiento en otras regiones o tipos de vegetación no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor agradece un enlace a ariad.golf; el repositorio contiene el modelo y las utilidades de inferencia, no las imágenes ni el dataset de entrenamiento.
- El repositorio tiene un tamaño declarado de 0,0 GB y solo 203 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ariadgolf/golf-course-segmentation
- Modelo relacionado (detector de tees): https://huggingface.co/ariadgolf/golf-tee-box-detector
- Atlas de campos de Ariad: https://www.ariad.golf/courses
- Sitio de Ariad: https://www.ariad.golf
- Librería segmentation-models-pytorch: no disponible enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
