# mobilint/resnetrs152_tf_in1k

## Resumen

`mobilint/resnetrs152_tf_in1k` es una conversión a formato MXQv7 del clasificador de imágenes ResNet-RS-152 preentrenado en ImageNet-1k, originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face. El modelo lo redistribuye Mobilint dentro de su catálogo `mblt-model-arxiv`, orientado a la ejecución de redes neuronales en sus aceleradores NPU Aries-RB.

Se trata de una red convolucional (CNN) de tipo ResNet con escalado ResNet-RS, diseñada para clasificación de imágenes en 1.000 clases de ImageNet. El artefacto publicado no son pesos en safetensors ni GGUF, sino un binario compilado MXQv7 de 92.825.739 bytes (aproximadamente 88,5 MiB) con SHA-256 `aac32dc298db78e7937f5c14faf2d4ad496a06f4e748253b5b882b913dfa4502`, validado en la release check 1.5.1 con una precisión top-1 de 0,83654 sobre las 50.000 muestras de validación de ImageNet.

Su relevancia es acotada pero concreta: no es un modelo de propósito general ni un LLM, sino un checkpoint de visión ya compilado y verificado para un backend de inferencia específico (Mobilint/Aries-RB), con métricas de retención de precisión respecto al modelo original (99,947 % de retención en top-1). Resulta útil para quien necesite un clasificador de imágenes de alta precisión en hardware Mobilint, o como referencia de un pipeline de conversión y validación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-RS-152 (red neuronal convolucional residual, familia ResNet con escalado ResNet-RS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto precompilado en formato MXQv7; no se documentan variantes de cuantización) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (binario compilado, 92.825.739 bytes); origen en `timm` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-RS-152, una red convolucional residual de la familia ResNet con las modificaciones de escalado propuestas en ResNet-RS (ajustes de profundidad, anchura, resolución de entrada y técnicas de regularización para entrenamiento a gran escala). El checkpoint original proviene de `timm/resnetrs152.tf_in1k`, es decir, la variante entrenada con pesos inicializados desde TensorFlow y ajustada sobre ImageNet-1k.

El artefacto distribuido por Mobilint no incluye los pesos en formato PyTorch, sino el resultado de compilar el grafo a MXQv7 para el backend Aries-RB. La model card documenta el esquema de inferencia `all` y cuatro modos de ejecución soportados: `single`, `multi`, `global4` y `global8`. La validación se realizó con la release check 1.5.1 (run `20261205T111608Z-72698cf5`, toolchain `2ce0bc8a4676`) sobre el conjunto `imagenet/val/all-50000`, con hashes de anotaciones y de lista de muestras registrados para trazabilidad. No se documentan en la información disponible detalles sobre número de tokens, composición del dataset más allá de ImageNet-1k, ni fases de RLHF o DPO (no aplicables a un clasificador de visión).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales de alto nivel (representaciones de penúltima capa), aprovechables para tareas downstream.
- Inferencia compilada para el backend Mobilint Aries-RB en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Precisión top-1 verificada de 0,83654 sobre las 50.000 imágenes de validación de ImageNet.
- Retención de precisión del 99,947 % respecto al checkpoint original de `timm`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio o vídeo documentadas.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint Aries-RB: el artefacto MXQv7 está compilado y verificado para ese backend, por lo que se puede desplegar directamente sin reconvertir pesos, con una precisión top-1 de 0,83654 en ImageNet.
- Etiquetado automático de catálogos de producto: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, útil como primer filtro en pipelines de moderación o catalogación masiva.
- Extracción de características para búsqueda visual por similitud: usando las activaciones de capas intermedias como embeddings, se pueden construir índices vectoriales para recuperación de imágenes.
- Filtrado previo en pipelines de visión más complejos: como etapa de clasificación rápida antes de un detector o un modelo multimodal, descartando imágenes irrelevantes antes de invocar modelos más costosos.
- Validación de pipelines de conversión y compilación: el repositorio documenta hashes, run_id y toolchain, lo que lo convierte en una referencia reproducible para verificar que una conversión a MXQv7 mantiene la precisión (retención del 99,947 %).
- Benchmarking de aceleradores: al ser un ResNet-RS-152 con precisión conocida, sirve para medir throughput y latencia de un dispositivo Aries-RB en los modos `single`, `multi`, `global4` y `global8`.
- Investigación en visión por computador: punto de partida para fine-tuning o destilación sobre dominios específicos, partiendo de un backbone convolucional profundo ya entrenado en ImageNet-1k.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,83654 | `imagenet/val/all-50000` (50.000 muestras) |
| ImageNet-1k | retencion top-1 respecto al original | 99,947 % | `imagenet/val/all-50000` |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El binario MXQv7 ocupa 92.825.739 bytes (aproximadamente 88,5 MiB), lo que da una cota inferior del espacio de pesos, pero no se documenta el consumo de memoria de activaciones ni el formato de ejecución.
- GPU recomendadas: no disponible. El artefacto está compilado para el backend Mobilint Aries-RB (NPU), no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es un formato estándar de ejecución en CUDA, por lo que no se puede asumir que funcione en RTX 4090 u otras GPU consumer sin reconversión.
- Opciones de despliegue: librería `mobilint` (según el campo `library_name` de la model card) sobre Aries-RB, con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no aplicables a este modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnetrs152_tf_in1k | no disponible | no aplica | 0,83654 (verificado en release check) | Apache-2.0 | MXQv7, backend Aries-RB |
| timm/resnetrs152.tf_in1k | no disponible | no aplica | no disponible en la informacion | Apache-2.0 (checkpoint) | PyTorch (safetensors/pth) en Hugging Face |
| Otras variantes ResNet-RS de timm | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | PyTorch |

La comparativa se limita al modelo original de `timm` del que deriva, ya que la información proporcionada no incluye resultados numéricos de otras alternativas. La diferencia práctica principal es el formato: el checkpoint de `timm` es portable a cualquier framework PyTorch, mientras que el de Mobilint está compilado para su NPU y no es directamente reutilizable fuera de ese backend.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1.000 clases de ImageNet-1k; no generaliza a clases fuera de ese vocabulario sin reentrenamiento.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k en cuanto a distribución de clases, sesgos geográficos y culturales del dataset; no se documentan análisis específicos de sesgo en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; la model card advierte de que la publicación no otorga derechos adicionales y que la licencia upstream sigue siendo aplicable. No se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding.
- El artefacto está atado al backend Mobilint Aries-RB y al formato MXQv7; no es portable a GPU o CPU sin reconversión.
- Los datos de parámetros totales, cuantización y requisitos de memoria no están documentados, lo que dificulta planificar el despliegue sin consultar la documentación de Mobilint.
- La fecha de creación del repositorio (2026-12-15) y el run_id de la release check (20261205) indican un artefacto reciente; conviene verificar la vigencia de la toolchain `2ce0bc8a4676` antes de reproducir la validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/resnetrs152_tf_in1k
- Checkpoint original en timm: https://huggingface.co/timm/resnetrs152.tf_in1k/blob/7407e1efa10f0e7dc2cbed26b43d851cb9bc6dde/README.md
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnetrs152_tf_in1k
