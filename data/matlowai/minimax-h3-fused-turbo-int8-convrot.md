# MATLOWAI/minimax-h3-fused-turbo-int8-convrot

## Resumen

MiniMax-H3 Fused Turbo (INT8 ConvRot) es un único archivo de 21 GB para ComfyUI que condensa en un solo checkpoint de difusión las capacidades de generación de vídeo de MiniMax-H3: texto-a-vídeo, imagen-a-vídeo y vídeo de referencia (reference-to-video), con audio sincronizado. Lo publica el usuario MATLOWAI como fusión y cuantización de la familia MiniMax-H3 de MiniMaxAI, partiendo de la conversión para ComfyUI de xmarre del transformer podado con delta de referencia fusionado.

El archivo integra dos LoRA ya fundidas en los pesos: el turbo de lightx2v (FL2VA Turbo 8-step v1.0, redimensionado a rango 24, a fuerza 1.0) y Mystic v2.0 (a fuerza 0.7, orientado a suavidad de movimiento). Tras la fusión, las cuatro matrices Lineales pesadas de cada uno de los 50 bloques (`qkv_proj`, `out_proj`, `fc1`, `fc2`) se cuantizan a INT8 con ConvRot (grupo 256, por canal) en el formato nativo `comfy_quant` de ComfyUI; el resto permanece en BF16/F32. El resultado permite generar vídeo en 4 pasos con un único cargador `UNETLoader` y sin cargadores LoRA adicionales.

