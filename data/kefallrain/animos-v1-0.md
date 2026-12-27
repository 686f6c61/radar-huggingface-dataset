# kefallrain/AniMos-v1.0

## Resumen

AniMos v1.0 es un ajuste fino completo en BF16 del modelo de difusion texto-a-imagen MOSS-Image-Base (5,08 mil millones de parametros, arquitectura DiT) desarrollado por el usuario kefallrain sobre el modelo base de OpenMOSS-Team. El modelo especializa a la base en ilustracion anime dibujada a mano y fotografias reales, y esta pensado para generar imagenes en resolucion nativa 2K (hasta 2048x2048 y formatos como 1408x2048) dentro de ComfyUI.

Su relevancia practica es doble: por un lado proporciona un checkpoint completo BF16 de 10,16 GB para el cargador `UNETLoader`, y por otro incluye un LoRA extraido por SVD de rango 128 (567,1 MiB) que permite aplicar la especializacion sobre el modelo base INT8 en tarjetas de 16 GB como la RTX 4060 Ti. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial sin restricciones de atribucion fuertes.

El reparto se publica bajo licencia Apache-2.0 con pesos en formato safetensors (checkpoint completo y LoRA PEFT), flujo de trabajo JSON para ComfyUI y ejemplos renderizados nativamente a 2K sin reescalado ni inpainting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), base MOSS-Image-Base |
| Parametros totales | 5,08 B (backbone DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin contexto textual propio; el encoder de texto es Qwen3.5 9B en el flujo recomendado) |
| Tipos de cuantizacion | BF16 (checkpoint completo); LoRA BF16 compatible con base INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint completo DiT BF16, 10,16 GB; LoRA PEFT rango 128 BF16, 567,1 MiB) |
| Tamano del repositorio | 10,8 GB |
| Pipeline | text-to-image |
| Libreria | diffusion-single-file |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Entrenamiento | 600 pasos sobre ilustraciones anime y fotografias reales |
| Etiquetas de activacion | ninguna; se recomienda prosa natural en ingles |

## Arquitectura y entrenamiento

AniMos v1.0 es un ajuste fino completo en punto flotante BF16 del backbone DiT de 5,08 B de parametros de `OpenMOSS-Team/MOSS-Image-Base`. El entrenamiento consistio en 600 pasos sobre un conjunto de ilustraciones anime hechas a mano y fotografias reales. No se documentan el numero total de tokens o imagenes, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

Ademas del checkpoint completo, se publica un LoRA PEFT derivado por descomposicion SVD con rango 128 y precision BF16 (`animos_v1_s600_svd_r128.safetensors`, 567,1 MiB), pensado para inyectarse sobre el modelo base en precision INT8 o BF16 con fuerzas de 1,05 a 1,15. El flujo de ComfyUI recomendado usa el encoder de texto `qwen3.5_9b_w4a8_gptq.safetensors` (tipo `moss_image`) y el VAE `flux2-vae_small.safetensors`, con parches de muestreo `ModelSamplingAuraFlow(shift=5.5)` y `SkipLayerGuidanceDiTSimple(single_layers="22", end_percent=1.0)`. El autor documenta un esquema de muestreo en dos etapas (0 a 25 pasos con CFG 3,0 con SLG activo y 25 a 35 pasos con CFG 1,0 sin SLG) que reduce de 100 a 60 evaluaciones de funcion de red y baja el tiempo de 179,5 s a 108,1 s en una RTX 4060 Ti a 1408x2048.

## Capacidades

