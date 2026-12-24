# AI-KSK/ksk-video-220-comfyui-workflows

## Resumen

AI-KSK/ksk-video-220-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que acompañan al episodio 220 de la serie AI-KSK. El episodio consiste en una comparativa de once pruebas entre dos modelos de edición de imagen de terceros, JoyAI-Image-Edit y Qwen-Image-Edit 2511, centrada en instrucciones multi-paso, control de cámara y cambios de punto de vista. El repositorio distribuye dos archivos JSON de grafos, no pesos de modelos.

Los grafos están construidos sobre modelos de terceros que el autor no entrena ni redistribuye: Qwen-Image-Edit y Z-Image Turbo, además de otros checkpoints como Wan2.1 VAE, ae.safetensors y LoRAs. El valor del repositorio es la conexión de nodos, los ajustes concretos y el registro de lo que falló, empaquetado como material reproducible del episodio. El tamaño del repositorio es de 0,0 GB, coherente con que solo contiene grafos y dos imágenes de portada.

Es relevante ahora por su temática: la edición progresiva de imagen (instrucciones encadenadas sobre una misma imagen) frente a la edición de un solo paso, un área donde la calidad de los modelos de imagen todavía varía mucho. No incluye benchmarks de latencia ni resultados numéricos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos ComfyUI; los modelos referenciados son de terceros (Qwen-Image-Edit, Z-Image Turbo, Wan2.1 VAE) |
| Parametros totales | No disponible (los pesos no se redistribuyen) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los grafos referencian archivos bf16, fp8_scaled y pth |
| Idiomas soportados | en |
| Licencia | other (contenidos del repo: Apache-2.0 según el autor; modelos de terceros con sus propias condiciones) |
| Formato de pesos | JSON de grafos ComfyUI; los modelos referenciados son safetensors y pth |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Los grafos son circuitos de nodos ComfyUI (64 nodos en total repartidos en dos archivos: `JoyAI Image单图编辑.json` con 13 nodos y `JoyAI Image对比2511.json` con 51 nodos) que cargan checkpoints, LoRAs y VAEs externos, aplican prompts y guardan o previsualizan imágenes. La composición de nodos medida incluye tres nodos `Note`, tres `SaveImage`, tres `KepStringLiteral`, tres `LoadImage`, tres `LoraLoaderModelOnly` y tres `PreviewImage`.

Los grafos se dejan tal como se exportaron, con el diseño de nodos original y los ajustes que se usaron realmente, incluso los incómodos. Las dependencias externas son ComfyUI (compilación reciente) y ComfyUI-LayerStyle. Los modelos referenciados son: `JoyAI-Image-Und-merger_bf16.safetensors`, `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`, `Wan2.1_VAE.pth`, `ae.safetensors`, `joy_image_transformer.safetensors`, `lenovo__z.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_3_4b.safetensors`, `qwen_image_edit_2511_bf16.safetensors`, `qwen_image_vae.safetensors`, `z_image_turbo_bf16.safetensors` y `zit_fdpo_v1.safetensors`. Los grafos resuelven estos archivos por nombre exacto.

## Capacidades

- Edición de imagen de una sola toma a partir de una imagen de entrada y un prompt de texto.
- Comparativa directa entre JoyAI-Image-Edit y Qwen-Image-Edit 2511 en once pruebas centradas en instrucciones multi-paso.
- Control de cámara y cambios de punto de vista dentro del grafo comparativo.
- Carga e intercambio de hasta tres LoRAs sin recablear el grafo (nodos `LoraLoaderModelOnly`).
- Previsualización intermedia de cada etapa antes de lanzar un render largo.
- Guardado de salida en PNG mediante tres nodos `SaveImage`.
- Generación de imagen con Z-Image Turbo en 8 pasos (según la arquitectura referenciada).

## Casos de uso

- Evaluación comparativa de modelos de edición de imagen: ejecutar el grafo de 51 nodos con la misma imagen y prompt en ambos modelos para comparar resultados de instrucciones multi-paso en un entorno local reproducible.
- Revisión de un flujo de edición progresiva: re-ejecutar solo la etapa que falla en la cadena de nodos en lugar de repetir todo el render, gracias a los nodos de previsualización intermedios.
- Experimentación con LoRA de estilo: usar los tres `LoraLoaderModelOnly` para intercambiar adaptadores concretos y medir su impacto en el resultado de la edición (cargando de uno en uno según las advertencias del autor).
- Prototipado de edición con control de cámara: aplicar prompts que describen cambios de punto de vista a fotografías existentes y comprobar la coherencia geométrica dentro del grafo comparativo.
- Base para flujos propios: reutilizar el cableado de nodos y los ajustes como plantilla para construir pipelines de edición de imagen en ComfyUI sin partir de cero.
- Documentación de fallos: el repositorio conserva los ajustes originales que se ejecutaron, sirviendo como registro de qué configuraciones fallaron y por qué en comparativas de modelos de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se publica ninguna medición de tiempo de ejecución y que el rendimiento depende de la GPU, la resolución, el número de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM: no disponible. Depende de los checkpoints que se carguen (en el repositorio figuran, entre otros, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_3_4b.safetensors` y `qwen_image_edit_2511_bf16.safetensors`), así como de la resolución y los ajustes de offload.
- GPU recomendadas: no disponible. El autor no publica requisitos de GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (compilación reciente) con la extensión ComfyUI-LayerStyle; el autor enlaza dos copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; no se ha publicado ningún benchmark de tiempo real.

## Comparativa con modelos similares

| Aspecto | Este repositorio (AI-KSK) | JoyAI-Image-Edit (referenciado) | Qwen-Image-Edit 2511 (referenciado) |
|---|---|---|---|
| Tipo | Flujos ComfyUI (JSON) | Modelo de edición de imagen | Modelo de edición de imagen |
| Parametros | No aplica | No disponible | No disponible |
| Contexto | No aplica | No disponible | No disponible |
| Licencia | other (contenidos Apache-2.0) | No disponible | No disponible |
| Disponibilidad | Repo Hugging Face, espejos en ModelScope, Civitai y RunningHub | Pesos de terceros, no redistribuidos | Pesos de terceros, no redistribuidos |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto; si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan de forma silenciosa o ruidosa según el nodo.
- Apilar varios LoRAs multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar una sola variación (de movimiento o de estilo) cada vez.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en una compilación de ComfyUI puede fallar en otra sin cambiar el JSON.
- Los modelos referenciados son liberaciones de terceros bajo sus propias condiciones; este repositorio no redistribuye pesos ni reclama haberlos entrenado. Para uso comercial hay que revisar la licencia de cada modelo referenciado.
- Solo inglés como idioma declarado en los metadatos del repositorio.
- No hay benchmarks ni mediciones de latencia publicadas; cualquier estimación de rendimiento sería no verificada.
- Riesgo de alucinación y sesgos: no hay documentación al respecto, pero los modelos de imagen subyacentes pueden introducir artefactos o desviaciones en la edición.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-220-comfyui-workflows
- Tutorial en Bilibili (en chino): https://www.bilibili.com/video/BV1MEQbBsE5z/
- Tutorial en YouTube: https://www.youtube.com/watch?v=uv7JK5-X0jc
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999121122009088?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999122329968640?inviteCode=rh-v1111
- Paquete en Quark: https://pan.quark.cn/s/b9834d4d8f98
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-220-comfyui-workflows
- Civitai (JoyAI Image单图编辑): https://civitai.com/models/3066063
- Civitai (JoyAI Image对比2511): https://civitai.com/models/3066065
