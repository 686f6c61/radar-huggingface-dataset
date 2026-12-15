# mobilint/regnetv_064_ra3_in1k

## Resumen

`mobilint/regnetv_064_ra3_in1k` es una conversión y publicación del checkpoint `timm/regnetv_064.ra3_in1k`, un clasificador de imágenes de la familia RegNetV (variante de RegNet con atención de canal) entrenado sobre ImageNet-1k. Lo publica Mobilint, que lo redistribuye en su formato propietario MXQv7 (MXQ) junto con metadatos de verificación de release, pensado para su despliegue en el acelerador de inferencia Aries-RB de la compañía. No es un modelo nuevo: es un artefacto de compilación/empaquetado de un checkpoint de `timm` con licencia Apache-2.0.

El interés práctico es acotado pero claro: ofrece un clasificador de 1000 clases con 83,57 % de top-1 en el conjunto de validación de ImageNet (50.000 muestras), empaquetado en unos 109 MB (MXQv7) y validado con una retención del 99,81 % frente al modelo de referencia. Es relevante para quien necesite un backbone de clasificación ligero y ya compilado para el stack de Mobilint (modos `single`, `multi`, `global4`, `global8`), no para quien busque un modelo multimodal o generativo.

Conviene señalar que el repositorio no incluye pesos en safetensors ni GGUF, y que la model card no documenta detalles de arquitectura, número de parámetros ni receta de entrenamiento más allá de "imagenet-1k".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RegNetV (variante RegNet con atención de canal, según la nomenclatura `regnetv` de `timm`); detalles de capas no disponibles en la información proporcionada |
| Parámetros totales | No disponible (el tamaño del artefacto MXQ es de 109.190.138 bytes, ~109 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantización | No disponible; el artefacto publicado está en formato MXQv7 y no se documentan niveles de cuantización |
| Idiomas soportados | No aplica (clasificación de imágenes en 1000 clases de ImageNet-1k) |
| Licencia | Apache-2.0 (código `timm` Apache-2.0; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (MXQ), 109.190.138 bytes; SHA-256 `d4dfc855849c5013f653e0e809effa02d92777a25f180142a378fddd77b71ace` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RegNetV de `timm` (PyTorch Image Models), una variante de RegNet que incorpora atención de canal en los bloques. La información disponible no detalla el número de etapas, anchos, profundidad, tamaño de entrada ni mecanismo de atención concreto; tampoco se documenta el número de tokens de entrenamiento, la composición del dataset (más allá de "imagenet-1k") ni si hubo técnicas de ajuste fino, destilación o regularización específicas. La variante `ra3` en el nombre indica el uso de RandAugment en la receta de entrenamiento de `timm`, aunque los hiperparámetros exactos no se reproducen en la ficha.

La contribución de Mobilint no es arquitectónica sino de empaquetado y verificación: compila el checkpoint a su formato MXQv7 para el acelerador Aries-RB, con modos de ejecución soportados `single`, `multi`, `global4` y `global8`, y publica el resultado de su "release check" 1.5.1 (run `20261205T111608Z-8463470b`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet. El JSON de la model card incluye hashes de anotaciones y de lista de muestras para trazabilidad de la evaluación, además de un campo `compile.inference_scheme: "all"`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (protocolo `imagenet/imagenet-top1@1`).
- Inferencia en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Ejecución orientada al acelerador Aries-RB de Mobilint (formato MXQv7).
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador puro.
- No se documentan capacidades de detección, segmentación ni extracción de embeddings, aunque el backbone podría reutilizarse para tareas derivadas (no verificado en la información disponible).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado para el acelerador Aries-RB, por lo que se puede desplegar directamente en ese stack sin conversión adicional, con 83,57 % de top-1 en ImageNet como referencia de calidad.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en las 1.000 categorías de ImageNet para descartar o etiquetar contenido antes de almacenarlo o publicarlo, aprovechando el tamaño reducido (~109 MB) del artefacto.
- Etiquetado automático de catálogos de producto: asignar categorías gruesas (animales, vehículos, objetos cotidianos) a imágenes de inventario en pipelines de e-commerce, donde las clases de ImageNet cubren muchas categorías de producto.
- Preprocesado en pipelines de visión: usar el modelo como primer filtro para decidir si una imagen requiere un modelo más pesado (detección, OCR, segmentación), reduciendo el coste computacional en el resto del pipeline.
- Benchmarking y validación de toolchains: el repositorio incluye un protocolo de release check con hashes de datos y una métrica de retención (99,81 %), útil como caso de prueba reproducible para verificar que una compilación o cuantización no degrada la precisión.
- Investigación en eficiencia de modelos: como punto de partida para estudiar el compromiso precisión/tamaño en la familia RegNetV, comparando el checkpoint original de `timm` con la versión MXQv7 publicada.
- Clasificación en dispositivos de borde con el runtime de Mobilint: si el acelerador Aries-RB se integra en equipos de borde, el modelo cabe en ~109 MB y ofrece una precisión de referencia de 83,57 % top-1 sin necesidad de reentrenamiento.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,83568 (83,57 %) | Release check 1.5.1, run `20261205T111608Z-8463470b`, toolchain `2ce0bc8a4676` |
| Retención frente al modelo de referencia | Top-1 accuracy retention | 99,8137 % | Campo `retention_percent` del JSON de la model card |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto pesa ~109 MB, por lo que el requisito de memoria sería del orden de cientos de MB, pero no se documenta.
- GPU recomendadas: el artefacto está compilado para el acelerador Aries-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CPU.
- ¿Cabe en GPU de consumo? No disponible: no se especifica si el formato MXQv7 es ejecutable en GPUs de consumo; el formato y la librería (`mobilint`) apuntan a hardware específico.
- Opciones de despliegue: runtime de Mobilint con soporte para MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son stacks de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/regnetv_064_ra3_in1k` | No disponible (~109 MB en MXQv7) | Imagen (resolución no disponible) | 83,57 % top-1 en ImageNet-1k | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/regnetv_064.ra3_in1k` | No disponible en la información | Imagen | Punto de referencia del que deriva (retención 99,81 %) | Apache-2.0 | Hugging Face (checkpoint `timm`) |
| Otras variantes RegNet de `timm` (p. ej. `regnetx`, `regnety`) | No disponible en la información | Imagen | No disponible en la información | Apache-2.0 | Hugging Face |

La única comparación directa documentada es con el checkpoint original de `timm`, del que este artefacto es una conversión a MXQv7 con una retención del 99,81 % en top-1. No se dispone de datos para comparar con ResNet, EfficientNet u otras familias.

## Limitaciones y advertencias

- Es un clasificador de 1.000 clases de ImageNet: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí hay riesgo de clasificación errónea fuera de la distribución de ImageNet; el 16,4 % de error top-1 en validación es la referencia.
- Sesgos conocidos: los derivados del dataset ImageNet-1k (sesgos de representación por clase, geográficos y culturales); la model card no documenta un análisis de sesgos.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantía; la model card indica que la licencia upstream de `timm` sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registraron términos específicos del dataset en el onboarding.
- Caveat para producción: el formato MXQv7 y la librería `mobilint` implican dependencia del runtime y del hardware Aries-RB; no hay evidencia en la información disponible de que los pesos puedan cargarse en PyTorch, ONNX Runtime o TensorRT sin herramientas de conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creación/actualización (diciembre de 2026) son posteriores a la fecha habitual de referencia: conviene verificar la vigencia y el soporte del toolchain antes de adoptarlo.
- No se documenta el tamaño de entrada esperado (resolución, normalización) ni el preprocesado; habría que consultar la configuración de `timm` para `regnetv_064.ra3_in1k`.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetv_064_ra3_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/regnetv_064.ra3_in1k/tree/804163d8b85a23709590cc470866571c5cef5305
- README upstream: https://huggingface.co/timm/regnetv_064.ra3_in1k/blob/804163d8b85a23709590cc470866571c5cef5305/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm` (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetv_064_ra3_in1k
