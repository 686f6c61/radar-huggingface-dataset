# fastforks/coatnet-rmlp-1-rw2-224-sw-in12k-ft-in1k-fp16

## Resumen

El modelo `coatnet-rmlp-1-rw2-224-sw-in12k-ft-in1k-fp16` es una conversión a float16 del checkpoint de clasificación de imágenes `timm/coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k`, publicada por el usuario fastforks. No se trata de un modelo nuevo ni reentrenado: es el mismo conjunto de pesos de CoAtNet (una arquitectura híbrida que combina convoluciones y atención) con los tensores de coma flotante convertidos de float32 a float16 para reducir el tamaño del repositorio de 167 MB a 85,8 MB. El autor original de los pesos es el proyecto timm, que mantiene una colección de checkpoints preentrenados y afinados para visión por computador.

El modelo está pensado para clasificación de imágenes a resolución 224x224. El sufijo del nombre indica su procedencia: preentrenado en ImageNet-12k (`sw_in12k`) y afinado posteriormente en ImageNet-1k (`ft_in1k`), con un tamaño de variante "1" dentro de la familia CoAtNet RMLP. La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización orientado a despliegue ligero, útil para quien quiera cargar los pesos en fp16 y ahorrar memoria, pero sin mejoras de precisión declaradas frente al original.

