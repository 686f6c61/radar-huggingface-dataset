# leinops/qwen-image-edit-uncensored-GGUF

## Resumen

`leinops/qwen-image-edit-uncensored-GGUF` es una compilacion cuantizada en formato GGUF del modelo de difusion Qwen-Image-Edit-2511, derivada a su vez de `Phr00t/Qwen-Image-Edit-Rapid-AIO`, con dos ajustes finos ya fusionados (baked-in) en los pesos: un LoRA Turbo de 4 pasos (Lightning) y un LoRA NSFW. El autor del repositorio es leinops y el modelo esta pensado para pipelines de edicion y generacion de imagen a imagen (image-to-image) y texto a imagen (text-to-image) en ComfyUI.

La build ocupa 56,2 GB en el repositorio y los metadatos del Hub indican 20.430.401.088 parametros en los pesos completos. El modelo base aporta una arquitectura de transformador de difusion multimodal, con un text encoder basado en Qwen2.5-VL-7B-Instruct. La finalidad practica es ofrecer un modelo de edicion de imagen rapido (a partir de 4 pasos) y con contenido sin censura, a cambio de prescindir de la licencia original y asumir restricciones de uso responsable.

La relevancia actual es limitada pero concreta: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se publico y actualizo el 25 de diciembre de 2026, y su licencia figura como "unknown", lo que lo hace inadecuado para entornos comerciales sin una revision legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador de difusion para imagen, con text encoder Qwen2.5-VL-7B-Instruct y VAE propio |
| Parametros totales | 20.430.401.088 (metadatos del Hub, pesos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (transformador), Q4_0 (text encoder), F16 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | unknown |
| Formato de pesos | GGUF (transformador, text encoder, mmproj) y safetensors (VAE) |

Componentes de la build, segun la model card:

| Componente | Archivo | Tamano aproximado |
|---|---|---|
| Transformador | `qwen-image-edit-2511-uncensored-Q4_K_M.gguf` | 11,7 GB |
| Text encoder | `Qwen2.5-VL-7B-Instruct-q4_0.gguf` | 4,43 GB |
| mmproj | `Qwen2.5-VL-7B-Instruct-mmproj-f16.gguf` | 1,35 GB |
| VAE | `qwen_image_vae.safetensors` | 254 MB |

## Arquitectura y entrenamiento

El modelo parte de Qwen-Image-Edit-2511, un transformador de difusion para edicion de imagen, y se distribuye en formato GGUF para su ejecucion en ComfyUI mediante un GGUF Loader actualizado (`comfyui-gguf-loader`, instalado desde el canal remoto del ComfyUI Manager). La model card no detalla la arquitectura interna (atencion, numero de capas, dimensiones), la composicion del dataset ni el volumen de tokens o imagenes de entrenamiento: esa informacion no esta disponible.

Sobre el modelo base se han fusionado dos LoRA: uno Turbo de tipo Lighting de 4 pasos y uno NSFW. La fusion es estatica, es decir, los pesos resultantes ya contienen ambos ajustes y no requieren cargar LoRA por separado. El autor recomienda un CFG de 1.0 para las variantes turbo, un rango de 4 pasos (minimo) a 16 pasos (maximo) y resoluciones desde 512x512 hasta 1024x1024. No se documentan procesos de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en 4 pasos, senalada por el autor como el punto fuerte del modelo.
- Edicion de imagen a imagen (image-to-image), incluyendo instrucciones en lenguaje natural como eliminar ropa o transferir un logotipo a una prenda.
- Edicion guiada por referencia visual: la muestra de la model card imprime un logotipo exacto de la imagen de entrada sobre una camiseta.
- Generacion rapida: 4 pasos minimos con CFG 1.0, lo que reduce el tiempo de inferencia frente a difusiones de 20-50 pasos.
- Contenido sin censura orientado a adultos (NSFW), con la advertencia del autor de que existen salvaguardas para contenido ilegal.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni soporte multilingue explicito.

## Casos de uso

- Generacion rapida de imagenes de concepto: con 4 pasos y CFG 1.0, el modelo permite iterar prompts de texto a imagen en segundos en una GPU consumer, util para bocetos visuales.
- Edicion por instrucciones en lenguaje natural: se parte de una imagen y se le aplica un prompt descriptivo; la muestra de la model card transfiere un logotipo a una camiseta, lo que sirve para prototipos de merchandising.
- Pipelines de image-to-image en ComfyUI: integrable mediante el GGUF Loader actualizado y el workflow de ejemplo publicado, adecuado para flujos de trabajo artistico que necesiten edicion rapida.
- Prototipado de contenido para adultos en entornos privados: el LoRA NSFW fusionado permite generar y editar imagenes de este tipo sin cargar LoRA adicionales, siempre que el operador asuma la responsabilidad legal del contenido.
- Investigacion sobre fusion de LoRA: el repositorio sirve como ejemplo practico de fusion estatica de dos LoRA (Turbo y NSFW) sobre un modelo de difusion GGUF, reproducible con los componentes listados.
- Pruebas de cuantizacion GGUF en difusion: los archivos Q4_K_M y Q4_0 permiten evaluar el impacto de la cuantizacion en calidad y latencia sobre un modelo de 20.000 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los componentes suman aproximadamente 18,2 GB (11,7 GB de transformador + 4,43 GB de text encoder + 1,35 GB de mmproj + 0,25 GB de VAE); con overhead de ejecucion en ComfyUI conviene contar con 20-24 GB de VRAM.
- GPU recomendadas: no disponibles en la documentacion; por el tamano de los pesos encajan tarjetas de 24 GB o mas, como RTX 4090 o RTX 5090, y GPUs de datacenter como A100 o H100.
- GPU consumer: es viable en tarjetas de 24 GB tras cargar el text encoder, aunque no hay confirmacion oficial del autor.
- Opciones de despliegue: ComfyUI con `comfyui-gguf-loader` (requisito explicito de la model card) y el workflow de ejemplo `qwen_image_edit_nsfw.json`. No se documentan vLLM, Ollama, llama.cpp ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles; el autor solo indica 4 pasos con CFG 1.0 como configuracion minima.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `leinops/qwen-image-edit-uncensored-GGUF` | 20.430.401.088 | GGUF Q4_K_M | unknown | No disponible | 0 descargas | Fusion Turbo + NSFW |
| `Phr00t/Qwen-Image-Edit-Rapid-AIO` | No disponible | No disponible | No disponible | No disponible | Modelo base | Sin fusion NSFW documentada |
| `Qwen/Qwen-Image-Edit-2511` | No disponible | No disponible | No disponible | No disponible | Modelo base original | Sin fine-tune NSFW |
| `ChrisColeTech/qwen-image-edit-uncensored-GGUF` | No disponible | GGUF | No disponible | No disponible | Referenciado en la model card | Build similar con workflow |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada salvo su papel como base o referencia en la model card.

## Limitaciones y advertencias

- Licencia "unknown": no hay autorizacion explicita de uso comercial; cualquier despliegue en produccion requiere revision legal previa.
- El propio autor reconoce que la edicion no es el punto fuerte del modelo y que necesita mas ajuste para ediciones NSFW mas fuertes.
- Contenido para adultos (NSFW): la model card indica salvaguardas para contenido ilegal, pero el operador es responsable del uso; no es apto para entornos sin control.
- Riesgo de alucinacion visual: no hay evaluacion publicada de fidelidad de la edicion ni de preservacion de identidad o marcas.
- Resolucion acotada: la configuracion recomendada oscila entre 512x512 y 1024x1024; no se documenta soporte para resoluciones mayores.
- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta.
- Se requiere un GGUF Loader actualizado desde el canal remoto de ComfyUI Manager; versiones antiguas pueden no cargar los pesos.
- Idiomas y capacidades multilingues no documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/leinops/qwen-image-edit-uncensored-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base (Phr00t): https://huggingface.co/Phr00t/Qwen-Image-Edit-Rapid-AIO
- Build de referencia con workflow: https://huggingface.co/ChrisColeTech/qwen-image-edit-uncensored-GGUF
- Workflow de ejemplo: https://huggingface.co/ChrisColeTech/qwen-image-edit-uncensored-GGUF/resolve/main/workflow_example/qwen_image_edit_nsfw.json
