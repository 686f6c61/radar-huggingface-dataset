# kefallrain/AniMos-v2

## Resumen

AniMos v2 es un ajuste fino de parámetros completos (full-parameter fine-tune) del modelo de difusión MOSS-Image, un transformer de difusión (DiT) de 5,08 mil millones de parámetros orientado a generación de imágenes texto-a-imagen. Lo desarrolla el usuario kefallrain y se distribuye bajo licencia Apache 2.0. El objetivo es especializar el modelo base en ilustración anime 2D moderna, conservando dos capacidades nativas del MOSS-Image original: el renderizado de texto en chino e inglés dentro de la imagen y la composición espacial de múltiples personajes.

El modelo se publica en dos hitos diferenciados, v2a y v2b, entrenados sobre bases distintas (MOSS-Image-Base y MOSS-Image-heal respectivamente) y con estrategias de entrenamiento diferentes. Ambos se ofrecen en dos formatos: BF16 completo (unos 10,2 GB) e INT8 ConvRot (unos 5,4 GB), este último pensado para ejecutarse en GPUs de consumo con 16 GB de VRAM sin nodos personalizados de cuantización en ComfyUI.

Es relevante ahora porque demuestra que el ecosistema MOSS-Image admite fine-tunes de comunidad centrados en estilos concretos, con flujos de trabajo listos para ComfyUI v0.42 o superior y sin dependencias externas. La ficha se basa únicamente en la model card publicada; no hay datos de benchmarks ni de composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT), base MOSS-Image |
| Parametros totales | 5,08 mil millones (DiT) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el texto se procesa con encoder Qwen3.5 9B) |
| Tipos de cuantizacion | BF16 completo e INT8 ConvRot (atención en BF16 en v2a) |
| Idiomas soportados | Renderizado de texto en imagen en chino e inglés; idiomas de prompt no especificados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos sobre MOSS-Image, un DiT de 5,08B. El pipeline de inferencia emplea un encoder de texto Qwen3.5 9B en BF16 (`qwen3.5_9b_bf16.safetensors`, cargado con `CLIPLoader` de tipo `moss_image`) y un VAE `flux2-vae_small.safetensors`. La cadena de nodos recomendada en ComfyUI es `UNETLoader` → `ModelSamplingAuraFlow` (shift=5.0) → `SkipLayerGuidanceDiTSimple` (single_layers=22, end=1.0) → `KSampler` (euler/simple, 50 pasos, CFG 3.0) → `VAEDecodeTiled`.

Los dos hitos se entrenaron de forma distinta. v2a parte de MOSS-Image-Base con un entrenamiento progresivo en tres etapas (512 / 768 / 1024 píxeles) durante 2.200 pasos; produce lineart nítido, contraste de superficies brillantes y rótulos bilingües chino/inglés sólidos, y funciona con prompts cortos y negativo vacío. v2b parte de MOSS-Image-heal con un entrenamiento EMA en dos etapas (512 / 1024) durante 3.800 pasos; ofrece mayor variedad compositiva e iluminación atmosférica más suave con prompts descriptivos, aunque en prompts muy breves (por ejemplo "anime girl" o "1girl") conviene añadir un negativo corto para mejorar fondos y acabado. No se detalla en la model card el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes texto-a-imagen especializada en ilustración anime 2D.
- Renderizado de texto dentro de la imagen en chino e inglés (rótulos, carteles, señalética bilingüe).
- Composición espacial de múltiples personajes en una misma escena.
- Estilos variados: escenas urbanas nocturnas, interiores, paisajes costeros, retratos y acción.
- Funcionamiento con prompts cortos o vacíos (especialmente v2a) y con prompts descriptivos largos (v2b).
- Integración nativa en ComfyUI v0.42 o superior sin nodos personalizados.
- Soporte de LoRA training y merging a partir de los pesos BF16 completos.
- No se documentan capacidades de tool calling, agentes ni audio (no aplica a un modelo de imagen).

## Casos de uso

