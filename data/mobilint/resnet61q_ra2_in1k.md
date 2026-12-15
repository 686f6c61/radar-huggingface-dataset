# mobilint/resnet61q_ra2_in1k

## Resumen

`mobilint/resnet61q_ra2_in1k` es una conversión y empaquetado del checkpoint `timm/resnet61q.ra2_in1k`, una red convolucional ResNet de la familia ResNet-Q (ResNet con atención de canal) entrenada sobre ImageNet-1k y publicada originalmente en la librería `pytorch-image-models` (timm) de Hugging Face. El repositorio lo distribuye Mobilint como artefacto compilado en formato MXQv7 (extensión MXQ, tamaño 54 044 181 bytes) dentro de la carpeta `aries-rb/`, destinado a su toolchain y runtime de inferencia, no como pesos PyTorch convencionales.

El modelo resuelve clasificación de imágenes en 1 000 clases de ImageNet. Su relevancia es acotada pero concreta: es un checkpoint de referencia verificado por el "release check" 1.5.1 de Mobilint (run `20261205T111608Z-af20f8ea`, toolchain `2ce0bc8a4676`) con una precisión top-1 de 0,82248 sobre las 50 000 imágenes de validación de ImageNet, y una retención de precisión del 99,68 % respecto al modelo de origen. Sirve como pieza de evaluación y despliegue para hardware/simuladores de Mobilint, no como modelo fundacional.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, con licencia Apache-2.0 declarada tanto en la model card como en el código de timm. No hay información sobre parámetros, contexto ni idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-Q (CNN residual con atención de canal, variante `resnet61q` de timm) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto MXQ de Mobilint); checkpoint original en timm en formato PyTorch |

Datos adicionales del artefacto: SHA-256 `eebdc85c3eb65c8b555cc0474d3ea266d324b8e50cfbba4931f2df1dee55ca04`, tamaño 54 044 181 bytes, esquema de compilación `inference_scheme: all`, variante `baseline-setcal`.

## Arquitectura y entrenamiento

La arquitectura subyacente es `resnet61q`, una ResNet de la colección ResNet-Q de timm. Estas variantes introducen mecanismos de atención de canal (atención tipo squeeze-and-excitation con proyecciones) sobre los bloques residuales estándar, manteniendo el esquema de CNN con conexiones residuales. El sufijo `ra2` indica el esquema de aumento de datos RandAugment con 2 operaciones y magnitud por defecto de la receta de timm, y `in1k` indica entrenamiento sobre ImageNet-1k (1 000 clases).

Los datos de entrenamiento declarados en la model card son ImageNet-1k; no se registró ninguna finding sobre los términos del dataset en el onboarding. No hay información disponible sobre número de tokens, composición del dataset, número de épocas, optimizador, ni sobre si se aplicó RLHF/DPO (no aplica a un clasificador de imágenes). La innovación técnica destacable en este repositorio no está en el modelo sino en el pipeline de publicación: compilación a MXQv7 con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y verificación de retención de precisión frente al checkpoint original (99,68 % de retención top-1).

## Capacidades

- Clasificación de imágenes en las 1 000 clases de ImageNet-1k.
- Inferencia por lotes mediante los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Ejecución sobre el toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`), orientado a hardware/simulador propio.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en pipelines de visión por computador: el modelo puede etiquetar imágenes en 1 000 categorías de ImageNet con una precisión top-1 de 0,82248, adecuado como baseline o componente de filtrado previo en sistemas de catalogación de imágenes.
- Validación de toolchain y runtime de Mobilint: sirve como modelo de referencia para comprobar que el compilador MXQv7 y los modos `single`/`multi`/`global4`/`global8` producen resultados correctos frente al checkpoint timm original, gracias a la métrica de retención del 99,68 %.
- Benchmarking de hardware de inferencia: al ser un CNN pequeño (54 MB en MXQv7) con precisión conocida sobre 50 000 muestras, es útil para medir latencia y throughput en placas o aceleradores de Mobilint.
- Detección de regresiones en cuantización/compilación: la retención top-1 de 99,68 % permite fijar un umbral objetivo y detectar degradaciones al recompilar o cambiar de modo de ejecución.
- Prototipado de clasificación de imágenes en entornos con runtime de Mobilint: para equipos que ya trabajan con la toolchain de Mobilint y necesitan un clasificador ImageNet listo para usar sin entrenar.
- Investigación reproducible sobre ResNet-Q: el artefacto incluye hashes de anotaciones y de lista de muestras (`f80f13d5...`, `3d4b3ee1...`), lo que facilita reproducir la evaluación sobre el split de validación de ImageNet.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,82248 | ImageNet (val) | 50 000 |
| Retencion top-1 vs. checkpoint original | 99,68004653868529 % | ImageNet (val) | 50 000 |

Protocolo declarado: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`. No hay resultados de benchmarks adicionales (top-5, throughput, latencia) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 54 044 181 bytes (aproximadamente 51,5 MiB), por lo que el requisito de memoria es del orden de decenas de megabytes más los buffers de activación.
- GPU recomendadas: no disponible; el artefacto está compilado para el runtime de Mobilint (toolchain `2ce0bc8a4676`), no para CUDA estándar.
- Cabe en GPU consumer: no disponible (depende del soporte del runtime de Mobilint en el hardware concreto).
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet61q_ra2_in1k | ResNet-Q (MXQv7) | no disponible | 0,82248 (según release check) | Apache-2.0 | Hugging Face, repo Mobilint |
| timm/resnet61q.ra2_in1k | ResNet-Q (PyTorch) | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face, timm |
| Otras ResNet de timm (p. ej. ResNet-50) | ResNet | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face, timm |

La comparación directa con el checkpoint original de timm es la más relevante: el artefacto de Mobilint retiene el 99,68 % de la precisión top-1 del modelo de origen, según la propia model card. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y de representación de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de las 1 000 categorías de ImageNet.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin componente textual).
- Restricciones de licencia: Apache-2.0 en la model card y en el código de timm; la model card advierte de que "publication grants no additional rights" y que la licencia upstream sigue siendo aplicable. No se registró finding sobre los términos del dataset ImageNet-1k en el onboarding, por lo que el uso comercial del modelo entrenado debe evaluarse con cautela respecto a los términos del dataset.
- Caveats para producción: el artefacto está en formato MXQv7 y depende del toolchain/runtime de Mobilint (versión 1.5.1, toolchain `2ce0bc8a4676`); no es un checkpoint PyTorch estándar y no se puede cargar directamente con `transformers` ni con `timm` sin el runtime correspondiente. El repositorio tiene 0 descargas y 0 likes, y la fecha de creación/actualización indicada es 2026-12-15, lo que sugiere un artefacto reciente y poco validado por la comunidad.
- La evaluación se limita a top-1 sobre ImageNet val; no hay datos de robustez, calibración ni rendimiento en dominios fuera de ImageNet.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/resnet61q_ra2_in1k
- Checkpoint original en timm: https://huggingface.co/timm/resnet61q.ra2_in1k
- README del checkpoint original: https://huggingface.co/timm/resnet61q.ra2_in1k/blob/d2939c5e1865cfbeb28113fb8e592c6d4727598a/README.md
- Repositorio pytorch-image-models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet61q_ra2_in1k
