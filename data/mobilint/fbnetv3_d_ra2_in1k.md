# mobilint/fbnetv3_d_ra2_in1k

## Resumen

`mobilint/fbnetv3_d_ra2_in1k` es un modelo de clasificación de imágenes basado en la arquitectura FBNetV3-D, originalmente publicado en la librería `timm` (PyTorch Image Models) y redistribuido por mobilint en formato ONNX/MXQ para su despliegue en aceleradores y toolchains propios. El modelo se ha entrenado sobre ImageNet-1k y está pensado para tareas de clasificación de imagen a 1000 clases con un coste computacional reducido, típico de la familia FBNetV3, diseñada mediante búsqueda de arquitecturas neuronales (NAS) para maximizar la precisión por FLOP.

La relevancia de esta ficha radica en que mobilint no publica los pesos originales de `timm` sin más, sino una compilación verificada en formato MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, acompañada de una evaluación reproducible sobre las 50 000 muestras de validación de ImageNet. El resultado reportado es una precisión top-1 de 0,78934 (78,93 %), con una retención del 99,07 % respecto al checkpoint de referencia, lo que indica que la cuantización/compilación introduce una degradación mínima.

El modelo se distribuye bajo licencia Apache-2.0 y ocupa aproximadamente 13,6 MB en disco (13 616 628 bytes), lo que lo sitúa en la categoría de modelos ligeros aptos para dispositivos con recursos limitados. No es un modelo generativo ni multimodal: es un clasificador de imágenes puro, sin capacidades de texto, tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FBNetV3-D (red neuronal convolucional encontrada mediante NAS, familia FBNetV3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible explícitamente; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado por mobilint); el modelo upstream en `timm` se distribuye en formato PyTorch/safetensors |
| Tamaño del artefacto | 13 616 628 bytes (~13,6 MB) |
| SHA-256 | `5e8d96ead79035cd734d1fe0d844e35047d7958cc755b24a7ded54c9467433a1` |
| Pipeline | image-classification |
| Librería | mobilint |
| Dataset de entrenamiento | ImageNet-1k |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |

## Arquitectura y entrenamiento

FBNetV3-D es una red convolucional (CNN) de la familia FBNetV3, obtenida mediante búsqueda de arquitecturas neuronales (Neural Architecture Search) con el objetivo de optimizar el compromiso entre precisión y coste computacional (FLOPs/latencia). El sufijo `ra2_in1k` del identificador indica que el checkpoint upstream de `timm` fue entrenado con el esquema de aumento de datos RandAugment (`ra2`) sobre ImageNet-1k. No se dispone en la información proporcionada de detalles sobre el número exacto de capas, canales, operaciones convolucionales concretas, número de tokens de entrenamiento (no aplica en visión) ni si se empleó destilación, recorte aleatorio o técnicas adicionales de regularización.

El artefacto publicado por mobilint no es el checkpoint PyTorch original, sino una compilación en formato MXQv7 generada por su toolchain (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-bfb260d2`). La compilación soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) que probablemente corresponden a diferentes estrategias de paralelización o reparto de capas en el acelerador, aunque la model card no detalla su semántica. La evaluación reportada sobre ImageNet (50 000 muestras) arroja una precisión top-1 de 0,78934 y una retención del 99,07 % respecto al modelo de referencia, lo que sugiere que la compilación preserva prácticamente intacta la precisión del checkpoint original.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el toolchain de mobilint (formato MXQv7) con modos `single`, `multi`, `global4` y `global8`.
- Ejecución ligera: el artefacto ocupa ~13,6 MB, adecuado para dispositivos con memoria reducida.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo de pensamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el modelo puede desplegarse en dispositivos con pocos recursos (móviles, cámaras inteligentes, SoCs embebidos) gracias a sus ~13,6 MB y a su arquitectura CNN optimizada por NAS, ejecutando inferencia local sin depender de la nube.
- Filtrado y organización automática de librerías fotográficas: clasificar imágenes entrantes en categorías ImageNet-1k para etiquetado preliminar, indexación o moderación básica de contenido antes de un paso de revisión humana.
- Preprocesado en pipelines de visión por computador: usar el modelo como extractor de etiquetas o como componente de un pipeline mayor (detección, segmentación, búsqueda visual) donde se necesite una clasificación rápida y barata de la escena.
- Monitorización industrial y control de calidad: clasificar imágenes de producto o de línea de producción en categorías predefinidas (siempre que las clases relevantes estén cubiertas por ImageNet-1k o se realice un fine-tuning posterior).
- Evaluación comparativa de toolchains de despliegue: al incluir métricas reproducibles (top-1 0,78934, retención 99,07 %, hashes de anotaciones y de lista de muestras), sirve como referencia para validar la fidelidad de compiladores y cuantizadores en aceleradores mobilint.
- Investigación en eficiencia de modelos: útil como baseline ligero en estudios de NAS, pruning o cuantización, dado que su precisión y tamaño están documentados de forma verificable.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,78934 | `imagenet/val/all-50000` | 50 000 |
| ImageNet-1k | Retención top-1 vs. referencia | 99,066 % | `imagenet/val/all-50000` | 50 000 |

No se han publicado resultados adicionales (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ocupa ~13,6 MB, por lo que la huella de memoria es muy reducida (del orden de decenas de MB incluyendo buffers de activación, aunque no se documenta el pico exacto).
- GPU recomendadas: no disponible. El modelo está compilado para el toolchain de mobilint (formato MXQv7), por lo que su ejecución está orientada a aceleradores soportados por dicha plataforma, no a GPUs de propósito general documentadas.
- Cabe en GPU de consumo: no disponible; no se especifica compatibilidad con RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: toolchain de mobilint (release check 1.5.1, toolchain `2ce0bc8a4676`) con modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador CNN).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/fbnetv3_d_ra2_in1k | FBNetV3-D (CNN, NAS) | no disponible | no aplica | 0,78934 (reportado) | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/fbnetv3_d.ra2_in1k | FBNetV3-D (CNN, NAS) | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (checkpoint PyTorch) |
| Otras variantes FBNetV3 (p. ej. FBNetV3-B, FBNetV3-C, FBNetV3-E, FBNetV3-F, FBNetV3-G) | CNN, NAS | no disponible | no aplica | no disponible en la información | Apache-2.0 (timm) | Hugging Face / timm |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas como MobileNetV3, EfficientNet o RegNet; se indica "no disponible" para esos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado sobre ImageNet-1k, hereda los sesgos de etiquetado y de representación de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o en clases ambiguas de ImageNet-1k.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; no tiene ventana de contexto. Su alcance se limita a las 1000 clases de ImageNet-1k.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia. La model card advierte de que la licencia upstream de `timm` (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un hallazgo de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial estricto.
- Caveats para producción: el artefacto está en formato MXQv7 y depende del toolchain de mobilint; no es directamente cargable en frameworks estándar como PyTorch, ONNX Runtime o TensorFlow sin conversión. Los modos `single`, `multi`, `global4` y `global8` no están descritos en detalle, por lo que su selección requiere consultar la documentación de mobilint. La fecha de creación/actualización del repositorio (2026-12-15) y el hecho de que el modelo tenga 0 descargas y 0 likes sugieren que se trata de una publicación reciente o de nicho, sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/fbnetv3_d_ra2_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/fbnetv3_d.ra2_in1k/blob/33f33f6b71b806083da741b5cb0d3474c89d8b54/README.md
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/fbnetv3_d_ra2_in1k