- Generacion de imagenes texto-a-imagen en resolucion nativa 2K (1408x2048, 1536x2048, 2048x1344) sin reescalado ni inpainting.
- Especializacion en ilustracion anime con lineas de tinta finas y sombras frias, combinada con entornos y lenguaje fotografico real (lentes 35 mm, 50 mm u 85 mm).
- Generacion de retratos y escenas con control de pose, composicion de manos y direccion de luz mediante prompts estructurados en tres parrafos.
- Integracion directa en ComfyUI con nodos nativos (ComfyUI >= 0.42), sin nodos personalizados.
- Compatible con decodificacion en mosaico (`VAEDecodeTiled`, tile_size 512, overlap 64) para resoluciones grandes.
- Soporte de LoRA de rango 128 para ajuste sobre modelos base INT8 o BF16.
- Sin etiquetas de activacion obligatorias; se recomienda prosa natural en ingles.
- No se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Generacion de ilustraciones anime en produccion editorial: el modelo permite renderizar portadas, ilustraciones de articulos o paneles de manga a 2K directamente, sin reescalado, lo que elimina la perdida de detalle en ojos, cabello y manos que suele aparecer con pipelines de upscaling.
- Prototipado visual en ComfyUI: con el flujo JSON incluido y nodos nativos, un equipo puede montar un pipeline reproducible de 35 pasos en dos etapas sobre una RTX 4060 Ti de 16 GB sin instalaciones adicionales.
- Generacion de arte conceptual para videojuegos y anime: el control de pose, vestuario y direccion de luz mediante prompts en tres parrafos permite iterar escenas coherentes con un estilo de linea y color definido.
- Ajuste sobre infraestructura existente con base INT8: el LoRA de 567,1 MiB se aplica sobre `moss_image_base_int8_convrot.safetensors` con `LoraLoaderModelOnly` a fuerza 1,05-1,15, evitando reemplazar un pipeline ya desplegado.
- Creacion de material promocional con estetica anime y fotografia real: el lenguaje de camara y luz en los prompts permite mezclar fondos fotograficos con personajes 2D para carteles, banners o thumbnails.
- Investigacion en ajuste fino de difusion: al ser un ajuste BF16 completo sobre MOSS-Image-Base con LoRA SVD publicado, sirve como punto de partida para estudios de destilacion de LoRA, comparativas de rank o evaluacion de tecnicas de muestreo en dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta tiempos de inferencia en una RTX 4060 Ti de 16 GB: 179,5 s con muestreo estandar de 50 pasos (100 NFEs) y 108,1 s con el esquema en dos etapas (60 NFEs) a 1408x2048.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo BF16 de 10,16 GB requiere al menos 16 GB de VRAM junto con el encoder de texto y el VAE; el LoRA de 567,1 MiB sobre base INT8 reduce el requisito a tarjetas de 16 GB.
- GPU recomendadas: el autor ha validado en RTX 4060 Ti de 16 GB; tarjetas de 16 GB o mas como RTX 4080, RTX 4090, RTX A5000, A100 o H100 son adecuadas, aunque no se documentan mediciones en ellas.
- Cabe en consumer GPU: si, en modelos de 16 GB o superiores usando la ruta INT8 + LoRA; en tarjetas de 8-12 GB no hay datos de viabilidad con este flujo.
- Opciones de despliegue: ComfyUI (flujo JSON incluido, nodos nativos, ComfyUI >= 0.42); no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 179,5 s por imagen a 1408x2048 en RTX 4060 Ti con 50 pasos y 100 NFEs; 108,1 s con el esquema en dos etapas y 60 NFEs; decodificacion en mosaico con tile_size 512 y overlap 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AniMos v1.0 | 5,08 B (DiT) | 2K nativo | Apache-2.0 | Hugging Face, Civitai | Finetune textual de MOSS-Image-Base |
| OpenMOSS-Team/MOSS-Image-Base | 5,08 B (DiT) | 2K nativo | Apache-2.0 | Hugging Face | Modelo base sin especializacion anime |
| AniMos v2 | no disponible | no disponible | no disponible | Hugging Face | Version posterior enlazada por el autor |

No se dispone de datos de benchmarks para ninguno de los modelos comparados, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre ilustraciones anime y fotografias reales, el modelo hereda los sesgos esteticos y demograficos de esos datasets, no documentados por el autor.
- Riesgo de alucinacion: como modelo de difusion, puede generar anatomia incorrecta, manos con dedos de mas o menos y texto ilegible; el autor recomienda terminar los prompts con `No visible text.` para mitigarlo.
- Limitaciones de idioma: no hay datos sobre idiomas soportados; el autor recomienda prompts en ingles, y la base tiende a derivar hacia fotografia si no se nombra explicitamente el estilo de ilustracion anime.
- Comportamiento de la base: sin indicaciones de estilo, MOSS-Image-Base deriva hacia fotografia, por lo que el control estetico depende de la estructura del prompt en tres parrafos.
- Dependencias del flujo: el flujo recomendado depende de versiones concretas de ComfyUI (>= 0.42), del encoder Qwen3.5 9B en formato W4A8 GPTQ y del VAE `flux2-vae_small`, lo que complica la reproducibilidad con otras versiones.
- Entrenamiento corto: 600 pasos sobre el modelo base implican un ajuste limitado; puede no generalizar a estilos muy alejados del anime o a dominios fuera del dataset.
- Licencia: Apache-2.0 permite uso comercial y modificaciones, pero conviene revisar las condiciones heredadas del modelo base y las politicas de las plataformas donde se distribuya (Civitai, Hugging Face).
- Sin resultados de calidad: no hay benchmarks de FID, CLIP score ni evaluaciones humanas publicadas, por lo que la calidad debe validarse internamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/AniMos-v1.0
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Version v2 en Hugging Face: https://huggingface.co/kefallrain/AniMos-v2
- Civitai (checkpoint completo BF16): https://civitai.com/models/3072903
- Civitai (LoRA SVD-r128 y galeria comunitaria): https://civitai.com/models/3072242
