# gatheluck/asis-sela-imagenet1k

## Resumen

SeLa · ImageNet-1K encoder es un codificador visual basado en ResNet-50, entrenado con el método de aprendizaje autosupervisado SeLa (SeLa, Self-Labeling) por el equipo Vision Model Baselines de gatheluck. Se publica como parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", un esfuerzo por reestablecer líneas base comparables de visión por computador en la era del deep learning moderno. El checkpoint contiene únicamente el backbone (backbone ResNet-50) que produce características de 2048 dimensiones; no incluye cabeza de clasificación ni estado del optimizador.

El modelo está pensado como extractor de características de imagen, no como clasificador listo para usar. Su relevancia es la de servir como referencia reproducible: el autor documenta la configuración exacta de preprocesado, hashes de los ficheros y un script de carga verificado que permite reproducir la conversión a safetensors con diferencia máxima absoluta de cero en tres imágenes de validación. Es, por tanto, un artefacto de investigación más que un modelo de producción.

El checkpoint se distribuye con licencia MIT en un repositorio de 0,1 GB. No se especifican idiomas (es un modelo de visión) ni se han publicado resultados de benchmarks más allá de la precisión top-1 de ImageNet-1K reportada en el paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (ResNetV2) con cabecera autosupervisada SeLa |
| Parametros totales | no disponible (ResNet-50 estándar, ~25,6 M en el backbone) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 × 3) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 en variante ResNetV2, configurada en el código de referencia con `num_classes=3000`, `num_heads=10` y `arch='resnetv2'`. El entrenamiento sigue el paradigma SeLa: aprendizaje autosupervisado con autoetiquetado, que combina agrupamiento de características con asignación de pseudoetiquetas para entrenar el codificador sin anotaciones humanas. El checkpoint liberado corresponde al backbone entrenado sobre ImageNet-1K; la cabeza de clasificación y el estado del optimizador no se incluyen.

La innovación documentada en esta release es la reproducibilidad del proceso de exportación: el autor fija los hashes SHA-256 del código fuente (`a94d4091...`) y de los pesos (`c1f3c276...`), y verifica que las características del checkpoint original y del encoder exportado coinciden exactamente (diferencia máxima absoluta de cero) sobre tres imágenes de validación con preprocesado compartido: redimensionado del lado corto a 256 píxeles con interpolación bilineal, recorte central a 224 × 224 y normalización con media [0,485, 0,456, 0,406] y desviación estándar [0,229, 0,224, 0,225]. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de ImageNet-1K.

## Capacidades

- Extracción de características de imagen: genera vectores de 2048 dimensiones a partir de imágenes RGB de 224 × 224.
- Aprendizaje autosupervisado: el codificador fue entrenado sin etiquetas mediante SeLa, lo que lo hace útil como inicialización o como extractor genérico.
- Uso como backbone: puede servir de base para tareas posteriores (clasificación lineal, detección, segmentación) tras añadir las cabezas correspondientes.
- No incluye cabeza de clasificación: no realiza predicciones de clase directamente.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües.
- No dispone de modo thinking ni de decodificación especulativa (no es un modelo generativo de lenguaje).

## Casos de uso

- Extracción de embeddings para búsqueda visual: usar el codificador para generar vectores de 2048 dimensiones por imagen y construir un índice de similitud coseno para recuperación de imágenes similares en un catálogo.
- Clasificación lineal sobre características congeladas: entrenar una regresión logística o una SVM sobre los embeddings extraídos para tareas de clasificación con pocos datos, aprovechando que el backbone ya está entrenado de forma autosupervisada.
- Inicialización de modelos de visión: cargar el backbone como punto de partida en pipelines de fine-tuning para detección o segmentación, sustituyendo la inicialización aleatoria.
- Reproducción de líneas base en investigación: comparar nuevos métodos autosupervisados contra este checkpoint como referencia fija, gracias a los hashes y al script de carga verificados.
- Preprocesado en pipelines de visión industrial: usar el extractor para generar descriptores de imágenes en un sistema de control de calidad, siempre que se valide antes el rendimiento en el dominio concreto.
- Docencia y experimentación: ejemplo reproducible de carga de pesos safetensors con verificación de integridad, útil para enseñar prácticas de reproducibilidad en visión por computador.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 | 56,372 % | Reportado en la Figura 2 (v45) del paper original; no remedido durante la exportación |

No se han publicado otros resultados de benchmarks en la información disponible. La comparación de características entre checkpoint original y exportado se limitó a tres imágenes de validación (diferencia máxima absoluta de cero), lo que no equivale a una validación completa de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el backbone ResNet-50 (aproximadamente 100 MB de pesos), más el espacio para activaciones de un lote de imágenes de 224 × 224.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con torchvision y safetensors, siguiendo el script de la model card; también es posible exportarlo a ONNX o TorchScript para servir con TensorRT o similar, aunque no se documentan estas rutas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| SeLa · ImageNet-1K (este) | ResNet-50 + SeLa | ~25,6 M (backbone) | 224 × 224 × 3 | 56,372 % top-1 ImageNet-1K | MIT |
| SimCLR ResNet-50 | ResNet-50 + SimCLR | ~25,6 M | 224 × 224 × 3 | no disponible en esta ficha | MIT/Apache según release |
| MoCo v2 ResNet-50 | ResNet-50 + MoCo | ~25,6 M | 224 × 224 × 3 | no disponible en esta ficha | MIT |
| DINO ViT-S/16 | ViT | ~21 M | 224 × 224 × 3 | no disponible en esta ficha | Apache 2.0 |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los valores de los otros modelos deberían consultarse en sus respectivas model cards antes de usarse en una decisión técnica.

## Limitaciones y advertencias

- Es un artefacto de investigación: el propio autor indica que su rendimiento en otros datos y entornos de despliegue no ha sido evaluado.
- No incluye cabeza de clasificación: no puede usarse directamente para predecir clases sin entrenar una cabeza adicional.
- Sesgos: no documentados en la información disponible; al entrenarse sobre ImageNet-1K, puede heredar los sesgos de ese dataset.
- Riesgo de alucinación: no aplica directamente (no es un modelo generativo), pero los embeddings pueden producir similitudes engañosas fuera de la distribución de entrenamiento.
- Limitaciones de entrada: solo acepta imágenes RGB de 224 × 224 con el preprocesado especificado; otras resoluciones o canales requieren adaptación.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no garantiza idoneidad para producción; conviene revisar el fichero NOTICE del repositorio.
- Verificación limitada: la equivalencia entre checkpoint original y exportado se comprobó en tres imágenes, no en el conjunto de validación completo.
- Sin mantenimiento documentado: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-sela-imagenet1k
- Página del proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada de SeLa (commit 77fb5e0): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/sela
- Configuración del encoder: https://huggingface.co/gatheluck/asis-sela-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-sela-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-sela-imagenet1k/blob/main/NOTICE
