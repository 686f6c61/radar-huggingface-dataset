# adcw447/nf_seresnet50.anfr_in1k

## Resumen

nf_seresnet50.anfr_in1k es un modelo de clasificación de imágenes basado en una ResNet-50 sin normalización de activación (normalization-free), con atención de canal Squeeze-and-Excitation en cada bloque, publicado por el autor adcw447 en Hugging Face. Forma parte de la familia de backbones ANFR presentados en el artículo "An Architecture Built for Federated Learning: Addressing Data Heterogeneity through Adaptive Normalization-Free Feature Recalibration" (TMLR, 2025, arXiv:2410.02006), cuyos experimentos de aprendizaje federado parten de estos pesos.

El modelo resuelve un problema concreto del aprendizaje federado: la normalización por lotes (BatchNorm) se comporta de forma inestable cuando los datos están repartidos de forma heterogénea entre clientes. La propuesta sustituye la normalización de activación por una estandarización de pesos escalada y añade recalibración de características mediante SE, lo que permite entrenar de forma federada sin las dependencias de estadísticas por lote.

Se trata de un modelo de visión puro (28,09 millones de parámetros, entrada de 224 x 224) preentrenado en ImageNet-1k con un top-1 de 80,4. Su relevancia actual es doble: por un lado, la arquitectura ya existía en la librería timm pero carecía de pesos publicados; por otro, ofrece un backbone listo para usar en escenarios federados donde BatchNorm resulta problemática. El repositorio es pequeño (0,1 GB) y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nf_seresnet50 (ResNet-50 sin normalización de activación, con estandarización de pesos escalada y atención SE en cada bloque) |
| Parametros totales | 28.088.024 (28,09 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con las cuantizaciones habituales de timm/PyTorch, no documentadas por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 modificada: elimina la normalización de activación (no hay BatchNorm ni LayerNorm) y la sustituye por una estandarización de pesos escalada, manteniendo la atención de canal Squeeze-and-Excitation en cada bloque residual. Esta combinación, denominada ANFR (Adaptive Normalization-Free Feature Recalibration), está pensada para que el modelo no dependa de estadísticas calculadas por lote, lo que lo hace adecuado para entornos federados con datos no independientes e idénticamente distribuidos entre clientes.

El entrenamiento se realizó con el script de entrenamiento de timm sobre ImageNet-1k, usando RMSProp (variante TensorFlow), tasa de aprendizaje 0,09 con batch de 1.024, decaimiento por pasos, weight decay de 7e-6, RandAugment (rand-m8-n2-mstd1), mixup 0.2, drop path 0.1, precisión mixta y una media móvil exponencial de los pesos con decaimiento 0,9999. Los pesos publicados corresponden precisamente a esa media móvil, que es la que cargaron los experimentos del artículo. No se documenta el número exacto de tokens ni de épocas en la información disponible.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone para tareas posteriores (detección, segmentación, clasificación con transferencia).
- Funcionamiento sin normalización de activación, lo que facilita su uso en pipelines federados o con lotes pequeños e irregulares.
- Compatible con el ecosistema timm: creación del modelo con `timm.create_model` y carga de pesos desde el Hub.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente discriminativo de visión.
- Sin capacidades multilingües ni de generación de texto.
- Sin modo de razonamiento (thinking mode), visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Aprendizaje federado con datos heterogéneos: el modelo sirve como punto de partida para experimentos federados donde BatchNorm provoca inestabilidad; su diseño sin normalización de activación evita depender de estadísticas por lote y encaja con el escenario descrito en el artículo.
- Clasificación de imágenes en producción con lotes pequeños: al no requerir normalización de activación, el comportamiento es más estable cuando el tamaño de lote es variable o muy reducido, algo habitual en servicios de inferencia en tiempo real.
- Extracción de características para transferencia: se puede congelar el backbone y entrenar una cabeza ligera para tareas de clasificación específicas de dominio con pocos datos etiquetados.
- Detección y segmentación como backbone: su arquitectura tipo ResNet-50 con SE es compatible con frameworks de detección que aceptan backbones de timm, aunque requiere adaptación de las cabezas.
- Prototipado rápido en investigación: al estar integrado en timm y tener pesos publicados, permite reproducir experimentos del artículo y comparar con otras variantes de ResNet sin escribir código de carga personalizado.
- Evaluación de robustez frente a normalización: útil para estudiar cómo afecta la ausencia de BatchNorm a la calibración y a la generalización en distintos regímenes de lote.
- Despliegue en entornos con recursos limitados: con 28 millones de parámetros y 0,1 GB de pesos, cabe en GPUs de consumo y en CPU para inferencia por lotes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet-1k top-1 | 80,4 | Tabla 10 del artículo (arXiv:2410.02006) |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,11 GB solo para pesos, más activaciones; en la práctica, menos de 1 GB para lotes pequeños.
- VRAM estimada en FP16: alrededor de 0,06 GB para pesos; el modelo completo con activaciones cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 y H100, aunque el modelo es demasiado pequeño para aprovechar las GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo actuales e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: timm con PyTorch, exportación a ONNX, TorchScript y TensorRT; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama (orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nf_seresnet50.anfr_in1k | 28,09 M | Imagen 224 x 224 | ImageNet-1k top-1 80,4 | MIT | Hugging Face (timm) |
| ResNet-50 estándar (timm) | ~25,6 M | Imagen 224 x 224 | No disponible en esta información | BSD-3 / Apache-2 (según variante) | timm |
| Otras variantes SE-ResNet-50 | ~28 M | Imagen 224 x 224 | No disponible en esta información | Según variante | timm |

No se dispone de datos numéricos de los modelos alternativos en la información proporcionada; la comparación de rendimiento con ResNet-50 estándar y SE-ResNet-50 queda pendiente de verificación con sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos: al entrenarse solo con ImageNet-1k, hereda los sesgos de etiquetas y de distribución de esa base de datos; puede fallar en dominios visuales alejados de ella.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no procesa texto ni tiene ventana de contexto; la entrada está fijada a imágenes de 224 x 224 con interpolación bicúbica y normalización con media y desviación estándar de ImageNet.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (ImageNet-1k) para usos derivados.
- Caveats para producción: el modelo se publicó como backbone para experimentos federados, no como clasificador de producción validado; no hay datos de calibración, robustez ni latencia publicados. El número de descargas (70) y de likes (0) indica una adopción muy baja, por lo que la comunidad de validación es mínima.
- Los pesos corresponden a la media móvil exponencial del entrenamiento, no a los pesos finales sin promediar; esto puede afectar a la reproducibilidad exacta de otros experimentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adcw447/nf_seresnet50.anfr_in1k
- Artículo en OpenReview: https://openreview.net/forum?id=GtdYFLsblb
- Artículo en arXiv: https://arxiv.org/abs/2410.02006
- Repositorio de código: https://github.com/siomvas/ANFR
