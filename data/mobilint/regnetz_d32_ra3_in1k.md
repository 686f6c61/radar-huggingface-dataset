# mobilint/regnetz_d32_ra3_in1k

## Resumen

`regnetz_d32_ra3_in1k` es un modelo de clasificación de imágenes de la familia RegNetZ, publicado por Mobilint como artefacto compilado en formato MXQv7 para su plataforma Aries-RB. El modelo se deriva del checkpoint `timm/regnetz_d32.ra3_in1k` del repositorio `pytorch-image-models` (timm), entrenado sobre ImageNet-1k y con licencia Apache-2.0.

La relevancia de esta ficha es que no se distribuye el checkpoint original de PyTorch, sino una versión compilada y verificada mediante el proceso de "release check" de Mobilint (versión 1.5.1), con hashes SHA-256 y métricas de evaluación reproducibles sobre las 50.000 muestras de validación de ImageNet. El resultado reportado es una precisión top-1 de 0,83542, con una retención del 99,42 % respecto al modelo de referencia.

El repositorio ocupa 0,2 GB y se publica con el pipeline `image-classification` y la librería `mobilint`. Se trata, por tanto, de un artefacto orientado a despliegue en hardware o runtime específico de Mobilint, no de un modelo para fine-tuning genérico en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetZ (familia RegNet, red convolucional con diseño de espacio de diseño parametrizado); variante d32 con entrenamiento RA3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado de Mobilint); el checkpoint upstream de timm está en formato PyTorch |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RegNetZ, una variante de las redes RegNet caracterizadas por un espacio de diseño de arquitectura parametrizado que permite escalar sistemáticamente ancho, profundidad y resolución. La variante `d32` indica una configuración concreta dentro de ese espacio de diseño, y el sufijo `ra3` corresponde al esquema de entrenamiento con RandAugment (política de aumento de datos automática) empleado en timm para los modelos preentrenados en ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k, según declara la model card upstream. No se dispone de información detallada sobre el número de épocas, la composición exacta del dataset, el uso de técnicas de regularización adicionales ni de ajuste fino con RLHF o DPO (no aplicable en clasificación de imágenes). La innovación destacable de esta publicación no está en la arquitectura, sino en el proceso de compilación y verificación: el artefacto MXQv7 se somete a un "release check" con modos de ejecución soportados (`single`, `multi`, `global4`, `global8`), hash SHA-256 verificable y evaluación reproducible sobre ImageNet.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias) si el runtime lo permite, aunque no se documenta explícitamente.
- Ejecución en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint, orientados a distintos esquemas de paralelismo o agregación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente discriminativo de visión.
- No tiene capacidades multilingües ni de procesamiento de lenguaje.
- No dispone de modo "thinking" ni de capacidades de audio o vídeo documentadas.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado para el runtime Aries-RB, por lo que se usaría directamente en despliegues con esa plataforma para etiquetar imágenes en 1.000 categorías con una precisión top-1 del 83,5 %.
- Filtrado y moderación de contenido visual: como clasificador genérico de ImageNet, puede emplearse como primera etapa para descartar o etiquetar imágenes en pipelines de moderación, aunque requeriría fine-tuning para categorías específicas de contenido.
- Etiquetado automático de datasets: el modelo puede preetiquetar grandes volúmenes de imágenes con las clases de ImageNet para acelerar la curación de datos antes de una revisión humana.
- Extracción de características para búsqueda visual: si el runtime expone las activaciones de la penúltima capa, el modelo serviría como backbone para indexar imágenes y construir búsqueda por similitud.
- Clasificación en dispositivos de borde: al tratarse de un artefacto compilado y de tamaño reducido (0,2 GB en el repositorio), es adecuado para inferencia en dispositivos con recursos limitados que ejecuten el runtime de Mobilint.
- Validación de pipelines de compilación: el modelo se publica como referencia verificada (hash, métricas, modos soportados), por lo que puede usarse como caso de prueba para validar toolchains de compilación o comparar la retención de precisión tras la compilación (99,42 % reportado).
- Benchmark de hardware: con una precisión top-1 conocida y un conjunto de evaluación fijo (ImageNet val, 50.000 muestras), sirve para medir latencia y throughput de la plataforma Aries-RB en una carga estándar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (validación, 50.000 muestras) |
| Top-1 accuracy | 0,83542 |
| Retención top-1 respecto al modelo de referencia | 99,41688880426506 % |
| Protocolo | imagenet/imagenet-top1@1 |
| Release check | 1.5.1, run `20261205T111608Z-aa11a9f3` |
| Toolchain hash | `2ce0bc8a4676` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 197.174.532 bytes (aproximadamente 188 MiB), pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está orientado a la plataforma Aries-RB de Mobilint, no a GPU genéricas.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090, A100, H100 ni otras GPU convencionales.
- Opciones de despliegue: runtime de Mobilint (librería `mobilint`, plataforma Aries-RB) con modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnetz_d32_ra3_in1k | no disponible | no aplica | Top-1 0,83542 en ImageNet val | Apache-2.0 | Artefacto MXQv7 para Mobilint |
| timm/regnetz_d32.ra3_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Checkpoint PyTorch en Hugging Face |
| Otras variantes RegNetZ de timm | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Checkpoints PyTorch en Hugging Face |

La comparativa se limita al modelo upstream de timm, del que deriva directamente. No se dispone de datos de benchmarks de alternativas como ResNet, EfficientNet o ConvNeXt en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- El artefacto está compilado en formato MXQv7 y depende del runtime de Mobilint; no es un checkpoint PyTorch estándar y no puede cargarse directamente con `timm` o `torchvision`.
- Solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo de propósito general ni admite prompts en lenguaje natural.
- No se documentan sesgos específicos, pero como modelo entrenado en ImageNet hereda los sesgos de etiquetado y distribución de ese dataset.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas o poco calibradas fuera de la distribución de ImageNet.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no otorga derechos adicionales sobre el código upstream de timm y que los términos del dataset de entrenamiento (ImageNet-1k) no fueron verificados en el onboarding.
- No se dispone de información sobre calibración, robustez ante perturbaciones ni rendimiento en dominios distintos de ImageNet.
- El número de descargas y likes es 0 en el momento de la consulta, lo que indica que el artefacto es reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetz_d32_ra3_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/regnetz_d32.ra3_in1k/blob/1da791f74cff312c8b1cf5652de483379d04c093/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetz_d32_ra3_in1k
