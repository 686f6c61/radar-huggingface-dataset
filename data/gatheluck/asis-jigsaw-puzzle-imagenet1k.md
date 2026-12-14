# gatheluck/asis-jigsaw-puzzle-imagenet1k

## Resumen

El modelo `gatheluck/asis-jigsaw-puzzle-imagenet1k` es un codificador de visión de estilo AlexNet entrenado por el equipo Vision Model Baselines mediante aprendizaje autosupervisado con la tarea de rompecabezas (jigsaw puzzle) sobre ImageNet-1K. Forma parte del trabajo "Revisiting Vision Model Baselines in the Deep Learning Era", cuyo objetivo es reevaluar arquitecturas clásicas como AlexNet bajo metodologías de entrenamiento modernas. El checkpoint publicado contiene únicamente el codificador, sin cabeza de clasificación ni estado del optimizador, y produce características de 8.192 dimensiones.

El modelo resuelve el problema de obtener representaciones visuales genéricas sin etiquetas, útiles como extractor de características para tareas posteriores. Su relevancia es fundamentalmente metodológica: sirve como línea base reproducible para comparar técnicas de aprendizaje autosupervisado con arquitecturas antiguas. La evaluación reportada en la figura 2 (v45) del trabajo original indica una precisión top-1 del 4,744% en ImageNet-1K, un valor muy bajo que refleja que el codificador no se ha afinado para clasificación.

Se trata de un artefacto de investigación con licencia MIT, publicado en diciembre de 2026, con cero descargas y un tamaño de repositorio de 0,0 GB según los metadatos de Hugging Face. No dispone de model card con información sobre idiomas, datos de entrenamiento detallados ni benchmarks adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AlexNet (CNN) con entrenamiento autosupervisado jigsaw puzzle |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una AlexNet adaptada para la tarea de rompecabezas: el codificador (`model.encoder`) procesa imágenes de 224 × 224 y produce un mapa de características que, tras un pooling adaptativo a 4 × 4 y aplanado, da lugar a un vector de 8.192 dimensiones. El checkpoint exportado contiene solo los pesos del codificador, con prefijo `encoder.`, y no incluye cabeza de clasificación ni optimizador, lo que confirma que se distribuye como extractor de características puro.

El entrenamiento se realizó con aprendizaje autosupervisado mediante la tarea de jigsaw puzzle sobre ImageNet-1K, un método que consiste en reordenar parches de una imagen y predecir su permutación. No se dispone de información sobre el número de tokens, composición exacta del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de la propia tarea pretexto. El autor indica que la conversión del checkpoint original al exportado se verificó comparando tres imágenes de validación con preprocesamiento compartido, obteniendo una diferencia absoluta máxima de características de cero, aunque advierte que esta comprobación no equivale a una validación completa de precisión.

## Capacidades

