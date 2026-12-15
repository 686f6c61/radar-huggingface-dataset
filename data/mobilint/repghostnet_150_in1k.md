# mobilint/repghostnet_150_in1k

## Resumen

`repghostnet_150_in1k` es un modelo de clasificación de imágenes publicado por Mobilint en Hugging Face, derivado del checkpoint `timm/repghostnet_150.in1k` de la librería PyTorch Image Models (timm). Se trata de una red convolucional ligera de la familia RepGhostNet, pensada para tareas de reconocimiento de imagen en entornos con recursos limitados, y entrenada sobre ImageNet-1k. El modelo original se ha convertido al formato propietario MXQv7 de Mobilint para su despliegue en su stack de inferencia (referenciado en la model card como `aries-rb`).

La relevancia de esta ficha es acotada: no es un modelo generativo ni un LLM, sino un clasificador de imagen de propósito específico (1.000 clases de ImageNet). Su interés reside en que Mobilint publica resultados de verificación reproducibles sobre el conjunto de validación completo de ImageNet (50.000 muestras), con una precisión top-1 de 0,7701, lo que permite evaluar la fidelidad de la conversión al formato MXQ y su retención respecto al modelo original (99,42 %).

El repositorio tiene un tamaño de 0,0 GB según Hugging Face y 8.111.100 bytes según el manifiesto del artefacto, lo que confirma que se trata de un modelo muy pequeño, adecuado para dispositivos de borde o aceleradores dedicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepGhostNet (red convolucional ligera de la familia GhostNet con módulos de reparametrización) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen) |
| Tipos de cuantizacion | Formato MXQv7; modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | No aplica (clasificacion de imagen, sin capacidades linguisticas) |
| Licencia | MIT (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 8.111.100 bytes); el modelo original de timm usa safetensors/PyTorch |
| Etiquetas declaradas | `mobilint`, `onnx`, `image-classification`, `aries-rb` |
| Dataset de entrenamiento | ImageNet-1k |
| Entrada / salida | Imagen -> 1.000 clases de ImageNet |

## Arquitectura y entrenamiento

RepGhostNet es una arquitectura convolucional diseñada para eficiencia computacional. Combina las ideas de GhostNet (generación de mapas de características "fantasma" de bajo coste a partir de operaciones baratas) con técnicas de reparametrización de estructuras (al estilo RepVGG), de modo que durante el entrenamiento se usan ramas múltiples que luego se fusionan en una única rama en inferencia. El modelo `repghostnet_150` corresponde a una de las variantes de la familia, con un presupuesto de cómputo intermedio dentro de la serie.

El checkpoint original fue entrenado por el equipo de timm sobre ImageNet-1k. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens (no aplica), composición del dataset, técnicas de aumento de datos ni procesos de ajuste fino adicionales. La model card de Mobilint no documenta el proceso de conversión a MXQv7 ni el calibrado de cuantización, más allá de indicar que se ejecutó una "release check" con la versión 1.5.1 del toolchain (hash `2ce0bc8a4676`) y el esquema de inferencia `all`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en formato MXQv7 con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- Diseñado para despliegue en el stack de Mobilint (`aries-rb`), orientado a aceleradores dedicados.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general (VQA, detección, segmentación) ni tool calling.
- No dispone de modo de razonamiento ni capacidades multilingües.
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo, con 8,1 MB de artefacto MXQ, puede ejecutarse en aceleradores de bajo consumo para etiquetar imágenes en tiempo real en cámaras o sensores industriales.
- Filtrado y moderación de contenido visual: como clasificador de 1.000 clases, puede usarse como primera etapa para descartar o priorizar imágenes en pipelines de moderación antes de pasar a modelos más costosos.
- Organización automática de bibliotecas de imágenes: etiquetado de fotos por categoría (animales, objetos, escenas) en aplicaciones de gestión documental o archivos fotográficos.
- Verificación de modelos convertidos: el manifiesto publica la precisión top-1 (0,7701) y la retención (99,42 %) sobre ImageNet val, lo que permite usar este modelo como referencia para validar el pipeline de cuantización MXQ de Mobilint.
- Prototipado de visión en investigación: como baseline ligero para comparar arquitecturas convolucionales eficientes en tareas de clasificación.
- Integración en sistemas de control de calidad industrial: clasificación de piezas o defectos en categorías predefinidas cuando el conjunto de clases se alinea con las etiquetas de ImageNet o se reentrena el modelo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,7701 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-227ce08e` |
| Retencion top-1 | 99,419 % | ImageNet val | Respecto al modelo original de timm |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | Identidad de datos verificada por SHA-256 |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQ ocupa 8,1 MB, por lo que el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información. Por tamaño, el modelo es apto para GPUs de gama baja, iGPU y aceleradores dedicados; el stack `aries-rb` de Mobilint sugiere despliegue en hardware específico de la compañía.
- Cabe en GPU consumer: sí, con margen amplio (el artefacto pesa 8,1 MB).
- Opciones de despliegue: el formato MXQv7 requiere el toolchain de Mobilint; el checkpoint original de timm puede desplegarse con PyTorch, ONNX Runtime u otros runtimes compatibles con el formato original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repghostnet_150_in1k (este) | No disponible | No aplica | 0,7701 (MXQv7) | MIT (checkpoint) | Hugging Face (mobilint) |
| repghostnet_100_in1k (timm) | No disponible | No aplica | No disponible | MIT (checkpoint) | Hugging Face (timm) |
| MobileNetV3-Large (timm) | No disponible | No aplica | No disponible | Apache-2.0 / MIT segun checkpoint | Hugging Face (timm) |
| GhostNet 1.0 (timm) | No disponible | No aplica | No disponible | Apache-2.0 / MIT segun checkpoint | Hugging Face (timm) |

No se dispone en la información proporcionada de los valores numéricos de los modelos alternativos; la comparativa se limita a la categoría y licencia. La ventaja diferencial de esta publicación es la disponibilidad de un artefacto MXQv7 verificado con precisión top-1 reproducible.

## Limitaciones y advertencias

- El modelo solo clasifica imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- No se documentan sesgos específicos, pero hereda los sesgos del dataset ImageNet-1k (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de distribución.
- La licencia del checkpoint es MIT, pero el código de timm es Apache-2.0; la model card advierte de que "la publicación no otorga derechos adicionales" y que la licencia upstream sigue aplicando. Verificar antes de uso comercial.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain; no es directamente portable a otros runtimes sin conversión.
- No se registraron términos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede afectar a usos comerciales.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de adopción ni mantenimiento continuado.
- No hay información sobre calibración de cuantización, sensibilidad a la resolución de entrada ni robustez frente a perturbaciones.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/repghostnet_150_in1k
- Checkpoint original en timm: https://huggingface.co/timm/repghostnet_150.in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de artefactos MXQ: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/repghostnet_150_in1k
