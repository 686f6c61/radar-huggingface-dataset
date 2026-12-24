# AI-KSK/ksk-video-161-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-161-comfyui-workflows` no es un modelo de aprendizaje automatico, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como parte del episodio 161 de su serie de videos sobre IA. Contiene un unico archivo JSON de grafo con 146 nodos y una imagen de portada, y su proposito es reproducir una comparativa de generacion de imagen entre los modelos Qwen-Image 2512, Flux 2, Z-Image y la familia Flux 2 Klein (variantes de 4B y 9B) evaluando realismo, seguimiento de instrucciones y renderizado de texto.

El valor del repositorio esta en la configuracion: la disposicion de nodos, los parametros de muestreo, los LoRA seleccionados y el registro de ajustes que fallaron. Los pesos de los modelos referenciados son de terceros (Black Forest Labs para Flux, Alibaba/Qwen para Qwen-Image, Z-Image Turbo, entre otros) y no se redistribuyen en el repositorio, cuyo tamano es de 0,0 GB.

Es relevante para desarrolladores que quieran replicar una comparativa multivariante de generacion de imagen en ComfyUI sin reconstruir a mano el cableado de 17 archivos de pesos distintos, aunque la ausencia de pesos, de documentacion de hardware y de benchmarks medidos limita su reproducibilidad inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows en JSON para ComfyUI, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian archivos bf16, fp8mixed y fp8_scaled de terceros) |
| Idiomas soportados | `en`, `zh` (prompts y documentacion) |
| Licencia | Apache-2.0 (contenido del repositorio); pesos de terceros bajo sus propios terminos |
| Formato de pesos | No aplica (el repositorio no incluye pesos; las referencias son a archivos `.safetensors` de terceros) |

## Arquitectura y entrenamiento

No hay entrenamiento: el artefacto es un grafo de ComfyUI exportado, con 146 nodos, que contiene 13 `CLIPTextEncode`, 8 `VAELoader`, 8 `CLIPLoader`, 8 `UNETLoader`, 8 nodos `String Literal`, 8 `AddLabel` y 4 nodos de carga de LoRA. El grafo se conserva tal como se ejecuto, sin limpieza posterior del layout.

Los grafos referencian por nombre exacto de archivo los siguientes pesos de terceros: `Flux2TurboComfyv2.safetensors`, `Qwen-Image-2512-Lightning-4steps-V1.0-bf16.safetensors`, `Wuli-Qwen-Image-2512-Turbo-LoRA-4steps-V2.0-bf16(1).safetensors`, `ae.safetensors`, `flux-2-klein-4b.safetensors`, `flux-2-klein-9b.safetensors`, `flux-2-klein-base-4b.safetensors`, `flux2-vae.safetensors`, `flux2_dev_fp8mixed.safetensors`, `linflux_000004500.safetensors`, `mistral_3_small_flux2_fp8.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_3_4b.safetensors`, `qwen_3_8b_fp8mixed.safetensors`, `qwen_image_2512_bf16.safetensors`, `qwen_image_vae.safetensors` y `z_image_turbo_bf16.safetensors`. La resolucion es por nombre literal, por lo que renombrar o mover archivos rompe los loaders. Los modelos subyacentes que se evaluan son Qwen-Image / Qwen-Image-Edit, Z-Image Turbo (modelo de imagen de 8 pasos) y la familia FLUX.

## Capacidades

- Generacion de imagen texto-a-imagen mediante el grafo de ComfyUI, con entrada de imagenes fijas y prompt de texto y salida en PNG.
- Evaluacion comparativa de cuatro rutas de generacion en un mismo grafo: Qwen-Image 2512, Flux 2, Z-Image y Flux 2 Klein 4B/9B.
- Carga y combinacion de adaptadores LoRA sin recablear el grafo (4 nodos de carga de LoRA).
- Flujos con variantes HIGH/LOW emparejadas para modelos segmentados en dos ficheros (p. ej. `flux2_dev_fp8mixed` y EL emparejado correspondiente).
- Inspeccion de nodos intermedios de previsualizacion antes de lanzar una renderizacion completa.
- No soporta, por si mismo: generacion de texto, codigo, tool calling, agentes, vision, audio ni razonamiento multietapa. Dichas capacidades pertenecerian a los modelos de terceros referenciados, no a este repositorio.

## Casos de uso

