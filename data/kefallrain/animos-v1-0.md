# kefallrain/AniMos-v1.0

## Resumen

AniMos v1.0 es un ajuste fino completo en BF16 del modelo de difusion de imagenes MOSS-Image-Base de OpenMOSS-Team, un DiT (Diffusion Transformer) de 5.080 millones de parametros. Lo desarrolla el usuario kefallrain y esta especializado en ilustracion anime de estilo comercial, entrenado durante 600 pasos sobre ilustraciones anime humanas de uso comercial mezcladas con fotografia real como replay, sin imagenes sinteticas.

El problema que resuelve es el sesgo hacia fotografia que presenta el modelo base: MOSS-Image-Base tiende a generar imagenes fotograficas salvo que se indique explicitamente un estilo de ilustracion. AniMos v1.0 desplaza ese comportamiento hacia ilustracion anime 2D manteniendo la capacidad del modelo base para combinar entornos fotograficos con sujetos anime. Ademas, el autor extrae mediante SVD dos LoRAs PEFT (rank 128 y rank 64) del delta de pesos, lo que permite aplicar el ajuste sobre el modelo base cuantizado en INT8 en tarjetas de 16 GB sin cambiar de checkpoint.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino de un DiT de 5B con recursos de consumo (RTX 4060 Ti de 16 GB) y porque publica el workflow de ComfyUI con nodos nativos, incluyendo un esquema de muestreo en dos etapas que reduce el tiempo de inferencia a 2K de 179,5 s a 108,1 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), ajuste fino de OpenMOSS-Team/MOSS-Image-Base |
| Parametros totales | 5,08B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el codificador de texto es qwen3.5_9b_w4a8_gptq) |
| Tipos de cuantizacion | BF16 (checkpoint completo); INT8 disponible en el modelo base (moss_image_base_int8_convrot.safetensors) |
| Idiomas soportados | no disponible (prompts recomendados en ingles) |
| Licencia | Apache-2.0 (heredada de OpenMOSS-Team/MOSS-Image-Base) |
| Formato de pesos | safetensors (checkpoint completo BF16 de 10,16 GB; LoRA PEFT rank 128 de 567,1 MiB) |

## Arquitectura y entrenamiento

AniMos v1.0 es un ajuste fino completo (full finetune) en BF16 del DiT de 5,08B de MOSS-Image-Base. El entrenamiento consistio en 600 pasos sobre un dataset de ilustraciones anime humanas de uso comercial, mezcladas con fotografia real como replay para evitar el olvido catastrofico y conservar la capacidad fotografica del modelo base. No se emplearon imagenes sinteticas en el dataset.

La innovacion tecnica destacable es la extraccion de LoRAs PEFT de rank 128 y rank 64 mediante descomposicion SVD del delta de pesos entre el modelo base y el ajuste. Esto permite aplicar el ajuste sobre el backbone INT8 del modelo base con `LoraLoaderModelOnly` a una fuerza de 1,05 a 1,15, evitando cargar el checkpoint completo de 10,16 GB. El autor proporciona tambien un workflow de ComfyUI con nodos nativos (ComfyUI >= 0.42) que incluye el esquema Speed35 de dos etapas: pasos 0 a 25 con CFG 3,0 tras `SkipLayerGuidanceDiTSimple` y pasos 25 a 35 con CFG 1,0 conectados directamente a `ModelSamplingAuraFlow(shift=5.5)`, reduciendo el numero de NFEs de 100 a 60.

## Capacidades

