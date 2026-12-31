# Langzaigg/moss_anime_turbo_aio

## Resumen

MOSS Anime Turbo AIO v2.1 es una familia de modelos de difusion (DiT, Diffusion Transformer) orientada a la generacion de imagenes de estilo anime, desarrollada por el usuario Langzaigg como un fine-tuning no oficial sobre OpenMOSS-Team/MOSS-Image-SFT. El repositorio agrupa tres variantes de estilo con el mismo flujo de generacion: v2.1 general o neutro, v2.1m de estilo pictorico (thick-paint) y v2.1s de estilo cel-shading.

La propuesta practica del proyecto es un "AIO" (all-in-one): los componentes Turbo y LoRA ya estan fusionados en los pesos, de modo que no hace falta apilar un LoRA adicional en inferencia. Todos los ficheros son DiT-only y se distribuyen en formato safetensors para ComfyUI, con dos precisiones: BF16 (9,47 GiB por variante) e INT8 ConvRot (5,04 GiB por variante), que reduce a la mitad el peso de descarga y la memoria del DiT.

Su relevancia actual radica en que empaqueta una receta completa de generacion anime en 8 pasos con euler + simple y CFG 1.0, con un repositorio de 109,1 GB que conserva tambien versiones anteriores (v2.0, v1.3, v1.2) para rollback. Acumula 9.615 descargas con solo 2 likes, lo que sugiere uso tecnico mas que popularidad comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), segun la model card, derivada de MOSS-Image |
| Parametros totales | no disponible (solo se publican tamanos de fichero: 9,47 GiB en BF16 y 5,04 GiB en INT8 ConvRot) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 e INT8 ConvRot (168 pesos de proyeccion INT8 por filas, escalas FP32, group size 256; normas, embedders, capas de modulacion y cabezas de salida en BF16) |
| Idiomas soportados | no disponibles (prompts recomendados en ingles; chino tambien funcional segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (familia diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo es una DiT especializada en generacion texto-a-imagen, construida sobre el recetario turbo de MOSS-Image y con el modelo base OpenMOSS-Team/MOSS-Image-SFT. La variante INT8 ConvRot introduce una cuantizacion selectiva: 168 matrices de proyeccion de las capas del transformer se almacenan como INT8 rowwise con escalas en FP32 y grupo de 256, mientras que las capas sensibles a precision (normas, embedders, modulacion y cabezas de salida) permanecen en BF16.

Los componentes Turbo y LoRA ya estan integrados en los pesos, por lo que el autor advierte explicitamente de no anadir un LoRA Turbo adicional en inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO, datos que quedan como no disponibles. La receta de muestreo por defecto es de 8 pasos con sampler euler + simple y CFG 1.0.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo anime con tres subestilos: general, pictorico (v2.1m) y cel-shading (v2.1s).
- Funcionamiento con 8 pasos y CFG 1.0, lo que reduce el coste de inferencia frente a pipelines de 20-50 pasos.
- Formato de prompt hibrido: bloque estructurado de etiquetas seguido de una frase en lenguaje natural (`nltags`), con ingles recomendado.
- Modo Layout, descrito como `summary` mas `items` en cajas, para composicion estructurada de la escena.
- Modos de imagen de referencia (reference-image modes).
- Integracion con ComfyUI mediante flujo de tres componentes: `UNETLoader`, `CLIPLoader` (tipo `moss_image`) y `VAELoader`.
- Integracion con la extension ComfyUI-AnimaFlow, con seleccion de variante por configuracion global (`moss_variant`) o por peticion en `/moss/generate` y en la herramienta MCP `generate_moss_image`.
- No incluye tool calling, agentes, razonamiento multi-paso, vision ni audio: es un pipeline generativo de imagen, no un modelo de lenguaje.

## Casos de uso

- Ilustracion anime para publicaciones y portadas: el modelo genera la imagen en 8 pasos con CFG 1.0, lo que permite iterar sobre un prompt estructurado y producir variantes rapidamente en un flujo de trabajo creativo.
- Consistencia de estilo en una serie: al usar una variante fija (por ejemplo `2.1s` con cel-shading ya integrado en los pesos), todas las imagenes de una misma coleccion comparten tratamiento, sin necesidad de trigger tags adicionales.
- Pipeline de generacion por lotes en servidor ComfyUI: la seleccion de variante mediante `ANIMATOOL_MOSS_VARIANT` y `ANIMATOOL_MOSS_UNET_NAME` permite cambiar de estilo sin reconfigurar el workflow, util en granjas de render.
- Produccion sobre GPU con VRAM limitada: la variante INT8 ConvRot reduce el fichero a 5,04 GiB y la memoria del DiT a la mitad respecto a BF16, lo que facilita el despliegue en tarjetas de 12-16 GB.
- Herramientas interactivas con agente: la extension AnimaFlow expone el modelo mediante una herramienta MCP (`generate_moss_image`), lo que permite que un asistente invoque la generacion de imagenes dentro de una conversacion.
- Prototipado de assets para videojuegos o VTuber: los reference-image modes y el modo Layout permiten fijar composicion y encuadre con una frase `summary` y una lista de `items`, adecuado para bocetos de personajes y escenas.
- Evaluacion comparativa de versiones: el repositorio conserva v2.0, v1.3 y v1.2 con checksums SHA-256, lo que permite reproducir resultados antiguos o comparar estilos antes de migrar a v2.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el peso del fichero DiT es de 5,04 GiB en INT8 ConvRot y 9,47 GiB en BF16, a lo que hay que sumar el text encoder Qwen3.5-9B en INT8 y el VAE FLUX.2.
- GPU recomendadas: no indicadas en la model card. Por tamano de fichero, el INT8 ConvRot es apto para GPU de consumo de 12-16 GB; el BF16 requiere al menos 16 GB y es mas holgado en placas de 24 GB (RTX 3090/4090) o profesionales (A100, H100).
- Compatibilidad con GPU de consumo: si para la variante INT8 ConvRot, segun el tamano de fichero; el autor recomienda INT8 ConvRot por defecto precisamente por reducir la memoria del DiT.
- Opciones de despliegue: ComfyUI (flujo `UNETLoader + CLIPLoader + VAELoader`; no usar `CheckpointLoaderSimple` con estos ficheros DiT-only) y la extension ComfyUI-AnimaFlow, que sirve el endpoint `/moss/generate` y la herramienta MCP `generate_moss_image`.
- Otros servidores (vLLM, TGI, llama.cpp, Ollama): no disponibles o no aplicables a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles. La receta de 8 pasos con euler + simple y CFG 1.0 reduce el numero de evaluaciones del modelo frente a configuraciones de difusion tipicas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS Anime Turbo AIO v2.1 (este) | no disponible (DiT de 5,04 GiB INT8 / 9,47 GiB BF16) | no disponible | no disponible | apache-2.0 | Hugging Face, ComfyUI |
| OpenMOSS-Team/MOSS-Image-SFT (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de anime fine-tuning tipo SDXL | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base declarado en la model card. No hay datos de parametros, contexto ni benchmarks de ese modelo base, y no se han identificado otras alternativas concretas en las fuentes disponibles.

## Limitaciones y advertencias

- Es un fine-tuning no oficial: no lo publica el equipo de OpenMOSS, sino el usuario Langzaigg, por lo que el soporte y la trazabilidad del entrenamiento dependen del autor individual.
- Los ficheros son DiT-only: usar `CheckpointLoaderSimple` en ComfyUI falla; hay que montar el flujo de tres componentes (`UNETLoader`, `CLIPLoader` con tipo `moss_image`, `VAELoader`) con el text encoder Qwen3.5-9B INT8 y el VAE FLUX.2.
- No se debe apilar otro LoRA Turbo en inferencia: los componentes Turbo y LoRA ya estan fusionados en los pesos y hacerlo degradaria los resultados.
- Requiere una version reciente de ComfyUI con soporte de MOSS-Image.
- Riesgo de alucinacion y sesgos: la model card no documenta evaluaciones de sesgo ni de fidelidad de prompt; no hay benchmarks publicados que permitan estimar la tasa de fallo en composicion, conteo de objetos o texto dentro de la imagen.
- Idiomas: los prompts se recomiendan en ingles y la model card indica que el chino tambien funciona; no hay informacion sobre soporte de castellano ni de otras lenguas en el prompt.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso, pero el modelo base declara su propia licencia y no consta en la informacion disponible si impone condiciones adicionales; conviene revisarla antes de distribuir.
- Tamano del repositorio: 109,1 GB, con multiples versiones historicas y checksums SHA-256; descargar solo el fichero necesario evita consumo innecesario de disco y red.
- El nombre "AIO" puede inducir a error: no indica un checkpoint unico completo, sino la receta de generacion compuesta por varios componentes.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Langzaigg/moss_anime_turbo_aio
- Modelo base: OpenMOSS-Team/MOSS-Image-SFT (referenciado en la model card, sin URL directa en la informacion proporcionada)
- Extension ComfyUI-AnimaFlow: https://github.com/Langzaigg/ComfyUI-AnimaFlow