- Reproduccion de la comparativa del episodio 161: abrir el grafo `2512 _ Flux 2 _ Z Image _ Klein对比测试.json`, cargar los 17 pesos y ejecutar las cuatro rutas para comparar realismo, fidelidad al prompt y renderizado de tipografia con las mismas semillas.
- Auditoria de configuracion de nodos: al contener el grafo original con los ajustes tal como se ejecutaron, sirve como referencia de parametros (steps, CFG, sampler, emparejamiento HIGH/LOW) para quien quiera trasladar la receta a su propio pipeline de ComfyUI.
- Base para analisis de fallos de renderizado de texto: el episodio documenta que el resultado de 4B se interpreta como patron impreso y que el rotulado de un cartel se debe evaluar aparte; el grafo permita aislar esa etapa y repetirla.
- Prototipado de tuberias de generacion de imagen con carga intercambiable de LoRA: los 4 nodos de carga permiten cambiar un estilo o adaptador sin rehacer el cableado, util para probar estilos en lotes pequenos.
- Punto de partida para despliegue en RunningHub o ModelScope: el repositorio enlaza copias ejecutables en RunningHub y un espejo en ModelScope, de modo que un equipo sin GPUs locales puede ejecutar la comparativa en la nube y despues replicar el grafo en local.
- Material de formacion interna: al tratarse de un grafo de 146 nodos con etiquetas (`AddLabel`) y literales de cadena, se puede usar para explicar a un equipo como se organiza una comparativa multivariante dentro de ComfyUI.
- Integracion experimental en un pipeline de evaluacion de modelos de imagen: exportar los PNG generados y puntuarlos con un evaluador externo por instruccion, texto y estructura en una matriz 2512 / Flux 2 / Z-Image / Klein 4B / Klein 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no publica benchmark de tiempo de reloj porque el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y que cualquier cifra sin esos parametros carece de sentido. Tampoco hay tabla numerica de calidad percibida: las conclusiones del episodio son cualitativas (por ejemplo, que la iluminacion y la tela se consideran mas equilibradas en Flux 2 que en el modelo de 4B).

## Requisitos de hardware

- VRAM: no disponible. El repositorio no publica cifras y depende de los modelos de terceros cargados (los archivos referenciados llegan a bf16 y fp8_scaled).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los grafos incluyen configuraciones de fp8mixed y fp8_scaled, pero la card no confirma en que GPU se ejecutaron.
- Despliegue: ComfyUI (build reciente) con la extension ComfyUI-Easy-Use; alternativa gestionada mediante RunningHub (dos copias ejecutables enlazadas) y espejo en ModelScope.
- Latencia y throughput: no disponible. La card advierte que depende de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

El objeto comparado aqui no es un modelo sino un repositorio de workflows. Como referencias de la misma categoria (grafos de ComfyUI publicados para comparativas de imagen):

| Repositorio / alternativa | Contenido | Modelos que referencian | Coste de reproduccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK Ep. 161 (este repo) | 1 grafo, 146 nodos, 1 imagen de portada, 0 GB | Flux 2, Flux 2 Klein 4B/9B, Qwen-Image 2512, Z-Image Turbo | Requiere descargar 17 pesos de terceros | Apache-2.0 (grafo); pesos de terceros | Hugging Face, ModelScope, dos copias en RunningHub |
| Repositorios oficiales de Black Forest Labs (Flux / Flux 2) | Grafos y docs de la familia Flux, variantes dev/fp8 | Flux, Flux 2 | Acceso a pesos de la propia organizacion | Terminos propios del fabricante | Black Forest Labs / Hugging Face |
| Repositorios oficiales de Qwen-Image (Alibaba) | Grafos + pesos del modelo | Qwen-Image, Qwen-Image-Edit | Descarga de los propios pesos | Terminos propios del fabricante | Hugging Face / ModelScope |
| Espejo ModelScope de esta misma serie | Copia del repositorio en ModelScope | Los mismos | Igual al anterior | Apache-2.0 (grafo) | ModelScope |

No se dispone en la informacion proporcionada de una comparativa numerica de calidad entre los modelos que el repositorio evalua: las conclusiones son cualitativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni pipeline de inferencia: es solo el grafo y una portada. Sin descargar los 17 archivos de terceros y ajustar los loaders, no funciona.
- Los grafos resuelven los pesos por nombre exacto de archivo: renombrar o reubicar los archivos rompe los loaders, en silencio o con error segun el nodo.
- Apilar varios LoRA multiplica su efecto en vez de mezclarlo; la propia card recomienda cargar un solo movimiento o estilo a la vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin tocar el JSON.
- Licencia: el contenido del repositorio es Apache-2.0, pero los pesos referenciados (Flux 2, Flux 2 Klein, Qwen-Image, Z-Image Turbo, Mistral 3 Small, Qwen 2.5 VL) son releases de terceros con sus propios terminos y restricciones para uso comercial; hay que revisarlos por separado antes de produccion.
- La card incluye un enlace de afiliado (88API) con divulgacion de comision: conviene tratarlo como contenido promocional, no como parte tecnica.
- No hay benchmarks de latencia ni de calidad medidos; no hay guia de VRAM ni de resolucion por modelo.
- Idioma: prompts y titulos mezclan chino y ingles; la documentacion tecnica esta en ingles y las conclusiones del autor, parcialmente en chino.
- Las conclusiones cualitativas sobre que modelo gana en realismo, instruccion, texto o estructura son las del autor del episodio, no una evaluacion controlada con metricas objetivas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-161-comfyui-workflows
- Tutorial en video (chino, Bilibili): https://www.bilibili.com/video/BV1htrDBhEEX/
- Tutorial en video (YouTube): https://www.youtube.com/watch?v=9AAx3cGuBD8
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2012077264858521602?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999288399241216?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-161-comfyui-workflows
- Plataforma de API enlazada como afiliado: https://88api.ai/sign-up?aff=usx3
