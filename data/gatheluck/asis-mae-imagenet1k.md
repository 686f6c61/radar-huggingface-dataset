# gatheluck/asis-mae-imagenet1k

## Resumen

asis-mae-imagenet1k es un codificador visual (encoder) basado en la arquitectura Masked Autoencoder (MAE) con un Vision Transformer ViT-L/16 como backbone, publicado por el equipo Vision Model Baselines del usuario gatheluck. No es un modelo generativo ni un clasificador completo: es un extractor de características que produce embeddings de 1.024 dimensiones a partir de imágenes de 224 × 224 píxeles, sin cabeza de clasificación ni optimizador incluido en el checkpoint. Su propósito es servir como referencia reproducible en el estudio "Revisiting Vision Model Baselines in the Deep Learning Era", que reevalúa líneas base de visión bajo protocolos de entrenamiento homogéneos.

El modelo se entrenó de forma auto-supervisada sobre ImageNet-1K con el objetivo MAE (reconstrucción de parches enmascarados) y alcanzó un 72,142 % de top-1 en la evaluación original del experimento registrado. El checkpoint exportado en formato safetensors ocupa 1,2 GB y se distribuye bajo licencia MIT. Su relevancia actual es acotada: se trata de un artefacto de investigación orientado a reproducibilidad de benchmarks, no de un modelo listo para producción. La model card advierte explícitamente que el rendimiento en otros datos y configuraciones de despliegue no ha sido evaluado.

La liberación incluye un mecanismo de verificación criptográfica (hashes SHA-256 del código fuente y de los pesos) y una implementación anclada a un commit concreto del repositorio del autor, lo que garantiza que la inferencia sea bit a bit reproducible. Esa trazabilidad es, en la práctica, el principal valor diferencial del checkpoint frente a otros encoders MAE disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/16 con objetivo de preentrenamiento Masked Autoencoder (MAE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224 × 224 píxeles en parches de 16 × 16) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder.safetensors) |
| Dimension de embeddings | 1.024 |
| Pooling | token CLS |
| Preprocesado de referencia | redimensionado lado corto a 256 px (bicúbica), recorte central 224 × 224, normalización con media [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225] |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la receta MAE estándar: un ViT-L/16 procesa la imagen dividida en parches de 16 × 16 píxeles, con una fracción de parches enmascarada durante el preentrenamiento y un decodificador ligero que reconstruye los píxeles faltantes. Solo se exporta el encoder, configurado para hacer pooling sobre el token CLS, que es el que produce el vector de 1.024 dimensiones. La posición espacial se codifica mediante una rejilla seno/coseno bidimensional fija que se regenera en el constructor anclado, motivo por el cual el tensor `enc_pos_embed` no aparece en el fichero de pesos y debe inyectarse al cargar el state dict.

El entrenamiento se realizó de forma auto-supervisada sobre ImageNet-1K, sin datos etiquetados en la fase de preentrenamiento. La model card no detalla el número de tokens vistos, la composición del dataset más allá de ImageNet-1K ni si hubo fases posteriores de ajuste fino supervisado o preferencias. La evaluación reportada (72,142 % top-1) corresponde al experimento original registrado en la figura 2 (v45) del estudio, y no fue remedida durante la exportación.

La innovación técnica destacable no está en la arquitectura, sino en el protocolo de publicación: el código de definición del modelo y los pesos se verifican mediante SHA-256 (`edbb3131...` para `mae_vit.py` y `398a0766...` para `encoder.safetensors`), y la carga se hace con `strict=True` tras inyectar la codificación posicional. El autor comparó el checkpoint original y el exportado sobre tres imágenes de validación con preprocesado compartido y obtuvo una diferencia absoluta máxima de características de cero, lo que valida la conversión aunque no constituye una medición completa de precisión.

## Capacidades

- Extracción de características visuales: genera un embedding de 1.024 dimensiones por imagen, apto para tareas de recuperación, clustering o clasificación lineal con sonda externa.
- Feature extraction para transfer learning: al ser un encoder preentrenado con MAE, sirve como inicialización para ajuste fino en tareas de visión descendentes.
- Procesamiento de imágenes RGB de 224 × 224 con el pipeline de preprocesado documentado.
- Reproducibilidad verificable: hashes de código y pesos permiten auditar que la inferencia coincide con la versión publicada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje: es exclusivamente un modelo visual.
- No incluye cabeza de clasificación; cualquier tarea supervisada requiere entrenar una sonda o un cabezal sobre los embeddings.

## Casos de uso

