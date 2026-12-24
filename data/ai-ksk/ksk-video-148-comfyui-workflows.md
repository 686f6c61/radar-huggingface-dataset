# AI-KSK/ksk-video-148-comfyui-workflows

## Resumen

AI-KSK/ksk-video-148-comfyui-workflows no es un modelo de IA, sino un repositorio de grafos de trabajo (workflows) para ComfyUI publicados como parte del episodio 148 de la serie AI-KSK. Los grafos encadenan dos modelos de terceros: Qwen-Image-Edit-2511, para edicion de imagen guiada por texto, y SeedVR2, para restauracion y reescalado a megapixeles. El repositorio incluye 3 archivos JSON con 71 nodos en total y una imagen de portada generada en la ejecucion registrada.

El aporte concreto es el cableado de los nodos, los ajustes de los loaders y la documentacion de lo que fallo, no los pesos. AI-KSK declara explicitamente que no entreno los modelos ni redistribuye sus pesos; el repositorio pesa 0.0 GB. Es relevante ahora porque documenta una ruta practica de relighting con LoRA (enfasis de luz y sombra) combinada con un reescalado por tiles, un flujo habitual para produccion de imagen en estudios pequenos que trabajan con ComfyUI local.

La licencia del repositorio es Apache-2.0, pero los modelos referenciados tienen sus propios terminos, lo que conviene verificar antes de cualquier uso comercial. El repositorio no tiene descargas ni likes registrados y fue actualizado el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows JSON para ComfyUI que orquestan Qwen-Image-Edit-2511 y SeedVR2 |
| Parametros totales | No disponible (depende de los modelos de terceros referenciados: Qwen-Image-Edit-2511 bf16, Qwen2.5-VL 7B fp8, LoRA, SeedVR2 7B Q4_K_M) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos bf16, fp8_scaled y GGUF Q4_K_M de SeedVR2) |
| Idiomas soportados | No disponibles (las notas y la documentacion del autor estan en chino e ingles) |
| Licencia | Apache-2.0 (solo para los grafos y notas del repositorio; los pesos son de terceros) |
| Formato de pesos | No aplica: el repositorio no contiene pesos. Los grafos referencian archivos .safetensors y .gguf por nombre exacto |

## Arquitectura y entrenamiento

El repositorio contiene tres grafos de ComfyUI con 27, 27 y 17 nodos respectivamente: dos rutas de edicion con Qwen-Image-Edit-2511 (una de edicion multi-imagen y otra de edicion de una sola imagen con una variante "anti-desplazamiento") y una ruta de reescalado masivo por tiles. La composicion de nodos documentada incluye LoadImage (7), ImageScaleToTotalPixels (6), TextEncodeQwenImageEditPlus (4), LoraLoaderModelOnly (4), GetImageSize+ (4) y Image Comparer de rgthree (3), entre otros.

Los modelos subyacentes son Qwen-Image-Edit-2511 (con un LoRA de luz y sombra y una variante Lightning de 4 pasos en bf16), el codificador de texto Qwen2.5-VL 7B en fp8 escalado, los VAE de Qwen-Image y SeedVR2 en GGUF Q4_K_M. No hay entrenamiento propio, ni datos de entrenamiento, ni procesos de RLHF o DPO asociados a este repositorio. La innovacion tecnica es operativa: carga de LoRA intercambiable sin recablear el grafo, comparadores de imagen intermedios y un escenario de reescalado por tiles separado del de edicion.

## Capacidades

- Edicion de imagen guiada por texto con Qwen-Image-Edit-2511, tanto con una como con varias imagenes de entrada.
- Relighting mediante LoRA de luz y sombra: enfasis de sombreado en ropas, superficies y objetos, con direccion de luz controlada por prompt.
- Composicion de escenas con dos sujetos (el propio autor describe un ejemplo de composicion en una cafeteria).
- Reescalado y restauracion a megapixeles con SeedVR2 en modo tiled, pensado para imagenes de gran resolucion.
- Carga de adaptadores LoRA intercambiables por nodo LoraLoaderModelOnly, sin cambiar el cableado.
- Salida en PNG a partir de imagenes fijas y prompts de texto.
- Integracion con el ecosistema ComfyUI (ComfyUI-TTP tile tools, ComfyUI-SeedVR2, ComfyUI-Easy-Use, rgthree-comfy).
- No es un modelo de chat: no hay tool calling, agentes, generacion de texto libre ni capacidades multilingues documentadas.

## Casos de uso

