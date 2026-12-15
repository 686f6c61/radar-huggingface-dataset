# mobilint/resnet51q_ra2_in1k

## Resumen

`resnet51q_ra2_in1k` es una conversión del checkpoint `resnet51q.ra2_in1k` del repositorio `pytorch-image-models` (timm) de Hugging Face, publicada por Mobilint en formato MXQv7 para su despliegue sobre aceleradores Aries-RB. Se trata de un modelo de clasificación de imágenes basado en una variante ResNet-51Q con receta de entrenamiento RandAugment2 sobre ImageNet-1k, empaquetado y verificado con el toolchain de Mobilint (release check 1.5.1).

El modelo no es una arquitectura nueva: es un artefacto de despliegue que reproduce el comportamiento del checkpoint original de timm con precisión top-1 de 0,82068 sobre las 50 000 imágenes de validación de ImageNet, lo que supone una retención del 99,65 % respecto al modelo de referencia. Su relevancia radica en que permite ejecutar un backbone de visión consolidado en hardware de borde de Mobilint con modos de compilación específicos (`single`, `multi`, `global4`, `global8`), algo poco habitual en el ecosistema abierto.

La licencia declarada es Apache-2.0, heredada del checkpoint de timm, y los pesos ocupan aproximadamente 45 MB (44 965 603 bytes). No dispone de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-51Q (variante ResNet con receta RandAugment2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint) |
| Idiomas soportados | no disponible (modelo de visión, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (empaquetado para Aries-RB); checkpoint original en timm |
| Tamano del artefacto | 44 965 603 bytes (~45 MB) |
| Modos de compilacion soportados | single, multi, global4, global8 |
| SHA-256 | 08426e5593e2350544e36cd3899b86cef1efa11dadce9018f35c15ee32fec5c0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-51Q, una variante de la familia ResNet implementada en `pytorch-image-models` (timm) que emplea bloques residuales con configuración de canales y profundidad ajustadas respecto a ResNet-50 estándar. La receta `ra2` corresponde a RandAugment2, un esquema de aumento de datos automático aplicado durante el entrenamiento. El dataset de entrenamiento declarado en la model card es ImageNet-1k.

No se dispone de información sobre el número exacto de tokens o épocas, la composición detallada del dataset, ni sobre si se aplicó RLHF, DPO u otras técnicas de alineación (no aplicables en un clasificador de imágenes). La innovación destacable de esta publicación no está en la arquitectura, sino en el proceso de conversión a MXQv7 y la verificación de retención de precisión tras la compilación con el toolchain de Mobilint (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-4c8030c6`).

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k.
- Inferencia en aceleradores Aries-RB de Mobilint mediante el formato MXQv7.
- Cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) que permiten ajustar el esquema de ejecución según el hardware disponible.
- Precisión top-1 verificada de 0,82068 sobre el conjunto de validación completo de ImageNet (50 000 muestras).
- No soporta tool calling, function calling ni agentes.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de capacidades de visión más allá de la clasificación (no hay detección, segmentación ni generación).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware de borde: el modelo se integra en pipelines de inferencia en dispositivos Aries-RB de Mobilint, clasificando imágenes en las 1 000 clases de ImageNet con un artefacto de 45 MB y modos de compilación adaptables al presupuesto de cómputo.
- Filtrado y moderación de contenido visual: como clasificador genérico de ImageNet puede usarse como primera etapa para etiquetar imágenes entrantes y derivar reglas de moderación o enrutamiento hacia modelos más especializados.
- Etiquetado automático de datasets: el modelo permite pre-anotar grandes volúmenes de imágenes con clases de ImageNet antes de una revisión humana, reduciendo el coste de curación de datos.
- Prototipado de pipelines de visión en edge: por su tamaño reducido y su licencia Apache-2.0, es adecuado para validar flujos de captura, preprocesado y clasificación en dispositivos con recursos limitados.
- Benchmarking de aceleradores: al publicarse con precisión top-1 y retención documentadas, sirve como referencia para medir la fidelidad de compilación del toolchain de Mobilint frente al checkpoint original de timm.
- Evaluación comparativa de backbones: puede emplearse como línea base ResNet en estudios que comparen arquitecturas de clasificación sobre ImageNet-1k, dado que su precisión está verificada y su licencia es permisiva.

## Benchmarks y rendimiento

| Benchmark | Conjunto | Metrica | Resultado |
|---|---|---|---|
| ImageNet-1k | val, 50 000 muestras | Top-1 accuracy | 0,82068 |
| Retencion tras compilacion | ImageNet-1k | Top-1 retention | 99,64787877316108 % |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto pesa 44 965 603 bytes (~45 MB), por lo que el requisito de memoria es bajo en cualquier acelerador.
- GPU recomendadas: el modelo está empaquetado para aceleradores Aries-RB de Mobilint; no se documentan GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: librería `mobilint` con formato MXQv7 y modos `single`, `multi`, `global4`, `global8`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet51q_ra2_in1k (Mobilint, MXQv7) | no disponible | Clasificacion ImageNet-1k | Top-1 0,82068 | Apache-2.0 | Hugging Face (mobilint) |
| resnet51q.ra2_in1k (timm) | no disponible | Clasificacion ImageNet-1k | Top-1 de referencia (retencion 99,65 % en la conversion) | Apache-2.0 | Hugging Face (timm) |
| Otras variantes ResNet de timm (p. ej. resnet50) | no disponible | Clasificacion ImageNet-1k | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita al checkpoint original de timm, del que este artefacto es una conversión directa. No se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y distribución de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet-1k.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene contexto; su dominio es exclusivamente la clasificación de imágenes en 1 000 clases.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; la model card indica que la licencia upstream de timm sigue siendo aplicable y que la publicación no otorga derechos adicionales. No se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1k) en el onboarding.
- Caveats para producción: el formato MXQv7 es propietario de Mobilint y requiere su toolchain y aceleradores Aries-RB; no es directamente portable a otros runtimes. La precisión reportada corresponde a la verificación de release 1.5.1 y puede variar con otras versiones del toolchain.
- El repositorio no tiene descargas ni likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet51q_ra2_in1k
- Checkpoint original en timm: https://huggingface.co/timm/resnet51q.ra2_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet51q_ra2_in1k
