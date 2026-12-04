# gatheluck/siglip2-giant-imagenet1k-finetune

## Resumen

SigLIP 2 Giant fine-tuned on ImageNet-1K es un clasificador de imágenes de 1.000 clases obtenido al ajustar el codificador visual del modelo multimodal SigLIP 2 Giant de Google sobre el conjunto ImageNet-1K. Lo publica el equipo Vision Model Baselines (cuenta de Hugging Face `gatheluck`) como parte de un proyecto de referencia para comparar arquitecturas de visión en la era del aprendizaje profundo. El resultado es un modelo puramente de visión, sin torre de texto, que recibe una imagen y devuelve una distribución de probabilidad sobre las 1.000 clases de ImageNet.

El interés del modelo es doble. Por un lado, sirve como baseline reproducible: se publican tres semillas de entrenamiento con resultados muy estables (87,00 ± 0,09 % de top-1 en validación), lo que permite medir la varianza del ajuste fino. Por otro lado, demuestra el rendimiento de la familia SigLIP 2 cuando se especializa en clasificación cerrada, un escenario distinto al uso zero-shot para el que se diseñó originalmente el modelo base.

La arquitectura subyacente es un Vision Transformer de tipo SigLIP 2 con parches de 16×16 y resolución de entrada de 384 píxeles en el modelo base, aunque el protocolo de evaluación descrito en la model card utiliza recorte central a 224 píxeles. El repositorio ocupa 7,0 GB y se distribuye bajo licencia Apache-2.0. Es relevante ahora porque ofrece un punto de comparación limpio y verificable frente a clasificadores ViT clásicos y porque documenta con detalle el protocolo de ajuste fino, algo poco habitual en modelos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer SigLIP 2 (parches 16×16, pooling MAP) con cabeza lineal de clasificación |
| Parametros totales | no disponible (repo de 7,0 GB en safetensors; el modelo base es de escala "giant") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tres ficheros, uno por semilla, en `weights/`) |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-giant-opt-patch16-384`, un codificador visual SigLIP 2 de tipo ViT con parches de 16 píxeles y resolución nativa de 384. Sobre ese codificador se añade una cabeza lineal de 1.000 salidas (`torch.nn.Linear(config.hidden_size, 1000)`) que se entrena junto con el backbone. La salida de pooling utilizada es la de tipo MAP del codificador visual, y las etiquetas siguen el orden de clases de ImageFolder empleado en el entrenamiento.

El ajuste fino se realizó con DistributedDataParallel sobre ocho ranks, con un tamaño de batch efectivo de 1.024 y una tasa de aprendizaje de 0,0005. Se entrenaron 100 épocas, alcanzando la actualización 125.100 en el checkpoint final almacenado. Se publican tres semillas (0, 1 y 2) cuyos resultados de top-1 en validación son 86,932 %, 87,098 % y 86,964 %, con una media de 87,00 ± 0,09 % (desviación estándar muestral). La evaluación de las 50.000 imágenes de validación la realizó el rank 0 al final de la época 100 sobre su clasificador guardado.

El protocolo de validación indicado en la model card consiste en redimensionar el lado corto a 256 píxeles con interpolación bicúbica, recorte central a 224 píxeles y preprocesado nativo del modelo. La carga estricta de los 658 tensores se verificó con Transformers 5.16.1 y PyTorch, y se comprobó que los logits de tres imágenes de validación de clases distintas coincidían exactamente entre el checkpoint de entrenamiento y su exportación, en nueve pares imagen-semilla. Los ficheros publicados excluyen pesos de texto, estado del optimizador, imágenes y anotaciones.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K, con salida de logits por clase.
- Extracción de características visuales mediante el codificador SigLIP 2 subyacente, reutilizable para otras tareas de visión.
- No incluye torre de texto: no realiza zero-shot por prompt textual ni búsqueda imagen-texto.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de generación de texto.
- No incorpora modo de razonamiento (thinking), visión generativa, audio ni vídeo.
- El ajuste fino está orientado a clasificación cerrada; su uso como extractor de embeddings requiere adaptar la cabeza o descartarla.

## Casos de uso

- Clasificación automática de imágenes en pipelines de etiquetado: el modelo devuelve una distribución sobre 1.000 clases de ImageNet, útil para preetiquetar grandes volúmenes de imágenes antes de una revisión humana.
- Baseline de referencia en investigación: permite comparar nuevas arquitecturas o técnicas de ajuste fino contra un resultado estable y reproducible (87,00 ± 0,09 % top-1) con tres semillas publicadas.
- Filtrado de contenido en conjuntos de datos: al clasificar en clases genéricas, se puede usar para descartar categorías no deseadas antes del entrenamiento de otros modelos.
- Extracción de embeddings visuales para búsqueda por similitud: usando el backbone SigLIP 2 sin la cabeza de clasificación, se obtienen representaciones de imagen reutilizables en sistemas de recuperación.
- Evaluación de robustez y calibración: al disponer de tres checkpoints con resultados casi idénticos, se puede estudiar la varianza del modelo ante perturbaciones o cambios de preprocesado.
- Prototipado rápido de clasificadores en dominios cercanos a ImageNet: sirve como punto de partida para ajustes finos adicionales sobre categorías propias, dado que la licencia Apache-2.0 permite uso comercial.
- Docencia y divulgación: el protocolo de ajuste fino documentado y los scripts de carga facilitan reproducir el experimento en cursos de visión por computador.

## Benchmarks y rendimiento

| Modelo | Semilla | Top-1 validación ImageNet-1K (%) |
|---|---|---|
| SigLIP 2 Giant fine-tuned (este modelo) | 0 | 86,932 |
| SigLIP 2 Giant fine-tuned (este modelo) | 1 | 87,098 |
| SigLIP 2 Giant fine-tuned (este modelo) | 2 | 86,964 |
| SigLIP 2 Giant fine-tuned (media de tres semillas) | — | 87,00 ± 0,09 |

No se han publicado en la información disponible resultados de benchmarks frente a otros modelos comparables (ViT, ConvNeXt, EVA, etc.) ni métricas adicionales como top-5, precisión por clase o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio pesa 7,0 GB en safetensors, por lo que se necesita al menos ese orden de magnitud de memoria para cargar el modelo completo en precisión original, más el espacio para activaciones.
- GPU recomendadas: tarjetas con 16 GB o más de VRAM para cargar el modelo completo (A100, H100, L40S, RTX 4090, RTX A6000). En GPUs de 8-12 GB sería necesario cuantizar o dividir el modelo.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y RTX 3090 (24 GB); en tarjetas de 8-12 GB requiere cuantización, que no se distribuye oficialmente.
- Opciones de despliegue: carga con Transformers 5.16.1 y safetensors según el código de la model card; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SigLIP 2 Giant fine-tuned (este modelo) | ViT SigLIP 2 + cabeza lineal | no disponible (repo 7,0 GB) | Imagen 384 nativa, evaluación a 224 | 87,00 ± 0,09 % | Apache-2.0 | Hugging Face |
| google/siglip2-giant-opt-patch16-384 | ViT SigLIP 2 multimodal | no disponible | Imagen 384 | no disponible (zero-shot, no comparable directamente) | Apache-2.0 | Hugging Face |
| Clasificadores ViT clásicos ajustados en ImageNet-1K | ViT + cabeza lineal | variable según variante | Imagen 224-384 | variable; no disponible en esta ficha | variable | Hugging Face / repositorios |

No se dispone en la información proporcionada de resultados numéricos de modelos alternativos que permitan una comparación cuantitativa rigurosa. La comparación con el modelo base SigLIP 2 Giant no es directa porque este se evalúa habitualmente en modo zero-shot y no con ajuste fino supervisado.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre ImageNet-1K, hereda los sesgos de anotación y la distribución de clases de ese conjunto, con posibles desequilibrios geográficos y culturales.
- Riesgo de alucinación: en clasificación no hay generación de texto, pero el modelo puede asignar con alta confianza clases incorrectas ante imágenes fuera de distribución.
- Limitación de dominio: solo cubre 1.000 clases de ImageNet; cualquier categoría fuera de ese vocabulario se fuerza a la clase más cercana, lo que produce errores silenciosos.
- Limitación de entrada: el protocolo de validación usa recorte central a 224 píxeles pese a que el modelo base es de 384; desviarse del preprocesado documentado puede degradar el rendimiento.
- Sin capacidades de texto: no sirve para zero-shot con prompts, búsqueda imagen-texto ni tareas multimodales, a pesar de provenir de un modelo SigLIP 2.
- Licencia: Apache-2.0 permite uso comercial, pero se exige atribución a Tschannen et al. (SigLIP 2), Deng et al. (ImageNet), Russakovsky et al. (ILSVRC) y al trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*; los ficheros publicados excluyen pesos de texto, estado del optimizador, imágenes y anotaciones.
- Reproducibilidad: los resultados dependen de la versión de Transformers (5.16.1) y del preprocesado nativo; cambios en la librería o en el pipeline pueden alterar las métricas.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-imagenet1k-finetune
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Proyecto Vision Model Baselines: https://gatheluck.github.io/VisionModelBaselines/
- Protocolo de ajuste fino: https://github.com/gatheluck/VisionModelBaselines/blob/7329a77fa924ad5ad48f38d20e016256da8f87d1/docs/current_protocols/BASIC5_FINETUNE_v1.md
- Repositorio del proyecto: https://github.com/gatheluck/VisionModelBaselines
- Paper SigLIP 2 (Tschannen et al.): no disponible en la información proporcionada
- Paper ImageNet (Deng et al.): no disponible en la información proporcionada
- Paper ILSVRC (Russakovsky et al.): no disponible en la información proporcionada
- Trabajo *Revisiting Vision Model Baselines in the Deep Learning Era*: no disponible en la información proporcionada
