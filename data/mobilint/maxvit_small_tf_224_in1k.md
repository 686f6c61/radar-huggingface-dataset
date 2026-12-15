# mobilint/maxvit_small_tf_224_in1k

## Resumen

`maxvit_small_tf_224_in1k` es un modelo de clasificación de imágenes basado en la arquitectura MaxViT (Multi-Axis Vision Transformer), publicado por el usuario `mobilint` en Hugging Face. No se trata de un modelo entrenado desde cero por Mobilint: es una redistribución del checkpoint original de la librería `timm` (`timm/maxvit_small_tf_224.in1k`), convertido y empaquetado en formato MXQv7 (MXQ) para su despliegue sobre el runtime de Mobilint (`aries-rb`).

El modelo resuelve el problema estándar de clasificación de imágenes a resolución 224x224 sobre las 1000 clases de ImageNet-1k, con una precisión top-1 reportada de 0,84358 sobre las 50.000 muestras de validación. Su relevancia es acotada: no aporta un avance algorítmico nuevo, sino una versión compilada y verificada del checkpoint de timm para ejecución en el stack de aceleración de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`.

El repositorio ocupa aproximadamente 0,1 GB y el artefacto principal (un fichero MXQ) pesa 103.379.759 bytes. La licencia declarada es Apache-2.0, heredada del código de timm y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (Multi-Axis Vision Transformer), variante small, resolución 224 |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en formato MXQv7; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (MXQ) para el runtime `aries-rb`; el checkpoint original de timm esta en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

MaxViT combina atención local por ventanas con atención global en una estructura jerárquica de bloques, alternando operaciones de atención a lo largo de dos ejes (espacial y de ventanas) para reducir el coste cuadrático de la atención completa. La variante `small` con prefijo `tf` corresponde a la configuración entrenada con pesos inicializados desde TensorFlow (procedimiento habitual en timm para esta familia) y entrada de 224x224 píxeles.

El entrenamiento se realizó sobre ImageNet-1k, según indica la model card de origen. No se documenta en la información disponible el número de tokens o épocas, la composición exacta del dataset más allá de ImageNet-1k, ni si hubo fases de ajuste fino con RLHF/DPO (no aplicable a un clasificador de imágenes). La innovación relevante de esta publicación no es arquitectónica sino de despliegue: el checkpoint se compila a MXQv7 con soporte para los modos `single`, `multi`, `global4` y `global8`, y se verifica mediante una release check (versión 1.5.1, run `20261205T111608Z-b8157488`, toolchain `2ce0bc8a4676`). El fichero MXQ tiene SHA-256 `2e7f9a71c8401de0c09245867dcc6558fd6534f2415ecb9cf5fa73dddde96d7e`.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k a resolución 224x224.
- Extracción de características visuales intermedias (representaciones de la red) para tareas downstream, si el runtime lo expone.
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o reparto de carga en el acelerador.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente discriminativo de visión.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de imágenes en catálogos: el modelo asigna una de las 1000 clases de ImageNet a cada imagen 224x224, útil como etiquetador rápido en pipelines de inventario o moderación de contenido genérico.
- Filtrado previo en sistemas de visión: usar la salida top-1/top-5 como etapa de descarte antes de modelos más costosos (detección, segmentación o VLM), reduciendo el cómputo total.
- Benchmarking de hardware y runtime: al ser un checkpoint verificado con precisión top-1 de 0,84358 sobre 50.000 muestras, sirve para validar la corrección numérica de despliegues sobre el acelerador `aries-rb` y comparar los modos `single`, `multi`, `global4` y `global8`.
- Extracción de embeddings para búsqueda visual: las representaciones internas del backbone MaxViT pueden alimentar índices de similitud para recuperación de imágenes por contenido.
- Clasificación en el borde (edge): el tamaño del artefacto (unos 103 MB) y la resolución fija de 224x224 lo hacen apto para inferencia embebida en dispositivos con acelerador compatible con MXQv7.
- Prototipado de investigación en visión: punto de partida reproducible para fine-tuning sobre dominios específicos (médico, industrial, satelital) cuando se necesita una arquitectura MaxViT con pesos preentrenados en ImageNet-1k.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,84358 | ImageNet (val) | 50.000 |
| Retencion top-1 | 99,8887 % | ImageNet (val) | 50.000 |

El dato de retención (99,8887 %) indica que la versión compilada a MXQv7 conserva prácticamente toda la precisión del checkpoint original. No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 103.379.759 bytes (aproximadamente 98,6 MiB), por lo que el peso en memoria es del orden de 100 MB más las activaciones de una imagen 224x224.
- GPU recomendadas: el modelo está compilado para el runtime `aries-rb` de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en GPU de consumo: no disponible; la ejecución está orientada al acelerador `aries-rb`, no a CUDA genérico.
- Opciones de despliegue: runtime `mobilint` con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxvit_small_tf_224_in1k (esta ficha) | no disponible | 224x224 | 0,84358 | Apache-2.0 | Hugging Face (mobilint), MXQv7 |
| timm/maxvit_small_tf_224.in1k | no disponible | 224x224 | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm), PyTorch/safetensors |
| Otras variantes MaxViT de timm (tiny, base, large) | no disponible | 224x224 / 384x384 | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al ecosistema timm porque no se han proporcionado datos de modelos alternativos (ConvNeXt, Swin, ViT) en la información disponible. La diferencia principal frente al checkpoint original de timm es el formato de despliegue (MXQv7 frente a PyTorch) y la verificación de precisión asociada a la release check.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases de ImageNet-1k: no reconoce categorías fuera de ese vocabulario ni genera descripciones.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase y sesgos geográficos/culturales en las anotaciones).
- Riesgo de alucinación en el sentido de falsos positivos de clasificación: el modelo siempre asigna una de las 1000 clases, incluso ante entradas fuera de distribución.
- Resolución de entrada fija de 224x224; imágenes de mayor resolución requieren redimensionado previo, con la pérdida de detalle asociada.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el checkpoint original de timm; conviene revisar la licencia upstream y los términos del dataset ImageNet-1k.
- El despliegue está ligado al runtime `aries-rb` y al formato MXQv7; no hay garantía de portabilidad a otros backends sin reconversión.
- No se documentan términos de uso del dataset de entrenamiento ("No dataset terms finding was recorded at onboarding"), lo que introduce incertidumbre jurídica para usos comerciales estrictos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/maxvit_small_tf_224_in1k
- Checkpoint original de timm: https://huggingface.co/timm/maxvit_small_tf_224.in1k
- Repositorio pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_small_tf_224_in1k
