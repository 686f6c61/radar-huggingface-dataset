# mobilint/coatnet_bn_0_rw_224_sw_in1k

## Resumen

`coatnet_bn_0_rw_224_sw_in1k` es una conversión del modelo CoAtNet original de la librería `timm` (PyTorch Image Models) al formato MXQv7 de Mobilint, pensada para su despliegue en el acelerador Aries-RB de ese fabricante. CoAtNet combina bloques de convolución y de atención (atención relativa por ventanas) para clasificación de imágenes, y esta variante corresponde al checkpoint entrenado en ImageNet-1k con resolución de 224x224, normalización BatchNorm y atención relativa por ventanas (`rw_224_sw`).

El modelo no es una nueva arquitectura ni un entrenamiento propio de Mobilint: es un artefacto derivado del checkpoint público de `timm`, reempaquetado para el runtime de Mobilint y validado con un release check que reporta una precisión top-1 de 0,82124 sobre las 50 000 imágenes de validación de ImageNet (retención del 99,67 % respecto al modelo de referencia). El repositorio de Hugging Face ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para quien necesite ejecutar un clasificador de imágenes con precisión cercana al estado del arte de 2020-2021 en hardware Aries-RB, con pesos verificables por SHA-256 y modos de ejecución definidos (`single`, `multi`, `global4`, `global8`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CoAtNet (híbrido convolución + atención con atención relativa por ventanas) |
| Parametros totales | no disponible (el artefacto MXQ ocupa 42 559 587 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (formato propietario MXQv7; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 (código de `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (artefacto principal), con etiqueta `onnx` en los metadatos del repositorio |

## Arquitectura y entrenamiento

CoAtNet es una arquitectura híbrida que apila etapas de convolución (bloques MBConv con normalización BatchNorm) seguidas de etapas de atención con atención relativa por ventanas, de forma que las primeras capas explotan la localidad inductiva de las convoluciones y las últimas capturan dependencias globales mediante atención. La variante `bn_0_rw_224_sw_in1k` usa BatchNorm, atención relativa (`rw`), entrada de 224x224 y pesos preentrenados en ImageNet-1k; el sufijo `sw` indica que el checkpoint procede del espacio de nombres `sw_in1k` de `timm` (pesos portados desde el entrenamiento original en JAX/Flax).

No se documenta en la información disponible el número de tokens, el esquema de aumento de datos, ni si hubo fases de ajuste fino posteriores. Tampoco se describe ninguna innovación técnica añadida por Mobilint más allá del reempaquetado al formato MXQv7 y la compilación con `inference_scheme: all`, que habilita los modos de ejecución `single`, `multi`, `global4` y `global8` sobre el acelerador Aries-RB.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k a resolución 224x224.
- Extracción de características visuales intermedias (el backbone CoAtNet es reutilizable para tareas downstream, aunque este artefacto se publica solo como clasificador).
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución en el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- No soporta generación de texto, tool calling, razonamiento multi-paso, agentes, visión generativa, audio ni capacidades multilingües.

## Casos de uso

- Clasificación masiva de imágenes en servidores con acelerador Aries-RB: el modelo procesa lotes de imágenes de 224x224 con una precisión top-1 de 0,82124 en ImageNet, adecuada para etiquetado automático de catálogos o moderación de contenido en entornos donde ya se dispone de hardware Mobilint.
- Filtrado previo en pipelines de visión: usar el clasificador como primera etapa para descartar o enrutar imágenes antes de modelos más costosos (detección, segmentación, OCR), aprovechando su coste computacional reducido frente a modelos generativos.
- Validación de despliegue y benchmarking de hardware: el artefacto incluye SHA-256, run ID y configuración de release check, por lo que sirve para verificar que una instalación de Aries-RB y su toolchain reproducen la precisión esperada.
- Investigación en eficiencia de modelos híbridos: CoAtNet es una referencia habitual para estudiar el compromiso entre convoluciones y atención; esta versión permite medir latencia y precisión en hardware específico sin reentrenar.
- Clasificación de imágenes médicas o industriales tras ajuste fino: aunque el checkpoint está entrenado en ImageNet, el backbone puede adaptarse a dominios concretos si el flujo de trabajo de Mobilint permite recompilar el modelo ajustado al formato MXQ.
- Control de calidad en líneas de producción: clasificación de defectos o categorías de producto en tiempo casi real sobre imágenes de 224x224, siempre que la precisión top-1 de ImageNet sea representativa del dominio objetivo.
- Demo educativa de despliegue de modelos de visión en hardware especializado: el repositorio incluye la configuración JSON completa del release check, lo que facilita reproducir el flujo de compilación y evaluación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,82124 | 50 000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-d5307801`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 99,67 % | — | Respecto al checkpoint de referencia |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 42 559 587 bytes (aproximadamente 40,6 MiB), pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: el modelo está orientado al acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU convencionales (A100, H100, RTX 4090) ni con CUDA.
- Cabe en consumer GPU: no disponible; la etiqueta `onnx` sugiere que podría existir una ruta ONNX, pero no se detalla en la información proporcionada.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coatnet_bn_0_rw_224_sw_in1k (este) | no disponible | Imagen 224x224 | Top-1 0,82124 en ImageNet-1k (50 000 muestras) | Apache-2.0 | Hugging Face (mobilint), formato MXQv7 |
| timm/coatnet_bn_0_rw_224.sw_in1k | no disponible | Imagen 224x224 | No disponible en la información proporcionada | Apache-2.0 (model card) | Hugging Face (timm), pesos PyTorch |
| Otras variantes CoAtNet de timm | no disponible | Imagen 224x224 | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes para comparar con alternativas de otras familias (ViT, ConvNeXt, EfficientNet) en las mismas condiciones de hardware y evaluación.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en ImageNet-1k; su precisión fuera de ese dominio (imágenes médicas, industriales, satelitales) no está garantizada y requeriría ajuste fino.
- No se documentan sesgos específicos, pero los sesgos heredados de ImageNet-1k (clases desbalanceadas, sesgos geográficos y culturales en las anotaciones) son aplicables.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que la licencia upstream de `timm` sigue siendo aplicable y que la publicación no concede derechos adicionales; los términos del conjunto de datos ImageNet-1k no se registraron en el onboarding.
- El formato MXQv7 es propietario de Mobilint; la portabilidad a otros runtimes no está documentada.
- El repositorio no registra descargas ni likes, y el tamaño reportado es 0,0 GB, lo que sugiere un artefacto de nicho con soporte limitado de la comunidad.
- No se documentan requisitos de memoria, latencia ni compatibilidad con GPU convencionales, lo que dificulta planificar despliegues fuera de Aries-RB.
- La fecha de creación y actualización del repositorio (2026-12-15) es posterior a la fecha de la consulta; conviene verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/coatnet_bn_0_rw_224_sw_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/coatnet_bn_0_rw_224.sw_in1k/blob/aec4c668375cdd6fbb374c7f218121301c7427a4/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/coatnet_bn_0_rw_224_sw_in1k
