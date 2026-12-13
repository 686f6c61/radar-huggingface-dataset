# deepglugs/lotf-models

## Resumen
Legacy of the Fallen (lotf-models) es una colección de modelos de identidad de personajes publicada por el usuario deepglugs para la comunidad de modders del videojuego Legacy of the Fallen. No se trata de un modelo de lenguaje, sino de un paquete de pesos de difusión texto-a-imagen (checkpoints fusionados y LoRAs de ejecución) que permiten generar ilustraciones coherentes con el reparto oficial del juego. El repositorio agrupa cuatro familias de modelos base: Illustrious, Flux.2 Klein, Qwen-Image 2.1 y FLUX 3 Image Klein.

El paquete incluye dos checkpoints fusionados —`illustrious_lotf_v1.safetensors` (6,5 GB) y `klein_lotf_v1_fp8.safetensors` (8,5 GB)— y cuatro LoRAs de ejecución que cubren SDXL/Illustrious, Flux.2 Klein, Qwen-Image 2.1 y FLUX 3 Image Klein. La propuesta de valor es la fidelidad de identidad: cada personaje tiene un token de activación propio y una descripción canónica que debe declararse explícitamente en el prompt, ya que los tokens fijan el parecido pero no todos los atributos.

Es relevante ahora porque demuestra un patrón de publicación habitual en el ecosistema de imagen generativa: un estudio o proyecto publica LoRAs de personajes con licencia propia para que la comunidad modder genere arte consistente con la obra original, incluyendo instrucciones de prompt, trampas conocidas y flujos de trabajo para ComfyUI. El repositorio ocupa 19 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión texto-a-imagen (checkpoints fusionados y LoRAs) sobre bases Illustrious, Flux.2 Klein, Qwen-Image 2.1 y FLUX 3 Image Klein |
| Parametros totales | no disponible (FLUX 3 Image Klein: 5,6B según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a modelos de difusión) |
| Tipos de cuantizacion | fp8 en el checkpoint de Klein; LoRAs en safetensors (precisión no especificada) |
| Idiomas soportados | no disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | lotf-community (license: other, con enlace a LICENSE) |
| Formato de pesos | safetensors (checkpoints y LoRAs); LoKr en Qwen-Image 2.1 y FLUX 3 Image Klein |

## Arquitectura y entrenamiento
Los archivos son adaptaciones de bajo rango (LoRA) y fusiones de las mismas sobre modelos base de difusión. Illustrious y Klein se distribuyen como checkpoint fusionado, es decir, el entrenamiento de identidad de los personajes está integrado en el modelo base y no requiere etiqueta LoRA en el prompt. Los mismos entrenamientos se ofrecen por separado como LoRAs de ejecución para apilarlos con otras LoRAs de concepto. Qwen-Image 2.1 y FLUX 3 Image Klein solo se distribuyen como LoRAs de ejecución, y en ambos casos con formato LoKr.

La model card indica que Qwen-Image 2.1 fue entrenado con subtítulos en formato JSON, de modo que un prompt en prosa solo activa parcialmente el parecido; recomienda renderizar en retrato de 832×1216 en lugar de 1024 cuadrado. Para FLUX 3 Image Klein se especifican 16 pasos de muestreo, cfg 1 y resolución 832×1216, con requisito de ComfyUI 0.41 o superior y tres archivos base del repositorio `black-forest-labs/flux-3-image-klein-comfy`. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, algo que no aplica a este tipo de modelos.

