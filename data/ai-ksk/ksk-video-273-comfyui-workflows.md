# AI-KSK/ksk-video-273-comfyui-workflows

## Resumen

AI-KSK/ksk-video-273-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de grafos de ComfyUI publicado por el usuario AI-KSK dentro de su serie de episodios tecnicos. El repositorio reune seis flujos de trabajo en formato JSON orientados al acabado y escalado de imagenes a 4K y 6K sobre modelos Krea 2 y Qwen-Image, con 101 nodos en total repartidos entre `CLIPTextEncode`, `UNETLoader`, `VAEDecode`, `SaveImage`, `CLIPLoader` y `VAELoader`.

El valor practico del repositorio esta en el cableado y los ajustes: los grafos se guardan tal como se ejecutaron, incluyendo rutas de pesos por nombre exacto y cadenas de muestreo que combinan variantes Turbo y RAW, LoRAs de terceros, VAEs de Wan y Qwen-Image y modelos de upscale tipo Real-ESRGAN. No se redistribuyen pesos ni se entrena ningun modelo, por lo que el repositorio no contiene parametros, arquitectura ni contexto propios.

Es relevante ahora porque documenta una cadena de postprocesado concreta (desbloqueo de textura, fusion de modelos, muestreo Clownshark x WanVAE y escalado 4K/6K) que suele ser dificil de reproducir sin los archivos exactos y sin conocer las dependencias. El repo pesa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos de ComfyUI sobre modelos de terceros (Krea 2, Qwen-Image) |
| Parametros totales | No disponible (no se redistribuyen pesos) |
| Parametros activos | No disponible (no es un modelo MoE propio) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a pesos fp8 y bf16 en los nombres de archivo, no se distribuyen |
| Idiomas soportados | Ingles (etiqueta `en` del repositorio) |
| Licencia | `other` en la metadata de Hugging Face; el README declara Apache-2.0 para los grafos y notas, y terminos propios para los modelos de terceros |
| Formato de pesos | No aplica: los grafos son JSON de ComfyUI; los pesos referenciados son `.safetensors` y `.pth` de terceros |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni entrenamiento asociado a este repositorio. Los seis grafos de ComfyUI estan construidos sobre modelos Qwen-Image y Qwen-Image-Edit, junto con variantes de Krea 2 (Turbo y RAW), LoRAs adicionales como `krea2_turbo_lora_rank_64_bf16.safetensors` o `QJ_Krea2_Lora_E15_mk2.safetensors`, el VAE de Qwen-Image, el VAE de Wan 2.1 y modelos de superresolucion como `RealESRGAN_x4plus.pth` y `4x_NMKD-Superscale-SP_178000_G.pth`.

La composicion de nodos de los grafos parseados es: `CLIPTextEncode` x11, `UNETLoader` x8, `VAEDecode` x7, `SaveImage` x7, `CLIPLoader` x6 y `VAELoader` x6, con 101 nodos en total. Los autores declaran explicitamente que no entrenaron ninguno de los modelos referenciados, que no los redistribuyen y que su aportacion se limita al cableado, los ajustes y el registro de fallos. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas propias.

## Capacidades

- Generacion y edicion de imagenes por prompt de texto mediante grafos de ComfyUI.
- Desbloqueo de textura y control de condiciones en un flujo dedicado.
- Fusion de modelos Turbo y RAW en un grafo especifico (`Krea2合并模型实现.json`).
- Muestreo con combinacion Clownshark x WanVAE (`Krea2新采样成片引擎｜Clownshark×WanVAE质感版.json`).
- Escalado y acabado de alta resolucion a 4K y 6K (`Krea2巨幅成片引擎｜4K_6K高清放大链.json`).
- Dos rutas bifasicas RAW x Turbo: borrador con RAW y cierre con Turbo.
- Entrada de texto y salida de imagenes PNG.
- No se documentan capacidades de tool calling, agentes, audio ni video, pese al nombre del repositorio.

## Casos de uso

