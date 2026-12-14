# gatheluck/asis-jigsaw-puzzle-pp-imagenet1k

## Resumen

Jigsaw++ es un codificador visual (encoder) de tipo AlexNet entrenado con aprendizaje autosupervisado mediante la tarea de rompecabezas de imágenes (jigsaw puzzle) sobre ImageNet-1K. Lo desarrolla el equipo Vision Model Baselines, vinculado al proyecto "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es reevaluar arquitecturas clásicas de visión bajo protocolos de entrenamiento modernos. El checkpoint publicado es únicamente el extractor de características: no incluye cabeza de clasificación ni estado del optimizador.

El modelo produce representaciones de 9.216 dimensiones a partir de entradas de 224 × 224 píxeles y se distribuye con licencia MIT. Su relevancia es fundamentalmente metodológica: sirve como línea base reproducible para comparar técnicas de aprendizaje autosupervisado y para estudiar hasta qué punto una arquitectura convolucional antigua como AlexNet sigue siendo competitiva en la era del deep learning. La precisión top-1 reportada en ImageNet-1K es del 24,650 %, un valor bajo en términos absolutos que refleja el carácter de línea base del experimento y no un modelo listo para producción.

El repositorio tiene un tamaño de 0,0 GB según los metadatos de Hugging Face, sin descargas ni likes registrados, y fue creado en diciembre de 2026. La model card advierte explícitamente de que se trata de un artefacto de investigación cuya evaluación en otros datos y entornos de despliegue no se ha realizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AlexNet (variante cluster classification, `alexnet_cluster_cls`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una AlexNet adaptada a un esquema de clasificación por clústeres (`alexnet_cluster_cls`) con `num_classes=2000`, entrenada de forma autosupervisada mediante la resolución de rompecabezas de imágenes sobre ImageNet-1K. El checkpoint exportado contiene solo el submodulo `features.` del modelo, es decir, el tronco convolucional que actúa como extractor; la cabeza de clasificación se ha eliminado deliberadamente. La salida del encoder, tras aplanado, es un vector de 9.216 dimensiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de ImageNet-1K, ni sobre si se aplicaron técnicas de ajuste fino con RLHF o DPO (poco habituales en visión). La model card documenta un proceso de verificación de la exportación: se compararon el checkpoint original y el encoder exportado sobre tres imágenes de validación con preprocesamiento compartido (redimensionado del lado corto a 256 píxeles con interpolación bilineal, recorte central a 224 × 224 y normalización con media [0,485, 0,456, 0,406] y desviación estándar [0,229, 0,224, 0,225]), obteniendo una diferencia absoluta máxima de características de cero. Los hashes SHA-256 del código fuente y de los pesos están fijados en la model card para garantizar la reproducibilidad.

## Capacidades

- Extracción de características visuales: genera embeddings de 9.216 dimensiones para imágenes de 224 × 224 píxeles.
- Aprendizaje autosupervisado: entrenado con la tarea de rompecabezas, sin etiquetas de clase supervisadas en la fase de preentrenamiento.
- Uso como backbone congelado: las características pueden alimentar clasificadores lineales, sistemas de recuperación o pipelines de clustering.
- No incluye cabeza de clasificación: no realiza predicciones de clase directamente.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües, de texto, audio o vídeo.
- Sin modo de razonamiento (thinking) ni decodificación especulativa.

## Casos de uso

- Línea base en investigación de aprendizaje autosupervisado: sirve para comparar nuevas técnicas de SSL contra una referencia AlexNet reproducible con hashes verificables, en el marco del proyecto Vision Model Baselines.
- Extracción de características para clasificación lineal: congelar el encoder y entrenar una regresión logística sobre los embeddings de 9.216 dimensiones para tareas de clasificación de imágenes con pocos datos.
- Recuperación de imágenes por similitud: usar los vectores de características para construir índices de vecinos más cercanos en catálogos o archivos visuales.
- Clustering y análisis exploratorio de datasets visuales: agrupar imágenes no etiquetadas a partir de sus embeddings para detectar duplicados, clases latentes o anomalías.
- Reproducción de experimentos: el pin del código fuente y los hashes SHA-256 permiten replicar exactamente la inferencia en entornos de investigación y auditoría.
- Detección de regresiones en pipelines de visión: al ser un modelo pequeño y determinista, puede actuar como referencia fija para validar cambios en el preprocesamiento de imágenes.
- Docencia y formación: ejemplo didáctico de cómo una arquitectura convolucional clásica se reutiliza como extractor en un esquema autosupervisado moderno.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1K | Top-1 accuracy | 24,650 % | Figura 2 (v45) del experimento original; no remedido durante la exportación |

No se han publicado en la información disponible resultados de otros benchmarks (lineal probing, transferencia a otras tareas, mAP de recuperación) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de AlexNet y el tamaño del repositorio (0,0 GB), se espera un consumo inferior a 1 GB en FP32 para lotes pequeños, aunque no hay cifra confirmada.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; el modelo es compatible con tarjetas de consumo como RTX 3060, RTX 4090 o superiores, así como A100 y H100, aunque estas últimas están sobredimensionadas para esta carga.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño reducido de AlexNet.
- Opciones de despliegue: la model card solo documenta la carga mediante PyTorch, torchvision y safetensors con el código pineado del repositorio VisionModelBaselines. No se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos numéricos de modelos comparables (por ejemplo, otras líneas base AlexNet autosupervisadas o ResNet preentrenadas con tareas jigsaw) que permitan una comparación rigurosa de parámetros, contexto, rendimiento y licencia. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Precisión baja: el 24,650 % de top-1 en ImageNet-1K es muy inferior al de modelos modernos; no es apto para clasificación directa en producción.
- Artefacto de investigación: la propia model card declara que el rendimiento en otros datos y entornos de despliegue no se ha evaluado.
- Sin cabeza de clasificación: requiere entrenar un clasificador externo sobre las características extraídas.
- Validación de exportación limitada: la equivalencia con el checkpoint original se comprobó solo con tres imágenes, no con la validación completa.
- Sesgos: no documentados; al entrenarse sobre ImageNet-1K, es probable que herede sesgos de representación de ese dataset, aunque no hay análisis publicado.
- Riesgo de alucinación: no aplica en el sentido de los modelos generativos, pero las características pueden producir predicciones erróneas si se usan fuera de dominio.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías y el modelo se distribuye como artefacto de investigación.
- Dependencia del código fuente: la inferencia requiere el repositorio VisionModelBaselines en un commit concreto y la variable de entorno `VISION_BASELINES_ROOT`; no es un modelo plug-and-play con `transformers`.
- Idiomas: sin soporte lingüístico; no debe evaluarse como modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-pp-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación pineada en GitHub: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/jigsaw_puzzle_pp
- Configuración del encoder: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-pp-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-pp-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-pp-imagenet1k/blob/main/NOTICE