- Construcción de índices de similitud visual: extraer embeddings de 1.024 dimensiones de un catálogo de imágenes y usar búsqueda por vecino más cercano para recuperación visual, aprovechando que el vector CLS está pensado para representación global.
- Clasificación lineal con sonda: congelar el encoder y entrenar una regresión logística sobre los embeddings para tareas con pocas etiquetas, un protocolo habitual en evaluación de representaciones auto-supervisadas.
- Ajuste fino para detección o segmentación: usar el encoder como backbone inicial en arquitecturas descendentes, dado que el preentrenamiento MAE sobre ImageNet-1K proporciona representaciones transferibles.
- Auditoría de reproducibilidad en investigación: replicar exactamente los resultados del estudio "Revisiting Vision Model Baselines" cargando el checkpoint con los hashes verificados, útil para comparar líneas base bajo condiciones controladas.
- Generación de características para pipelines de duplicados casi idénticos: comparar embeddings de imágenes con preprocesado fijo para detectar near-duplicates en datasets de entrenamiento.
- Docencia y experimentación con MAE: el ejemplo de carga incluido en la model card permite reproducir el flujo completo en PyTorch con torchvision y safetensors, sin dependencias de frameworks de alto nivel.
- Base para estudios de robustez: al ser un artefacto de investigación con métricas registradas, sirve como punto de partida para medir degradación ante corrupción de imagen o cambios de dominio, aunque el autor advierte que ese rendimiento no ha sido evaluado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| ImageNet-1K top-1 | 72,142 % | Evaluación original registrada en la figura 2 (v45) del estudio; no remedida durante la exportación |
| Diferencia de características original vs. exportado | 0 (máximo absoluto) | Tres imágenes de validación con preprocesado compartido; no equivale a precisión de validación completa |

No se han publicado resultados de benchmarks adicionales (por ejemplo, lineal probing, transferencia a otras tareas o comparativas numéricas con otros encoders) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Un ViT-L/16 con 1.024 dimensiones de embedding implica un modelo de varios cientos de millones de parámetros; el repositorio ocupa 1,2 GB, lo que da una cota inferior del espacio de pesos en precisión original.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del checkpoint, es razonable esperar que quepa en GPUs de consumo con suficiente memoria, pero no hay medición publicada.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: la model card solo documenta carga directa con PyTorch y safetensors mediante la implementación anclada del repositorio del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un encoder visual de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| asis-mae-imagenet1k | ViT-L/16 + MAE | no disponible | 224 × 224 px | 72,142 % top-1 ImageNet-1K (registrado) | MIT | Hugging Face, 0 descargas |
| MAE ViT-L/16 original (Facebook AI) | ViT-L/16 + MAE | no disponible en esta ficha | 224 × 224 px | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| DINOv2 ViT-L/14 | ViT-L/14 auto-supervisado | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos verificados en la información proporcionada para establecer comparaciones numéricas fiables con alternativas. La comparativa anterior solo refleja categorías de modelos comparables, no resultados medidos.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que el rendimiento en otros datos y configuraciones de despliegue no ha sido evaluado.
- Sin cabeza de clasificación: no puede usarse directamente para predicción de clases; requiere sonda o cabezal adicional.
- Evaluación limitada de la exportación: la equivalencia entre checkpoint original y exportado se comprobó solo sobre tres imágenes, no sobre el conjunto de validación completo.
- Dependencia de implementación anclada: la carga exige el código del repositorio en un commit concreto y la inyección manual de la codificación posicional; usar otra implementación puede romper la reproducibilidad.
- Preprocesado fijo: desviarse del pipeline documentado (redimensionado, recorte y normalización) altera los embeddings y no está cubierto por ninguna garantía.
- Sin datos de sesgo: no se han publicado análisis de sesgos demográficos o de dominio para este checkpoint.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones erróneas en dominios alejados de ImageNet-1K.
- Licencia MIT: permite uso comercial y modificación, pero no exime de las obligaciones de atribución; conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado más allá de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/asis-mae-imagenet1k
- Proyecto "Revisiting Vision Model Baselines in the Deep Learning Era": https://gatheluck.github.io/VisionModelBaselines/
- Implementación anclada de MAE: https://github.com/gatheluck/VisionModelBaselines/tree/77fb5e0f8fab9f8bc3f86091bd4cc9b965f985cc/methods/mae
- Configuración del encoder: https://huggingface.co/gatheluck/asis-mae-imagenet1k/blob/main/encoder_config.json
- Licencia: https://huggingface.co/gatheluck/asis-mae-imagenet1k/blob/main/LICENSE
- Aviso legal: https://huggingface.co/gatheluck/asis-mae-imagenet1k/blob/main/NOTICE
