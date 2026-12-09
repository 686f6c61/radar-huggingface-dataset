# Lonecatone23/Animosity

## Resumen

Animosity es una colección de pesos de ajuste fino (fine-tuning) orientada a la generación de imágenes con una estética concreta: iluminación low-key, colores profundos y detalle nítido, lo que el autor denomina un look "oscuro, moody y cinematográfico". No se trata de un modelo único, sino de un paquete de variantes construidas sobre cuatro modelos base distintos: MOSS Image (variante denominada AniMOSSity), Krea 2 Turbo, Anima e Illustrious. El autor es Lonecatone23, un creador independiente que publica en Hugging Face y CivitAI.

El modelo está pensado para su uso dentro de ComfyUI, con instrucciones explícitas sobre qué archivo descargar según la VRAM disponible y la ubicación de cada archivo en el árbol de directorios de ComfyUI. La variante principal, AniMOSSity, es un LoRA integrado en MOSS Image SFT con un peso de 0.9, distribuido en versiones int8 y bf16. Las demás variantes son checkpoints o pesos de difusión para sus respectivos modelos base.

La relevancia de esta ficha es limitada en el ámbito de la IA generativa de texto: Animosity es un modelo de texto-a-imagen (pipeline text-to-image) y no un modelo de lenguaje. El dato de "parámetros totales" de 12.820.073.036 corresponde a los tensores del archivo safetensors principal, no a un modelo autoregresivo. La licencia es MIT y el repositorio ocupa 178,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (text-to-image) sobre cuatro bases: MOSS Image, Krea 2 Turbo, Anima e Illustrious; no se detalla la arquitectura interna de cada base |
| Parámetros totales | 12.820.073.036 (según safetensors del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | int8 (convrot), bf16, fp8, q8_0 GGUF |
| Idiomas soportados | No disponible; los prompts se procesan mediante el text encoder correspondiente (qwen3.5_9b_int8_convrot para MOSS, qwen_3_06b_base para Anima) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Animosity no define una arquitectura propia: son pesos ajustados sobre modelos de difusión preexistentes. La variante AniMOSSity aplica un LoRA (129 MB) sobre MOSS Image SFT con un factor de 0.9 y lo integra en el checkpoint; el autor indica que la versión int8 produce la misma imagen que la bf16. Para Krea 2 Turbo se distribuyen checkpoints en int8, bf16, fp8 y GGUF q8_0. Para Anima se ofrece un único archivo de 4,2 GB (animosity_animaV20Base.safetensors) y para Illustrious un checkpoint completo de 7,3 GB (Animosity_Illustrious_v1.1.safetensors).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables en este contexto de difusión). Tampoco se detallan innovaciones técnicas más allá de las propias de los modelos base. La información de configuración se limita a los parámetros de muestreo recomendados por el autor para cada variante.

## Capacidades

- Generación de imágenes texto-a-imagen con estética cinematográfica oscura (low-key, colores profundos, detalle nítido).
- Cuatro variantes sobre bases distintas, lo que permite elegir el equilibrio entre velocidad y calidad: Krea 2 Turbo con 10 pasos y cfg 1.0, MOSS Image con 25 pasos y cfg 2.5, Anima con 40 pasos y cfg 5, Illustrious con distintos samplers.
- Integración nativa con ComfyUI, incluyendo Skip Layer Guidance en la capa 22 para MOSS (valores 0 a 0.5).
- Uso de text encoders Qwen (qwen3.5_9b_int8_convrot para MOSS; qwen_3_06b_base para Anima) y VAEs específicos (flux2-vae para MOSS; qwen_image_vae para Krea 2 y Anima).
- Distribución de un LoRA independiente (Animosity_MOSS LoRA, 129 MB) para aplicar el estilo sobre configuraciones SFT de MOSS o combinarlo con otros LoRA.
- Compatibilidad con GGUF para flujos que cargan modelos en ese formato (variante Krea 2 q8_0).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión; son capacidades ajenas al propósito del modelo.

## Casos de uso

