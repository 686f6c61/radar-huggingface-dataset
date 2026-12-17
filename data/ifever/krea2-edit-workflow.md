# ifever/krea2-edit-workflow

## Resumen

`ifever/krea2-edit-workflow` no es un modelo de lenguaje, sino un paquete de recursos para ComfyUI que empaqueta un flujo de trabajo de edicion de imagen ("cuatro en uno") junto con todos los pesos y nodos personalizados necesarios para ejecutarlo. El flujo cubre edicion con dos imagenes, edicion con una imagen, extension de imagen (outpainting) y repintado/eliminacion local (inpainting). El autor es el usuario de Hugging Face `ifever` y el repositorio se publica bajo licencia Apache 2.0.

El paquete incluye un modelo de difusion `krea2_turbo_fp8_scaled.safetensors`, un LoRA de edicion de identidad `Krea2-编辑identity_edit_v1_2.safetensors`, un codificador de texto `qwen3vl_4b_fp8_scaled.safetensors` (Qwen3-VL de 4.000 millones de parametros en FP8) y un VAE `qwen_image_vae.safetensors`, ademas de cinco nodos personalizados de la comunidad (`comfyui-krea2edit`, `ComfyUI-Easy-Use`, `ComfyUI-KJNodes`, `rgthree-comfy` y `ComfyUI_essentials`). El repositorio ocupa 38,6 GB.

Su relevancia es practica: permite reproducir un pipeline completo de edicion de imagen en ComfyUI con un solo comando de descarga (`hf download`), sin tener que localizar manualmente pesos, LoRAs y extensiones. No se trata de un modelo entrenado desde cero ni de una publicacion de investigacion, sino de una distribucion de inferencia lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de flujo de trabajo ComfyUI; incluye un modelo de difusion Krea2 Turbo y un codificador de texto Qwen3-VL 4B) |
| Parametros totales | No disponible para el modelo de difusion; el codificador de texto tiene 4.000 millones de parametros (Qwen3-VL 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a un flujo de edicion de imagen) |
| Tipos de cuantizacion | FP8 escalado (`fp8_scaled`) en el modelo de difusion y en el codificador de texto; el LoRA y el VAE se distribuyen en safetensors sin cuantizacion indicada |
| Idiomas soportados | No disponibles (el codificador de texto es Qwen3-VL, multilingue, pero el repo no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`.safetensors`) y flujo de trabajo en JSON |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo de difusion Krea2 Turbo ni su proceso de entrenamiento: no se indica numero de parametros, dataset, tokens de entrenamiento, ni si hubo tecnicas de alineacion como RLHF o DPO. Lo unico deducible de la estructura es que se trata de un pipeline de difusion para edicion de imagen que combina un modelo de difusion en FP8 escalado, un LoRA de identidad y un codificador de texto basado en Qwen3-VL de 4.000 millones de parametros, lo que sugiere condicionamiento multimodal texto-imagen.

Los nodos personalizados incluidos (`comfyui-krea2edit`, `ComfyUI-Easy-Use`, `ComfyUI-KJNodes`, `rgthree-comfy`, `ComfyUI_essentials`) aportan la logica de orquestacion del flujo: seleccion de modo de edicion, carga de LoRA, preprocesado de mascaras y utilidades de gestion de grafo. El flujo JSON define cuatro tareas diferenciadas: edicion con dos imagenes, edicion con una imagen, extension de imagen y repintado/eliminacion local.

## Capacidades

- Edicion de imagen con dos imagenes de entrada (composicion o transferencia entre dos referencias).
- Edicion de imagen con una sola imagen de entrada.
- Extension de imagen (outpainting) para ampliar el lienzo mas alla del encuadre original.
- Repintado y eliminacion local (inpainting) mediante mascaras.
- Preservacion de identidad mediante el LoRA `Krea2-编辑identity_edit_v1_2`.
- Condicionamiento de texto en lenguaje natural a traves del codificador Qwen3-VL 4B.
- Ejecucion integrada en ComfyUI con nodos personalizados incluidos en el propio repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: el paquete es exclusivamente de edicion de imagen.

## Casos de uso

- Repintado de producto en fotografia comercial: cargar una foto de catalogo, dibujar una mascara sobre el fondo y sustituirlo por un entorno nuevo sin alterar el objeto, aprovechando el modo inpainting del flujo.
- Extension de encuadre para redes sociales: tomar una imagen cuadrada y ampliarla a formato vertical u horizontal con el modo outpainting, manteniendo coherencia de estilo gracias al VAE y al condicionamiento de texto.
- Edicion guiada por instrucciones sobre una unica imagen: cambiar vestuario, iluminacion o color de un retrato mediante el modo de edicion de una imagen y el LoRA de identidad para conservar los rasgos del sujeto.
- Composicion de dos referencias: combinar un sujeto de una imagen con el estilo o la escena de otra mediante el modo de doble imagen, util para moodboards y pruebas de concepto de direccion de arte.
- Eliminacion de objetos no deseados en lotes de fotografia: usar el modo de eliminacion local con mascaras generadas automaticamente para limpiar fondos de un catalogo antes de publicarlo.
- Prototipado de pipelines de edicion en ComfyUI: el repositorio sirve como entorno reproducible (descarga con `hf download` y nodos incluidos) para que un equipo evalue Krea2 Turbo antes de integrarlo en su propia infraestructura.
- Formacion y demostraciones: al empaquetar pesos, LoRA, VAE y nodos en un unico repo, es adecuado para talleres y tutoriales en los que se necesita un entorno funcional en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 38,6 GB en disco; es necesario reservar ese espacio antes de la descarga.
- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos del modelo de difusion y del codificador de texto estan en FP8 escalado, lo que reduce el consumo frente a FP16; como referencia orientativa, un pipeline de difusion con codificador de 4B en FP8 suele requerir del orden de 12-24 GB de VRAM, pero el autor no publica cifras.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano del paquete, tarjetas consumer de gama alta (RTX 4090 de 24 GB) son el minimo razonable; para produccion se esperaria A100 o H100, aunque no hay dato confirmado.
- Cabe en GPU consumer: probablemente en RTX 4090 y modelos con 24 GB o mas, no confirmado por el autor.
- Opciones de despliegue: ComfyUI (entorno objetivo del repositorio), con los nodos personalizados incluidos. El autor proporciona instrucciones para Google Colab mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de flujo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros flujos de edicion de imagen ni con otros modelos de difusion, y no hay datos de rendimiento publicados que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de generacion textual, razonamiento o codigo.
- La model card esta redactada en chino y no documenta arquitectura, numero de parametros del modelo de difusion ni datos de entrenamiento; la informacion tecnica es escasa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni de validacion externa del flujo.
- Depende de cinco nodos personalizados de terceros (`comfyui-krea2edit`, `ComfyUI-Easy-Use`, `ComfyUI-KJNodes`, `rgthree-comfy`, `ComfyUI_essentials`); cambios o incompatibilidades en esos nodos pueden romper el flujo.
- El nombre del flujo JSON incluye caracteres no ASCII (`▶▷`), lo que puede causar problemas en algunos sistemas de ficheros o scripts de automatizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia de los nodos personalizados incluidos, que pueden tener terminos propios distintos.
- No se documentan sesgos, tasas de alucinacion visual ni limitaciones de idioma del condicionamiento de texto.
- Al ser un paquete de pesos de terceros, no hay garantia de procedencia o de que los pesos correspondan a una version oficial de Krea2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifever/krea2-edit-workflow
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