- Generacion de imagenes text-to-image con pipeline `text-to-image` y salida a resolucion nativa 2K (1408x2048, 1536x2048, 2048x1344).
- Especializacion en ilustracion anime 2D: linework de tinta fina, brillos de iris en capas, desplazamientos de tono en sombras frias (lavanda o pizarra) y brillos de piel mate-satinados.
- Combinacion de entornos fotograficos con sujetos anime 2D cuando el prompt incluye lenguaje de camara y iluminacion real.
- Control de pose y geometria de manos mediante descripcion explicita de posiciones de ambas manos en el prompt.
- Sin trigger words: los prompts se escriben en prosa natural en ingles describiendo sujeto, vestuario, lente, iluminacion y estilo.
- Integracion con ComfyUI mediante nodos nativos, sin nodos personalizados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de ilustraciones anime a resolucion nativa 2K: el modelo produce imagenes de 1408x2048, 1536x2048 y 2048x1344 directamente, sin upscaling ni inpainting, lo que resulta adecuado para portadas, posters y arte promocional que requieren detalle fino en ojos, cabello y manos.
- Produccion de arte conceptual para videojuegos o series: la capacidad de combinar entornos fotograficos con sujetos anime permite generar fondos realistas con personajes 2D, util para bocetos de escenarios y direccion de arte.
- Flujos de trabajo en ComfyUI con hardware de consumo: con el LoRA SVD rank 128 sobre el backbone INT8, el modelo cabe en una RTX 4060 Ti de 16 GB, lo que permite a estudios pequenos y artistas individuales ejecutar inferencia 2K local sin GPU de datacenter.
- Iteracion rapida de prompts con el esquema Speed35: el muestreo en dos etapas reduce el tiempo de 179,5 s a 108,1 s por imagen a 1408x2048 en una RTX 4060 Ti, adecuado para exploracion de variaciones con semillas emparejadas.
- Generacion de assets para proyectos de ilustracion comercial: la licencia Apache-2.0 heredada permite uso comercial, y el entrenamiento se realizo sobre ilustraciones anime humanas de uso comercial, lo que reduce el riesgo de contaminacion con imagenes sinteticas.
- Integracion en pipelines de generacion por lotes: el checkpoint completo BF16 se carga directamente en `UNETLoader` sin LoRA, lo que simplifica despliegues donde la VRAM no es limitante y se prefiere maxima fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son tiempos de inferencia medidos por el autor en una RTX 4060 Ti de 16 GB a 1408x2048: 179,5 s con muestreo estandar de 50 pasos (euler/simple, CFG 3,0, SLG bloque 22) y 108,1 s con el esquema Speed35 de dos etapas (60 NFEs en lugar de 100).

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA SVD rank 128 (567,1 MiB) sobre el backbone INT8 esta disenado para tarjetas de 16 GB; el checkpoint completo BF16 de 10,16 GB requiere mas VRAM, aunque no se especifica la cifra exacta.
- GPU recomendadas: RTX 4060 Ti de 16 GB (configuracion validada por el autor con muestras nativas 2K); no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, en RTX 4060 Ti de 16 GB con el backbone INT8 mas LoRA.
- Opciones de despliegue: ComfyUI con nodos nativos (version >= 0.42), usando `UNETLoader`, `LoraLoaderModelOnly`, `ModelSamplingAuraFlow(shift=5.5)`, `SkipLayerGuidanceDiTSimple(single_layers="22", end_percent=1.0)` y `VAEDecodeTiled(tile_size=512, overlap=64)`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje, no aplicables a este DiT).
- Codificador de texto y VAE: `qwen3.5_9b_w4a8_gptq.safetensors` (type="moss_image") y `flux2-vae_small.safetensors`.
- Latencia y throughput: 179,5 s por imagen a 1408x2048 con 50 pasos y 108,1 s con el esquema Speed35 en RTX 4060 Ti de 16 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. La unica referencia directa es el modelo base del que deriva:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AniMos v1.0 | 5,08B (DiT) | no disponible | sin benchmarks; 108,1 s/imagen a 2K en RTX 4060 Ti 16 GB (Speed35) | Apache-2.0 | Hugging Face y Civitai |
| OpenMOSS-Team/MOSS-Image-Base | 5,08B (DiT) | no disponible | sin benchmarks en la informacion disponible | Apache-2.0 | Hugging Face |

No se conocen en la informacion proporcionada otros modelos comparables de la misma categoria (DiT text-to-image especializados en anime) con datos verificables.

## Limitaciones y advertencias

- Sesgo hacia fotografia en el modelo base: MOSS-Image-Base deriva hacia imagenes fotograficas salvo que el prompt nombre explicitamente un estilo de ilustracion anime; los prompts deben estructurarse en tres parrafos (sujeto y manos, lente e iluminacion, estilo y acabado).
- Riesgo de geometria incorrecta en manos y cruces de brazos: el autor recomienda especificar la posicion explicita de ambas manos en el prompt para evitar artefactos.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir texto visible no deseado; el autor recomienda terminar los prompts con "No visible text.".
- Entrenamiento corto: 600 pasos de ajuste fino sobre el modelo base; no se documenta evaluacion cuantitativa de la calidad ni de la retencion de capacidades del modelo base.
- Idiomas: no se documenta soporte multilingue; los prompts recomendados estan en ingles.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, lo que permite uso comercial; el entrenamiento uso ilustraciones anime humanas de uso comercial y fotografia real de replay, sin imagenes sinteticas.
- Caveat de produccion: el LoRA SVD rank 128 debe aplicarse con fuerza entre 1,05 y 1,15; fuera de ese rango el comportamiento no esta documentado.
- Dependencia de version: el workflow proporcionado requiere ComfyUI >= 0.42 con nodos nativos; no se garantiza compatibilidad con versiones anteriores ni con nodos personalizados.
- Modelo con 0 descargas y 2 likes en Hugging Face en el momento de la consulta: no existe validacion de la comunidad ni evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/AniMos-v1.0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Civitai (checkpoint completo BF16): https://civitai.com/models/3072903
- Civitai (LoRA SVD-r128 y galeria de la comunidad): https://civitai.com/models/3072242
