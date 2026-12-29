# kefallrain/comfyui-moss-sr

## Resumen

`kefallrain/comfyui-moss-sr` es un repositorio de pesos y material grafico para el proyecto comfyui-moss-sr, un conjunto de nodos y workflows de superresolucion para ComfyUI que aplican aumento de resolucion de 1K a 2K y de 1K a 4K sobre MOSS-Image-Base Turbo v1 y sobre modelos de latente de 32 canales compatibles con FLUX.2. El autor, kefallrain, publica aqui el unico checkpoint de pesos del proyecto (`MOSS-Flux2-LatentSR-32ch-v1.safetensors`, 44,6 MB) junto con las figuras de muestra, mientras que la logica de nodos y los workflows de referencia residen en el repositorio de GitHub enlazado.

El interes practico del proyecto es el coste de recursos: la etapa de superresolucion se ejecuta sobre latentes de 32 canales y codifica imagenes de 4K sin costuras de tile en 6 GB de VRAM, lo que permite generar 4096x4096 en GPUs de consumo como la RTX 5080 de 16 GB. El autor reporta una etapa SR caliente de 3,43-3,52 s y una mediana de 8,29 s de extremo a extremo en 30 escenas de 4096x4096, lo que lo sitúa como una alternativa de upscaling dentro del ecosistema ComfyUI para modelos FLUX.2 de 32 canales.

Se publica bajo licencia Apache 2.0, con 418 descargas y actualizacion el 24 de diciembre de 2026. No es un modelo de lenguaje ni un modelo multimodal autonomo: es un modelo de difusion/imagen a imagen especializado en upscaling latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion en espacio latente de 32 canales, disenado para superresolucion sobre latentes compatibles con FLUX.2; se ejecuta como nodo de ComfyUI |
| Parametros totales | No disponible (el checkpoint publicado pesa 44,6 MB y el repo completo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un modelo de imagen) |
| Tipos de cuantizacion | No disponible; arquitectura de pesos en coma flotante en un unico archivo safetensors (el tipo exacto, fp16 o bf16, no se especifica) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en archivo unico (`MOSS-Flux2-LatentSR-32ch-v1.safetensors`, SHA-256 `e762be36e54cce80d801829913da9ccd52f9398812a265229eac230c6bdfc88f`) |

## Arquitectura y entrenamiento

El checkpoint publicado es un unico archivo safetensors de 44,6 MB que actua como upscaler latente de 32 canales, pensado para colocarse en `ComfyUI/models/latent_upscale_models/` y ser encadenado con el modelo base MOSS-Image-Base Turbo v1 o con cualquier modelo FLUX.2 de 32 canales. En los workflows descritos, la superresolucion combina esta etapa de latente con un modelo de upscale clasico de espacio de pixeles, en concreto `2xHFA2k_LUDVAE_SPAN` (4,5 MB, licencia CC-BY-4.0) colocado en `ComfyUI/models/upscale_models/`, lo que da lugar al enfoque que el autor denomina 4K pixel-seeded.

La model card no proporciona informacion sobre la composicion del dataset de entrenamiento, el numero de pasos, el uso de procesos de refinamiento (RLHF, DPO u otros) ni sobre innovaciones internas de arquitectura mas alla de la mencion expresa a latentes de 32 canales y a la compatibilidad con FLUX.2. El modelo base es `OpenMOSS-Team/MOSS-Image-Base`, emparentado con la familia MOSS-Image-Base Turbo v1 del propio autor.

## Capacidades

- Aumento de resolucion de 1K a 2K y de 1K a 4K en workflows de ComfyUI, con generacion de imagenes de 4096x4096.
- Upscaling en espacio latente de 32 canales compatible con modelos FLUX.2 y con MOSS-Image-Base Turbo v1.
- Encodificado de imagenes de 4K sin costuras de tile (sin seams) utilizando 6 GB de VRAM en la etapa correspondiente.
- Preservacion de estilos de LoRA de terceros a 4K, segun la figura de muestra incluida en el repositorio.
- Integracion mediante nodos de ComfyUI y workflows de referencia, con soporte descrito para la API de ComfyUI.
- No dispone de capacidades de texto, codigo, tool calling, agentes, vision ni audio: es exclusivamente un modelo de procesamiento de imagen.

## Casos de uso

- Escalado de imagenes generadas con FLUX.2: el usuario parte de una imagen 1K generada con un modelo de 32 canales y aplica el nodo de superresolucion latente para obtener 2K o 4K en una etapa adicional de pocos segundos, manteniendo la coherencia del latente original.
- Produccion de material grafico de 4K en GPU de consumo: con 16 GB de VRAM (el autor reporta pruebas en RTX 5080) es posible generar render finales de 4096x4096 en un flujo ComfyUI sin recurrir a maquinas de datacenter.
- Flujos de imagen a imagen con preservacion de estilo: al mostrar la preservacion de LoRA de terceros a 4K, el modelo es adecuado para ampliar renders de estilo consistente sin perder la estetica aplicada por el LoRA.
- Ampliacion de fotografias y assets en pipelines de diseno: el modelo puede insertarse en un workflow automatizado que sube ficheros a la API de ComfyUI y devuelve versiones a 2K para previsualizacion y 4K para entrega.
- Procesado por lotes de escenas de alta densidad de detalle: la mediana de 8,29 s por imagen 1K a 4K en 30 escenas de alto detalle sugiere viabilidad para lotes pequenos en una sola GPU, aunque no para un servicio de alto caudal.
- Prototipado de flujos de superresolucion para MOSS-Image-Base: el repositorio incluye workflows `fast_frontier`, `2k_turbo`, `4k_hybrid`, `moss_sr_4k_pixel_seeded_frontier` y `moss_sr_4k_fast_frontier`, utiles como plantilla para ajustar el equilibrio entre calidad y tiempo de inferencia.

