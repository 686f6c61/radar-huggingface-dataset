# AI-KSK/ksk-video-200-comfyui-workflows

## Resumen

AI-KSK/ksk-video-200-comfyui-workflows es un repositorio de Hugging Face que no contiene pesos de un modelo generativo entrenado, sino un conjunto de flujos de trabajo (workflows) de ComfyUI y notas de tutorial para la familia Z-Image Turbo, un modelo de generacion de imagenes texto-a-imagen. Lo publica el usuario AI-KSK y se distribuye con licencia "other" y un tamano de repositorio de 0.0 GB, lo que confirma que no aloja checkpoints propios.

El contenido documenta un experimento A/B con semilla fija sobre tres complementos de Z-Image Turbo: un codificador de texto mejorado (enhanced encoder), un LoRA Flow-DPO y un LoRA Ultra Real, ademas de su combinacion con ControlNet para renderizado segmentado. Los grafos incluidos describen ramas de KSampler a 9 pasos, CFG 1, sampler euler y denoise 1, con el UNET z_image_turbo_bf16.safetensors, el CLIP qwen_3_4b.safetensors (o su variante GGUF Qwen3-4b-Z-Image-Engineer-V4-F16.gguf) y el VAE ae.safetensors.

Es relevante ahora porque Z-Image Turbo es una arquitectura de difusion de pocos pasos que se esta adoptando en entornos ComfyUI, y estas notas recogen observaciones practicas sobre adherencia al prompt, color, detalle y control de pose que los usuarios de pipelines texto-a-imagen necesitan para ajustar pesos y pasos. No obstante, se trata de material de tutorial con un unico prompt y una unica semilla, no de una evaluacion sistematica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows ComfyUI para Z-Image Turbo, no un modelo propio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona un encoder en formato GGUF F16: Qwen3-4b-Z-Image-Engineer-V4-F16.gguf) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | no disponible (el repo no contiene pesos; los workflows referencian safetensors y GGUF) |

## Arquitectura y entrenamiento

El repositorio no define ni entrena un modelo. Describe grafos de ComfyUI que orquestan componentes de la familia Z-Image Turbo: un UNET de difusion (z_image_turbo_bf16.safetensors), un codificador de texto basado en Qwen 3 de 4B (qwen_3_4b.safetensors, cargado tambien como lumina2 en la comparacion completa) y el VAE ae.safetensors. Sobre esa pila se aplican LoRAs: zit_fdpo_v1 (Flow-DPO) y lenovo__z (Ultra Real), con pesos que van de 1.0 a 0.72.

El grafo de comparacion tiene 47 nodos y cuatro ramas de KSampler a 9 pasos, CFG 1, sampler euler, scheduler simple y denoise 1. El grafo completo tiene 180 nodos e incorpora un segundo codificador qwen_3_4b cargado como lumina2, ImageScaleBy lanczos 1.5 en cuatro ramas y CFGGuider fijado a 1. No se detallan datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO mas alla de la existencia del LoRA Flow-DPO. La afirmacion de "+60% data" del codificador mejorado se atribuye al autor de dicho codificador, no a este repositorio.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante flujos ComfyUI sobre Z-Image Turbo.
- Aplicacion de LoRA Flow-DPO para mejorar color e iluminacion percibidos.
- Aplicacion de LoRA Ultra Real para detalle y realismo (con advertencia de degradacion a peso 1.0).
- Uso de un codificador de texto mejorado para aumentar la adherencia al prompt.
- Renderizado segmentado con ControlNet para control de pose.
- Carga de codificadores en formato safetensors o GGUF.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Ajuste de adherencia al prompt: usar el codificador mejorado para que los objetos solicitados (por ejemplo, un juego de te) aparezcan correctamente en la escena, segun las notas del autor.
- Mejora de color e iluminacion: aplicar el LoRA Flow-DPO a pesos entre 0.8 y 0.7 para obtener resultados mas satisfactorios en las cuatro ramas comparadas.
- Control de pose con ControlNet: emplear el modelo Turbo CN 2602 en el segmento de alto ruido para fijar la forma cuando el codificador mejorado rompe el control de pose.
- Ajuste de LoRA en segmentos de bajo ruido: aplicar LoRAs de ganancia solo en el segmento de bajo ruido (5 pasos), donde el peso 1.0 se considera seguro.
- Comparacion A/B controlada: reutilizar los grafos de 47 y 180 nodos con semilla fija para evaluar variantes de LoRA y codificador.
- Reproduccion de tutoriales: seguir los flujos publicados en RunningHub, ModelScope y Civitai para replicar el experimento en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas observaciones son cualitativas: el codificador mejorado corrige la adherencia al prompt, Flow-DPO ofrece el mejor color e iluminacion de las cuatro variantes, y Ultra Real a peso 1.0 degrada la imagen y reduce el detalle.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (los grafos estan en formato JSON de ComfyUI); se menciona carga de codificadores en GGUF.
- Latencia y throughput: no disponibles. Se documentan 9 pasos por rama en la comparacion y 5 pasos en el segmento de bajo ruido del renderizado con ControlNet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-200-comfyui-workflows | no disponible (repo de workflows) | no disponible | observaciones cualitativas | other | Hugging Face, ModelScope, Civitai |
| Z-Image Turbo (UNET base) | no disponible | no disponible | no disponible | no disponible | referenciado en los grafos |
| Qwen3-4b-Z-Image-Engineer-V4 (codificador) | 4B (segun nombre del archivo) | no disponible | no disponible | no disponible | referenciado en los grafos |

No disponible informacion suficiente para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es material de tutorial y workflows.
- Los resultados se basan en un unico prompt, una unica semilla y cuatro imagenes, por lo que no son concluyentes.
- La afirmacion de "+60% data" del codificador mejorado procede del autor de dicho codificador y no esta verificada aqui.
- Los pesos de los LoRA y el numero de pasos estan acoplados: si se cambia el numero de pasos del segmento de bajo ruido, hay que repetir las pruebas.
- El codificador mejorado rompe el control de pose en el renderizado segmentado con ControlNet.
- Ultra Real a peso 1.0 degrada la imagen y reduce el detalle.
- Licencia "other": es necesario revisar los terminos concretos antes de un uso comercial.
- El README incluye enlaces de afiliado y codigos de invitacion (RunningHub, 88API) que pueden beneficiar al autor.
- Idioma documentado: solo ingles.
- Riesgo de alucinacion y sesgos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-200-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=HtEpu6Yyvck
- Video en Bilibili: https://www.bilibili.com/video/BV19YP9zPEcJ
- RunningHub (post 1): https://www.runninghub.ai/post/2072999203321978880?inviteCode=rh-v1111
- RunningHub (post 2): https://www.runninghub.ai/post/2072999202441175040?inviteCode=rh-v1111
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-200-comfyui-workflows
- Civitai (comparativa): https://civitai.com/models/3066045
- Civitai (comparativa de prueba): https://civitai.com/models/3066046
- Recursos Z-Image en Quark: https://pan.quark.cn/s/7f51e959b863
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