Su relevancia práctica es doble: reduce el consumo de VRAM en unos 21 GB frente a la ruta equivalente con LoRA en vivo (ComfyUI mantiene copias sin parchear de cada peso modificado) y simplifica el grafo, manteniendo el mismo resultado y tiempo de ejecución medido. El repositorio acumula 143.516 descargas y 333 likes desde su creación en agosto de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión MiniMax-H3 (variante FL2VA podada, con delta ref2va - fl2va de rango 1024 fusionado; 50 bloques) |
| Parámetros totales | No disponible (repo de 21,0 GB en INT8/BF16 mixto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 con ConvRot (grupo 256, por canal) en `qkv_proj`, `out_proj`, `fc1`, `fc2`; resto en BF16/F32 |
| Idiomas soportados | No disponibles (entrada texto/imagen; audio sincronizado generado) |
| Licencia | minimax-h3-community-license-agreement (`other`) |
| Formato de pesos | safetensors de archivo único (`diffusion-single-file`), layout `comfy_quant` |

## Arquitectura y entrenamiento

Se trata de una fusión de pesos, no de un entrenamiento nuevo. La base es el transformer `fl2va` podado de MiniMax-H3, al que se le incorpora un SVD de rango 1024 del delta entre los pesos `ref2va` y `fl2va`. De este modo, una sola partición atiende tanto la condicionamiento de primer/último fotograma como el de referencia. Sobre esa base se fusionan, mediante suma de deltas de bajo rango, el LoRA turbo de lightx2v (FL2VA Turbo 8-step v1.0, rango 24, fuerza 1.0) y el LoRA Mystic v2.0 (Civitai 2856467, fuerza 0.7) para suavidad de movimiento.

Después de la fusión se aplica una única pasada de cuantización: las cuatro Lineales pesadas de cada uno de los 50 bloques pasan a INT8 con ConvRot en el layout `comfy_quant` nativo de ComfyUI, sin cargador personalizado. El pipeline es image-text-to-video, con generación conjunta de vídeo y audio sincronizado y uso de atención dispersa SLA. No se dispone de datos sobre el dataset de entrenamiento original de MiniMax-H3, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo texto-a-vídeo e imagen-a-vídeo (pipeline `image-text-to-video`).
- Generación de vídeo condicionado por referencia (reference-to-video) mediante el delta fusionado.
- Generación de audio sincronizado con el vídeo (tag `synchronized-audio-video`).
- Modo turbo: generación válida en 4 pasos de muestreo; también operativa a 6, 8 y 25 pasos.
- Atención dispersa SLA para muestreo eficiente en secuencias largas de vídeo.
- Flujo de "de-rope" de 4+4 pasos con oráculo de jerk, `physical_blocks` 30-49 (DyRoPE) y adaptador warm375, orientado a mejorar regiones estáticas.
- No se ha documentado soporte de tool calling, agentes ni capacidades multilingües. Es un modelo generativo de vídeo, no de texto.

## Casos de uso

- Generación rápida de clips de 10 s con audio: con la receta de 4 pasos en 1152x640 y 243 fotogramas se obtiene un vídeo completo en 76 s en una GPU de 96 GB, adecuado para prototipado y previsualización.
- Producción de vídeo publicitario o de redes con audio incorporado: el modelo genera pista sonora sincronizada en la misma pasada, evitando un pipeline separado de audio.
- Extensión y control de movimiento mediante reference-to-video: usando el delta ref2va fusionado se condiciona la generación con una imagen o clip de referencia en el mismo checkpoint.
- Iteración de storyboardo: la variante de 6 pasos (80 s) y 8 pasos (103 s) permite probar varias tomas con la misma semilla (seed 42) antes de fijar la versión de 25 pasos (292 s).
- Estabilización de regiones con movimiento irregular: el flujo de-rope de 4+4 pasos aplica el oráculo de jerk para concentrar el segundo pase solo en fotogramas problemáticos, útil en planos con temblor o artefactos.
- Despliegue en estaciones con GPU de gama alta pero no de centro de datos: el archivo de 21 GB es el menor footprint de la receta y ComfyUI puede cargar y descargar transformer, codificador de texto y VAE según demanda.
- Sustitución de la pila de LoRA en vivo: al estar todo fusionado, se eliminan los dos nodos `LoraLoaderModelOnly` y se evita la copia de respaldo no parcheada, reduciendo la VRAM pico medida de 68,9 GB a 47,8 GB en 8 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica tiempos de ejecución comparando pipelines con el mismo prompt y semilla (1152x640, 243 fotogramas, SLA, una RTX PRO 6000 de 96 GB):

| Pipeline | Pasos | Tiempo total |
|---|---|---|
| Referencia, pase único | 4 | 76 s |
| 4 + 4 de-rope (Motion Lab) | 4 + 4 | ~374 s en frío |
| 4 + 4 de-rope + DyRoPE + warm375 | 4 + 4 | ~374 s en frío |
| Pase único | 6 | 80 s |
| Pase único | 8 | 103 s |
| Pase único | 25 | 292 s |

El autor indica que más pasos afinan ligeramente el dibujo y no alteran la banda sonora. El desglose del flujo de-rope en frío: ~65 s el pase 1, ~65 s el smear y codificación VAE de 685 fotogramas dilatados, y ~240 s el pase 2 con decodificación y recuperación.

## Requisitos de hardware

- VRAM estimada: en el recipe, con todo residente en una tarjeta de 96 GB, el pico medido con el archivo fusionado es de 47,8 GB y 42 GB residentes en 8 pasos; la ruta con LoRA en vivo dio 68,9 GB de pico y 64 GB residentes.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la referencia probada por el autor. El autor afirma que tarjetas más pequeñas funcionan porque ComfyUI carga y descarga transformer, codificador de texto y VAE según necesidad, a costa de más lentitud.
- Cabe en GPU de consumo: el archivo pesa 21 GB, por lo que en principio requiere al menos una GPU con más de 21 GB disponibles si se quiere evitar el offload, o bien el mecanismo de gestión de modelos de ComfyUI con offload a RAM de host. No se aportan cifras concretas para RTX 4090 ni otras tarjetas de consumo.
- Opciones de despliegue: ComfyUI mediante `UNETLoader` con weight_dtype `default` y layout `comfy_quant`, sin cargador personalizado. En AMD/ROCm, el autor remite al fork de ComfyUI ROCm de patientx, que incluye compilación ROCm del nodo de atención SLA. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este tipo.
- Latencia y throughput: por secuencia completa, 76 s para 243 fotogramas en 4 pasos, es decir, aproximadamente 3,2 fotogramas por segundo generados en la configuración medida.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos generativos de vídeo audiovisual (por ejemplo, familias comparables de vídeo-audio sincronizado) en la información disponible. La comparación interna que sí aporta el autor es entre el archivo fusionado y la pila de LoRA en vivo en ComfyUI:

| Variante | Pasos | VRAM pico | VRAM residente | Tiempo |
|---|---|---|---|---|
| Baked (este archivo) | 8 | 47,8 GB | 42 GB | 103 s |
| Live-LoRA (base + 2 LoRA) | 8 | 68,9 GB | 64 GB | 103 s |

Ambas producen el mismo resultado y el mismo tiempo de ejecución; la diferencia está en los ~21 GB de VRAM de las copias de respaldo no parcheadas que ComfyUI mantiene en la ruta con LoRA.

## Limitaciones y advertencias

- Licencia: `minimax-h3-community-license-agreement` (marcada como `other`). Conviene revisar sus restricciones comerciales antes de un uso en producción; no se detallan en la información disponible.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no disponible como dato medido; como modelo de difusión, puede generar contenido visual o sonoro incoherente con el prompt, el autor no aporta métricas de fidelidad.
- Rendimiento dependiente de la cuantización: las cuatro Lineales pesadas de cada bloque están en INT8, lo que puede introducir pérdida de calidad frente a BF16 puro; el autor no publica comparación numérica de calidad frente al modelo sin cuantizar.
- Dependencia de ComfyUI: el archivo usa el layout `comfy_quant` y requiere un ComfyUI con soporte de ese formato; en ROCm requiere el fork específico de patientx y su nodo SLA.
- Número de pasos: el recipe está diseñado para 4 pasos; subir a 6, 8 o 25 solo afina ligeramente el dibujo y multiplica el tiempo (hasta 292 s en 25 pasos).
- Idiomas y contexto: no hay información sobre idiomas soportados ni sobre longitud de contexto del condicionamiento textual.
- Uso en producción: los tiempos reportados corresponden a una GPU de 96 GB con todo residente; en hardware menor el comportamiento se degrada por offload y no hay cifras publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/minimax-h3-fused-turbo-int8-convrot
- Base (conversión ComfyUI): https://huggingface.co/xmarre/MiniMax-H3-Pruned-Ref-Delta-Fused-r1024-ComfyUI
- Base (diffusers): https://huggingface.co/diffusers-modular/MiniMax-H3-Pruned-Ref-Delta-Fused-r1024
- Modelo original de MiniMax: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Conversión Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- LoRA turbo (Kijai): https://huggingface.co/Kijai/MiniMax-H3_comfy/tree/main/loras
- LoRA turbo original: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Mystic v2.0: https://civitai.com/models/2856467
- Fork ROCm de ComfyUI: https://github.com/patientx-cfz/comfyui-rocm