- Relighting de retratos o bodegones: cargar la imagen en la ruta de edicion individual con el LoRA de luz y sombra activo y ajustar el prompt de direccion de luz; util para corregir iluminacion de fotos tomadas con flash o con luz plana.
- Composicion publicitaria con dos sujetos: la ruta multi-imagen permite colocar dos figuras en una escena y despues aplicar el LoRA para homogeneizar sombras en ropa y superficies, un flujo tipico de anuncios de hosteleria o moda.
- Restauracion y ampliacion de archivo historico: la ruta de SeedVR2 en tiles lleva capturas o escaneos de baja resolucion a resoluciones de megapixeles manteniendo detalle, util para impresion o archivo digital.
- Generacion de fondos y variantes de producto: iterar prompts de luz y sombra sobre una misma foto de producto sin cambiar el grafo, y comparar variantes con los nodos Image Comparer antes de elegir.
- Automatizacion de pipelines de Post-produccion: guardar los JSON y ejecutarlos por lotes (con los pesos en rutas fijas) para procesar un catalogo de imagenes con las mismas instrucciones de luz.
- Aprendizaje y reproduccion de resultados: los grafos conservan la configuracion exacta de la ejecucion registrada (seed, settings incomodos incluidos), lo que sirve para auditar que ajuste produjo que resultado antes de escalar a produccion.
- Prototipado de LoRA: el nodo LoraLoaderModelOnly permite probar adaptadores de estilo o relight sin recablear, util para comparar dos LoRA uno a uno y registrar la diferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo de ejecucion porque dependen de GPU, resolucion, numero de pasos y ajustes de offload. Tan solo se documentan datos estructurales: 3 grafos, 71 nodos en total y 27/27/17 nodos por archivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos referenciados: Qwen-Image-Edit-2511 en bf16 mas Qwen2.5-VL 7B en fp8 y los VAE suele exigir 24 GB o mas, y el branch Lightning de 4 pasos reduce pasos pero no el peso base; SeedVR2 7B en GGUF Q4_K_M es la ruta mas ligera de reescalado.
- GPU recomendadas: no disponible en el repositorio. Por los tamanos de los pesos referenciados, la inferencia completa en bf16 encaja en A100 40/80 GB, H100 o RTX 4090/A6000 de 24 GB con offload parcial.
- Cabe en GPU de consumo: probable con cuantizacion GGUF (SeedVR2 Q4_K_M) y cargando un solo modelo a la vez; bf16 completo no es viable en GPUs por debajo de 24 GB.
- Opciones de despliegue: ComfyUI con los custom nodes ComfyUI-TTP tile tools, ComfyUI-SeedVR2, ComfyUI-Easy-Use y rgthree-comfy. El autor enlaza 7 copias ejecutables en RunningHub con los mismos grafos.
- Latencia y throughput estimados: no disponibles; varia con resolucion, pasos y offload.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Modelos subyacentes | Licencia | Publicado |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-148-comfyui-workflows | Grafos ComfyUI | 3 JSON, 71 nodos, 1 imagen de portada | Qwen-Image-Edit-2511, SeedVR2, LoRA | Apache-2.0 (grafos) | 2026-11-29 |
| Qwen-Image-Edit-2511 (modelo oficial) | Modelo de edicion de imagen | Pesos safetensors | Qwen-Image-Edit-2511 | No disponible en la informacion | No disponible |
| SeedVR2 (modelo oficial) | Modelo de restauracion/reuperacion | Pesos safetensors y GGUF | SeedVR2 7B | No disponible en la informacion | No disponible |
| Otros workflows de ComfyUI para relighting | Grafos ComfyUI | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas con otros repositorios de workflows dentro de la informacion proporcionada; la comparacion relevante es generica: otros repositorios de ComfyUI suelen distribuir grafos con configuraciones similares y sin pesos, pero no se han localizado con datos verificables.

## Limitaciones y advertencias

- Carga por nombre exacto de archivo: los nodos loaders resuelven los pesos por nombre literal; renombrar o mover archivos a subcarpetas distintas provoca fallos silenciosos o visibles segun el nodo. Es la causa mas frecuente de que un grafo correcto falle.
- Apilamiento de LoRA: cargar varios LoRA multiplica sus efectos en lugar de mezclarlos; el autor recomienda cargar uno a la vez.
- Dependencia de version: los resultados dependen de hardware y version de ComfyUI; un grafo puede funcionar en un build y fallar en otro sin cambios en el JSON.
- Idioma de la documentacion: notas y tutoriales estan en chino; los videos en Bilibili y YouTube son la fuente principal de explicacion.
- Licencias de terceros: el Apache-2.0 cubre solo los grafos y notas del repositorio; los pesos de Qwen-Image-Edit-2511, SeedVR2 y el LoRA tienen sus propios terminos y no se redistribuyen, por lo que el uso comercial debe verificarse por separado.
- Sin benchmarks ni datos de calidad: no hay metricas objetivas de fidelidad de edicion ni de calidad de reescalado; la valoracion se basa en las imagenes de portada y en la grabacion del episodio.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluacion de sesgos ni de fidelidad de las ediciones documentada en el repositorio.
- Enlaces de afiliado: el autor incluye un enlace de referido a una plataforma de API (88API) y declara comision; los enlaces de RunningHub incluyen codigo de invitacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-148-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1DgvWBiEMG/
- Tutorial en YouTube: https://www.youtube.com/watch?v=K33Vs_x7Tuo
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2005600933931352066?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2005600974947450882?inviteCode=rh-v1111
- RunningHub (copia ejecutable 3): https://www.runninghub.ai/post/2005617652724891650?inviteCode=rh-v1111
- RunningHub (copia ejecutable 4): https://www.runninghub.ai/post/2072999326911340544?inviteCode=rh-v1111
- RunningHub (copia ejecutable 5): https://www.runninghub.ai/post/2072999327406268416?inviteCode=rh-v1111
- RunningHub (copia ejecutable 6): https://www.runninghub.ai/post/2072999327930556416?inviteCode=rh-v1111
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