- Acabado de imagenes generadas a 4K: usar el grafo `Krea2巨幅成片引擎｜4K_6K高清放大链.json` tras generar un borrador, aplicando la cadena de upscale con Real-ESRGAN y NMKD Superscale.
- Iteracion rapida de concepto: ejecutar la ruta bifasica RAW x Turbo para obtener un borrador con RAW y cerrar con Turbo, reduciendo el coste de pasos en pruebas de direccion de arte.
- Reproduccion de resultados publicados: los grafos conservan los ajustes originales, de modo que fijando la misma semilla y los mismos pesos se puede comparar con las imagenes de portada del repositorio.
- Ajuste de textura y detalle fino: el grafo de desbloqueo de textura con control de condiciones permite reforzar microdetalle antes de un upscale.
- Integracion en pipelines de ComfyUI existentes: los JSON son importables directamente en instalaciones recientes de ComfyUI con rgthree-comfy y Comfyroll.
- Depuracion de fallos por etapas: al estar los grafos encadenados, se puede reejecutar solo la etapa que falla en lugar de rehacer todo el render.
- Comparacion de variantes de VAE y muestreo: el grafo Clownshark x WanVAE permite evaluar el efecto del VAE de Wan frente al de Qwen-Image en la misma imagen de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README indica explicitamente que no se publica ningun benchmark de tiempo de reloj, porque el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos de terceros referenciados (Krea 2 y Qwen-Image en fp8 o bf16), del upscaler y de la resolucion de salida (4K/6K).
- GPU recomendadas: no disponibles en la documentacion. Los grafos usan pesos fp8 y bf16, lo que sugiere GPUs con soporte de precision reducida, pero el repositorio no especifica modelos.
- Encaje en GPU de consumo: no confirmado; el repositorio no documenta pruebas en GPUs de consumo.
- Opciones de despliegue: ComfyUI (version reciente), con las extensiones rgthree-comfy y Comfyroll. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a grafos de difusion.
- Latencia y throughput: no disponible; el README descarta publicar tiempos sin detallar GPU, resolucion, pasos y offload.
- Nota de entorno: los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una compilacion puede fallar en otra sin cambios en el JSON.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo sino una coleccion de grafos, por lo que una comparativa por parametros, contexto o licencia no es aplicable. Como referencia de categoria, los flujos compiten con otras colecciones de workflows de ComfyUI para Krea 2 y Qwen-Image publicadas en Civitai y ModelScope, pero no se dispone de datos comparativos medidos.

| Aspecto | Este repositorio | Alternativas de la misma categoria |
|---|---|---|
| Tipo | 6 grafos JSON de ComfyUI | Colecciones de workflows de ComfyUI |
| Parametros | No aplica (pesos de terceros) | No aplica |
| Licencia | `other` en HF; Apache-2.0 declarada para grafos y notas | Variable segun autor |
| Rendimiento medido | No publicado | No disponible |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas comun de fallo segun el propio README.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo valido puede dejar de funcionar tras actualizar sin tocar el JSON.
- La metadata de Hugging Face marca la licencia como `other`; el README declara Apache-2.0 solo para los grafos y notas, mientras que los modelos referenciados tienen terminos propios de terceros. Hay que revisar cada licencia antes de uso comercial.
- El repositorio no redistribuye pesos, por lo que no es autocontenido: requiere descargar manualmente mas de veinte archivos de modelos, LoRAs y VAEs.
- Varios nombres de archivo referenciados incluyen la etiqueta `nsfw` (por ejemplo `Krea2-Turbo_fp8_nsfw.safetensors` y `snofs_krea_000017500.safetensors`), lo que implica riesgo de contenido no apto para produccion sin filtros adicionales.
- El idioma declarado es unicamente ingles; no hay garantia de comportamiento con prompts en castellano.
- No hay benchmarks ni tiempos de ejecucion publicados, por lo que no se puede estimar coste operativo a partir del repositorio.
- Riesgo de alucinacion: no aplica como modelo de lenguaje, pero si aplica el riesgo propio de los modelos de difusion de terceros, no evaluado aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-273-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1oUTt6ZEEp/
- Tutorial en YouTube: https://www.youtube.com/watch?v=afMDpUkbO04
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2072998793915965440?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2073054390679859202?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2073054397298470914?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2073054420522332162?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 5: https://www.runninghub.ai/post/2073054429573640194?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 6: https://www.runninghub.ai/post/2073088665571643394?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-273-comfyui-workflows
- Civitai, Krea2 Merged Model Implementation Workflow: https://civitai.com/models/2753672
- Civitai, Krea2 Dual-Phase Rendering RAW Draft Turbo Finishing Workflow: https://civitai.com/models/2753689
- Civitai, Krea2 Merged Model Workflow (Episode 273): enlace truncado en la model card, no disponible completo
