# 1aurent/xcit_medium_24_p16_224.histoencoder

## Resumen

xcit_medium_24_p16_224.histoencoder es un backbone de extracción de características para histopatología de próstata, publicado en Hugging Face por el usuario 1aurent. Se trata de una adaptación del modelo HistoEncoder original (desarrollado por Jonathan Poupard y colaboradores), que emplea la arquitectura XCiT (Cross-Covariance Image Transformer) como encoder y fue preentrenado de forma auto-supervisada con el método DINO sobre 48 millones de parches de tejido prostático. El modelo no incluye cabeza de clasificación (num_classes=0): su salida es un vector de embeddings de 512 dimensiones por imagen.

La relevancia de este modelo radica en su condición de *foundation model* específico de dominio para patología digital. En lugar de partir de pesos de ImageNet, ofrece representaciones ajustadas al dominio histológico, lo que lo hace útil como extractor de características para tareas posteriores (detección de cáncer, segmentación de tejidos, clasificación de grados Gleason) mediante *linear probing* o *fine-tuning*. Con 83,9 millones de parámetros y un tamaño de repositorio de 0,3 GB, es lo suficientemente ligero para ejecutarse en GPUs de consumo.

El modelo se distribuye en formato safetensors y es compatible con la librería timm, lo que facilita su integración en pipelines existentes de visión por computador. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, un aspecto relevante para aplicaciones clínicas y de investigación traslacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XCiT (Cross-Covariance Image Transformer), encoder sin cabeza de clasificacion |
| Parametros totales | 83.909.248 (83,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision; entrada de imagen 224x224x3, cualquier tamano divisible por 16) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

XCiT sustituye la atención global sobre tokens por una atención sobre la matriz de covarianza entre canales (*cross-covariance attention*), lo que reduce la complejidad de O(N²) a O(N·d) y permite manejar secuencias de tokens más largas con menor coste computacional. El modelo usa parches de 16x16x3, dimensión de embedding de 512 y codificación posicional de Fourier, lo que le permite aceptar imágenes de cualquier resolución divisible por 16 sin reentrenamiento. La variante "medium_24" indica 24 bloques transformer en la configuración media.

El preentrenamiento es auto-supervisado con DINO sobre 48 millones de parches de tejido prostático, sin necesidad de etiquetas. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste supervisado posterior; el modelo se distribuye como backbone puro (num_classes=0). La innovación principal es la combinación de la eficiencia de XCiT con un corpus de dominio histopatológico a gran escala, lo que produce embeddings más discriminativos para tejido prostático que los de modelos genéricos preentrenados en ImageNet.

## Capacidades

- Extracción de embeddings de imágenes de histopatología (salida de 512 dimensiones por parche/imagen).
- Procesamiento de imágenes de cualquier resolución divisible por 16 gracias a la codificación posicional de Fourier.
- Representaciones auto-supervisadas de dominio específico para tejido prostático.
- Compatibilidad con timm: carga directa vía `timm.create_model`, transformaciones automáticas con `resolve_model_data_config`.
- Uso como backbone para *linear probing*, *fine-tuning* o extracción de características en pipelines de patología digital.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión, no de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades multimodales más allá de la imagen.

## Casos de uso

- Detección de cáncer de próstata: extraer embeddings de parches de biopsia y entrenar un clasificador lineal o una cabeza MLP para discriminar tejido tumoral de benigno, aprovechando que el backbone ya está preentrenado en el dominio.
- Clasificación de grado Gleason: usar los embeddings como entrada a un modelo de regresión ordinal o clasificación multiclase para estimar el grado histológico, reduciendo la necesidad de anotaciones masivas.
- Segmentación de tejidos: combinar los embeddings por parche con un decodificador ligero (por ejemplo, un cabezal de segmentación sobre mapas de características) para delimitar glándulas, estroma y áreas tumorales.
- Recuperación de imágenes por similitud (*content-based image retrieval*): indexar los embeddings de 512 dimensiones en una base vectorial para recuperar casos histológicamente similares en un archivo de patología.
- Control de calidad de portaobjetos: detectar artefactos, tejido necrótico o áreas mal teñidas comparando la distribución de embeddings con la de parches de referencia.
- Preentrenamiento transferido para otras tareas de patología: usar el backbone como inicialización en tareas con pocos datos (por ejemplo, metástasis en ganglios linfáticos) para acelerar la convergencia y mejorar la generalización.
- Investigación traslacional: generar representaciones para estudios de asociación entre morfología y variables clínicas (supervivencia, respuesta a tratamiento) sin depender de etiquetas durante la extracción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en FP32 para un batch pequeño (el modelo tiene 83,9 M de parámetros, ~336 MB en FP32); en FP16, ~170 MB de pesos más activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes. Para lotes grandes, se recomienda A100/H100 por ancho de banda.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; incluso en GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: timm (nativo), PyTorch, ONNX Runtime tras exportación, TorchScript; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xcit_medium_24_p16_224.histoencoder | 83,9 M | Imagen 224x224x3 (cualquier resolución divisible por 16) | Histopatología de próstata | Apache-2.0 | Hugging Face (timm) |
| HistoEncoder original (prostate_medium) | ~83,9 M (misma arquitectura) | Igual | Histopatología de próstata | Apache-2.0 | GitHub (pip install histoencoder) |
| XCiT medium (ImageNet) | ~84 M | Imagen 224x224 | Visión general | Apache-2.0 | timm |
| Otros foundation models de patología (p. ej., CTransPath, Phikon) | no disponible en esta ficha | no disponible | Histopatología general | varía | Hugging Face / GitHub |

La comparativa con CTransPath o Phikon no se detalla porque no se dispone de datos verificados en la información proporcionada; se recomienda consultar sus respectivas model cards para una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: el preentrenamiento se limita a tejido prostático; su rendimiento en otros órganos o tipos de tinción puede degradarse notablemente.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir representaciones poco fiables en parches atípicos, artefactos o imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; la entrada debe ser una imagen RGB. Resoluciones no divisibles por 16 no son válidas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso clínico requiere validación regulatoria independiente; el modelo no está certificado como dispositivo médico.
- Caveats para producción: no se documentan cuantizaciones oficiales; la ausencia de cabeza de clasificación obliga a entrenar una tarea downstream; el número de descargas (53) y likes (0) sugiere adopción limitada, por lo que conviene validar su robustez en datos propios antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/xcit_medium_24_p16_224.histoencoder
- Paper HistoEncoder: https://arxiv.org/abs/2411.11458
- Paper XCiT: https://arxiv.org/abs/2106.09681
- Repositorio original HistoEncoder: https://github.com/jopo666/HistoEncoder
- Licencia Apache-2.0 del original: https://github.com/jopo666/HistoEncoder/blob/main/LICENSE
- DOI del paper: 10.1016/j.jpi.2026.100715
