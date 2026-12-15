# mobilint/mambaout_base_in1k

## Resumen

`mobilint/mambaout_base_in1k` es una exportación cuantizada del modelo de clasificación de imágenes MambaOut-Base entrenado sobre ImageNet-1k, originalmente publicado en la colección `timm` de Hugging Face (`timm/mambaout_base.in1k`). El repositorio lo mantiene Mobilint y distribuye el checkpoint en su formato propietario MXQv7 (compatible con su toolchain de compilación), junto con los metadatos de la verificación de release que acredita una precisión top-1 de 0,84558 sobre las 50 000 imágenes de validación de ImageNet.

MambaOut es una arquitectura de visión que revisa críticamente los modelos de espacio de estados (SSM) tipo Mamba aplicados a imágenes: propone que, para clasificación de imágenes, las capas SSM no aportan ventajas frente a bloques de atención con puerta (gated attention) y que la mayor parte de la ganancia proviene de la arquitectura del backbone y del entrenamiento. El resultado es un backbone competitivo de tipo CNN/transformer híbrido, con un tamaño de checkpoint de unos 125,6 MB en MXQv7.

Su relevancia práctica es acotada pero clara: es un artefacto listo para desplegar en el runtime de Mobilint (con modos de ejecución `single`, `multi`, `global4` y `global8`), lo que permite integrar un clasificador ImageNet con precisión cercana al estado del arte en hardware acelerado sin necesidad de recompilar el modelo. No es un modelo generativo ni multimodal: es un clasificador de 1000 clases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MambaOut (backbone de visión con bloques de atención con puerta; revisión de SSM para clasificación de imágenes) |
| Parámetros totales | no disponible (el tamaño del checkpoint MXQv7 es de 125 651 178 bytes, ~125,6 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen; resolución de entrada no disponible) |
| Tipos de cuantización | no disponible (formato MXQv7 propietario de Mobilint; no se detalla el esquema de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés de ImageNet-1k) |
| Licencia | Apache-2.0 (código de timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el original en timm está en formato PyTorch/safetensors, no incluido aquí |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1000 clases) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| SHA-256 del artefacto | `def593dc2e932dfff3b8c3a25a170eee8e9fe477d49fd6d987a1d35aade3d843` |
| Librería | `mobilint` |

## Arquitectura y entrenamiento

MambaOut es un backbone de visión propuesto como análisis crítico de los modelos basados en espacio de estados (Mamba) para tareas de reconocimiento visual. La conclusión del trabajo original es que las capas SSM no resultan necesarias en clasificación de imágenes y que un diseño basado en bloques de atención con puerta (gated attention) reproduce o supera el rendimiento de los modelos Mamba visuales con menor complejidad. La variante `base` corresponde al escalado intermedio de la familia MambaOut.