La conversión es selectiva: solo 94 de los 424 tensores de coma flotante se almacenan en float16; el resto (estadísticas de normalización, embeddings, tensores 0-d/1-d y las convoluciones de las primeras etapas) permanece en float32 para no degradar la salida. El autor verifica que la inferencia en CUDA con el runner de fastforks produce resultados idénticos a los del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrida convolución + atención), variante RMLP, tamaño 1 |
| Parametros totales | no disponible (pesos float32 originales: 167,0 MB; fp16: 85,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | float16 (conversión selectiva; 94 de 424 tensores en fp16, resto en fp32) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura híbrida que intercala bloques convolucionales y bloques de self-attention para combinar la eficiencia inductiva de las CNN en las primeras etapas con la capacidad de modelado global de los transformers en las etapas profundas. La variante RMLP incorpora capas de perceptrón multicapa con conexiones residuales en lugar de las capas feed-forward estándar. El checkpoint parte de un preentrenamiento en ImageNet-12k y un afinamiento posterior en ImageNet-1k, ambos realizados por el proyecto timm; no se dispone de detalles sobre el número de tokens, composición del dataset ni uso de RLHF/DPO, que no aplican a un modelo de clasificación supervisada.

La innovación técnica de esta publicación concreta no está en el modelo sino en el procedimiento de conversión. fastforks aplica float16 solo a los tensores donde la pérdida de precisión es despreciable, manteniendo en float32 las estadísticas de normalización, los embeddings, los tensores de baja dimensión y las convoluciones de las etapas 0 y 1 (identificadas por prefijos como `stages.0.blocks.0.conv1_1x1.` o `stem.conv1.`), que se computan en float32 dentro del runner para evitar cambios en los pesos cargados. La verificación reportada compara la salida del archivo fp16 con la del original en modo portable y en modo kernels, obteniendo diferencias de logits idénticas (error medio 0,001629, máximo 0,005889 en portable; 0,00148 / 0,006223 en kernels) y resultado PASS en el test golden.

## Capacidades

- Clasificación de imágenes a 224x224 píxeles en las 1000 clases de ImageNet-1k.
- Extracción de características visuales (embeddings) para tareas downstream como detección, segmentación o recuperación, según el uso habitual de los checkpoints timm.
- Inferencia en float16 sobre CUDA, con reducción de memoria y tamaño de archivo frente al checkpoint original.
- Carga directa como safetensors con `load_state_dict` en entornos PyTorch/timm sin fastforks.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Sin capacidades multilingües, de texto, audio o visión generativa.

## Casos de uso

- Clasificación de imágenes en producción con restricciones de memoria: cargar el checkpoint en fp16 reduce el peso del modelo a la mitad (85,8 MB) y permite desplegarlo en GPUs de gama baja o en entornos con VRAM limitada, manteniendo la precisión del original según la verificación del autor.
- Prototipado rápido de pipelines de visión: al ser un checkpoint timm estándar, se integra directamente en `timm.create_model` y sirve para validar arquitecturas CoAtNet antes de invertir en entrenamiento propio.
- Extracción de features para búsqueda visual o recomendación: usar la salida del modelo como embedding de imagen para indexar catálogos y calcular similitud entre productos.
- Filtrado y moderación de contenido visual: clasificar imágenes en las categorías de ImageNet como primera etapa de un sistema de moderación, con el modelo actuando como clasificador rápido en CPU/GPU.
- Benchmark de cuantización: servir como caso de estudio para evaluar el impacto de la conversión selectiva a fp16 en modelos convolucionales híbridos, comparando logits y precisión frente al checkpoint float32.
- Despliegue en dispositivos edge con CUDA: el tamaño reducido y la inferencia en fp16 lo hacen apto para GPUs de consumo (por ejemplo, RTX 5060 Ti, usada en la verificación del autor) en tareas de clasificación en tiempo real.
- Base para fine-tuning ligero: al conservar la licencia Apache-2.0 y los nombres de claves originales, puede reutilizarse como inicialización para tareas de clasificación específicas de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de verificación de la conversión (error de logits frente al original), no métricas de precisión (top-1, top-5) sobre ImageNet ni otros conjuntos.

| Modo | Error medio / máximo (logits) | Salida frente al original | Resultado |
|---|---|---|---|
| portable | 0,001629 / 0,005889 (límite 0,0024 / 0,011) | idéntica | PASS |
| kernels | 0,00148 / 0,006223 (límite 0,0024 / 0,011) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en fp16 (85,8 MB de pesos) más activaciones a 224x224; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor verificó en una RTX 5060 Ti. Para lotes grandes, A100 o H100 aportan mayor throughput.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas (RTX 3060, 4060, 4090, etc.) e incluso en iGPU con soporte CUDA.
- Opciones de despliegue: PyTorch + timm (carga directa del safetensors), runner de fastforks en modo portable o kernels, y exportación a ONNX/TensorRT para producción.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coatnet-rmlp-1-rw2-224-sw-in12k-ft-in1k-fp16 (este) | CoAtNet RMLP | no disponible (85,8 MB fp16) | 224x224 | Apache-2.0 | Hugging Face (fastforks) |
| timm/coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k | CoAtNet RMLP | no disponible (167,0 MB fp32) | 224x224 | Apache-2.0 | Hugging Face (timm) |
| Otras variantes CoAtNet de timm (nano, 0, 2, 3, 4) | CoAtNet | variable según variante | 224x224 | Apache-2.0 | Hugging Face (timm) |

La comparación con alternativas de distinta familia (ResNet, EfficientNet, ViT) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de cuantización, no un modelo nuevo: no aporta mejoras de precisión y su rendimiento es el del checkpoint original de timm.
- Solo clasifica en las 1000 clases de ImageNet-1k; no es un modelo generativo ni admite prompts en lenguaje natural.
- La conversión a fp16 es selectiva: quien cargue el archivo fuera del runner de fastforks debe asegurarse de que `load_state_dict` castea correctamente los tensores fp16 al dtype del modelo, o los resultados pueden diferir.
- Riesgo de sesgos heredados del dataset ImageNet-12k/1k, con posibles desequilibrios por clase, contexto geográfico y demografía visual.
- Riesgo de alucinación no aplica en el sentido de los LLM, pero sí de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el copyright de los pesos originales permanece con los autores de timm; la conversión es de los mantenedores de fastforks.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026: no hay evidencia de uso en producción ni validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/coatnet-rmlp-1-rw2-224-sw-in12k-ft-in1k-fp16
- Modelo base (timm): https://huggingface.co/timm/coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` en el repositorio fastforks (commit `ab4505eba`)
- Referencia de licencia en timm: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
