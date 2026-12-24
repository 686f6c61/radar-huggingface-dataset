# LazyRig/Qwen-Image-2.1-int8-ov

## Resumen

Qwen-Image-2.1-int8-ov es una exportación cuantizada a INT8 en formato OpenVINO IR del checkpoint base Qwen-Image-2.1, un modelo de generación de imágenes a partir de texto (text-to-image) y edición de imágenes de referencia. Lo publica LazyRig, no Qwen, y no incluye fine-tuning adicional: es una conversión del checkpoint oficial base, no de la variante Turbo de ocho pasos.

El interés práctico del modelo reside en la cuantización: la compresión de pesos a INT8 en modo asimétrico por canal reduce el espacio en disco y la memoria necesaria para inferencia sobre hardware Intel, manteniendo el pipeline nativo de OpenVINO GenAI. El repositorio ocupa 23,2 GB y se distribuye bajo la licencia Qwen Research, restringida a investigación y evaluación.

No se han publicado datos sobre arquitectura interna, número de parámetros, longitud de contexto textual ni idiomas soportados en la información disponible; la ficha los marca como no disponibles en lugar de estimarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion y edicion de imagen; detalles de la red no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only, asimetrica, per-channel, sobre pesos elegibles; el resto de operaciones y tensores no se cuantizan a INT8 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (research or evaluation only; uso comercial requiere licencia separada de Qwen) |
| Formato de pesos | OpenVINO IR (exportado con Optimum Intel y NNCF) |
| Biblioteca | openvino |
| Tarea (pipeline) | text-to-image (generacion y edicion de imagen de referencia) |
| Modelo base | Qwen/Qwen-Image-2.1 (checkpoint base, no Turbo) |
| Tamano del repositorio | 23,2 GB |
| Conversion | Optimum Intel + NNCF |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint base oficial Qwen-Image-2.1, orientado a generar imágenes desde texto y a editar imágenes de referencia. La cuantización aplicada es weight-only INT8 asimétrica por canal sobre los pesos elegibles, realizada con Optimum Intel y NNCF. Según la model card, INT8 describe únicamente la compresión de pesos almacenados, no la precisión de todas las operaciones ni de todos los tensores.

No se ha aplicado fine-tuning adicional: la conversión parte del checkpoint base de Qwen y no de la variante Turbo de ocho pasos. El pipeline de inferencia debe ser el pipeline nativo OpenVINO GenAI Qwen Image 2.1. Para ediciones con dos o más imágenes de referencia se requiere GenAI 2026.5.1.0.dev20261116 o una compilación más reciente compatible, con OpenVINO y Tokenizers emparejados. La información disponible no detalla arquitectura interna, número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el checkpoint base.
- Edición de imágenes a partir de una o varias imágenes de referencia, procesadas en orden Picture 1, Picture 2, etc.
- Soporte de edición multi-imagen, sujeto al tamaño de las imágenes y a la memoria disponible.
- Configuración por defecto de LazyRig para modelos base nuevos: 40 pasos de denoising y salida cuadrada de 2048 × 2048.
- Devolución de una imagen RGB por edición en el flujo de LazyRig.
- Ejecución sobre hardware Intel mediante la librería OpenVINO.
- Soporte de herramientas de terceros: integración con LazyRig Server (Models → Add local model) apuntando a la carpeta con `model_index.json`.
- No consta soporte de tool calling, agentes, visión, audio, modo thinking ni capacidades multilingües documentadas.

## Casos de uso

