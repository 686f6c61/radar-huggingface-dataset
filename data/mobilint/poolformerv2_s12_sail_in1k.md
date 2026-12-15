# mobilint/poolformerv2_s12_sail_in1k

## Resumen

`mobilint/poolformerv2_s12_sail_in1k` es una conversión al formato MXQv7 del modelo de clasificación de imágenes PoolFormerV2-S12 entrenado sobre ImageNet-1k (`sail_in1k`), originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face y reempaquetado por Mobilint para su toolchain de compilación e inferencia (etiqueta `aries-rb`). No es un modelo nuevo: es un artefacto derivado del checkpoint `timm/poolformerv2_s12.sail_in1k`, con los pesos compilados y verificados mediante el release check 1.5.1 de Mobilint.

El modelo resuelve la tarea clásica de clasificación de imágenes en 1.000 clases (ImageNet-1k) con una arquitectura de tipo PoolFormer, que sustituye la atención por capas de *pooling* espacial como operador de mezcla de tokens. Su relevancia práctica es doble: por un lado, ofrece un backbone de visión muy ligero (fichero MXQ de ~19,7 MB) con una precisión top-1 verificada de 0,7746 sobre las 50.000 imágenes de validación de ImageNet; por otro, sirve como referencia reproducible de despliegue en el ecosistema de compilación de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`.

No dispone de datos de idiomas ni de ventana de contexto porque no es un modelo de lenguaje, sino un clasificador de imágenes puro con salida de 1.000 logits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PoolFormerV2 (vision backbone sin atención, mezcla por pooling) |
| Parametros totales | no disponible (variante S12; el fichero MXQ pesa 19.713.701 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; no se documentan niveles de cuantizacion) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (compilado); checkpoint original en safetensors/pytorch_model de timm |
| Tarea | image-classification (ImageNet-1k, 1.000 clases) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `cba384a0f3deb77a57a6afc23c5d24ea92c31b194e8c7d279094469dc60f85f8` |
| Release check | 1.5.1, run `20261205T111608Z-1f7d5c50`, toolchain `2ce0bc8a4676` |

## Arquitectura y entrenamiento

PoolFormerV2 es una evolución de la familia PoolFormer, que propone usar un operador de *pooling* (media sobre vecindad local) como mecanismo de mezcla de tokens en lugar de la self-attention de los Vision Transformers. La idea central es que la atención no es imprescindible para obtener buenos resultados en visión, y que un operador mucho más barato computacionalmente puede cumplir la misma función de agregación espacial. La variante S12 corresponde a la configuración pequeña de la familia, con una profundidad y un ancho reducidos respecto a S24, S36 y S48.

El entrenamiento se realizó sobre ImageNet-1k con el procedimiento estándar de `timm` (receta `sail_in1k`, que combina aumentos de datos y regularización propios de la librería). No se documentan en la información disponible el número exacto de tokens/imágenes vistas, la composición detallada del dataset ni si hubo fases de ajuste adicionales. El artefacto publicado por Mobilint no reentrena el modelo: toma el checkpoint de `timm`, lo compila a MXQv7 mediante su toolchain y verifica la precisión resultante (retention_percent de top-1 igual a 99,31 % respecto al modelo de referencia).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (salida de logits por clase).
- Extracción de características visuales como backbone congelado o ajustable para tareas downstream (detección, segmentación, clasificación de dominio específico).
- Inferencia compilada en el runtime de Mobilint con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), pensados para distintos esquemas de paralelismo o agrupación de batch.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y discriminativo.
- No dispone de modo de visión generativa ni de salida en lenguaje natural; la salida es un vector de probabilidades sobre las 1.000 clases.

## Casos de uso

- Clasificación de imágenes en producción con requisitos de huella mínima: el artefacto MXQ ocupa ~19,7 MB, lo que permite desplegarlo en dispositivos con memoria muy limitada y obtener la etiqueta top-1 en una sola pasada.
- Filtrado y moderación de contenido visual: usar la predicción de clase como señal preliminar para enrutar imágenes a revisión humana o a modelos más costosos cuando la confianza es baja.
- Etiquetado automático de catálogos de producto: clasificar imágenes de inventario en las 1.000 categorías de ImageNet como paso de preanotación antes de un ajuste fino específico del dominio.
- Backbone para transfer learning: congelar el extractor y entrenar una cabeza lineal sobre un dataset propio (por ejemplo, defectos de fabricación o especies vegetales) aprovechando que el modelo es ligero y rápido de ajustar.
- Benchmarking de toolchains de compilación: servir como caso de referencia reproducible para validar que un pipeline de compilación (MXQv7, release check 1.5.1) mantiene la precisión top-1 esperada (0,7746) tras la conversión.
- Prototipado en edge computing: integrar el clasificador en cámaras o dispositivos embebidos con runtime de Mobilint para tareas de conteo, detección de presencia o clasificación de escenas sin conexión a la nube.
- Evaluación comparativa de arquitecturas sin atención: usar este checkpoint como baseline en estudios que comparen PoolFormer frente a ViT, ConvNeXt o Swin en términos de precisión por coste computacional.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,7746 | 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-1f7d5c50` |
| ImageNet-1k | Retention percent (top-1) | 99,31 % | 50.000 muestras | Respecto al modelo de referencia antes de compilar |
| ImageNet-1k | Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Identidad de datos verificada por SHA-256 |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, throughput, latencia o precisión en datasets downstream).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ pesa 19.713.701 bytes (~19,7 MB), por lo que la huella de pesos es mínima y el cuello de botella será la memoria de activaciones según el tamaño de imagen de entrada.
- GPU recomendadas: no se especifican en la información disponible. El modelo está compilado para el runtime de Mobilint (`aries-rb`), por lo que la GPU objetivo depende de la plataforma soportada por ese runtime y no de un requisito genérico de CUDA.
- Cabe en GPU de consumo: por tamaño de pesos sí; la compatibilidad concreta depende del soporte del runtime de Mobilint en la GPU elegida, dato no disponible.
- Opciones de despliegue: runtime de Mobilint con formato MXQv7 (modos `single`, `multi`, `global4`, `global8`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de imágenes de este tipo. Para el checkpoint original de `timm` puede usarse PyTorch estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet-1k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poolformerv2_s12_sail_in1k (este) | no disponible (S12, MXQ ~19,7 MB) | Imagen (resolucion no especificada) | 0,7746 | Apache-2.0 | Hugging Face (mobilint) |
| poolformerv2_s12.sail_in1k (timm, original) | no disponible | Imagen | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes PoolFormerV2 (S24, S36, S48) | no disponible | Imagen | no disponible | Apache-2.0 | Hugging Face (timm) |
| ViT / ConvNeXt / Swin de tamano comparable | no disponible | Imagen | no disponible | variable | Hugging Face (timm) |

No se dispone en la información proporcionada de cifras de precisión de los modelos alternativos para establecer una comparación cuantitativa rigurosa; la única cifra verificada es la del modelo descrito.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1.000 clases de ImageNet-1k: no reconoce categorías fuera de ese vocabulario y no genera descripciones ni texto.
- Riesgo de error en clases visualmente próximas y en imágenes fuera de la distribución de ImageNet (dominio médico, satelital, industrial, etc.); la precisión top-1 de 0,7746 implica un 22,5 % de fallos en el conjunto de validación estándar.
- Sesgos heredados del dataset ImageNet-1k: desequilibrios de clase, sesgos geográficos y culturales en las anotaciones, y posibles correlaciones espurias aprendidas durante el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el aviso del autor indica que la licencia upstream de `timm` sigue siendo aplicable y que la publicación no concede derechos adicionales; conviene revisar el LICENSE de `pytorch-image-models` antes de redistribuir.
- El artefacto está en formato MXQv7 y depende del runtime de Mobilint (`aries-rb`); no es directamente cargable en PyTorch, ONNX Runtime o TensorFlow sin el toolchain correspondiente.
- No se documentan términos de uso del dataset de entrenamiento (ImageNet-1k) más allá de la referencia en la model card; el uso comercial de modelos entrenados con ImageNet puede estar sujeto a restricciones adicionales según la jurisdicción.
- Los modos `single`, `multi`, `global4` y `global8` implican esquemas de ejecución distintos; no se documenta si la precisión de 0,7746 se mantiene idéntica en todos ellos o solo en el modo evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/poolformerv2_s12_sail_in1k
- Checkpoint original en timm: https://huggingface.co/timm/poolformerv2_s12.sail_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/poolformerv2_s12_sail_in1k
