# liseolb9-eng/web2n-flux3-klein-lora

## Resumen

web2n-flux3-klein-lora es un adaptador LoRA de estilo para generación de texto a imagen, entrenado sobre el modelo base FLUX.3 Image Klein de Black Forest Labs. Lo desarrolla el usuario liseolb9-eng como proyecto de fin de curso de un curso de inteligencia visual, y su objetivo es generar fondos con el estilo visual del webtoon (cómic coreano) a partir de una sola línea de prompt, evitando el trabajo manual de dibujar o reconstruir cada fondo de viñeta.

El adaptador se distribuye en formato safetensors para la librería diffusers, con un tamaño de repositorio de 0,3 GB, y se compone de dos archivos: un LoRA de fondos (objeto principal del proyecto) y un LoRA de personajes como experimento de extensión. El entrenamiento se realizó sobre un conjunto de 42 imágenes de fondo y 63 de personaje generadas con Midjourney, con un total de 63.504.384 parámetros entrenables (aproximadamente el 1,3 % del modelo base).

Es relevante ahora porque demuestra que es posible ajustar un modelo de difusión de gran tamaño para un estilo artístico concreto con hardware de consumo (una RTX 5070 Ti de 16 GB), en menos de 65 minutos y con menos de 8 GB de VRAM pico, lo que rebaja considerablemente la barrera para experimentar con estilos de nicho como el webtoon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (FLUX.3 Image Klein); VAE + codificador de texto Qwen3-VL-4B + DiT |
| Parametros totales | 63.504.384 parámetros entrenables (aprox. 1,3 % del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base se usó en int8 (convrot) convertido a bf16, y el LoRA se entrena en fp32 |
| Idiomas soportados | en, ko |
| Licencia | flux-kommunity-license (FLUX Kommunity License), uso no comercial |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El adaptador se inserta sobre la arquitectura de FLUX.3 Image Klein: un VAE que comprime la imagen a latentes (1024×768 → 128×64×48), un codificador de texto Qwen3-VL-4B que convierte las leyendas en vectores y un transformer de difusión (DiT) que elimina el ruido. Se añadieron LoRA junto a 152 capas lineales del DiT, manteniendo fijos los pesos originales W y entrenando solo las matrices A y B según la fórmula de salida W·x + (α/r)·B(A·x). El objetivo de entrenamiento es flow matching, con predicción de velocidad y pérdida MSE frente a ε − x0.

La configuración de entrenamiento usa rank y alpha de 32/32, 1.500 pasos con batch de 1, tasa de aprendizaje fija de 1e-4, optimizador AdamW con weight decay de 1e-4, gradient clipping de 1,0, caption dropout del 5 %, timestep shift de 6,93 y gradient checkpointing. El dataset de fondos son 42 imágenes de 768×1024 generadas con Midjourney usando el código de estilo --sref 553712914, con leyendas que describen solo lugar, hora y luz, y composición, sin mencionar trazo ni coloración para que el estilo se aprenda implícitamente. El LoRA de personajes se entrenó con 63 imágenes de 576×1024 sobre fondo blanco. El entrenamiento de fondos llevó 64,9 minutos con 7,3 GB de VRAM pico; el de personajes, 48,9 minutos con 6,9 GB. El código de estructura del modelo se tomó de ostris/ai-toolkit (MIT).

## Capacidades

- Generación de fondos con estilo webtoon (línea de contorno y coloración plana) a partir de prompts en inglés o coreano.
- Control de escena mediante el orden lugar, hora y luz, composición, siguiendo el formato de las leyendas de entrenamiento.
- Funciona con y sin la palabra de activación "web2n": el estilo se mantiene aunque se omita el trigger, según la comparación del autor.
- Generación de personajes con el LoRA secundario `web2n_char_flux3klein_step0750.safetensors`, entrenado con el mismo método.
- Composición de viñetas de webtoon mediante un flujo que combina el LoRA de personajes, un modelo de edición de imagen (Qwen Image 2.1) y un modelo multimodal de imagen para generar cuatro viñetas.
- No soporta tool calling ni razonamiento multi-paso: es un modelo de difusión texto-imagen, no un LLM.
- Capacidades multilingües limitadas a inglés y coreano según la model card.

## Casos de uso

- Producción de fondos para webtoon: generar escenarios (aulas, trenes, calles) con estilo de cómic coreano para usarlos como base de viñetas, reduciendo el trabajo de dibujo manual por cut.
- Previsualización rápida de escenas: iterar sobre lugar, hora y luz con prompts cortos para decidir la ambientación antes de dibujar la versión final.
- Creación de storyboards: combinar el LoRA de fondos con el de personajes para bocetar secuencias completas de una historia antes de la producción definitiva.
- Prototipado de estilo para estudios pequeños: validar una dirección artística de webtoon con un coste de entrenamiento muy bajo (menos de 65 minutos y 7,3 GB de VRAM en una RTX 5070 Ti).
- Docencia y experimentación: servir como ejemplo reproducible de fine-tuning LoRA sobre un modelo de difusión grande con hardware de consumo, con código y registros de entrenamiento incluidos en el repositorio.
- Generación de material de referencia para ilustradores: producir imágenes de ambiente con la estética deseada que sirvan de guía de color y composición.
- Investigación sobre estilos de nicho: punto de partida para estudiar cómo se aprende el trazo y la coloración a partir de leyendas que no los describen explícitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no realizó evaluación cuantitativa (ni FID ni CLIP score) y que la selección de pasos se hizo por comparación visual de muestras con 5 prompts y una semilla fija. La pérdida se mantiene plana en torno a 0,52 porque el objetivo incluye ruido nuevo en cada paso.

## Requisitos de hardware

- Entrenamiento del LoRA: RTX 5070 Ti de 16 GB, con 7,3 GB de VRAM pico para el LoRA de fondos y 6,9 GB para el de personajes; 64,9 y 48,9 minutos respectivamente.
- Inferencia: no se especifica VRAM concreta para el adaptador; el modelo base FLUX.3 Image Klein se usó en pesos int8 (convrot) convertidos a bf16 durante el entrenamiento.
- GPU recomendadas: no disponible de forma explícita; el autor trabajó con una GPU de consumo de 16 GB, lo que sugiere que cabe en tarjetas de gama alta para consumidor con cuantización.
- Despliegue: ComfyUI con el nodo de carga de LoRA (modelo), KSampler a 28 pasos, cfg 3,5, sampler euler, scheduler simple y resolución 768×1024. La librería declarada es diffusers; no se mencionan vLLM, llama.cpp ni TGI (no aplican a difusión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| web2n-flux3-klein-lora | LoRA de estilo sobre FLUX.3 Image Klein | 63,5 M entrenables (1,3 % del base) | no aplica | flux-kommunity-license (no comercial) | Hugging Face, diffusers |
| FLUX.3 Image Klein (base) | Modelo de difusión texto-imagen | no disponible | no aplica | flux-kommunity-license | Hugging Face, Black Forest Labs |
| Alternativas de LoRA de estilo webtoon | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada, por lo que la comparación se limita a la naturaleza del artefacto y su licencia.

## Limitaciones y advertencias

- Distorsión de gran angular: los fondos generados presentan con frecuencia un efecto de lente angular, probablemente aprendido del dataset (dos tercios de las imágenes de entrenamiento usan esa composición) y no corregido por no incluir información de lente en las leyendas.
- Ausencia de validación cuantitativa: no hay conjunto de validación separado ni métricas como FID o CLIP score; la evaluación es puramente visual.
- Sin ablaciones: no se compararon distintos valores de rank ni de tasa de aprendizaje, ni la calidad del modelo original en bf16 frente al int8.
- El LoRA de personajes, a partir de 1.000 pasos, genera cuerpos adolescentes ante prompts de niños (observado con una sola semilla), lo que supone un riesgo de contenido inapropiado.
- Licencia restrictiva: la FLUX Kommunity License permite solo uso no comercial; cualquier uso comercial requiere revisar los términos originales y la autorización de Black Forest Labs.
- No es un producto oficial de Black Forest Labs y no está respaldado por la compañía.
- Idiomas limitados a inglés y coreano; no hay evidencia de buen rendimiento en castellano.
- El flujo de composición de viñetas descrito no está automatizado por script en su última etapa.
- Riesgo de alucinación visual: el modelo puede inventar detalles de escena no solicitados, aunque no se cuantifica en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liseolb9-eng/web2n-flux3-klein-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/liseolb9-eng/web2n-webtoon-dataset
- Modelo base FLUX.3 Image Klein: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Licencia del modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md
- Código de estructura tomado de ostris/ai-toolkit: https://github.com/ostris/ai-toolkit
