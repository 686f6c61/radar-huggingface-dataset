# Comfy-Org/JoyAI-Image-Edit

## Resumen

JoyAI-Image-Edit es un modelo de edicion de imagenes por difusion publicado por Comfy-Org como paquete redistribuido para su uso dentro de ComfyUI. Se trata de un reempaquetado de los pesos originales de jdopensource/JoyAI-Image-Edit-Plus, adaptado al formato de archivo unico (single-file) que emplea el ecosistema ComfyUI, de modo que el modelo pueda cargarse directamente en los flujos de trabajo del nodo sin necesidad de convertir pesos ni de recurrir a la libreria Diffusers. El modelo base es jdopensource/JoyAI-Image-Edit-Plus-Diffusers, y esta variante se distribuye bajo licencia Apache 2.0.

La tarea principal del modelo es la edicion de imagenes guiada por instrucciones en lenguaje natural (image-to-image), con soporte para multiples imagenes de entrada, segun indican las etiquetas del repositorio (image-editing, multi-image, image-to-image). El paquete incluye tres componentes separados: el modelo de difusion propiamente dicho, un codificador de texto basado en Qwen3-VL de 8B parametros y el VAE de Wan 2.1, lo que sugiere una arquitectura de difusion condicionada por un encoder multimodal de gran tamano.

La relevancia de esta publicacion es practica: elimina la friccion de integracion para quienes trabajan con ComfyUI, ofreciendo pesos ya divididos en las carpetas correctas y en dos precisiones (bf16 e int8 con "convrot"), ademas de un workflow de plantilla oficial. No obstante, la informacion publica disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni limites de contexto, por lo que esta ficha refleja unicamente lo verificable en la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para edicion de imagenes (image-to-image), condicionado por un codificador de texto multimodal Qwen3-VL 8B y VAE Wan 2.1 |
| Parametros totales | No disponible (el encoder de texto es Qwen3-VL de 8B; el tamano del modelo de difusion no se especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 e int8 (variante "convrot") |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivos unicos para ComfyUI) |
| Tamano del repositorio | 76,8 GB |
| Modelo base | jdopensource/JoyAI-Image-Edit-Plus-Diffusers |
| Pipeline | image-to-image |
| Libreria | ComfyUI |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna del modelo de difusion. Por la estructura de archivos del paquete se deduce una composicion en tres piezas: un modelo de difusion principal (joyai_image_edit_bf16.safetensors o su variante int8), un codificador de texto Qwen3-VL de 8B parametros adaptado a la tarea de edicion (qwen3vl_8b_joyimage_edit) y el VAE de Wan 2.1 (wan_2.1_vae.safetensors). El uso de un encoder basado en un modelo de vision-lenguaje de 8B es coherente con la capacidad declarada de edicion multi-imagen: el encoder procesa tanto la instruccion textual como las imagenes de referencia.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (como decodificacion especulativa o mecanismos de atencion alternativa). La variante int8 etiquetada como "convrot" sugiere una cuantizacion con rotacion de pesos orientada a convoluciones, pero no se detalla su implementacion.

## Capacidades

- Edicion de imagenes guiada por instrucciones: transforma una imagen de entrada segun una indicacion en lenguaje natural (pipeline image-to-image).
- Edicion con multiples imagenes de entrada: la etiqueta multi-image indica soporte para combinar o referenciar varias imagenes en una misma operacion.
- Condicionamiento multimodal: el encoder Qwen3-VL 8B permite interpretar tanto texto como contenido visual de las imagenes de referencia.
- Integracion nativa en ComfyUI mediante archivos single-file y un workflow de plantilla oficial.
- Dos niveles de precision (bf16 e int8) para ajustar el consumo de memoria a la GPU disponible.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni audio; se trata de un modelo especializado en edicion de imagenes.

## Casos de uso

- Edicion fotografica asistida por instrucciones: el modelo recibe una fotografia y una indicacion textual (por ejemplo, cambiar el fondo o el estilo) y devuelve la imagen editada, adecuado para flujos de retoque rapido sin mascaras manuales.
- Composicion multi-imagen: combinar elementos de varias imagenes de referencia en una sola salida, util para diseno de producto, collage o sustitucion de objetos entre fotografias.
- Prototipado en estudios de diseno: iterar variaciones visuales dentro de un grafo de ComfyUI, encadenando el modelo con otros nodos de preprocesado y postprocesado.
- Generacion de variantes de material grafico: producir versiones editadas de banners, ilustraciones o assets de marketing a partir de una imagen base y una instruccion.
- Previsualizacion de cambios en pipelines de contenido: integrar el modelo como etapa de edicion automatica antes de la revision humana en flujos de publicacion.
- Investigacion en edicion por difusion: al distribuirse bajo Apache 2.0 y con pesos en safetensors, sirve como base para experimentos academicos de edicion condicionada por lenguaje y multiples referencias visuales.
- Automatizacion por lotes en ComfyUI: al disponer de workflow de plantilla y archivos single-file, puede incorporarse a scripts que procesen lotes de imagenes con instrucciones predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 76,8 GB e incluye simultaneamente las variantes bf16 e int8 del modelo de difusion y del encoder, por lo que el peso en disco no equivale al consumo en VRAM.
- El componente mas pesado identificado es el encoder Qwen3-VL de 8B parametros; en bf16 requiere del orden de 16 GB solo para los pesos, a lo que se suma el modelo de difusion y el VAE.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los componentes, es previsible que las variantes bf16 requieran GPUs de gama alta (A100, H100 o RTX 4090); la variante int8 reduce el requisito, pero no se confirma ningun valor.
- Cabe en GPU de consumo: no confirmado. La existencia de una variante int8 sugiere que se persigue ese objetivo, pero no hay datos oficiales.
- Opciones de despliegue: ComfyUI (soporte nativo mediante los archivos single-file y el workflow de plantilla). No se documentan otros runners como vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de edicion de imagenes que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion tecnica muy limitada: no se publican datos de entrenamiento, benchmarks, limites de contexto ni idiomas soportados, lo que dificulta evaluar su calidad antes de desplegarlo.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede introducir elementos no presentes en la imagen original o alterar zonas no solicitadas; requiere revision humana en produccion.
- Sesgos: no documentados en la informacion disponible; es previsible que herede sesgos del dataset de entrenamiento del modelo original, pero no puede confirmarse.
- Idiomas: se desconoce si las instrucciones de edicion funcionan correctamente en castellano; no hay declaracion oficial al respecto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene verificar las condiciones del modelo original (jdopensource/JoyAI-Image-Edit-Plus) y de los componentes de terceros incluidos (Qwen3-VL y VAE de Wan 2.1), que pueden tener sus propias licencias.
- Dependencia del ecosistema ComfyUI: los pesos estan empaquetados para ese entorno; su uso fuera de el requeriria conversion al formato Diffusers del modelo base.
- Este repositorio es una redistribucion, no la publicacion original: para soporte, documentacion o actualizaciones conviene consultar el repositorio de jdopensource.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/JoyAI-Image-Edit
- Modelo base en Diffusers: https://huggingface.co/jdopensource/JoyAI-Image-Edit-Plus-Diffusers
- Repositorio original para ComfyUI: https://huggingface.co/jdopensource/JoyAI-Image-Edit-Plus-ComfyUI
- Workflow de plantilla: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_joyai_image_edit.json
- ComfyUI (repositorio oficial): https://github.com/Comfy-Org/ComfyUI
