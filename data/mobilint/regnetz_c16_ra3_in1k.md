# mobilint/regnetz_c16_ra3_in1k

## Resumen

`mobilint/regnetz_c16_ra3_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes RegNetZ C16 con configuración `ra3` y pesos preentrenados en ImageNet-1k, publicado por Mobilint a partir del checkpoint original de la librería `timm` (PyTorch Image Models). El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases y se distribuye en formato MXQv7, el formato propietario de Mobilint para su runtime y aceleradores, orientado a despliegue en hardware de inferencia de bajo consumo.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un artefacto derivado con fines de despliegue en la plataforma de Mobilint. La arquitectura subyacente es una red convolucional de la familia RegNet (diseño parametrizado por ancho y profundidad), sin mecanismos de atención ni contexto textual. El repositorio ocupa aproximadamente 0,1 GB y el archivo de pesos MXQ tiene 98.993.846 bytes.

El dato diferencial es que incluye una verificación de release con precisión top-1 de 0,82212 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,46 % respecto al modelo de referencia, lo que permite validar que la conversión al formato MXQ no degrada significativamente el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetZ C16 (red convolucional, familia RegNet) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el upstream en `timm` se distribuye en safetensors/PyTorch |

## Arquitectura y entrenamiento

RegNetZ C16 es una red neuronal convolucional perteneciente a la familia RegNet, en la que el diseño de la red se obtiene mediante un espacio de búsqueda parametrizado por ancho, profundidad y grupos de convolución. La variante `ra3` hace referencia a la configuración de aumento de datos y regularización empleada en `timm` (RandAugment con magnitud 3). No incorpora mecanismos de atención, bloques transformer ni componentes de tipo MoE.

El entrenamiento se realizó sobre ImageNet-1k, según declara la model card original de `timm`. No se dispone de información sobre el número exacto de tokens o épocas, la composición detallada del dataset ni si hubo fases de ajuste fino adicionales. La model card de Mobilint no documenta innovaciones técnicas propias más allá del empaquetado en MXQv7 y la verificación de retención de precisión tras la conversión.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales intermedias (potencialmente, aunque no se documenta explícitamente).
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelización o procesamiento por lotes en el runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de visión generativa: es un clasificador discriminativo.

## Casos de uso

- Clasificación automática de imágenes en pipelines de visión por computador: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, adecuado como componente base en sistemas de etiquetado o filtrado.
- Despliegue en hardware de inferencia de bajo consumo: al distribuirse en MXQv7 y con modos de ejecución específicos, está pensado para ejecutarse en aceleradores o NPU compatibles con el runtime de Mobilint.
- Validación de conversión de modelos: el campo de retención del 99,46 % permite usar este artefacto como referencia para comprobar que una conversión a MXQ no degrada la precisión.
- Prototipado de clasificación en entornos embebidos: el tamaño del archivo (unos 99 MB) facilita su integración en dispositivos con memoria limitada.
- Benchmarking de runtime: los modos `single`, `multi`, `global4` y `global8` permiten comparar latencias y throughput en distintas configuraciones de ejecución.
- Extracción de características para tareas downstream: aunque no está documentado, los modelos RegNet suelen emplearse como backbone congelado para clasificación o detección con cabezas personalizadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,82212 | ImageNet (val) | 50.000 |
| Retención top-1 respecto al upstream | 99,46 % | ImageNet (val) | 50.000 |

Datos obtenidos de la verificación de release 1.5.1, ejecución `20261205T111608Z-9f497a58`, toolchain `2ce0bc8a4676`. No se han publicado otros resultados de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo MXQ ocupa 98.993.846 bytes (aproximadamente 94,4 MiB), por lo que el requisito de memoria es del orden de cientos de MiB incluyendo buffers de activación.
- GPU recomendadas: no disponible; el formato MXQv7 y la librería `mobilint` apuntan a aceleradores compatibles con el runtime de Mobilint más que a GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta soporte para CUDA, ROCm ni Metal.
- Opciones de despliegue: runtime de Mobilint (`library_name: mobilint`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/regnetz_c16_ra3_in1k | no disponible | no aplica | 0,82212 | Apache-2.0 | MXQv7 |
| timm/regnetz_c16.ra3_in1k (upstream) | no disponible | no aplica | no disponible en la información | Apache-2.0 | PyTorch/safetensors |
| Otras variantes RegNetZ de timm | no disponible | no aplica | no disponible | Apache-2.0 | PyTorch/safetensors |

La comparación con alternativas de la misma categoría (por ejemplo, ResNet-50 o EfficientNet-B0) no puede completarse con datos verificados en la información proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Modelo discriminativo de clasificación: no genera texto ni mantiene conversaciones; cualquier uso fuera de clasificación de imágenes requiere adaptación.
- Riesgo de alucinación en el sentido generativo no aplica, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de la distribución de ImageNet-1k.
- Sesgos heredados del dataset ImageNet-1k: desequilibrios de clase, sesgos demográficos y de contexto presentes en las imágenes de entrenamiento.
- La licencia Apache-2.0 cubre el código de `timm` y la model card del checkpoint; no se registró una comprobación de términos del dataset de entrenamiento (ImageNet-1k), lo que conviene revisar para uso comercial.
- El formato MXQv7 es propietario: la portabilidad a otros runtimes no está garantizada y requiere el toolchain de Mobilint.
- La información sobre cuantización, parámetros y requisitos de hardware no está disponible, lo que dificulta planificar el despliegue sin consultar la documentación del runtime.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetz_c16_ra3_in1k
- Upstream en timm: https://huggingface.co/timm/regnetz_c16.ra3_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetz_c16_ra3_in1k
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