- Ilustración conceptual con estética cinematográfica: usar AniMOSSity en ComfyUI con 25 pasos, cfg 2.5, sampler er_sde y scheduler simple para generar keyframes o arte conceptual con iluminación low-key y paletas profundas.
- Producción de arte para videojuegos con requisitos de VRAM moderados: la variante int8 de AniMOSSity (5,4 GB) permite trabajar en GPUs de la serie RTX 30 en adelante, facilitando iteraciones rápidas en estaciones de trabajo consumer.
- Prototipado rápido de imágenes: Krea 2 Turbo con 10 pasos y cfg 1.0 reduce el coste por imagen, adecuado para explorar variaciones de composición antes de pasar a una variante de mayor calidad.
- Estilización consistente de una serie de imágenes: aplicar el LoRA Animosity_MOSS (129 MB) sobre un setup MOSS SFT propio o combinarlo con otros LoRA para mantener el look en un lote de assets.
- Flujos de trabajo en ComfyUI con GGUF: la variante Krea 2 q8_0 (15,6 GB) encaja en pipelines que ya cargan modelos en formato GGUF y requieren calidad bf16 con la mitad del tamaño.
- Referencia de alta fidelidad en estaciones con 32 GB de VRAM: usar el checkpoint Krea 2 bf16 (26,3 GB) como referencia para validar que las versiones cuantizadas no introducen diferencias perceptibles.
- Generación de arte para ilustración y fan art: la variante Illustrious (7,3 GB) como checkpoint completo en `checkpoints/`, con samplers como Dpmpp++ Karras o Deis y sgm_uniform según el acabado deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según variante: AniMOSSity int8 5,4 GB (adecuada para RTX 30 series y posteriores); AniMOSSity bf16 10,2 GB; Krea 2 int8/fp8 14,1 GB; Krea 2 bf16 26,3 GB (recomendado 32 GB de VRAM); Krea 2 q8_0 GGUF 15,6 GB; Anima 4,2 GB; Illustrious 7,3 GB.
- GPU recomendadas: RTX 30 series o superior para la variante int8 de MOSS; 32 GB de VRAM para la referencia bf16 de Krea 2. No se detallan modelos concretos como A100 o H100 en la información disponible.
- Cabe en GPU consumer: sí, al menos las variantes int8 de MOSS (5,4 GB) y Anima (4,2 GB); la variante bf16 de Krea 2 requiere 32 GB.
- Opciones de despliegue: ComfyUI (requiere versión posterior a 0.41.3 con soporte nativo de MOSS Image); carga de GGUF mediante los nodos correspondientes; el autor menciona su herramienta LC Model Optimizer (LC123 pack) para seleccionar y descargar el archivo adecuado según la tarjeta gráfica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animosity (AniMOSSity) | MOSS Image SFT | 12.820.073.036 (repo) | No aplica | MIT | Hugging Face, CivitAI |
| Animosity (Krea 2 Turbo) | Krea 2 Turbo | No disponible | No aplica | MIT | Hugging Face, CivitAI |
| Animosity (Anima) | Anima | No disponible | No aplica | MIT | Hugging Face, CivitAI |
| Animosity (Illustrious) | Illustrious | No disponible | No aplica | MIT | Hugging Face, CivitAI |

No se dispone de datos de rendimiento comparativo con otras variantes de estilo de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite generación de texto, razonamiento, código, tool calling ni agentes. Cualquier evaluación en esas tareas carece de sentido.
- Sesgos conocidos: no documentados en la información disponible; al ser un ajuste estético sobre modelos base, hereda los sesgos de dichas bases.
- Riesgo de alucinación: no aplicable en el sentido de texto; en imagen se traduce en posibles artefactos o desviaciones del prompt, sin datos cuantificados.
- Limitaciones de idioma: no se especifican; la cobertura depende de los text encoders Qwen empleados.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las licencias de los modelos base (MOSS Image, Krea 2 Turbo, Anima, Illustrious) y de los componentes auxiliares (VAEs, text encoders) antes de un despliegue en producción.
- Requisito de versión: MOSS Image necesita una versión de ComfyUI posterior a 0.41.3; versiones anteriores no cargarán la variante AniMOSSity.
- El repositorio ocupa 178,1 GB; la descarga completa no es necesaria, pero exige seleccionar el archivo adecuado según la VRAM disponible.
- El autor recomienda samplers y schedulers concretos por variante; usar otros puede degradar el resultado esperado.

## Enlaces

- Hugging Face: https://huggingface.co/Lonecatone23/Animosity
- CivitAI: https://civitai.com/models/2596298
- Instagram del autor: https://www.instagram.com/synth.studio.models/
- Ko-fi del autor: https://ko-fi.com/lonecatone