## Capacidades
- Generación de imágenes texto-a-imagen de los personajes del juego con identidad consistente mediante tokens de activación.
- Estilo anime/ilustrado rápido con Illustrious; estilo fotorrealista con Klein.
- Inpainting con máscara real en la familia Klein.
- Edición con imágenes de referencia en Qwen-Image 2.1, hasta 16 referencias.
- Separación limpia de dos personajes en escena, especialmente con Qwen-Image 2.1 y FLUX 3 Image Klein.
- Once personajes en Qwen-Image 2.1 y FLUX 3 Image Klein (pegasus, ceraphina, chrys, nashoba, kallirhoe, danu, igret, helen, lakapati), y seis en Illustrious y Klein.
- Variantes de personaje con tokens diferenciados (`chrys, 1boy` y `chrys, 1girl`).
- Generación rápida: aproximadamente 17 segundos por imagen de 1 MP en una RTX 4090 con FLUX 3 Image Klein.
- No soporta tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso
- Creación de arte para mods del juego: un modder usa el checkpoint fusionado de Illustrious para generar retratos y sprites de los personajes con la estética de la obra original, sin necesidad de cargar LoRAs adicionales.
- Ilustración de fan art consistente: la LoRA de ejecución de Qwen-Image 2.1 permite apilar el estilo de la casa con otras LoRAs de concepto y mantener el parecido de los personajes en una misma serie de ilustraciones.
- Edición de imágenes de referencia: Qwen-Image 2.1 admite hasta 16 imágenes de referencia, útil para trasladar un personaje a una pose o composición nueva conservando la identidad.
- Inpainting de detalle anatómico: la familia Klein soporta inpainting con máscara real, lo que permite corregir manos o anatomía tras una primera pasada, especialmente con FLUX 3 Image Klein, cuya anatomía explícita es más débil que la de Qwen.
- Escenas de dos personajes: FLUX 3 Image Klein ofrece la mejor separación de parejas y el resultado más cercano al aspecto de render 3D del juego, adecuado para ilustraciones de relación entre personajes.
- Prototipado rápido en ComfyUI: FLUX 3 Image Klein genera 1 MP en unos 17 segundos en una RTX 4090 con 16 pasos y cfg 1, lo que permite iterar sobre variaciones de prompt en minutos.
- Material promocional para la comunidad: los checkpoints fusionados permiten a usuarios sin experiencia en LoRAs generar imágenes coherentes con el juego para wikis, guías o hilos de modding.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un dato de rendimiento: aproximadamente 17 segundos por imagen de 1 MP en una RTX 4090 con FLUX 3 Image Klein (5,6B parámetros).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, un checkpoint fusionado de 6,5 GB en safetensors requiere al menos esa cantidad de VRAM más el overhead del pipeline; el checkpoint fp8 de Klein (8,5 GB) es más exigente.
- GPU recomendadas: RTX 4090 para FLUX 3 Image Klein según la model card (17 s por imagen de 1 MP). Para los checkpoints fusionados se recomienda una GPU con VRAM suficiente para cargar el archivo completo; no se especifican modelos A100 o H100.
- Cabe en GPU de consumo: sí, al menos FLUX 3 Image Klein en una RTX 4090. Para Illustrious y Klein no se detalla el mínimo, pero el tamaño de los archivos sugiere GPUs de gama alta con 12-24 GB.
- Despliegue: ComfyUI 0.41 o superior para FLUX 3 Image Klein, con los tres archivos base de `black-forest-labs/flux-3-image-klein-comfy`. Para el resto, los flujos están descritos en `workflows/README.md` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: 17 s por imagen de 1 MP en RTX 4090 con FLUX 3 Image Klein; sin datos para el resto de familias.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lotf-models (Illustrious) | Checkpoint fusionado + LoRA | no disponible | no aplica | lotf-community | Hugging Face, 19 GB |
| lotf-models (Flux.2 Klein) | Checkpoint fusionado fp8 + LoRA | no disponible | no aplica | lotf-community | Hugging Face |
| lotf-models (Qwen-Image 2.1) | LoRA de ejecución (LoKr) | no disponible | no aplica | lotf-community | Hugging Face |
| lotf-models (FLUX 3 Image Klein) | LoRA de ejecución (LoKr) | 5,6B (base) | no aplica | lotf-community | Hugging Face |

No se dispone de información sobre modelos comparables de la misma categoría (LoRAs de personajes para juegos) en la información proporcionada.

## Limitaciones y advertencias
- Los tokens de activación colisionan con priors del modelo base: `pegasus` puede renderizar un caballo literal y `nashoba` una cabeza de animal; es necesario anclar la descripción y usar negativos.
- Ceraphina y Chrys femenina se mezclan por compartir pelo plateado; el separador fiable es el tono de piel, no las marcas ni el pelo.
- En los modelos Illustrious, Ceraphina se renderiza con piel bronceada y melena corta; requiere prompt de rescate y negativos.
- Las escenas con más de dos personajes mezclan rasgos; para tres o más se recomienda renderizar cada uno por separado y componer.
- Qwen-Image 2.1 requiere prompt en JSON, no en prosa, y resolución de retrato 832×1216; un prompt en prosa solo activa parcialmente el parecido.
- El peso recomendado es 1.0; valores superiores deforman la anatomía sin mejorar la identidad.
- La anatomía explícita es más débil en FLUX 3 Image Klein que en Qwen; se recomienda una pasada de inpainting.
- Licencia `lotf-community` (license: other): es una licencia propia, no una licencia open source estándar. No se detallan en la información disponible las restricciones para uso comercial; es imprescindible revisar el archivo LICENSE del repositorio antes de usos productivos.
- No se especifican sesgos conocidos ni tasas de alucinación; en modelos de difusión el riesgo equivalente es la generación de anatomía incorrecta o atributos no solicitados.
- El repositorio no registra descargas ni likes, y la fecha de creación indicada (2026-08-31) es posterior a la fecha de actualización (2026-10-17), lo que sugiere metadatos inconsistentes que conviene verificar.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/deepglugs/lotf-models
- Guía de modding del juego: https://github.com/deepglugs/lotf/blob/main/modding.md
- Repositorio del juego en GitHub: https://github.com/deepglugs/lotf
- Archivos base de FLUX 3 Image Klein: https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy
- Flujos de trabajo y forma del prompt: `workflows/README.md` dentro del repositorio
- Licencia: archivo `LICENSE` dentro del repositorio