- Extracción de características visuales de 8.192 dimensiones a partir de imágenes RGB de 224 × 224.
- Aprendizaje autosupervisado: las representaciones se obtuvieron sin etiquetas, mediante la tarea de rompecabezas.
- Uso como backbone congelado para tareas posteriores (clasificación lineal, recuperación, detección, etc.).
- Preprocesamiento documentado: redimensionado del lado corto a 256 píxeles con interpolación bilineal, recorte central a 224 × 224 y normalización con media [0,485, 0,456, 0,406] y desviación estándar [0,229, 0,224, 0,225].
- No incluye cabeza de clasificación, por lo que no realiza predicciones de clases de forma directa.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Extracción de características para clasificación lineal: congelar el codificador y entrenar un clasificador lineal sobre los vectores de 8.192 dimensiones para evaluar la calidad de las representaciones en un dataset propio, siguiendo el protocolo habitual de evaluación de modelos autosupervisados.
- Recuperación de imágenes por similitud: usar las características como embedding para buscar imágenes visualmente parecidas en un catálogo, ya que el vector de 8.192 dimensiones captura información global de la imagen.
- Línea base en investigación de aprendizaje autosupervisado: comparar el rendimiento de métodos modernos (SimCLR, DINO, MAE) contra esta AlexNet jigsaw para medir la brecha entre arquitecturas clásicas y actuales bajo el mismo protocolo.
- Reproducibilidad de experimentos: al estar fijados los hashes SHA-256 del código fuente y de los pesos, permite reproducir exactamente la inferencia en un entorno controlado con PyTorch y torchvision.
- Docencia y formación: ilustrar cómo funciona una tarea pretexto de jigsaw puzzle y cómo se exporta un codificador sin cabeza de clasificación, con un ejemplo de código mínimo y verificable.
- Preprocesamiento en pipelines de visión: integrar el codificador como etapa de extracción de features dentro de un pipeline mayor, siempre que se acepte su baja precisión top-1 (4,744%) y se valide su comportamiento en el dominio objetivo.
- Auditoría de artefactos de investigación: comprobar la integridad de pesos y código mediante los hashes publicados antes de reutilizar el modelo en un experimento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1K top-1 accuracy | 4,744% | Figura 2 (v45) del trabajo original; no remedido durante la exportación |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor advierte explícitamente que el rendimiento en otros datos y configuraciones de despliegue no ha sido evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al ser una AlexNet, el consumo es bajo (del orden de cientos de MB en FP32 para el codificador, aunque el dato exacto no se proporciona).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no se documenta una cifra concreta.
- Opciones de despliegue: PyTorch con torchvision y safetensors, siguiendo la implementación fijada del repositorio VisionModelBaselines. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gatheluck/asis-jigsaw-puzzle-imagenet1k | AlexNet jigsaw | no disponible | 224 × 224 | 4,744% top-1 ImageNet-1K | MIT | Hugging Face |
| AlexNet original (Krizhevsky et al., 2012) | AlexNet supervisada | ~60 M | 224 × 224 | ~57% top-5 ImageNet | no disponible | Amplia |
| SimCLR (ResNet-50) | ResNet-50 autosupervisado | ~23 M | 224 × 224 | ~69% top-1 lineal ImageNet | no disponible | Amplia |
| DINO (ViT-S/16) | ViT autosupervisado | ~21 M | 224 × 224 | ~77% top-1 lineal ImageNet | no disponible | Amplia |

Los datos de los modelos comparables provienen de la literatura general y no de la información proporcionada; se incluyen solo como referencia orientativa. La comparación directa no es posible porque el checkpoint no incluye cabeza de clasificación y su precisión top-1 reportada corresponde a una evaluación concreta del trabajo original.

## Limitaciones y advertencias

- Precisión top-1 muy baja (4,744% en ImageNet-1K), lo que lo hace inadecuado para clasificación directa sin un clasificador adicional entrenado.
- No incluye cabeza de clasificación ni optimizador; es únicamente un codificador.
- El rendimiento en otros datos y configuraciones de despliegue no ha sido evaluado, según advierte el propio autor.
- La verificación de la exportación se limitó a tres imágenes de validación, no a una validación completa.
- Es un artefacto de investigación, sin garantías de robustez en producción.
- Riesgo de sesgos: no documentado; al entrenarse sobre ImageNet-1K, puede heredar sesgos de ese dataset.
- Riesgo de alucinación: no aplica directamente (no es un modelo generativo de texto), pero las representaciones pueden no ser fiables fuera de la distribución de ImageNet.
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías y recomienda tratar el modelo como artefacto de investigación.
- No se dispone de información sobre cuantizaciones, latencia ni throughput, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-imagenet1k
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Implementación fijada (jigsaw puzzle): https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/jigsaw_puzzle
- Configuración del codificador: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-imagenet1k/blob/main/LICENSE
- Aviso: https://huggingface.co/gatheluck/asis-jigsaw-puzzle-imagenet1k/blob/main/NOTICE
