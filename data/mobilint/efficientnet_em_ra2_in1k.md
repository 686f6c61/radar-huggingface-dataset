# mobilint/efficientnet_em_ra2_in1k

## Resumen

`efficientnet_em_ra2_in1k` es un modelo de clasificación de imágenes derivado de la familia EfficientNet, concretamente la variante EfficientNet-EM (EfficientNet con «edge» / «medium») con aumento de datos RandAugment2 (`ra2`), entrenada sobre ImageNet-1K. El checkpoint original procede de la librería `timm` (PyTorch Image Models) de Hugging Face, y esta publicación concreta es una redistribución empaquetada por Mobilint en formato ONNX/MXQ para su runtime propietario `aries-rb`.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet con un coste computacional reducido, orientado a despliegue en dispositivos edge. La relevancia de esta ficha radica en que Mobilint publica resultados verificados de su pipeline de compilación y evaluación: 0,79088 de top-1 accuracy sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,78 % respecto al rendimiento de referencia.

No se dispone de información sobre número de parámetros, longitud de contexto (no aplica, es un modelo de visión) ni idiomas soportados en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-EM (CNN, familia EfficientNet con compound scaling) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible (formato empaquetado MXQv7; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX empaquetado por Mobilint); tamaño 9.395.685 bytes |
| Tarea | Clasificación de imágenes (ImageNet-1K, 1.000 clases) |
| Dataset de entrenamiento | ImageNet-1K |
| SHA-256 del artefacto | `900d6b2a42c25f37619d4c02716eec6f4d54534d8a3914771c0cb354650bca01` |

## Arquitectura y entrenamiento

EfficientNet-EM es una red neuronal convolucional de la familia EfficientNet, que aplica «compound scaling» para escalar de forma conjunta profundidad, anchura y resolución de entrada. La variante EM corresponde a un punto de la escala orientado a eficiencia computacional (edge/medium), adecuado para inferencia en hardware con recursos limitados. El sufijo `ra2` indica que el entrenamiento utilizó RandAugment2 como política de aumento de datos, y `in1k` que el conjunto de entrenamiento es ImageNet-1K.

El checkpoint original proviene de `timm/efficientnet_em.ra2_in1k` (repositorio `huggingface/pytorch-image-models`), con licencia de código Apache-2.0 y model card que declara Apache-2.0 para el checkpoint. Mobilint ha reempaquetado los pesos en su formato MXQv7 y ha ejecutado una comprobación de release (versión 1.5.1, run `20261205T111608Z-859d8f55`, toolchain `2ce0bc8a4676`) con esquema de inferencia `all`. No se documentan detalles adicionales sobre hiperparámetros, número de épocas, optimizador ni técnicas de regularización más allá de RandAugment2.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Inferencia optimizada para el runtime `aries-rb` de Mobilint, con modos de ejecución `single`, `multi`, `global4` y `global8`.
- Empaquetado en formato MXQv7 (derivado de ONNX) para despliegue en hardware de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es exclusivamente un clasificador de imágenes.
- No dispone de modo «thinking» ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos edge: el modelo está empaquetado en MXQv7 para el runtime `aries-rb`, lo que permite ejecutar inferencia de clasificación ImageNet en hardware de Mobilint con bajo consumo y latencia reducida.
- Filtrado y moderación de contenido visual: clasificación automática de imágenes entrantes en 1.000 categorías para detectar contenido no deseado en pipelines de subida de usuario.
- Etiquetado automático de catálogos de producto: asignación de categorías ImageNet a imágenes de inventario o e-commerce como paso previo a un clasificador específico de dominio.
- Preprocesado para pipelines de visión: uso del modelo como extractor de características o clasificador base antes de etapas más específicas (detección, segmentación, re-ranking).
- Validación de pipelines de compilación y cuantización: el modelo sirve como referencia para verificar que el toolchain de Mobilint mantiene la precisión (retención del 99,78 % en top-1) tras la conversión a MXQv7.
- Benchmarking de hardware de inferencia: al ser un modelo pequeño (9,4 MB) y con accuracy conocido sobre ImageNet, es útil para medir throughput y latencia de aceleradores en condiciones reproducibles.
- Prototipado de aplicaciones de visión en investigación: punto de partida rápido para experimentos de clasificación con un checkpoint Apache-2.0 y resultados de referencia publicados.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| ImageNet-1K | Top-1 accuracy | 0,79088 | imagenet/val/all-50000 | 50.000 |
| ImageNet-1K | Retención top-1 | 99,7754 % | — | — |

Los resultados proceden de la comprobación de release 1.5.1 de Mobilint (run `20261205T111608Z-859d8f55`, toolchain `2ce0bc8a4676`), con protocolo `imagenet/imagenet-top1@1`. No se han publicado en la información disponible resultados comparativos con otros modelos (top-5, throughput, latencia) ni métricas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El artefacto MXQv7 ocupa 9.395.685 bytes (aproximadamente 9,4 MB), lo que sugiere un modelo muy ligero, pero no se especifica el consumo de memoria en runtime.
- GPU recomendadas: no disponible. El modelo está orientado al runtime `aries-rb` de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU consumer: no disponible. Al estar empaquetado en MXQv7 para `aries-rb`, no se documenta ejecución directa en CUDA, ROCm ni Metal.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes). El checkpoint original de `timm` puede cargarse con PyTorch/timm, pero esta publicación concreta es el artefacto MXQ.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo pertenece a la familia EfficientNet de `timm` (variantes B0-B7, EM, ES), pero no se han publicado en esta ficha métricas de esas alternativas para comparar.

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientnet_em_ra2_in1k (esta ficha) | no disponible | no aplica | 0,79088 | Apache-2.0 | Hugging Face (mobilint) |
| Alternativas EfficientNet de timm | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |
| Otras CNN de clasificación | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre ImageNet-1K hereda los sesgos de etiquetado y representación de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido generativo; el riesgo es de clasificación errónea en clases ambiguas o fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); las etiquetas de salida están en inglés (clases ImageNet).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia. La model card advierte de que la publicación no concede derechos adicionales y que la licencia upstream sigue siendo aplicable.
- Caveat de producción: el artefacto está empaquetado en MXQv7 y depende del runtime `aries-rb` de Mobilint; no es un checkpoint PyTorch estándar. Para uso fuera de ese runtime habría que recurrir al checkpoint original de `timm`.
- No se documentan términos de uso del dataset ImageNet-1K en el onboarding; conviene verificar las condiciones del dataset para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicación reciente o de baja adopción; no hay evidencia de validación comunitaria independiente.

## Enlaces

- Hugging Face (esta publicación): https://huggingface.co/mobilint/efficientnet_em_ra2_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/efficientnet_em.ra2_in1k
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientnet_em_ra2_in1k
