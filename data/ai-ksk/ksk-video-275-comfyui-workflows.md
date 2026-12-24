# AI-KSK/ksk-video-275-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-275-comfyui-workflows` no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) de ComfyUI publicados como episodio 275 de la serie AI-KSK. Contiene cuatro grafos verificados orientados a generación y edición de imagen sobre la familia Qwen-Image (concretamente Qwen-Image-Edit): muestreo en cuatro etapas RAW+Turbo, edición con LoRA de detalle, control espacial por mapa de profundidad y creación aleatoria de prompts.

El repositorio no redistribuye pesos ni entrena modelos: aporta el cableado de nodos, los ajustes y el registro de configuraciones que funcionaron (o fallaron). Los grafos suman 86 nodos repartidos en cuatro ficheros JSON, acompañados de 8 imágenes de portada generadas en la ejecución real. El interés práctico radica en que ofrece configuraciones reproducibles para técnicas de edición de imagen avanzadas en ComfyUI, un terreno donde la documentación escasa y los errores silenciosos de carga de pesos son habituales.

Los pesos referenciados son de terceros (Krea 2, Qwen-Image VAE, Depth Anything V2, LoRA de detalle y de control de profundidad) y deben obtenerse por separado; el repositorio no los incluye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: coleccion de workflows de ComfyUI sobre modelos Qwen-Image / Qwen-Image-Edit y Krea 2 |
| Parametros totales | No disponible (los pesos son de terceros, no redistribuidos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referenciados en los grafos: fp8, bf16, nvfp4 y fp32 (VAE) |
| Idiomas soportados | Ingles (tutorial); los prompts dependen del modelo subyacente |
| Licencia | `other` (en Hugging Face); el autor declara Apache-2.0 para grafos y notas |
| Formato de pesos | Los grafos cargan `.safetensors` y `.pth`; los workflows se distribuyen como JSON de ComfyUI |

## Arquitectura y entrenamiento

Los flujos se construyen sobre Qwen-Image y Qwen-Image-Edit, modelos de terceros que el autor no ha entrenado ni afirma como propios. El repositorio añade el cableado de nodos y la configuración de los grafos. La composición de nodos parseada incluye `CLIPTextEncode` ×5, `UNETLoader` ×5, `VAEDecode` ×5, `SaveImage` ×5, `SamplerCustomAdvanced` ×4 y `EmptyLatentImage` ×4, además de un nodo de carga de LoRA que permite intercambiar adaptadores sin recablear el grafo.

Los cuatro grafos cubren: muestreo RAW+Turbo en cuatro etapas con pares HIGH/LOW de ruido, edición de imagen con LoRA de mejora de detalle (`krea-detail-enhancer-exp.safetensors`), control espacial mediante mapa de profundidad (`depth-control-lora.safetensors` y `depth_anything_v2_vitl.pth`) y generación aleatoria de prompts. Los archivos de pesos referenciados incluyen variantes `krea2_raw_fp8_scaled`, `krea2_turbo_bf16`, `krea2_turbo_nvfp4`, `Krea2-Turbo_fp8_nsfw`, los VAE `qwen_image_vae`, `qwen_image_HDR_vae_fp32_comfy` y `wan_2.1_vae`, y `qwen3vl_4b_fp8_scaled`. No se documenta ningún proceso de entrenamiento, RLHF o DPO propio.

## Capacidades

- Edición y generación de imágenes fijas con ComfyUI (compatible con Qwen-Image / Qwen-Image-Edit).
- Muestreo Raw/Turbo en cuatro etapas con emparejamiento de ruido HIGH/LOW.
- Mejora de detalle mediante LoRA específico (`krea-detail-enhancer-exp.safetensors`).
- Control espacial por mapa de profundidad usando Depth Anything V2.
- Creación aleatoria de prompts.
- Etapa dedicada de upscale/restore dentro de al menos uno de los grafos.
- Sustitución de adaptadores LoRA sin recablear el grafo.
- Intercambio de archivos de pesos por Node en `UNETLoader`/`VAEDecode`.

## Casos de uso

- **Reproducción de pipelines de edición de imagen en ComfyUI**: cargar el grafo `Krea2 图像编辑与细节增强.json`, sustituir los loaders por las rutas locales de los pesos y ejecutar una pasada. Útil para equipos que quieren un punto de partida verificado en lugar de construir el grafo desde cero.
- **Restauración y upscaling en dos etapas**: el grafo incluye una fase explícita de upscale/restore, adecuada para flujos donde se edita a baja resolución y se restaura al final para no amplificar artefactos.
- **Control de composición por profundidad**: el grafo `Krea2 深度图空间控制.json` permite condicionar la imagen resultante al mapa de profundidad entrada, útil para cambiar apariencia manteniendo la geometría de la escena.
- **Generación de prompts aleatorios para iteración creativa**: `Krea2 随机提示词创作.json` produce variaciones de prompt sin escribir cada uno manualmente, orientado a sesiones de exploración cerrada y acotada.
- **Referencia para depurar fallos de carga de pesos**: dado que el autor deja constancia explícita de que los loaders resuelven por nombre exacto de fichero y que los grafos están tal como se ejecutaron, sirve como diagnóstico cuando una instalación falla silenciosamente al cargar `krea2_turbo_nvfp4` o `krea2_turbo_bf16`.
- **Base para pipelines de edición con LoRA intercambiable**: el nodo de carga de LoRA permite adjuntar distintos adaptadores sin rehacer el grafo, útil para equipos que producen varias variantes de una misma composición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no publica mediciones de wall-clock porque el tiempo de ejecución depende de la GPU, resolución, número de pasos y ajustes de offload, y que cualquier cifra sin esos parámetros sería engañosa. La composición de los grafos se describe únicamente a nivel de número de nodos (29, 18, 19 y 20 por fichero; 86 en total).

## Requisitos de hardware

- **VRAM estimada**: no disponible. Los pesos referenciados (`krea2_turbo_bf16`, `krea2_raw_fp8_scaled`, `krea2_turbo_nvfp4`, `qwen3vl_4b_fp8_scaled`, VAE en fp32) implican requisitos variables; el formato `nvfp4` indica intención de ejecución en GPU con soporte NVFP4.
- **GPU recomendadas**: no disponible. La documentación del autor no especifica modelos concretos.
- **Cabe en GPU de consumo**: no confirmado. La disponibilidad de variantes fp8, bf16 y nvfp4 sugiere que el autor apunta a hardware con cuantización nativa, pero sin cifras no se puede afirmar.
- **Opciones de despliegue**: ComfyUI con build reciente más los paquetes `ComfyUI-KJNodes`, `rgthree-comfy`, `ComfyUI-LayerStyle` y `Comfyroll`. Hay copias ejecutables en RunningHub enlazadas por el autor.
- **Latencia y throughput**: no disponible. Depende de GPU, resolución, pasos y offload.
- **Almacenamiento**: los pesos son externos; el repo en Hugging Face ocupa 0.0 GB porque solo contiene grafos e imágenes de portada.

## Comparativa con modelos similares

| Modelo / Recurso | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AI-KSK/ksk-video-275-comfyui-workflows | Grafos de ComfyUI sobre Qwen-Image / Krea 2 | No aplica (pesos de terceros) | No disponible | Sin benchmarks publicados | `other` en HF (Apache-2.0 para grafos según el autor) | Hugging Face, ModelScope, Civitai, RunningHub |
| Qwen-Image / Qwen-Image-Edit | Modelos de difusión para imagen | No disponible en la información | No disponible | No disponible en la información | Licencia del modelo original | Repositorios oficiales de Qwen (no incluido en el repo analizado) |
| Krea 2 / Krea2-Turbo | Modelos de difusión para imagen | No disponible en la información | No disponible | No disponible en la información | Licencia del modelo original | Distribución del autor del modelo (no incluida aquí) |

Los pesos concretos referenciados (`krea2_raw_fp8_scaled`, `krea2_turbo_bf16`, `krea2_turbo_nvfp4`, `krea-detail-enhancer-exp`, `depth-control-lora`, `depth_anything_v2_vitl`, `qwen3vl_4b_fp8_scaled`, `qwen_image_vae`, `qwen_image_HDR_vae_fp32_comfy`, `wan_2.1_vae`) son modelos de difusión y adaptadores de terceros bajo sus propias licencias. El repositorio no incluye sus datasets de entrenamiento, número de parámetros ni resultados de evaluación.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero: renombrar o mover un archivo rompe los loaders, avisando o fallando en silencio según el nodo. Es el fallo más documentado por el autor.
- Los resultados dependen del hardware y de la versión de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- El autor indica que **no se incluye trabajo de JSON de los workflows en el repositorio** en una frase del README, aunque también describe cuatro ficheros de workflow parseados. La información es contradictoria y no se resuelve en la documentación.
- No se publican mediciones de rendimiento que permitan fijar expectativas de latencia.
- Los pesos son de terceros bajo sus propios términos; el repositorio no los redistribuye ni acredita autoría sobre ellos. La licencia en Hugging Face figura como `other`, mientras el README afirma Apache-2.0 para los grafos: verificar antes de reutilizar en producción.
- Alguno de los pesos referenciados contiene la variante `Krea2-Turbo_fp8_nsfw`, por lo que conviene revisar la idoneidad del flujo en contextos con requisitos de contenido.
- El repositorio no ha recibido descargas ni likes en Hugging Face en el momento de la consulta, lo que se asocia a un ecosistema reducido de validación independiente.
- El contenido del README está en inglés y los nombres de los grafo están en chino; los tutoriales asociados están en chino e inglés.
- Los grafos referencian modelos base con requisitos de VRAM y soporte de cuantización (fp8, nvfp4) que no se detallan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-275-comfyui-workflows
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-275-comfyui-workflows
- Civitai — Krea2 Image Edit + Detail Enhancement (episodio 275): https://civitai.com/models/3051749
- Civitai — Krea2 Random Prompt Generator (episodio 275): https://civitai.com/models/3051752
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1nxM56cEta/
- Tutorial en YouTube: https://www.youtube.com/watch?v=pfGawt0ygHA
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2074891489469091842?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2074891512944619521?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (3): https://www.runninghub.ai/post/2074891519953297409?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (4): https://www.runninghub.ai/post/2074891526437687298?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/07bdc81784ce
- Plataforma 88API (enlace de afiliado del autor, con divulgación): https://88api.ai/sign-up?aff=usx3
