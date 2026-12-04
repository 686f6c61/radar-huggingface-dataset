# cuteyyt/EditVerse3D

## Resumen

EditVerse3D es un sistema de edición de objetos 3D desarrollado por el autor identificado como cuteyyt, presentado en el artículo "EditVerse3D: High-Quality 3D Object Editing with Region-Aware Learning" para ECCV 2026. El modelo resuelve la tarea de modificar un objeto 3D de origen a partir de una caja delimitadora (bounding box) aproximada y una imagen de referencia, generando una nueva versión del objeto coherente con la región indicada y la referencia visual aportada.

A diferencia de un modelo de lenguaje, EditVerse3D es un sistema generativo 3D con un pipeline de dos etapas: una etapa de estructura dispersa (SS, sparse structure) que predice la estructura editada del objeto, y una etapa de latente estructurado (SLat, structured latent) que predice las características sobre esa estructura. Esta separación permite editar la geometría y la apariencia de forma controlada mediante una región de interés.

El repositorio de Hugging Face distribuye únicamente los checkpoints oficiales de ambas etapas (4,6 GB en total), entrenados hasta los pasos 20.000 (SS) y 12.500 (SLat). No se trata de un modelo de propósito general ni de un LLM: es un modelo de investigación especializado en edición 3D, con licencia MIT, pensado para integrarse en el código oficial del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline generativo 3D en dos etapas: estructura dispersa (SS) y latente estructurado (SLat) con aprendizaje region-aware; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada multimodal 3D + imagen + bounding box) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`): `denoiser_step0020000.pt` y `denoiser_step0012500.pt` |

## Arquitectura y entrenamiento

EditVerse3D emplea un esquema de generación en dos fases. La primera, SS (sparse structure), actúa como un denoiser que predice la estructura del objeto editado; la segunda, SLat (structured latent), es otro denoiser que predice las características (features) sobre la estructura resultante. El entrenamiento se realizó en dos etapas separadas: 20.000 pasos para SS y 12.500 pasos para SLat, con checkpoints publicados en los directorios `editverse3d_ss_fixed_gb96_s20k` y `editverse3d_slat_fixed_gb96_s12p5k`.

La innovación declarada es el "region-aware learning": el modelo condiciona la edición a una caja delimitadora aproximada junto con una imagen de referencia, lo que permite restringir la modificación a una región concreta del objeto 3D. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO (no aplicables en un modelo generativo 3D). Tampoco se detallan innovaciones de decodificación o mecanismos de atención en la información proporcionada.

## Capacidades

- Edición de objetos 3D: modifica un objeto 3D de origen guiándose por una caja delimitadora aproximada y una imagen de referencia.
- Predicción de estructura: la etapa SS genera la geometría editada del objeto.
- Predicción de apariencia: la etapa SLat genera las características sobre la estructura predicha.
- Control regional: la edición se restringe a la región indicada mediante la bounding box.
- Condicionamiento por imagen: utiliza una imagen de referencia para dirigir el resultado de la edición.
- Integración con CLI y UI: los checkpoints se cargan por defecto desde las rutas indicadas por la interfaz de usuario y la CLI de objeto único del repositorio de código.
- No se documentan capacidades de texto, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Prototipado de variantes de producto: a partir de un modelo 3D base y una imagen de referencia, generar variantes editadas de un objeto (por ejemplo, cambiar un componente) para evaluar diseños antes de fabricar.
- Iteración de assets en videojuegos: editar regiones concretas de un objeto 3D existente (armas, props, mobiliario) usando una caja delimitadora y una referencia visual, reduciendo el trabajo manual de remodelado.
- Personalización en comercio electrónico: generar versiones editadas de un producto 3D (color, forma de una parte) a partir de una imagen del catálogo, para vistas previas interactivas.
- Edición asistida en diseño industrial: modificar una parte localizada de un modelo CAD convertido a malla, delimitando la región con una bounding box y aportando una referencia del resultado deseado.
- Investigación en generación 3D: servir como baseline reproducible para experimentos de edición 3D region-aware, con checkpoints y pasos de entrenamiento documentados.
- Creación de contenido para arquitectura y decoración: editar objetos de mobiliario en escenas 3D aportando imágenes de referencia del estilo deseado.
- Docencia y demostraciones: el pipeline de dos etapas (SS + SLat) permite ilustrar de forma didáctica la separación entre estructura y apariencia en modelos generativos 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamaño del repositorio (4,6 GB) corresponde únicamente a los pesos de los dos checkpoints.
- GPU recomendadas: no disponible; el nombre de los directorios (`gb96`) sugiere un entrenamiento orientado a GPUs de gran memoria, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo 3D); el despliegue previsto es mediante el repositorio de código oficial con la CLI o la UI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, EditVerse3D se posiciona en la categoría de edición generativa de objetos 3D condicionada por región e imagen, un nicho distinto al de los modelos de lenguaje y al de los generadores 3D texto-a-3D.

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EditVerse3D | Edicion 3D region-aware (SS + SLat) | no disponible | no aplica | MIT | Checkpoints en Hugging Face |
| Alternativas de edicion 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: los checkpoints corresponden a pasos de entrenamiento concretos (20.000 y 12.500) y no se documenta su robustez fuera de las condiciones del paper.
- Dependencia de la caja delimitadora: la calidad de la edición depende de que la región indicada sea correcta; una bounding box imprecisa puede producir resultados no deseados.
- Sin datos de sesgo ni de alucinación: no se han publicado análisis de sesgos, y el riesgo de artefactos geométricos o de textura no está cuantificado.
- Idiomas: no aplica, pero tampoco se documenta el soporte multilingüe de la interfaz o documentación.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda revisar las dependencias del repositorio de código, que pueden tener licencias distintas.
- Sin benchmarks públicos en la información disponible: no es posible validar el rendimiento frente a alternativas sin consultar el paper.
- Requisitos de hardware no especificados: la viabilidad en GPU de consumo no está confirmada, lo que supone un riesgo para despliegues en producción con recursos limitados.
- Formato de pesos propietario del pipeline (`.pt`): requiere el código oficial para cargarlos; no hay conversión a formatos estándar como safetensors o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/cuteyyt/EditVerse3D
- Página del proyecto: https://editverse3d.github.io/
- Paper (arXiv): https://arxiv.org/abs/2607.07187
- Checkpoint SS: https://huggingface.co/cuteyyt/EditVerse3D/blob/main/editverse3d_ss_fixed_gb96_s20k/ckpts/denoiser_step0020000.pt
- Checkpoint SLat: https://huggingface.co/cuteyyt/EditVerse3D/blob/main/editverse3d_slat_fixed_gb96_s12p5k/ckpts/denoiser_step0012500.pt
- Licencia: https://huggingface.co/cuteyyt/EditVerse3D/blob/main/LICENSE
