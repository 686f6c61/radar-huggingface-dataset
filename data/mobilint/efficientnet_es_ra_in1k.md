# mobilint/efficientnet_es_ra_in1k

## Resumen

`efficientnet_es_ra_in1k` es un modelo de clasificación de imágenes publicado por Mobilint en formato ONNX/MXQ, derivado del checkpoint `timm/efficientnet_es.ra_in1k` de la biblioteca PyTorch Image Models (timm). Se trata de una EfficientNet de escala "ES" (la variante más pequeña de la familia EfficientNetV2/EfficientNet reescalada), entrenada con la receta `ra_in1k` (RandAugment + entrenamiento en ImageNet-1k) y adaptada por Mobilint para su toolchain de despliegue y su runtime `aries-rb`.

El modelo resuelve el problema de clasificación de imágenes en 1.000 clases de ImageNet con un coste computacional muy bajo, lo que lo hace adecuado para inferencia en dispositivos con recursos limitados (edge, NPU, CPU). La publicación incluye una verificación de release con precisión top-1 de 0,77932 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,80 % respecto al checkpoint original.

Es relevante ahora porque Mobilint está publicando de forma sistemática checkpoints compilados y verificados (formato MXQv7, con modos de ejecución `single`, `multi`, `global4` y `global8`) para su stack de inferencia, lo que facilita la reproducibilidad y el despliegue en hardware propio sin necesidad de recompilar desde PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet (escala ES), CNN con bloques MBConv y atención por squeeze-and-excitation |
| Parametros totales | no disponible (el artefacto MXQ ocupa 7.251.002 bytes, ~7,25 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; no se detallan bits) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ, runtime `aries-rb`); checkpoint original en timm (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura EfficientNet en su escala "ES", una red convolucional compuesta por bloques MBConv (inverted residual con convoluciones separables en profundidad) y módulos de squeeze-and-excitation. La receta de entrenamiento `ra_in1k` de timm aplica RandAugment y otras técnicas de aumento de datos sobre ImageNet-1k (1.000 clases, conjunto de entrenamiento estándar). No se dispone de información sobre el número exacto de tokens o épocas, ni sobre si se empleó destilación o ajuste fino adicional en la publicación de Mobilint.

La innovación destacable de esta publicación no está en la arquitectura (que es la estándar de timm) sino en el proceso de compilación y verificación: Mobilint compila el checkpoint a su formato MXQv7 y lo evalúa con su toolchain (release 1.5.1, run `20261205T111608Z-b66a4c8b`, toolchain hash `2ce0bc8a4676`), reportando una retención de precisión del 99,80 % respecto al modelo original. El artefacto soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o agrupación de inferencia en el runtime `aries-rb`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 de 0,77932 sobre 50.000 muestras de validación).
- Inferencia optimizada para el runtime `aries-rb` de Mobilint, con modos `single`, `multi`, `global4` y `global8`.
- Ejecución en formato MXQv7, pensado para despliegue en hardware de Mobilint (NPU/aceleradores) y entornos con recursos limitados.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión generativa; la "visión" se limita a la codificación de la imagen para clasificación.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el modelo, con ~7,25 MB de artefacto, cabe en memoria de sistemas embebidos y permite etiquetar imágenes localmente sin conexión, usando el modo `single` del runtime `aries-rb`.
- Filtrado y moderación de contenido visual: se puede usar como primera etapa para detectar categorías de ImageNet en pipelines de moderación, descartando imágenes irrelevantes antes de modelos más costosos.
- Organización automática de galerías y archivos fotográficos: clasificación de lotes de imágenes en las 1.000 clases de ImageNet para etiquetado y búsqueda posterior.
- Preprocesado en pipelines de visión por computador: como extractor de etiquetas previo a etapas de detección o segmentación, aprovechando su bajo coste computacional.
- Control de calidad en líneas de producción industrial: clasificación de piezas o productos en categorías predefinidas (si se ajusta el modelo o se mapean las clases de ImageNet a categorías de interés).
- Benchmarking y validación de hardware: el modelo sirve como referencia reproducible (con SHA-256 y protocolo de evaluación documentados) para medir el rendimiento de aceleradores y comparar modos de ejecución (`single` frente a `multi`, `global4`, `global8`).
- Investigación en eficiencia de modelos: punto de partida para estudios de compresión, cuantización o destilación sobre una arquitectura CNN pequeña con precisión conocida.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,77932 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-b66a4c8b` |
| ImageNet-1k | retención top-1 | 99,80 % | — | Respecto al checkpoint original de timm |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el artefacto MXQ ocupa 7,25 MB, por lo que el modelo es muy ligero y previsiblemente cabe en memorias de pocos cientos de MB, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; el formato MXQv7 y el runtime `aries-rb` están orientados al hardware de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con formatos MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_es_ra_in1k (Mobilint) | no disponible (~7,25 MB en MXQ) | imagen (resolución no especificada) | top-1 0,77932 en ImageNet-1k | apache-2.0 | Hugging Face (mobilint) |
| timm/efficientnet_es.ra_in1k | no disponible | imagen | checkpoint original (referencia de retención 99,80 %) | apache-2.0 | Hugging Face (timm) |
| Otras EfficientNet de escala ES/B0 | no disponible | imagen | no disponible en esta ficha | apache-2.0 (timm) | Hugging Face (timm) |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas concretas (por ejemplo, EfficientNet-B0 o MobileNetV3); se indica "no disponible" en esos campos.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de etiquetado y de representación de dicho conjunto; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución; la precisión top-1 es del 77,9 %, con un 22,1 % de errores top-1.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); no se documenta el rango de resoluciones de entrada soportadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; la model card indica que la licencia upstream de timm sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registraron términos específicos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- Caveats para producción: el formato MXQv7 y el runtime `aries-rb` son específicos de Mobilint; la portabilidad a otros stacks no está documentada. El artefacto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción. La fecha de creación (2026-12-15) indica una publicación reciente. El SHA-256 del artefacto es `99b6cccc9a9a1cd02f33074ae42a8908e09c3522d81d0cb6df6a697e68340f8c`.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientnet_es_ra_in1k
- Checkpoint original en timm: https://huggingface.co/timm/efficientnet_es.ra_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_es_ra_in1k