El entrenamiento del checkpoint original se realizó sobre ImageNet-1k, según indica la model card de origen en `timm`. No se dispone en la información proporcionada del número de tokens/imágenes de entrenamiento, la composición exacta del dataset, el uso de aumentos de datos, destilación, ni de si hubo fases de ajuste fino o regularización específicas. Tampoco se detalla el esquema de cuantización aplicado para producir el artefacto MXQv7 ni el proceso de compilación con el toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T111608Z-e828d9dc`).

La innovación destacable de este repositorio concreto no es arquitectónica sino de despliegue: el checkpoint se publica ya compilado en MXQv7 con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), lo que sugiere distintas estrategias de paralelismo o agrupación de operandos en el acelerador de Mobilint. La retención de precisión declarada frente al modelo de referencia es del 99,8159 % en top-1, es decir, la cuantización introduce una pérdida mínima.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Salida de probabilidades por clase (protocolo `imagenet/imagenet-top1@1`).
- Ejecución en el runtime de Mobilint con cuatro modos de compilación (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: las etiquetas de salida son las clases de ImageNet-1k en inglés.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio o vídeo.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado y verificado, por lo que puede cargarse directamente en el runtime del acelerador sin pasar por una conversión adicional, con una precisión top-1 de 0,84558 sobre ImageNet.
- Etiquetado automático de catálogos de producto: el modelo asigna una de las 1000 clases de ImageNet a cada imagen; es adecuado como primer filtro o como generador de etiquetas gruesas en pipelines de gestión de inventario o moderación de contenido.
- Preprocesado para sistemas de búsqueda visual: extraer la predicción de clase como característica discreta para indexar imágenes y alimentar un motor de búsqueda o un sistema de recomendación.
- Filtrado previo en pipelines de visión más complejos: usar el clasificador como etapa de descarte rápido (por ejemplo, separar imágenes de personas, vehículos o animales) antes de invocar modelos más costosos de detección o segmentación.
- Evaluación comparativa de cuantización: al publicarse con métricas de retención (99,8159 % de la precisión top-1 original), sirve como referencia para medir el impacto de la cuantización MXQv7 frente al checkpoint de `timm` en el mismo conjunto de validación.
- Control de calidad en líneas de fabricación: clasificación de piezas o defectos visuales reentrenando la cabeza de clasificación sobre las clases propias de la planta, partiendo del backbone preentrenado en ImageNet.
- Benchmark de rendimiento de aceleradores: el repositorio incluye run ID, hash de toolchain y modos de ejecución, lo que facilita reproducir pruebas de latencia y throughput entre versiones del runtime.

## Benchmarks y rendimiento

| Modelo | Dataset | Muestras | Métrica | Valor |
|---|---|---|---|---|
| mambaout_base_in1k (MXQv7, release check 1.5.1) | ImageNet (val) | 50 000 | Top-1 accuracy | 0,84558 |
| mambaout_base_in1k (referencia, retención) | ImageNet (val) | 50 000 | Retención top-1 | 99,8159 % |

Protocolo declarado: `imagenet/imagenet-top1@1`, conjunto `imagenet/val/all-50000`, con hashes de anotaciones (`f80f13d5…`) y de lista de muestras (`3d4b3ee1…`). No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas numéricas con otros backbones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 125,6 MB, por lo que el peso en memoria es del orden de cientos de MB incluyendo buffers de activación, pero no se detalla el pico de memoria.
- GPU recomendadas: no disponible. El artefacto está compilado para el runtime de Mobilint (acelerador propio), no para GPU convencionales; no se indica compatibilidad con CUDA.
- Cabe en GPU de consumo: no disponible; no se declara soporte para RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: runtime de Mobilint con la librería `mobilint` y el formato MXQv7; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles. El repositorio incluye identificadores de release check y toolchain que permiten reproducir la medición, pero no publica cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/mambaout_base_in1k | no disponible (~125,6 MB en MXQv7) | Imagen (resolución no disponible) | Top-1 0,84558 en ImageNet val | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/mambaout_base.in1k | no disponible | Imagen | no disponible en esta ficha | Apache-2.0 (checkpoint) | Hugging Face, formato timm |
| Otros backbones de timm (p. ej. ConvNeXt, Swin) | no disponible | Imagen | no disponible | Apache-2.0 en su mayoría | Hugging Face |

La comparación numérica con alternativas no está disponible en la información proporcionada; el único dato objetivo es la precisión top-1 del artefacto MXQv7 y su retención frente al checkpoint de referencia.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases de ImageNet-1k: no reconoce categorías fuera de ese conjunto y no genera texto ni descripciones.
- Riesgo de sesgo heredado de ImageNet-1k: el dataset tiene desequilibrios conocidos entre clases y sesgos geográficos y culturales en la recolección de imágenes; las predicciones pueden degradarse en dominios alejados de la distribución de entrenamiento.
- Riesgo de alucinación en el sentido de falsos positivos: el modelo siempre asigna una de las 1000 clases, incluso ante imágenes fuera de dominio o ambiguas, sin mecanismo de abstención.
- La información de entrenamiento (número de imágenes, aumentos, receta) no está detallada en la model card; la reproducibilidad del entrenamiento no está garantizada.
- El formato MXQv7 es propietario de Mobilint: el artefacto no es portable a otros runtimes sin reconversión, y no se documenta el esquema de cuantización ni su impacto por clase.
- La licencia Apache-2.0 se declara tanto para el código de timm como para el checkpoint, pero la model card advierte de que la publicación no concede derechos adicionales y que no se registró un análisis de términos del dataset de entrenamiento (ImageNet-1k); conviene revisar los términos de ImageNet para uso comercial.
- No se declaran requisitos de hardware ni latencias, por lo que la planificación de capacidad en producción requiere medir en el acelerador objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación es 2026-12-15: es un artefacto reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mambaout_base_in1k
- Checkpoint de origen en timm: https://huggingface.co/timm/mambaout_base.in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mambaout_base_in1k
