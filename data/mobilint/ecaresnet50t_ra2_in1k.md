# mobilint/ecaresnet50t_ra2_in1k

## Resumen

`mobilint/ecaresnet50t_ra2_in1k` es una conversión y empaquetado del checkpoint `timm/ecaresnet50t.ra2_in1k`, una red convolucional de la familia ECA-ResNet (ResNet-50 con atención de canal eficiente, ECA, y reentrenamiento con RandAugment 2) publicada originalmente en la librería `timm` de Hugging Face. El modelo realiza clasificación de imágenes sobre las 1000 clases de ImageNet-1k y lo distribuye `mobilint` como artefacto compilado en formato MXQv7 para su toolchain de inferencia (Aries-RB), no como pesos PyTorch o safetensors convencionales.

El interés de esta ficha es doble: por un lado, documenta un backbone CNN clásico y bien conocido (ECA-ResNet-50-T, ~25 M de parámetros) con una precisión top-1 de 0,81516 sobre las 50 000 imágenes de validación de ImageNet, medida en la release check 1.5.1 de Mobilint; por otro, ilustra el patrón de publicación de checkpoints ya compilados para hardware de borde, con modos de ejecución `single`, `multi`, `global4` y `global8`, y una retención de precisión del 98,97 % respecto al modelo de referencia.

