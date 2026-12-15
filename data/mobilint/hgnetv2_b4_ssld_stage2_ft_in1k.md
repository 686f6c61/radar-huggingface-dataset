# mobilint/hgnetv2_b4_ssld_stage2_ft_in1k

## Resumen

`mobilint/hgnetv2_b4_ssld_stage2_ft_in1k` es un modelo de clasificación de imágenes basado en la arquitectura HGNetV2 (variante B4) publicado por Mobilint. Se trata de una conversión y empaquetado del checkpoint original `timm/hgnetv2_b4.ssld_stage2_ft_in1k` de la librería `pytorch-image-models` (timm), preentrenado con el esquema SSLD (Self-Supervised Learning Distillation) sobre ImageNet-22k y afinado posteriormente sobre ImageNet-1k.

El modelo se distribuye en formato MXQv7, un formato propietario de Mobilint orientado a su toolchain de compilación y despliegue (versión de release check 1.5.1), con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. El artefacto pesa 22.172.765 bytes (aproximadamente 21,1 MiB) y reporta una precisión top-1 de 0,83806 sobre las 50.000 muestras de validación de ImageNet.

Su relevancia es acotada pero concreta: no es un modelo de propósito general ni un LLM, sino un clasificador de imágenes compacto y ya compilado para el runtime de Mobilint, útil para integrar clasificación de imagen en pipelines de inferencia sobre el hardware o toolchain de ese proveedor. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (variante B4), red convolucional de clasificación de imágenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 ya compilado; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), SHA-256 `c1b92fb53671a4d1b191420b4e80cb29486cdbabac526c94229866314e230c46` |
| Tamano del artefacto | 22.172.765 bytes (~21,1 MiB) |
| Tarea | image-classification (ImageNet-1k, 1.000 clases) |
| Libreria | mobilint |
| Modos soportados | `single`, `multi`, `global4`, `global8` |

## Arquitectura y entrenamiento

El modelo deriva de HGNetV2, una familia de redes convolucionales diseñada para ofrecer una buena relación entre precisión y coste computacional, empleada habitualmente como backbone en tareas de visión por computador. La variante B4 corresponde a un escalado intermedio de la familia.

El entrenamiento original, según la model card, se realizó con el esquema SSLD (destilación autosupervisada) sobre ImageNet-22k y posterior afinado sobre ImageNet-1k (`ssld_stage2_ft_in1k`). No se detallan en la información disponible el número de tokens o imágenes vistas, la composición exacta del dataset más allá de las citadas ImageNet-1k e ImageNet-22k, ni si hubo técnicas adicionales de regularización o aumento de datos.

La aportación específica de esta publicación no es arquitectónica, sino de empaquetado: Mobilint convierte el checkpoint de timm a su formato MXQv7 y lo valida con su toolchain (release check 1.5.1, run `20261205T111608Z-f988da5e`, toolchain `2ce0bc8a4676`), registrando una retención de precisión top-1 del 99,85 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia compilada para el runtime de Mobilint (formato MXQv7).
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión generativa (no describe imágenes, solo las clasifica).
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Clasificación de imágenes en producción sobre el toolchain de Mobilint: el artefacto MXQv7 está ya compilado y validado, por lo que puede desplegarse directamente en el runtime de Mobilint sin reconversión, obteniendo etiquetas ImageNet-1k con una precisión top-1 de 0,838.
- Filtrado y moderación de contenido por categoría visual: usar las 1.000 clases de ImageNet para etiquetar lotes de imágenes en pipelines de ingestión y descartar o enrutar según la categoría detectada.
- Etiquetado automático de datasets de imagen: preanotar grandes volúmenes de imágenes con clases ImageNet antes de una revisión humana, aprovechando el tamaño reducido del artefacto (~21 MiB) para procesar en paralelo.
- Backbone de extracción de características: al ser una red HGNetV2, puede emplearse como extractor congelado en tareas downstream (detección, segmentación, búsqueda visual) si el runtime expone las activaciones intermedias.
- Clasificación en dispositivos con recursos limitados: el peso del artefacto y los modos `global4`/`global8` permiten ajustar el esquema de ejecución a hardware con restricciones de memoria o cómputo.
- Validación de pipelines de compilación: el modelo sirve como caso de referencia para verificar que una instalación del toolchain de Mobilint reproduce la precisión top-1 reportada (0,83806) sobre ImageNet val (50.000 muestras).
- Búsqueda visual y recuperación por similitud: combinar las características del backbone con un índice vectorial para recuperar imágenes visualmente parecidas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Protocolo |
|---|---|---|---|
| ImageNet (val, 50.000 muestras) | top-1 accuracy | 0,83806 | `imagenet/imagenet-top1@1` |
| Retención respecto al modelo de referencia | top-1 accuracy | 99,8523 % | release check 1.5.1 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa ~21,1 MiB, por lo que el peso en memoria es muy reducido y el consumo dominante será el de las activaciones intermedias de una red B4.
- GPU recomendadas: no disponible; el formato MXQv7 está orientado al runtime y toolchain de Mobilint, no a GPUs de propósito general.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; no se documenta soporte para CUDA ni para ejecución fuera del runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint con el toolchain release check 1.5.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/hgnetv2_b4_ssld_stage2_ft_in1k` | no disponible | no aplica | top-1 0,83806 en ImageNet val | Apache-2.0 | MXQv7 en Hugging Face |
| `timm/hgnetv2_b4.ssld_stage2_ft_in1k` | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | checkpoint timm en Hugging Face |
| Otras variantes HGNetV2 (B0, B1, B2, B3, B5) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 (timm) | checkpoints timm |

La comparativa se limita al propio linaje HGNetV2 porque la información proporcionada no incluye datos de modelos alternativos de otras familias (ResNet, EfficientNet, ConvNeXt) para contrastar.

## Limitaciones y advertencias

- Es un clasificador de ImageNet-1k: solo predice entre 1.000 clases fijas y no generaliza a categorías fuera de ese conjunto sin reentrenamiento o adaptación.
- Riesgo de alucinación en el sentido de falsos positivos: siempre asigna una de las 1.000 etiquetas, incluso ante imágenes fuera de dominio o ambiguas.
- Sesgos conocidos: no se documentan en la información disponible, pero hereda los sesgos de ImageNet-1k e ImageNet-22k en cuanto a distribución de clases y representación de personas y culturas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte de que la licencia upstream de timm sigue siendo aplicable y que la publicación no concede derechos adicionales; no se registró un análisis de términos de los datasets de entrenamiento.
- Dependencia del runtime: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` están atados al toolchain de Mobilint (release check 1.5.1); fuera de ese entorno no hay garantía de ejecución.
- No hay información sobre latencia, throughput ni requisitos de hardware verificados, lo que dificulta planificar un despliegue en producción sin pruebas propias.
- El modelo no procesa texto ni tiene capacidades generativas, por lo que no debe evaluarse con criterios de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hgnetv2_b4_ssld_stage2_ft_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/hgnetv2_b4.ssld_stage2_ft_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hgnetv2_b4_ssld_stage2_ft_in1k