- Ilustración anime para publicaciones: generar portadas, ilustraciones de capítulos o arte promocional con estética 2D consistente usando v2a para lineart nítido y contraste marcado.
- Señalética y carteles bilingües: crear escenas con texto legible en chino e inglés (por ejemplo rótulos de restaurantes o carteles urbanos) aprovechando la capacidad nativa de renderizado de texto del MOSS-Image original.
- Escenas multi-personaje: componer ilustraciones con varios personajes en un mismo encuadre para cómics, viñetas o key art, gracias a la composición espacial heredada del modelo base.
- Fondos y atmósferas: usar v2b con prompts descriptivos para generar paisajes y fondos con iluminación atmosférica suave destinados a fondos de escritorio, visual novels o juegos.
- Prototipado de arte conceptual: iterar rápidamente sobre ideas de personajes y escenarios en un pipeline de ComfyUI antes de pasar a producción manual.
- Ajuste con LoRA para estilo propio: partir de los pesos BF16 (10,2 GB) para entrenar LoRAs de personaje o estilo y fusionarlos, ya que la model card indica que el formato completo está pensado para entrenamiento y merging.
- Despliegue en estaciones de trabajo modestas: ejecutar la variante INT8 ConvRot (5,4 GB) en GPUs de 16 GB para generar ilustraciones en local sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante INT8 ConvRot (5,4 GB de pesos) está indicada para GPUs de 16 GB; la variante BF16 (10,2 GB) requiere 24 GB o más según la model card.
- GPU recomendadas: GPUs de consumo con 16 GB (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) para INT8; RTX 4090, A100 o H100 para BF16 y para entrenamiento de LoRA.
- Cabe en GPU de consumo: sí, con la variante INT8 en tarjetas de 16 GB; la BF16 en tarjetas de 24 GB.
- Opciones de despliegue: ComfyUI v0.42 o superior con nodos nativos (`UNETLoader`, `ModelSamplingAuraFlow`, `SkipLayerGuidanceDiTSimple`, `KSampler`, `VAEDecodeTiled`); no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles. La configuración de referencia usa 50 pasos con sampler euler/simple y CFG 3.0.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. A continuación se comparan únicamente los datos disponibles del propio modelo frente a su base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AniMos v2 (v2a/v2b) | 5,08B (DiT) | no disponible | Apache 2.0 | Hugging Face y Civitai |
| MOSS-Image-Base | 5,08B (DiT) | no disponible | no disponible en esta ficha | Hugging Face (OpenMOSS-Team) |
| MOSS-Image-heal | 5,08B (DiT) | no disponible | no disponible en esta ficha | Hugging Face (KBlueLeaf) |

## Limitaciones y advertencias

- Especialización de estilo: el ajuste está orientado a anime 2D; su comportamiento en fotorrealismo u otros estilos no está documentado.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar texto ilegible, anatomía incorrecta o detalles incoherentes, especialmente con prompts ambiguos.
- Diferencias entre hitos: v2b rinde peor con prompts de una o dos palabras si no se añade un negativo corto; v2a está optimizado para prompts breves con negativo vacío.
- Sesgos: no se documentan sesgos conocidos, pero el dataset de entrenamiento no se describe, por lo que no puede evaluarse su composición ni posibles sesgos de representación.
- Idiomas: solo se garantiza el renderizado de texto en chino e inglés; el soporte de otros idiomas en la imagen no está indicado.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base (MOSS-Image-Base y MOSS-Image-heal), cuya licencia no se detalla en esta ficha.
- Dependencias: requiere los archivos complementarios del ecosistema MOSS-Image (encoder Qwen3.5 9B y VAE flux2) y ComfyUI v0.42 o superior; no funciona de forma aislada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que puede indicar que los pesos no están alojados o que la publicación está incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/AniMos-v2
- Página en Civitai: https://civitai.com/models/3072903
- Hito anterior (AniMos v1.0): https://huggingface.co/kefallrain/AniMos-v1.0
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base MOSS-Image-heal: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