No se trata de un modelo generativo ni multimodal: es un clasificador de imagen puro, sin capacidades de texto, tool calling ni agentes. Su relevancia práctica está en pipelines de visión por computador en producción donde se prioriza latencia, tamaño reducido (28 452 903 bytes, unos 28,5 MB) y licencia permisiva Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo ResNet-50 con atención de canal eficiente (ECA) y variante "t" (tiered/optimizada de timm), familia `eca_resnet` |
| Parametros totales | no disponible de forma explícita en la información proporcionada (la familia ResNet-50 ronda los 25 M, pero no se declara en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye ya compilado en MXQv7; no se listan niveles de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes con etiquetas de ImageNet-1k en inglés) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint, 28 452 903 bytes, SHA-256 `d90221441b7799a3ff076485b8872f9d7ae4b73dcfdfbdd489fcf9803ee1f3a3`); el upstream en timm usa pesos PyTorch |
| Entrada / salida | Imagen RGB (resolución estándar de ImageNet, 224×224 en el upstream) → vector de 1000 clases |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Pipeline | `image-classification` |
| Librería | `mobilint` |
| Dataset de entrenamiento | ImageNet-1k (según la model card upstream) |
| Dataset de evaluación | ImageNet val, 50 000 muestras (`imagenet/val/all-50000`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ECA-ResNet-50-T: un ResNet-50 en el que los bloques de atención de canal (ECA, Efficient Channel Attention) se insertan tras las convoluciones, sustituyendo mecanismos de atención más costosos como SE (Squeeze-and-Excitation) por una convolución 1D de kernel pequeño sobre el descriptor de canal. La variante "t" de `timm` aplica ajustes de diseño (profundidad de bloques, canales y strides) orientados a mejorar la relación precisión/coste computacional. El sufijo `ra2_in1k` indica que el checkpoint se entrenó con RandAugment 2 sobre ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k (1,28 M de imágenes de entrenamiento, 1000 clases). La model card no detalla el número de épocas, la composición exacta del dataset, el optimizador ni si hubo fases de destilación o ajuste fino posteriores; esos datos figuran en la documentación de `timm` para la familia `eca_resnet`, no en este repositorio. Tampoco se documenta RLHF/DPO, algo que no aplica a un clasificador supervisado.

La innovación relevante de esta publicación no está en el modelo, sino en el empaquetado: `mobilint` compila el checkpoint a MXQv7 con un esquema de inferencia `all` y cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), lo que permite desplegar el mismo clasificador con distintos grados de paralelismo o agregación de lotes según el acelerador. La release check 1.5.1 (run `20261205T111608Z-85a0c0a0`, toolchain `2ce0bc8a4676`) reporta una retención de precisión top-1 del 98,9656 % frente al modelo de referencia, es decir, una pérdida de aproximadamente 1,03 puntos porcentuales atribuible a la compilación/cuantización.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k (objetos, animales, escenas, vehículos, alimentos, etc.).
- Extracción de características visuales intermedias (el backbone ECA-ResNet-50-T es reutilizable como extractor para tareas downstream, aunque esta publicación solo expone la cabeza de clasificación).
- Inferencia optimizada para hardware de borde mediante el toolchain de Mobilint (Aries-RB), con modos `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, audio ni vídeo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: las etiquetas de salida son las 1000 clases de ImageNet en inglés.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Moderación y filtrado de contenido visual en plataformas: el modelo clasifica cada imagen subida en una de 1000 categorías con 0,815 de top-1, lo que permite aplicar políticas por clase (por ejemplo, bloquear armas o contenido sensible) con un coste de 28,5 MB por instancia y sin dependencias de GPU de gran formato.
- Etiquetado automático de catálogos de e-commerce: clasificación de fotos de producto en categorías de ImageNet como punto de partida para taxonomías propias, con ajuste fino posterior de la cabeza sobre datos del negocio.
- Búsqueda visual y organización de bibliotecas de imágenes: usar el backbone como extractor de embeddings para indexar y recuperar imágenes similares, aprovechando que la arquitectura ECA-ResNet-50-T es un extractor denso bien conocido.
- Control de calidad en líneas de fabricación: clasificación de piezas o defectos en cámaras industriales, donde el tamaño reducido y los modos `global4`/`global8` permiten procesar varios flujos en un único acelerador de borde.
- Clasificación en dispositivos con recursos limitados: despliegue en cámaras inteligentes, drones o terminales IoT que ejecutan el artefacto MXQv7 con el runtime de Mobilint, sin necesidad de un servidor central.
- Filtrado previo en pipelines de visión más complejos: actuar como etapa rápida de descarte (por ejemplo, separar "persona", "vehículo" o "animal" antes de invocar un detector o un modelo multimodal más caro), reduciendo el coste computacional aguas abajo.
- Benchmarking y validación de toolchains: servir como referencia reproducible (SHA-256 y run_id documentados) para comparar la retención de precisión de distintas versiones del compilador o de los modos de ejecución.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy | 0,81516 (81,52 %) | ImageNet val, 50 000 muestras |
| Retención top-1 vs. referencia | 98,9656 % | Release check 1.5.1, run `20261205T111608Z-85a0c0a0` |
| Toolchain | `2ce0bc8a4676` | Release 1.5.1 |
| Esquema de inferencia | `all` | Compilación MXQv7 |

No se han publicado en la información disponible resultados de top-5, latencia, throughput ni comparativas con otros modelos compilados. Los únicos números verificables son los anteriores, procedentes del bloque JSON de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El artefacto MXQv7 ocupa 28,45 MB, por lo que la huella de pesos es inferior a 30 MB; el consumo total dependerá del runtime de Mobilint y del tamaño de lote.
- GPU recomendadas: no disponibles. El artefacto está compilado para el toolchain Aries-RB de Mobilint, orientado a aceleradores de borde; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado. Por tamaño de pesos (28,5 MB) cabría en cualquier GPU consumer, pero la ejecución requiere el runtime específico de Mobilint, no un backend estándar.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/ecaresnet50t_ra2_in1k` (esta ficha) | no disponible (familia ResNet-50) | Imagen 224×224, 1000 clases | 0,81516 (medido en MXQv7) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/ecaresnet50t.ra2_in1k` (upstream) | no disponible en esta ficha | Imagen 224×224, 1000 clases | no disponible aquí (referencia del 98,97 % de retención) | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otras ECA-ResNet de `timm` (p. ej. `ecaresnet50d`, `ecaresnet101d`) | no disponible en esta ficha | Imagen 224×224, 1000 clases | no disponible | Apache-2.0 | Hugging Face, pesos PyTorch |
| ResNet-50 estándar de torchvision | no disponible en esta ficha | Imagen 224×224, 1000 clases | no disponible | BSD-3-Clause | PyTorch Hub / torchvision |

La comparación cuantitativa con alternativas no puede completarse con los datos proporcionados: solo se dispone de la precisión de este artefacto compilado. La diferencia clave frente al upstream de `timm` es el formato (MXQv7 compilado frente a pesos PyTorch) y el runtime de ejecución (Mobilint frente a PyTorch/ONNX Runtime).

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de ImageNet-1k (predominio de clases de países occidentales, etiquetas culturalmente sesgadas, infrarrepresentación de determinadas categorías). La model card no documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución, con confianza alta en clases incorrectas; no se documentan temperaturas ni calibración.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; las etiquetas de salida están en inglés y limitadas a las 1000 clases de ImageNet. No admite prompts ni instrucciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. La model card advierte de que la publicación no otorga derechos adicionales sobre el código upstream de `timm` y que no se registraron términos específicos del dataset ImageNet-1k en el onboarding, por lo que el uso comercial de los pesos debe evaluarse frente a las condiciones de ImageNet.
- Caveat de producción: el artefacto está en formato MXQv7 y requiere el runtime de Mobilint; no es ejecutable directamente con PyTorch, ONNX Runtime, TensorRT ni llama.cpp. La retención de precisión del 98,97 % implica una pérdida de ~1,03 puntos de top-1 respecto a la referencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado del repo es 0,0 GB pese a que el artefacto pesa 28,45 MB; conviene verificar la integridad con el SHA-256 publicado.
- No se documentan requisitos de hardware, latencias ni compatibilidad con aceleradores concretos, lo que dificulta la planificación de capacidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/ecaresnet50t_ra2_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/ecaresnet50t.ra2_in1k/tree/6875a28e2b3790b9b9552d228103444c81d9a837
- README upstream: https://huggingface.co/timm/ecaresnet50t.ra2_in1k/blob/6875a28e2b3790b9b9552d228103444c81d9a837/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/ecaresnet50t_ra2_in1k
