# mobilint/CoAtNet_1_RW_224

## Resumen

CoAtNet_1_RW_224 es la versión cuantizada y empaquetada en formato MXQ del modelo de clasificación de imágenes CoAtNet-1 (variante con preentrenamiento en ImageNet-1k y pesos `sw_in1k` de la librería `timm`) publicada por Mobilint. El modelo original combina convoluciones y atención (arquitectura híbrida CoAtNet) para clasificar imágenes en las 1.000 clases de ImageNet a una resolución de 224x224 píxeles.

Mobilint redistribuye estos pesos preentrenados como artefactos MXQv7 listos para su toolchain de compilación e inferencia sobre aceleradores propios (referenciados como "aries-rb"), con modos de ejecución `single`, `multi`, `global4` y `global8`. La model card reporta una precisión top-1 de 0,83518 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,90 % respecto al modelo base.

El interés práctico de esta ficha radica en que documenta un artefacto de despliegue concreto (70,2 MB, SHA-256 verificado) para clasificación de imágenes en producción, más que un modelo de propósito general. No es un modelo de lenguaje ni soporta generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrida convolucional + atención), variante 1 con pesos `sw_in1k` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes, entrada 224x224) |
| Tipos de cuantización | MXQv7 (formato propietario de Mobilint); modos de ejecución `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (artefacto de 70.195.069 bytes); modelo base en `timm` |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura híbrida que intercala bloques convolucionales (MBConv) en las etapas iniciales con bloques de atención por ventanas relativas en las etapas finales, buscando combinar la eficiencia inductiva de las CNN con la capacidad de modelado global de los transformers. La variante `coatnet_1_rw_224.sw_in1k` corresponde al modelo CoAtNet-1 preentrenado con pesos de ImageNet-1k mediante la receta de `timm` (entrenamiento con `sw_in1k`, es decir, pesos de inicialización de ImageNet-1k y ajuste fino en la misma tarea).

El artefacto publicado por Mobilint no es un modelo entrenado desde cero, sino una conversión y cuantización del checkpoint de `timm` al formato MXQv7 de su toolchain. La model card indica que la evaluación se realizó con la release 1.5.1 (run `20261205T091501Z-91ddebd3`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet. No se documentan detalles adicionales de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO (no aplica a un modelo de clasificación).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a resolución 224x224.
- Inferencia en múltiples modos de ejecución (`single`, `multi`, `global4`, `global8`) según el esquema de compilación del toolchain de Mobilint.
- Extracción de características visuales mediante el backbone CoAtNet (uso potencial como modelo base para tareas de visión, aunque no se documenta explícitamente).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción: el modelo puede etiquetar imágenes en una de las 1.000 clases de ImageNet con una precisión top-1 del 83,5 %, adecuado para triaje visual o moderación de contenido en entornos con aceleradores compatibles con el toolchain de Mobilint.
- Filtrado y organización de catálogos de imágenes: útil para preclasificar grandes volúmenes de fotografías antes de un etiquetado más fino o de una revisión humana, gracias a su tamaño reducido (70 MB) y a la inferencia compilada.
- Detección de contenido no deseado en plataformas: las clases de ImageNet incluyen categorías de objetos y escenas que permiten descartar o marcar imágenes antes de su publicación.
- Validación de calidad en cámaras industriales: clasificación de piezas o escenas en entornos controlados donde la resolución 224x224 es suficiente y se requiere baja latencia sobre hardware dedicado.
- Benchmarking y verificación de toolchains de cuantización: el artefacto incluye hashes, run_id y métricas de retención (99,90 %), lo que lo convierte en una referencia reproducible para comparar versiones del compilador o del acelerador.
- Integración en aplicaciones de búsqueda visual: el backbone CoAtNet puede emplearse para generar embeddings de imagen que alimenten un índice vectorial, siempre que se exporte la salida intermedia correspondiente.
- Prototipado de sistemas de visión en edge: el tamaño compacto del artefacto MXQ y los modos de ejecución predefinidos facilitan el despliegue en dispositivos con recursos limitados compatibles con Mobilint.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,83518 | Release check 1.5.1, run `20261205T091501Z-91ddebd3` |
| Retención respecto al modelo base | Top-1 accuracy | 99,9019 % | Calculado por Mobilint sobre el modelo `timm` original |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 70,2 MB, por lo que el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de memoria libre, asumiendo overhead del runtime.
- GPU recomendadas: el artefacto está orientado a aceleradores compatibles con el toolchain de Mobilint ("aries-rb"); no se documenta compatibilidad con GPU NVIDIA genéricas.
- Cabe en GPU de consumo: sí, por tamaño, siempre que el runtime MXQ esté disponible para el dispositivo; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: librería `mobilint` y toolchain MXQv7; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoAtNet_1_RW_224 (Mobilint, MXQ) | no disponible | 224x224 | Top-1 0,83518 en ImageNet | Apache 2.0 | Hugging Face (`mobilint/CoAtNet_1_RW_224`) |
| timm/coatnet_1_rw_224.sw_in1k | no disponible | 224x224 | Modelo base de referencia (no se reporta cifra en la información) | Apache 2.0 | Hugging Face / `timm` |
| Otras variantes CoAtNet de `timm` | no disponible | 224x224 | no disponible | Apache 2.0 | Hugging Face / `timm` |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (por ejemplo, EfficientNet o ViT) más allá de la referencia al modelo base de `timm`.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes: no genera texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Solo clasifica en las 1.000 clases de ImageNet; cualquier categoría fuera de ese conjunto se mapeará a la clase más cercana, con riesgo de errores semánticos.
- Resolución de entrada fija de 224x224; imágenes de mayor resolución requieren redimensionado previo, lo que puede degradar la precisión en objetos pequeños.
- Riesgo de sesgo heredado del dataset ImageNet: desequilibrios de clase y sesgos de representación demográfica y geográfica propios del conjunto de entrenamiento.
- La cuantización MXQ introduce una pérdida de precisión del 0,098 % en top-1 respecto al modelo base; en dominios distintos de ImageNet la degradación podría ser mayor y no está medida.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el modelo base de `timm` también es Apache 2.0, pero conviene verificar los términos del toolchain de Mobilint para el despliegue.
- Dependencia del runtime propietario de Mobilint: el artefacto MXQv7 no es directamente consumible por frameworks estándar (PyTorch, ONNX Runtime) sin la toolchain del fabricante.
- No se documentan métricas de calibración, robustez frente a perturbaciones ni comportamiento en dominios fuera de ImageNet.
- El repositorio tiene un tamaño de 0,7 GB, muy superior al artefacto MXQ de 70 MB, lo que sugiere la presencia de ficheros adicionales no descritos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/CoAtNet_1_RW_224
- Repositorio de artefactos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/CoAtNet_1_RW_224
- Modelo base en `timm` (referencia): https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/coatnet_1_rw_224.sw_in1k