- Prototipado rápido de generación visual: el checkpoint permite producir imágenes cuadradas a 2048 × 2048 en 40 pasos con pesos comprimidos a INT8, lo que hace viable probar conceptos creativos en equipos con memoria limitada.
- Evaluación de modelos antes de licenciar el uso comercial: al no estar permitido el uso comercial sin licencia de Qwen, encaja en flujos internos de investigación y evaluación comparativa.
- Edición de producto con imágenes de referencia: se pueden pasar una o varias fotografías ordenadas (Picture 1, Picture 2) para editar contenido manteniendo referencias visuales, siempre que la memoria y el tamaño de entrada lo permitan.
- Despliegue en infraestructura Intel ya existente: al estar exportado a OpenVINO IR, se integra con la librería OpenVINO y evita reescribir el pipeline de inferencia en otro formato.
- Validación de pipelines de generación en entornos de servidor local: con LazyRig Server se registra el modelo localmente apuntando a la carpeta que contiene `model_index.json` y se ejecuta sin depender de servicios externos.
- Flujos de edición iterativa con múltiples referencias: útil para variantes de una imagen manteniendo coherencia entre referencias, con la precaución de requerir una versión de GenAI 2026.5.1.0.dev20261116 o más reciente.
- Benchmarking de cuantización: comparar el comportamiento del checkpoint base INT8 OpenVINO frente al checkpoint original para medir degradación visual y consumo de memoria en hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 23,2 GB en disco; el espacio real de trabajo debe ser mayor para los pesos cargados y las cachés de inferencia.
- Con cuantización weight-only INT8, la memoria requerida se reduce respecto al checkpoint base, pero la información disponible no ofrece cifras concretas de VRAM ni de RAM.
- El pipeline nativo es OpenVINO GenAI, por lo que el hardware objetivo son CPUs, iGPUs o aceleradores Intel compatibles con OpenVINO; no se documentan GPU NVIDIA ni AMD.
- No consta que el modelo quepa en GPUs de consumo concreta (RTX 4090, etc.) porque no se publican parámetros totales ni presupuesto de memoria.
- Opciones de despliegue documentadas: librería OpenVINO y pipeline OpenVINO GenAI Qwen Image 2.1; LazyRig Server como servidor local. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles. Como referencia de cómputo, la configuración por defecto de LazyRig usa 40 pasos de denoising y resolución de 2048 × 2048, lo que implica un coste de generación elevado.
- Requisito de versión para edición multi-imagen: OpenVINO GenAI 2026.5.1.0.dev20261116 o posterior, con OpenVINO y Tokenizers compatibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LazyRig/Qwen-Image-2.1-int8-ov | Exportacion INT8 OpenVINO del checkpoint base Qwen-Image-2.1 | INT8 weight-only per-channel | Salida por defecto 2048 × 2048 a 40 pasos | Qwen Research (solo investigacion/evaluacion) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen-Image-2.1 | Checkpoint base original | Original sin cuantizar | no disponible | Qwen Research | Hugging Face (oficial) |
| Variante Turbo de Qwen-Image-2.1 (8 pasos) | Checkpoint oficial de Qwen | no disponible | 8 pasos de denoising | Qwen Research | Hugging Face (referenciada en la model card) |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Qwen Research License limita el uso a investigación y evaluación; cualquier uso comercial requiere una licencia separada de Qwen.
- Es una exportación de LazyRig, no una publicación oficial de Qwen; la responsabilidad de la conversión y de posibles regresiones recae en el exportador.
- La cuantización INT8 weight-only no garantiza que todas las operaciones y tensores se ejecuten en INT8, por lo que el perfil de memoria real puede ser mayor que el sugiero el tamaño en disco.
- Requiere la versión correcta de OpenVINO GenAI; para edición con dos o más imágenes de referencia se necesita la compilación 2026.5.1.0.dev20261116 o posterior con OpenVINO y Tokenizers emparejados.
- Se debe mantener intacta la estructura de directorios del repositorio (incluido `model_index.json`) para que el pipeline local funcione.
- El orden de las imágenes de referencia importa (Picture 1, Picture 2, …); un orden incorrecto produce ediciones distintas a las esperadas.
- No consta información sobre sesgos, alucinaciones visuales, idiomas soportados ni límites de contexto textual, por lo que no pueden acotarse riesgos en esos aspectos.
- El número de referencias admitidas en edición depende del tamaño de las imágenes y de la memoria disponible, sin valores máximos documentados.
- Repositorio recién creado con 0 descargas y 0 likes: no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LazyRig/Qwen-Image-2.1-int8-ov
- Checkpoint base original: https://huggingface.co/Qwen/Qwen-Image-2.1/tree/790c92633540aa0cb11d9abf19eb46d861714758
- Repositorio de LazyRig Server: https://github.com/LazyRig/lazyrig-server
- Guía de actualizaciones del runtime de LazyRig (edición multi-imagen): https://github.com/LazyRig/lazyrig-server/blob/ef7bc2d/docs/RUNTIME-UPDATES.md#qwen-image-21-multi-image-editing
- Licencia Qwen Research (fichero LICENSE del repositorio): https://huggingface.co/LazyRig/Qwen-Image-2.1-int8-ov/blob/main/LICENSE
- Aviso de atribución y conversión (fichero NOTICE): https://huggingface.co/LazyRig/Qwen-Image-2.1-int8-ov/blob/main/NOTICE
