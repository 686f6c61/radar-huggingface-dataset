# mobilint/resnet26_bt_in1k

## Resumen

`mobilint/resnet26_bt_in1k` es una conversión y publicación del checkpoint ResNet-26 con "bag of tricks" (bt) entrenado sobre ImageNet-1k, originalmente distribuido por el proyecto `timm` (PyTorch Image Models) de Hugging Face. Mobilint lo republica en su formato propietario MXQ (MXQv7) junto con una carpeta `aries-rb/` destinada a su toolchain de compilación y despliegue para aceleradores ARIES-RB.

No es un modelo generativo ni de lenguaje: se trata de un clasificador de imágenes convolucional puro, pensado para ejecutarse en hardware de inferencia de borde (edge AI). Su relevancia radica en que proporciona un artefacto ya compilado y verificado (release check 1.5.1) con métricas reproducibles sobre el conjunto de validación completo de ImageNet (50 000 muestras), lo que facilita la integración en pipelines de visión por computador sin necesidad de reentrenar ni reconvertir.

El modelo alcanza un 76,226 % de top-1 accuracy sobre ImageNet val, con una retención del 99,77 % respecto al checkpoint de referencia, lo que indica una pérdida mínima de precisión tras la cuantización/compilación al formato MXQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-26 (CNN residual, variante "bag of tricks" de timm) |
| Parametros totales | no disponible (tamaño del artefacto MXQ: 16 709 678 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | formato MXQv7; modos soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQ (MXQv7); origen ONNX/timm |
| Entrada | imagen RGB (clasificación ImageNet-1k, 1000 clases) |
| Dataset de entrenamiento | ImageNet-1k |
| SHA-256 del artefacto | `3f75655a2da2514c5c3919e2b313d754fff01e467f729c8524d95ad122193b8d` |

## Arquitectura y entrenamiento

La arquitectura subyacente es una ResNet de 26 capas en la variante "bag of tricks" (`resnet26.bt_in1k`) de `timm`, que incorpora mejoras de entrenamiento respecto a la ResNet clásica (ajustes en inicialización, regularización y schedule de datos). El checkpoint original fue entrenado sobre ImageNet-1k con 1000 clases.

Mobilint no ha reentrenado el modelo: ha tomado el checkpoint público de `timm` (commit `76ee10a47c8d677cfce096a8ff2c813d0c29b739`) y lo ha compilado al formato MXQv7 mediante su toolchain (hash `2ce0bc8a4676`), generando el artefacto `aries-rb/` con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. La verificación de release (release 1.5.1, run `20261205T111608Z-3ab8283e`) reporta una retención de top-1 accuracy del 99,77 % frente al modelo de referencia, lo que cuantifica la degradación introducida por la conversión.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Inferencia optimizada para aceleradores ARIES-RB de Mobilint mediante el formato MXQv7.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o reparto de carga en el acelerador.
- Extracción de características intermedias (comportamiento estándar de una ResNet, aunque no documentado explícitamente en la model card).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo "thinking", visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware de borde: el artefacto MXQv7 está compilado para ARIES-RB, por lo que puede desplegarse directamente en dispositivos con ese acelerador para tareas de etiquetado de imágenes con baja latencia.
- Filtrado y moderación de contenido visual: con 1000 clases ImageNet y un top-1 del 76,2 %, es adecuado como primera etapa de cribado en pipelines de moderación o catalogación automática.
- Indexación y etiquetado automático de catálogos de imágenes: integrable en sistemas de gestión de activos digitales (DAM) para asignar categorías ImageNet a grandes volúmenes de imágenes.
- Validación de pipelines de compilación: al incluir métricas reproducibles (release check 1.5.1, SHA-256 y hashes de anotaciones), sirve como modelo de referencia para verificar que el toolchain de Mobilint produce artefactos correctos.
- Benchmarking de aceleradores: útil para medir throughput y precisión de ARIES-RB en una carga de clasificación estándar y bien documentada.
- Prototipado de sistemas de visión en robótica o IoT industrial: clasificación de escenas u objetos en dispositivos con recursos limitados donde no cabe un modelo de mayor tamaño.
- Investigación en cuantización y compilación: la comparación entre los modos `single`, `multi`, `global4` y `global8` permite estudiar el compromiso entre precisión y rendimiento en el acelerador.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| Top-1 accuracy (ImageNet val) | 0,76226 (76,226 %) | `imagenet/imagenet-top1@1`, 50 000 muestras |
| Retención de top-1 vs. referencia | 99,7749 % | release check 1.5.1 |
| Tamaño del artefacto | 16 709 678 bytes | MXQv7 |

No se han publicado resultados de latencia, throughput ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- El artefacto está compilado para el acelerador ARIES-RB de Mobilint; no se documenta ejecución en GPU convencionales (NVIDIA/AMD) ni en CPU.
- VRAM estimada: no disponible. El tamaño del artefacto MXQ es de ~16,7 MB, lo que sugiere un consumo de memoria muy reducido, pero no se especifica el requisito exacto en el acelerador.
- GPU recomendadas: no aplica; el destino es ARIES-RB. No se indica compatibilidad con A100, H100, RTX 4090 ni similares.
- Opciones de despliegue: toolchain de Mobilint (`mobilint` library, formato MXQv7). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet26_bt_in1k | no disponible (~16,7 MB MXQ) | no aplica | 76,226 % | Apache-2.0 | Hugging Face (formato MXQ) |
| timm/resnet26.bt_in1k | no disponible | no aplica | no disponible en esta ficha (referencia upstream) | Apache-2.0 | Hugging Face (PyTorch) |
| Otras ResNet de timm (p. ej. resnet50) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint upstream de `timm`, del que deriva directamente. No se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1000 clases ImageNet; no sirve para tareas de lenguaje, generación ni visión abierta (vocabulario cerrado).
- La precisión top-1 del 76,2 % es moderada: puede confundir clases visualmente similares y no es adecuada para aplicaciones que exijan alta exactitud sin una etapa de verificación posterior.
- El artefacto está atado al acelerador ARIES-RB y al toolchain de Mobilint; no es portable a GPU/CPU sin reconvertir desde el checkpoint original de `timm`.
- La licencia Apache-2.0 cubre el código de `timm` y el checkpoint, pero la model card advierte de que no se registraron términos específicos del dataset de entrenamiento (ImageNet-1k); conviene revisar las condiciones de uso de ImageNet para uso comercial.
- No se documentan sesgos específicos, pero al estar entrenado solo con ImageNet-1k hereda los sesgos de dicho dataset (predominio de categorías occidentales, clases desbalanceadas).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de distribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No se especifican requisitos de memoria ni latencia, lo que dificulta dimensionar despliegues en producción sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet26_bt_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/resnet26.bt_in1k/tree/76ee10a47c8d677cfce096a8ff2c813d0c29b739
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet26_bt_in1k
