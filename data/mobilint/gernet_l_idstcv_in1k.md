# mobilint/gernet_l_idstcv_in1k

## Resumen

`gernet_l_idstcv_in1k` es un modelo de clasificación de imágenes basado en la arquitectura GeResNet-L, originalmente publicado en el repositorio `pytorch-image-models` (timm) de Hugging Face y empaquetado por Mobilint en formato MXQv7 para su despliegue en sus aceleradores Aries-RB. Resuelve la tarea clásica de clasificación de imágenes en ImageNet-1k (1000 clases), ofreciendo un equilibrio entre precisión y eficiencia computacional gracias al diseño de bloques residuales con convoluciones agrupadas.

El modelo se distribuye como un checkpoint compilado para el runtime de Mobilint (librería `mobilint`), con modos de ejecución `single`, `multi`, `global4` y `global8`, y reporta una precisión top-1 de 0,81214 sobre el conjunto de validación completo de ImageNet (50 000 muestras). La relevancia actual radica en que permite desplegar un clasificador de imágenes con licencia Apache-2.0 en hardware de borde o aceleradores dedicados sin necesidad de recompilar desde PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GeResNet-L (CNN con bloques residuales y convoluciones agrupadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (33 111 733 bytes); checkpoint original en PyTorch/timm |

## Arquitectura y entrenamiento

GeResNet (Grouped Residual Network) es una familia de redes convolucionales que introduce convoluciones agrupadas en los bloques residuales para reducir el coste computacional manteniendo la capacidad representativa. La variante `L` es la de mayor escala de la familia GeResNet. El modelo fue entrenado sobre ImageNet-1k con el pipeline estándar de timm (`idstcv` hace referencia a la receta de entrenamiento con ImageNet-1k, data augmentation y schedule de decaimiento de learning rate propios de timm).

El checkpoint distribuido por Mobilint es una compilación del modelo original de timm al formato MXQv7, verificada mediante un release check (versión 1.5.1, run `20261205T111608Z-4d00511b`, toolchain `2ce0bc8a4676`). El proceso de compilación preserva el 99,84 % de la precisión top-1 original (retention_percent de 99,835 %), lo que indica una pérdida mínima por cuantización/compilación. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, composición del dataset más allá de ImageNet-1k, ni sobre uso de técnicas de ajuste fino adicionales.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia optimizada para aceleradores Aries-RB de Mobilint en cuatro modos: `single`, `multi`, `global4` y `global8`.
- Ejecución mediante la librería `mobilint` (runtime propietario).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión generativa (no es un VLM).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en producción con aceleradores Aries-RB: el modelo está precompilado en MXQv7 y verificado con un release check, por lo que puede desplegarse directamente en el runtime de Mobilint sin recompilación, reduciendo el tiempo de integración.
- Sistemas de visión en el borde (edge): al ser una CNN compacta (~33 MB en MXQv7) con modos `single`/`multi`/`global4`/`global8`, es adecuado para dispositivos con recursos limitados que necesitan clasificación top-1 con precisión superior al 81 %.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en pipelines de subida para detectar categorías sensibles antes de procesamiento posterior.
- Organización automática de bibliotecas de imágenes: etiquetado de fotos o assets en 1000 categorías para indexación y búsqueda.
- Preprocesamiento en pipelines de visión más complejos: uso como extractor de clase previo a etapas de detección, segmentación o recuperación.
- Benchmarking y validación de hardware: el modelo incluye métricas de release check reproducibles (SHA-256, run_id, toolchain_hash), lo que lo hace útil para validar el rendimiento de aceleradores Aries-RB en tareas de clasificación estándar.
- Evaluación comparativa de cuantización: el campo `retention_percent` (99,84 %) permite medir el impacto de la compilación MXQv7 frente al checkpoint original de timm.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,81214 | 50 000 muestras (val) |
| ImageNet-1k | Retencion tras compilacion MXQv7 | 99,835 % | respecto al checkpoint original |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint MXQv7 ocupa 33 111 733 bytes (~31,6 MiB) en disco, lo que sugiere un consumo de memoria muy reducido en el acelerador.
- GPU recomendadas: no disponible; el modelo está orientado a aceleradores Aries-RB de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MXQv7 es propietario y requiere el runtime `mobilint`.
- Opciones de despliegue: librería `mobilint` con modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador CNN).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gernet_l_idstcv_in1k (Mobilint) | no disponible | imagen (resolución no indicada) | 0,81214 | Apache-2.0 | MXQv7 para Aries-RB |
| gernet_l.idstcv_in1k (timm) | no disponible | imagen | no disponible en esta ficha | Apache-2.0 | PyTorch (timm) |
| Otras CNN de timm (p. ej. ResNet, EfficientNet) | no disponible | imagen | no disponible en esta ficha | Apache-2.0 (mayoría) | PyTorch (timm) |

La comparativa directa con alternativas concretas no está disponible en la información proporcionada; el único dato objetivo es la precisión top-1 de 0,81214 del checkpoint compilado.

## Limitaciones y advertencias

- El modelo solo realiza clasificación en las 1000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario.
- No se dispone de información sobre sesgos del dataset de entrenamiento (ImageNet-1k tiene sesgos conocidos de representación geográfica y demográfica).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o ambiguas.
- El formato MXQv7 es propietario de Mobilint y requiere su runtime; no es portable a PyTorch, ONNX estándar ni GGUF sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero el checkpoint original de timm mantiene su propia licencia (Apache-2.0) y la publicación de Mobilint no otorga derechos adicionales.
- No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede suponer una caveat legal para usos comerciales concretos.
- No hay información sobre latencia, throughput ni requisitos de memoria en el acelerador, lo que dificulta estimar el coste de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gernet_l_idstcv_in1k
- Checkpoint original en timm: https://huggingface.co/timm/gernet_l.idstcv_in1k/blob/e4de4ccc8c8f46049ffdd6db18871219068edd61/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gernet_l_idstcv_in1k
