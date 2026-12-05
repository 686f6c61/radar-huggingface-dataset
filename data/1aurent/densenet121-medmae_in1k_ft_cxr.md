# 1aurent/densenet121.medmae_in1k_ft_CXR

## Resumen

densenet121.medmae_in1k_ft_CXR es un modelo de clasificación de imágenes basado en la arquitectura DenseNet-121, adaptado al dominio de radiografía de tórax (CXR, chest X-ray) mediante ajuste fino. Lo publica el usuario 1aurent en Hugging Face bajo licencia Apache 2.0 y se distribuye en formato nativo de la librería timm. Con 7.051.854 parámetros, es un modelo compacto pensado para inferencia eficiente en entornos con recursos limitados.

El nombre del checkpoint sugiere una cadena de entrenamiento en dos fases: un preentrenamiento con la técnica MedMAE (masked autoencoder aplicado a imágenes médicas) sobre el conjunto ImageNet-1k, seguido de un ajuste fino específico para clasificación de radiografías de tórax. Esta combinación busca trasladar representaciones aprendidas de forma autosupervisada al dominio radiológico, donde el etiquetado supervisado es escaso y costoso.

Su relevancia actual radica en que ofrece un punto de partida ligero y de licencia permisiva para tareas de clasificación de imágenes médicas, con un tamaño de repositorio mínimo y compatibilidad directa con el ecosistema timm. No obstante, la información pública disponible es muy escasa: la model card apenas contiene metadatos y no detalla clases, dataset de ajuste fino ni métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (red convolucional densamente conectada) |
| Parametros totales | 7.051.854 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de timm/PyTorch) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una DenseNet-121, una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un bloque denso. Esta conectividad reduce el número de parámetros respecto a alternativas de profundidad similar y favorece la reutilización de características, lo que la hace adecuada para imágenes médicas con patrones sutiles. El modelo se integra en timm como clasificador de imágenes estándar.

Según la nomenclatura del checkpoint, el entrenamiento combina un preentrenamiento MedMAE sobre ImageNet-1k y un ajuste fino posterior sobre un conjunto de radiografías de tórax (CXR). MedMAE es una variante de masked autoencoding orientada a imágenes médicas, que reconstruye parches enmascarados para aprender representaciones. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset de ajuste fino, el número de clases de salida ni si se aplicaron técnicas de alineación como RLHF (no aplicable aquí) o aumentos de datos específicos. Tampoco se documentan innovaciones adicionales como decodificación especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación de imágenes: salida de logits por clase para una imagen de entrada, típicamente radiografías de tórax.
- Extracción de características: al ser un backbone timm, puede usarse como extractor de embeddings para tareas downstream.
- Ajuste fino: admite fine-tuning sobre datasets propios de imagen médica.
- Inferencia por lotes: compatible con pipelines estándar de PyTorch y timm.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la clasificación.

## Casos de uso

- Triaje de radiografías de tórax: el modelo puede clasificar imágenes en categorías de hallazgo para priorizar la revisión radiológica, aprovechando su ajuste fino en dominio CXR y su bajo coste computacional.
- Precribado en entornos con recursos limitados: con 7 millones de parámetros cabe en CPU o GPU de gama baja, lo que permite desplegarlo en centros sin infraestructura de alto rendimiento.
- Extracción de embeddings para búsqueda de imágenes similares: usar la penúltima capa como descriptor y construir índices vectoriales de estudios radiológicos.
- Ajuste fino sobre datasets propios: servir como inicialización para clasificación de patologías específicas cuando se dispone de pocos datos etiquetados.
- Control de calidad de pipelines de imagen médica: detectar imágenes mal adquiridas o fuera de distribución antes del análisis principal.
- Docencia y experimentación: modelo ligero para comparar estrategias de preentrenamiento autosupervisado en imagen médica sin grandes costes de cómputo.
- Integración en aplicaciones de investigación con licencia permisiva: la licencia Apache 2.0 facilita su uso en prototipos comerciales y académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 (7 millones de parámetros, aproximadamente 28 MB de pesos); en FP16 alrededor de 14 MB.
- GPU recomendadas: cualquier GPU moderna; funciona bien en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100, aunque el modelo es lo bastante pequeño para no requerir hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: timm y PyTorch de forma nativa; exportación a ONNX o TorchScript; integración en servicios con FastAPI o Triton; no requiere vLLM ni llama.cpp al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por su tamaño, se espera baja latencia en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| densenet121.medmae_in1k_ft_CXR | 7,05 M | no aplica | Clasificación CXR | Apache 2.0 | Hugging Face (timm) |
| DenseNet-121 estándar (ImageNet) | ~8 M | no aplica | Clasificación general | Apache 2.0 / BSD | timm, torchvision |
| ResNet-50 | ~25,6 M | no aplica | Clasificación general | Apache 2.0 | timm, torchvision |
| ViT-B/16 | ~86 M | no aplica | Clasificación general | Apache 2.0 | timm, Hugging Face |

La comparativa se limita a arquitecturas de referencia, ya que no se dispone de datos de rendimiento del modelo frente a alternativas específicas de imagen médica. El modelo destaca por su tamaño reducido y su especialización en CXR, pero no hay métricas públicas que permitan comparar su precisión.

## Limitaciones y advertencias

- Información insuficiente: la model card no documenta clases de salida, dataset de ajuste fino ni métricas, lo que impide validar su comportamiento real.
- Riesgo de sesgos: al desconocerse la distribución del dataset de entrenamiento, no se pueden evaluar sesgos demográficos, de equipo radiológico o de institución.
- Riesgo de alucinación: en clasificación, el equivalente es una predicción errónea con alta confianza; sin métricas publicadas no se puede estimar la calibración.
- Limitaciones de dominio: el ajuste fino está orientado a radiografía de tórax; su uso en otras modalidades (TC, RM) no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Uso clínico: no debe emplearse como herramienta diagnóstica sin validación regulatoria y supervisión médica; no consta certificación como dispositivo médico.
- Mantenimiento: el repositorio tiene pocas descargas y ningún like, lo que sugiere escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/1aurent/densenet121.medmae_in1k_ft_CXR
- Librería timm: https://github.com/huggingface/pytorch-image-models
- Referencia de DenseNet (paper original): https://arxiv.org/abs/1608.06993
- Referencia de masked autoencoders (MAE): https://arxiv.org/abs/2111.06377
