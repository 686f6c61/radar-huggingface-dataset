# mobilint/semnasnet_100_rmsp_in1k

## Resumen

`semnasnet_100_rmsp_in1k` es un modelo de clasificación de imágenes derivado de la familia SemNASNet-100 (arquitectura de búsqueda neural tipo MnasNet), originalmente publicado en la librería `timm` (PyTorch Image Models) por Hugging Face y redistribuido por Mobilint en formato ONNX/MXQ para su acelerador Aries-RB. El modelo está entrenado sobre ImageNet-1k y realiza clasificación de imágenes en 1.000 categorías, con una exactitud top-1 reportada de 0,75198 sobre las 50.000 muestras de validación de ImageNet.

La relevancia de esta ficha radica en que no es un modelo de lenguaje, sino un clasificador de visión compacto (5,47 MB en formato MXQ) optimizado para despliegue en hardware específico de Mobilint. La publicación incluye verificación de release (release check 1.5.1, run `20261205T111608Z-47c3bd08`) con hashes SHA-256 y métricas reproducibles, lo que facilita la trazabilidad en entornos de producción. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemNASNet-100 (familia MnasNet, búsqueda neural) |
| Parametros totales | no disponible (no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ para Aries-RB); tamaño 5.467.664 bytes |

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemNASNet-100, una arquitectura de red neuronal convolucional descubierta mediante búsqueda de arquitecturas neuronales (NAS) del linaje MnasNet, tal como se documenta en el repositorio `huggingface/pytorch-image-models` (timm). El checkpoint original `timm/semnasnet_100.rmsp_in1k` fue entrenado sobre ImageNet-1k (1.000 clases, aproximadamente 1,28 millones de imágenes de entrenamiento). No se dispone en la información proporcionada de detalles sobre el número exacto de tokens/imágenes vistas, composición del dataset, técnicas de aumento de datos, ni si se aplicó destilación o ajuste fino posterior.

La versión publicada por Mobilint se distribuye en formato MXQv7, un formato propietario para su acelerador Aries-RB, y soporta cuatro modos de ejecución del core: `single`, `multi`, `global4` y `global8`. La inferencia se compila con el esquema `all`. El release check 1.5.1 reporta una retención de exactitud top-1 del 99,65 % respecto al modelo de referencia, lo que indica una pérdida mínima por la conversión al formato MXQ.

## Capacidades

- Clasificación de imágenes en 1.000 categorías de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint en cuatro modos de core (`single`, `multi`, `global4`, `global8`).
- Ejecución en formato MXQv7 con compilación de inferencia `all`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües (es un clasificador de visión puro).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.
- Métricas verificadas y reproducibles mediante release check con hashes SHA-256 de anotaciones y listas de muestras.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo se despliega en el acelerador de Mobilint con los modos de core soportados para obtener etiquetas top-1 sobre flujos de imágenes en tiempo real, aprovechando su tamaño reducido (5,47 MB) y su exactitud top-1 de 0,752.
- Etiquetado automático de datasets de visión: dado su rendimiento en ImageNet-1k y su licencia Apache-2.0, puede usarse para preetiquetar imágenes en pipelines de curación de datos antes de una revisión humana.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en 1.000 categorías para descartar o enrutar contenido antes de etapas más costosas.
- Sistemas de visión embebidos: su tamaño compacto y su formato MXQ lo hacen adecuado para dispositivos con recursos limitados donde no cabe un modelo de visión de mayor envergadura.
- Benchmarking de hardware: el release check con métricas reproducibles (top-1 0,75198 sobre 50.000 muestras) permite validar el rendimiento del acelerador Aries-RB frente a la referencia en PyTorch/timm.
- Investigación en eficiencia de modelos: como punto de comparación de arquitecturas NAS (MnasNet/SemNASNet) frente a alternativas más recientes en tareas de clasificación de ImageNet-1k.
- Integración en pipelines de visión clásicos: sustitución directa del checkpoint `timm/semnasnet_100.rmsp_in1k` cuando se requiere el formato MXQ para el acelerador de Mobilint manteniendo una retención de exactitud del 99,65 %.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | top-1 accuracy | 0,75198 | Release check 1.5.1, run `20261205T111608Z-47c3bd08`, toolchain `2ce0bc8a4676` |
| Retencion respecto a referencia | top-1 accuracy | 99,65279618340843 % | Respecto al checkpoint original en timm |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el peso en formato MXQ ocupa 5.467.664 bytes (aproximadamente 5,47 MB), por lo que el consumo de memoria será muy reducido.
- GPU recomendadas: el modelo está orientado al acelerador Aries-RB de Mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica soporte en GPU estándar.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con modos `single`, `multi`, `global4` y `global8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semnasnet_100_rmsp_in1k (Mobilint, MXQ) | no disponible | no aplica | top-1 0,75198 en ImageNet-1k | Apache-2.0 | Hugging Face (mobilint) |
| timm/semnasnet_100.rmsp_in1k (referencia) | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| Otras variantes MnasNet/SemNASNet | no disponible | no aplica | no disponible | Apache-2.0 (timm) | Hugging Face (timm) |

No se dispone en la información proporcionada de datos suficientes para una comparativa numérica con alternativas concretas; la única referencia es el checkpoint original de timm, del que este modelo retiene el 99,65 % de la exactitud top-1.

## Limitaciones y advertencias

- Es un clasificador de imágenes de 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin reentrenamiento o ajuste fino.
- No es un modelo de lenguaje: no soporta texto, razonamiento, código ni tool calling.
- El formato MXQv7 es propietario de Mobilint y está orientado al acelerador Aries-RB; la portabilidad a otros runtimes (PyTorch, ONNX Runtime estándar, GPU convencionales) no está garantizada por la información disponible.
- La exactitud top-1 de 0,75198 implica un 24,8 % de error top-1 en ImageNet-1k; en aplicaciones sensibles debe validarse con datos propios.
- No se documentan sesgos específicos del modelo en la información proporcionada, aunque hereda los sesgos del dataset ImageNet-1k.
- La licencia Apache-2.0 permite uso comercial, pero la publicación indica que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales"; conviene revisar los términos del dataset ImageNet-1k para usos concretos.
- No se registraron hallazgos sobre términos del dataset en el onboarding, lo que deja una laguna documental sobre restricciones de uso de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/semnasnet_100_rmsp_in1k
- Checkpoint original en timm: https://huggingface.co/timm/semnasnet_100.rmsp_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/semnasnet_100_rmsp_in1k
