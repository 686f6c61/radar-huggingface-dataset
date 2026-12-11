# AI-KSK/ksk-video-187-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA entrenado, sino la documentación de un workflow de ComfyUI para realizar face swap sobre renders generados con Flux 2 Klein 9B. Lo publica el usuario AI-KSK como parte de su serie de vídeos técnicos, y el propio autor indica explícitamente que "this repository contains the write-up": el grafo JSON no se redistribuye, solo se describe a nivel de nodo junto con la lista de pesos necesarios para reproducirlo.

El flujo descrito es un grafo de 57 nodos que combina un enmascarado manual del rostro objetivo, una referencia facial de entrada, un LoRA específico de face swap (BFS, rank 128) y una pasada final de upscaling de 4 pasos sobre el mismo backbone. Se apoya en Flux 2 Klein 9B como modelo de difusión base, con Qwen 3 8B en precisión fp8 mixta como codificador de texto y el VAE de Flux 2.

Su relevancia es práctica más que arquitectónica: documenta un pipeline reproducible de edición facial de alta resolución sobre un modelo de difusión reciente, con parámetros concretos de muestreo (20 pasos, CFG 1, sampler euler, denoise 1) y advertencias explícitas sobre los puntos donde el vídeo y los ficheros del workflow no coinciden. No hay pesos, benchmarks ni métricas de calidad publicadas; el repositorio ocupa 0,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio documenta un workflow de ComfyUI sobre Flux 2 Klein 9B, no una arquitectura propia) |
| Parámetros totales | No disponible para el repositorio; el backbone referenciado es Flux 2 Klein 9B (9B nominales según nombre del checkpoint) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se menciona un codificador de texto en fp8 mixto: `qwen_3_8b_fp8mixed.safetensors`) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | `other` (sin texto de licencia publicado en la información disponible) |
| Formato de pesos | Safetensors (checkpoints `.safetensors` referenciados: `flux-2-klein-9b.safetensors`, `qwen_3_8b_fp8mixed.safetensors`, `flux2-vae.safetensors`, `bfs_head_v1_flux-klein_9b_step3500_rank128B.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica ningún modelo. Describe un grafo de ComfyUI de 57 nodos construido sobre un grafo base de la comunidad que el autor reescribió añadiendo una cola de alta resolución. El pipeline usa Flux 2 Klein 9B como modelo de difusión, Qwen 3 8B (fp8 mixto) como codificador de texto cargado con `CLIPLoader` de tipo `flux2`, y el VAE de Flux 2. El componente específico de la tarea es un LoRA de face swap de rango 128 (`bfs_head_v1_flux-klein_9b_step3500_rank128B.safetensors`) aplicado con peso 1.0.

El muestreo se realiza con `LanPaint_KSampler` a 20 pasos, CFG 1, sampler euler, scheduler simple y denoise 1, seguido de una cola de upscaling que consiste en una segunda pasada de 4 pasos KSampler sobre el mismo backbone, sin modelo adicional. El autor advierte que LanPaint es más lento que el inpaint nativo por diseño. No se publican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el repositorio no contiene un modelo entrenado por el autor.

## Capacidades

- Face swap sobre renders de Flux 2 Klein 9B mediante máscara dibujada manualmente sobre el rostro objetivo.
- Mezcla del rostro de referencia con el objetivo a través de un LoRA dedicado de face swap (BFS, rank 128, peso 1.0).
- Pipeline de upscaling de alta resolución en dos pasadas (20 pasos + 4 pasos) sobre el mismo backbone.
- Control de resolución mediante primitiva de megapíxeles (el fichero trae 2; el autor recomienda 1.5).
- Integración en ComfyUI como grafo de 57 nodos con nodos de carga de imagen, editor de máscara, KSampler y primitivas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Reproducción de un pipeline de face swap en ComfyUI: cargar las imágenes objetivo y de referencia, enmascarar el rostro y ejecutar el grafo con los parámetros indicados (20 pasos, CFG 1, euler, simple, denoise 1) para obtener el render con el rostro sustituido.
- Edición facial en producción de contenido digital: sustituir el rostro de un render generado por un actor o modelo de referencia antes de una pasada de upscaling, útil en flujos de previsualización de personajes.
- Iteración de alta resolución: usar la cola de 4 pasos sobre el mismo backbone para ampliar el resultado sin cargar un modelo de upscaling adicional, reduciendo el consumo de VRAM frente a pipelines con upscaler dedicado.
- Aprendizaje de flujos ComfyUI avanzados: el README documenta a nivel de nodo la lista de modelos, los parámetros de muestreo y las discrepancias entre fichero y vídeo, lo que sirve como material de referencia para construir grafos similares.
- Prototipado de LoRAs de face swap: el grafo sirve como banco de pruebas para evaluar el LoRA BFS rank 128 a distintos recuentos de pasos y ajustes de megapíxeles.
- Integración en entornos con API: el autor enlaza una plataforma de API (88API) y un post de RunningHub con el workflow, lo que permite ejecutar el pipeline sin montar la infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor califica el resultado de "Best result seen" como comparación propia, no como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El pipeline carga un backbone de 9B más un codificador de texto de 8B en fp8 mixto y un VAE, por lo que requiere una GPU con VRAM suficiente para el checkpoint completo; no se publica la cifra exacta.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090 u otros).
- ¿Cabe en GPU de consumo? No disponible. El autor no especifica requisitos mínimos ni confirma compatibilidad con GPUs de consumo.
- Opciones de despliegue: ComfyUI (grafo de 57 nodos). El autor enlaza RunningHub como plataforma para ejecutar el workflow y menciona una plataforma de API (88API) para acceso a modelos. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión de este tipo.
- Latencia y throughput: no disponibles. El autor solo señala que LanPaint es más lento que el inpaint nativo por diseño.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo comparable con otros checkpoints: es documentación de un workflow sobre Flux 2 Klein 9B. La información proporcionada no incluye datos de parámetros, contexto, rendimiento ni licencia de alternativas, por lo que no se puede construir una tabla comparativa fiable.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni el JSON del workflow: solo el README con la descripción a nivel de nodo y los nombres de fichero de los modelos. Hay que conseguir los pesos por separado.
- El grafo base no es original del autor: procede de un post de la comunidad y fue extendido con una cola de alta resolución.
- LanPaint es más lento que el inpaint nativo por diseño, lo que afecta al tiempo de iteración.
- Discrepancia en la primitiva de megapíxeles: el fichero trae 2, el vídeo recomienda 1.5, y el propio autor describe 2 megapíxeles como propenso a distorsión.
- Discrepancia en el recuento de pasos del LoRA: el nombre del fichero indica 3500, la narración del vídeo habla de unos 3700-3750 para los mismos pesos.
- La variante Klein 4B se describe como menos estable; el autor solo recomienda las variantes 2511 y Klein 9B.
- La afirmación "Best result seen" es una comparación subjetiva del autor, no un benchmark reproducible.
- Licencia `other` sin texto publicado: no se puede confirmar si el uso comercial está permitido. Hay que verificar la licencia de Flux 2 Klein 9B, del LoRA BFS y del codificador Qwen 3 8B por separado antes de usarlo en producción.
- El README incluye enlaces de afiliado (RunningHub con código de invitación, 88API con enlace de referido) y el autor declara que puede recibir comisión; conviene tenerlo en cuenta al evaluar las recomendaciones.
- Riesgo de alucinación y sesgos: no aplica de forma directa a un workflow de difusión, pero el face swap sobre rostros reales plantea problemas de consentimiento, suplantación de identidad y cumplimiento normativo que el repositorio no aborda.
- Idioma: la documentación está en inglés y las etiquetas del repositorio solo declaran `en`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-187-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=KqnEfQ-UCOM
- Post en RunningHub: https://www.runninghub.ai/post/2072999230954053632?inviteCode=rh-v1111
- Vídeo en Bilibili: https://www.bilibili.com/video/BV1WHfSBtE4u
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-187-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/3066028
- Plataforma de API 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
