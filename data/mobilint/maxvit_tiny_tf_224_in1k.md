# mobilint/maxvit_tiny_tf_224_in1k

## Resumen

`mobilint/maxvit_tiny_tf_224_in1k` es una conversión y empaquetado del checkpoint `timm/maxvit_tiny_tf_224.in1k`, un clasificador de imágenes basado en la arquitectura MaxViT (Multi-Axis Vision Transformer) preentrenado sobre ImageNet-1k a resolución 224x224. Lo publica la empresa mobilint dentro de su librería homónima, orientada a la compilación y despliegue de redes en sus aceleradores NPU de la familia Aries (etiqueta `aries-rb`).

El paquete no contiene los pesos originales en formato PyTorch o safetensors, sino un artefacto compilado en formato propietario MXQv7 de aproximadamente 50,7 MB, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que corresponden a distintas configuraciones de paralelismo o reparto de carga en el hardware de destino. La evaluación de la release 1.5.1 sobre las 50 000 imágenes de validación de ImageNet reporta una precisión top-1 de 0,83384, con una retención del 99,95 % respecto al modelo de referencia.

Su relevancia es acotada pero clara: es un ejemplo de cadena de conversión de un modelo de visión de referencia (timm) a un formato de despliegue de terceros, útil para quien necesite ejecutar clasificación de imágenes en hardware mobilint o validar la fidelidad numérica de dicha conversión. No es un modelo generativo ni un modelo de lenguaje: es un clasificador de imágenes de tamaño *tiny*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaxViT (Multi-Axis Vision Transformer), variante tiny, entrada 224x224 |
| Parametros totales | no disponible (el tamaño del artefacto MXQ es de 50 682 995 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto compilado en MXQv7; no se detalla el esquema numérico) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | apache-2.0 (checkpoint original de timm); código de timm Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); etiqueta `onnx` en los metadatos |

Datos adicionales del artefacto: SHA-256 `20c86da0b6df727d520e158eb85bad7d15a289e50f52f96e5b8d3fb8f64893c5`, modos soportados `single`, `multi`, `global4` y `global8`, release check 1.5.1 (run `20261205T111608Z-f0dfd4b3`, toolchain `2ce0bc8a4676`), tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento

MaxViT combina atención local por ventanas con atención global en una estructura jerárquica de bloques, alternando operaciones a lo largo de los ejes espaciales para reducir el coste cuadrático de la auto-atención. La variante `tiny` con prefijo `tf` corresponde a la implementación en TensorFlow de timm, adaptada a una entrada fija de 224x224 píxeles. El modelo se preentrenó sobre ImageNet-1k, según declara la model card original de timm.

La model card de esta publicación no aporta detalles sobre número de tokens de entrenamiento, composición del dataset más allá de `imagenet-1k`, ni sobre técnicas de ajuste como RLHF o DPO (no aplicables a un clasificador supervisado). Tampoco se documenta el proceso de calibración o compilación que transforma los pesos de timm en el artefacto MXQv7, ni el esquema de cuantización empleado. La única innovación técnica destacable es la propia cadena de conversión a MXQ con cuatro modos de ejecución en NPU y la métrica de retención (99,95 % de la precisión top-1 original), que sirve como control de calidad de dicha conversión.

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet-1k a resolución 224x224.
- Inferencia compilada para aceleradores mobilint Aries (`aries-rb`), con modos `single`, `multi`, `global4` y `global8`.
- Precisión top-1 de 0,83384 sobre el conjunto de validación completo de ImageNet (50 000 muestras).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, audio ni tool calling.
- No dispone de modo de razonamiento ni de etiquetas think.
- Multilingüismo: no aplica; el vocabulario de salida son las etiquetas de ImageNet-1k en inglés.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware mobilint: el artefacto MXQv7 está listo para cargarse en los aceleradores Aries con los modos `single` o `multi`, sin necesidad de reconvertir desde PyTorch.
- Validación de fidelidad de conversiones: la métrica de retención del 99,95 % permite comparar el rendimiento del artefacto compilado frente al checkpoint original de timm y detectar regresiones en el pipeline de compilación.
- Etiquetado automático de conjuntos de datos: con 0,83384 de top-1 en ImageNet, el modelo sirve para preetiquetar imágenes de dominio general antes de una revisión humana.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en 1000 categorías para descartar o enrutar contenido en pipelines de subida.
- Prototipado de sistemas de visión en dispositivos con NPU: al ser una variante *tiny*, encaja en escenarios de borde donde no cabe un backbone grande y se prioriza el consumo energético.
- Benchmark de referencia en evaluación de aceleradores: el par (modelo, precisión top-1, modos de ejecución) permite medir throughput y latencia de la NPU con una carga estandarizada y reproducible.
- Búsqueda y organización de bibliotecas de imágenes: indexación por categoría ImageNet para sistemas de gestión de activos digitales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (validación, 50 000 muestras) |
| Protocolo | `imagenet/imagenet-top1@1` |
| Top-1 accuracy | 0,83384 |
| Retencion top-1 respecto al original | 99,947 % |
| Release check | 1.5.1, run `20261205T111608Z-f0dfd4b3` |
| Toolchain | `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQ ocupa 50,7 MB, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no aplica; el artefacto está orientado a aceleradores mobilint Aries (`aries-rb`), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. El formato MXQv7 es propietario y no se indica que pueda ejecutarse en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: librería `mobilint` (library_name declarado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/maxvit_tiny_tf_224_in1k | no disponible | 224x224 | 0,83384 (medido en release check) | apache-2.0 | MXQv7, librería mobilint |
| timm/maxvit_tiny_tf_224.in1k | no disponible | 224x224 | no disponible en la información | apache-2.0 | PyTorch (timm) |
| Otras variantes MaxViT de timm (small, base, large) | no disponible | 224x224 o superior | no disponible en la información | apache-2.0 | PyTorch (timm) |

La comparación directa más relevante es con el checkpoint original `timm/maxvit_tiny_tf_224.in1k`, del que este artefacto deriva y respecto al cual retiene el 99,95 % de la precisión top-1. No se dispone de datos de otros clasificadores comparables (ResNet, ConvNeXt, ViT) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a las 1000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento.
- Riesgo de sesgo heredado del dataset ImageNet-1k, con desequilibrios conocidos entre clases y sesgos geográficos y culturales en las anotaciones.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no se reportan métricas de calibración.
- El formato MXQv7 es propietario de mobilint y no es portable a otros runtimes; la licencia Apache-2.0 cubre el checkpoint original, pero el uso del artefacto compilado puede depender de los términos de la librería `mobilint`.
- La model card advierte de que la publicación no otorga derechos adicionales sobre la licencia upstream de timm.
- No se documentan los términos del dataset de entrenamiento (la model card indica que no se registró ningún hallazgo de términos de dataset en el onboarding).
- No hay información sobre cuantización, precisión numérica ni degradación en dominios distintos de ImageNet.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Fechas de creación y actualización (2026-12-15) posteriores a la información de release check; no se detalla el historial de versiones.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/maxvit_tiny_tf_224_in1k
- Checkpoint original en timm: https://huggingface.co/timm/maxvit_tiny_tf_224.in1k/blob/041f2cce4d74c7539d63aa9fb85786e78072d487/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/maxvit_tiny_tf_224_in1k