## Benchmarks y rendimiento

Datos declarados por el autor en una RTX 5080 de 16 GB con ComfyUI v0.46.0. No se han publicado resultados de benchmarks estandar (PSNR, SSIM, LPIPS ni comparativas contra modelos de upscaling) en la informacion disponible.

| Workflow | Metrica | Resultado |
|---|---|---|
| `moss_sr_4k_pixel_seeded_frontier` | Etapa SR en caliente | 3,43-3,52 s |
| `moss_sr_4k_pixel_seeded_frontier` | Extremo a extremo 1K a 4K (mediana, 30 escenas 4096x4096) | 8,29 s |
| `moss_sr_4k_fast_frontier` | Etapa SR en caliente con `MOSS-Flux2-LatentSR-32ch-v1.safetensors` + `2xHFA2k_LUDVAE_SPAN` | 2,45 s |
| Encodificado de 4K | VRAM utilizada | 6 GB sin costuras de tile |

## Requisitos de hardware

- VRAM: el autor indica 6 GB de VRAM para encodificar imagenes de 4K sin costuras de tile; el conjunto de modelos base de 32 canales requiere ademas memoria propia, y el proyecto se presenta como apto para GPUs de consumo de 16 GB.
- GPU recomendadas: RTX 5080 de 16 GB es el entorno de pruebas reportado; no hay datos especificos publicados para A100, H100 ni RTX 4090, aunque al tratarse de workflow ComfyUI son compatibles las GPU NVIDIA con CUDA de suficiente VRAM.
- Cabe en GPU de consumo: si, segun el autor en GPUs de 16 GB; no hay informacion que confirme el encaje en GPUs de 8 GB o menos.
- Despliegue: nodos y workflows para ComfyUI (compatible con la API de ComfyUI). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, herramientas orientadas a modelos de lenguaje y no aplicables a este pipeline.
- Latencia y throughput: etapa SR de 2,45 s (variante rapida) y 3,43-3,52 s (variante flagship) en caliente; extremo a extremo 1K a 4K con mediana de 8,29 s. No hay datos de throughput agregado ni de latencia en otras GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas frente a otros upscalers de ComfyUI ni cifras de otros modelos latentes de superresolucion; el propio autor referencia modelos de la misma familia (MOSS-Image-Base Turbo v1, MOSS SFT Turbo v1) como piezas complementarias, no alternativas del mismo paso.

| Elemento | MOSS-Flux2-LatentSR-32ch-v1 | MOSS-Image-Base Turbo v1 (`kefallrain/moss-turbo-z3`) | `2xHFA2k_LUDVAE_SPAN` |
|---|---|---|---|
| Rol | Upscaler latente 32 canales | Modelo base de generacion | Upscaler de pixeles 2x |
| Tamano | 44,6 MB | No disponible | 4,5 MB |
| Licencia | Apache 2.0 | No disponible | CC-BY-4.0 |
| Uso en el pipeline | Etapa SR sobre latentes | Generacion 1K base | Refinado en espacio de pixeles |

## Limitaciones y advertencias

- Es un modelo de imagen a imagen y upscaling, no un modelo de lenguaje: no admite prompts de texto, razonamiento ni generacion de codigo.
- La model card no detalla sesgos, composicion del dataset ni riesgos de contenido de las imagenes resultantes; el control recae sobre el modelo base usado.
- La superresolucion puede amplificar artefactos presentes en la imagen de entrada; no hay metricas objetivas publicadas (PSNR, SSIM, LPIPS) que cuantifiquen la fidelidad del upscaling.
- Todas las cifras de rendimiento provienen de una unica configuracion (RTX 5080 de 16 GB, ComfyUI v0.46.0) y de 30 escenas; conviene tratarlas como orientativas en otros entornos.
- El uso en produccion depende de dos piezas con licencias distintas: el checkpoint Apache 2.0 y el upscaler de pixeles `2xHFA2k_LUDVAE_SPAN` bajo CC-BY-4.0, que exige atribucion.
- La licencia del modelo base (`OpenMOSS-Team/MOSS-Image-Base`) no se detalla en la informacion disponible; conviene verificarla antes de un uso comercial del paquete completo.
- El repositorio tiene 0 likes y 418 descargas, por lo que hay poca validacion comunitaria independiente del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/comfyui-moss-sr
- Repositorio GitHub de comfyui-moss-sr: https://github.com/lepetitprince716-prog/comfyui-moss-sr
- Workflows de referencia: https://github.com/lepetitprince716-prog/comfyui-moss-sr/tree/main/workflows
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- MOSS-Image-Base Turbo v1: https://huggingface.co/kefallrain/moss-turbo-z3
- MOSS SFT Turbo v1 LoRA: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Coleccion MOSS Suite: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- Upscaler de pixeles complementario: https://huggingface.co/Phips/2xHFA2k_LUDVAE_SPAN
