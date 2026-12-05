# hugeson0235/creativegen-pokemon-gen1-sd2-base-100k

## Resumen

CreativeGen Gen I es un checkpoint de la UNet de Stable Diffusion 2 base afinado por el usuario hugeson0235 para generar representaciones de las 126 especies de Pokémon de primera generación. El modelo no es un pipeline completo: contiene únicamente la UNet (865.910.724 parámetros) entrenada durante 100.000 pasos de optimizador a resolución 512 × 512, y debe combinarse con el resto de componentes del pipeline `Manojb/stable-diffusion-2-base` en la revisión fijada `64bf7b4f10eee35494b38d55c06c0c78cf8b44d0`.

El interés del checkpoint es acotado y experimental: forma parte de los experimentos "PhotoQuilt" del autor y se distribuye sin pipeline completo, sin model card de uso, sin licencia declarada y con cero descargas en el momento de la consulta. La arquitectura subyacente es la UNet de Stable Diffusion 2 base, un modelo de difusión latente con atención cruzada sobre embeddings de texto congelados del codificador de texto del pipeline base.

La relevancia práctica es limitada: se trata de un fine-tuning de dominio muy estrecho (arte oficial de Pokémon Gen I) sobre una base de 2022, sin benchmarks publicados y con incertidumbre legal explícita sobre los datos de entrenamiento. Resulta útil como caso de estudio de fine-tuning de difusión y como recurso para experimentación con estilos de ilustración de criaturas, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UNet de difusión latente (Stable Diffusion 2 base), con atención cruzada sobre texto |
| Parámetros totales | 865.910.724 (solo UNet) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; el condicionamiento de texto lo aporta el pipeline base) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite las cuantizaciones habituales de diffusers, no documentadas por el autor) |
| Idiomas soportados | no disponible (el condicionamiento textual depende del codificador del pipeline base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`unet/` con configuración y pesos) |

## Arquitectura y entrenamiento

El checkpoint es una UNet de difusión latente de Stable Diffusion 2 base, con 865.910.724 parámetros, entrenada a 512 × 512 píxeles durante 100.000 pasos de optimizador sin pasos omitidos, según el recibo de entrenamiento enlazado por el autor (`training.json`). No se documentan hiperparámetros como tasa de aprendizaje, tamaño de batch, optimizador, precisión mixta ni composición exacta del dataset más allá del recuento.

Los datos de entrenamiento consisten en 1.134 pares de imagen y máscara derivados de 378 representaciones de arte oficial, Dream World y HOME, cubriendo 126 especies de la primera generación. El repositorio upstream de los sprites declara CC0 pero identifica por separado las imágenes como propiedad de The Pokémon Company, y el autor indica que la elegibilidad de las imágenes y del checkpoint para su uso en cursos está pendiente de resolución. No se menciona RLHF, DPO ni ningún proceso de alineación; es un fine-tuning supervisado de difusión estándar.

## Capacidades

- Generación de imágenes de criaturas con estética de Pokémon de primera generación, a resolución 512 × 512.
- Condicionamiento por prompt de texto a través del codificador del pipeline `Manojb/stable-diffusion-2-base` (la UNet por sí sola no procesa texto).
- Reutilización como componente `unet=` dentro de `StableDiffusionPipeline` de diffusers.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusión, no un modelo de lenguaje.
- No dispone de modo thinking, visión, audio ni capacidades multimodales más allá de la generación texto-a-imagen.
- Capacidades multilingües: no documentadas; dependen del codificador de texto del pipeline base.

## Casos de uso

- Experimentación académica con fine-tuning de difusión: el checkpoint sirve para reproducir y analizar el efecto de 100.000 pasos de ajuste sobre una UNet de SD 2 base con un dataset pequeño (1.134 pares), útil en cursos y talleres de generación de imágenes.
- Generación de ilustraciones de criaturas para prototipos de juegos o ficción: permite obtener variaciones estilizadas de especies de Gen I a 512 × 512 para maquetas y pruebas de concepto internas.
- Estudio de sesgo y sobreajuste en datasets reducidos: con solo 378 imágenes fuente para 126 clases, el modelo es un caso práctico para medir memorización y colapso de diversidad.
- Composición de pipelines personalizados en diffusers: al cargarse como subcarpeta `unet/`, se puede integrar en pipelines con ControlNet, img2img o inpainting del ecosistema SD 2 base para experimentos de edición.
- Docencia sobre licencias y datos: el caso ilustra la tensión entre una declaración CC0 upstream y derechos de propiedad intelectual de terceros, útil como material formativo.
- Base para nuevos fine-tunings de estilo: sirve como punto de partida para ajustes posteriores con LoRA o DreamBooth sobre estilos de ilustración concretos, dado su bajo coste de inferencia a 512 × 512.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, la UNet de 865,9 M de parámetros ocupa aproximadamente 1,7 GB de pesos; el pipeline completo de SD 2 base suele requerir entre 6 y 8 GB de VRAM en fp16 a 512 × 512, y en torno a 4 GB con cuantización a 8 bits o con `enable_model_cpu_offload`.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para lotes grandes o despliegue concurrente.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en fp16; con 4 GB es viable usando offload a CPU y atención eficiente.
- Opciones de despliegue: `diffusers` (referencia del autor), así como los backends compatibles con SD 2 base como ComfyUI, Automatic1111 y servidores de inferencia basados en diffusers (TGI no soporta oficialmente pipelines de difusión estables).
- Latencia y throughput: no disponibles; dependen del hardware y del número de pasos de muestreo, no documentados por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreativeGen Gen I (este) | 865,9 M (UNet) | 512 × 512 | depende del pipeline base | no disponible | repo público, 0 descargas |
| Stable Diffusion 2 base (`Manojb/stable-diffusion-2-base`) | ~865 M (UNet) + VAE + text encoder | 512 × 512 | 77 tokens (OpenCLIP) | CreativeML OpenRAIL++-M | ampliamente disponible |
| Stable Diffusion 1.5 | ~860 M (UNet) | 512 × 512 | 77 tokens (CLIP) | CreativeML OpenRAIL-M | ampliamente disponible |
| SDXL base 1.0 | ~2,6 B (UNet) | 1024 × 1024 | 77 tokens (dual text encoder) | CreativeML OpenRAIL++-M | ampliamente disponible |

La comparación de rendimiento cualitativo no está disponible: el autor no publica métricas de FID, CLIP score ni evaluaciones humanas frente a la base sin ajustar.

## Limitaciones y advertencias

- Licencia no declarada: no hay términos explícitos de uso comercial, lo que impide asumir permisos de explotación.
- Riesgo legal sobre los datos: el repositorio upstream de sprites declara CC0 pero identifica las imágenes como propiedad de The Pokémon Company; el propio autor señala que la elegibilidad está pendiente.
- Dataset muy pequeño (378 imágenes para 126 clases): alta probabilidad de sobreajuste, memorización y baja diversidad en las muestras.
- No es un pipeline completo: requiere cargar la base `Manojb/stable-diffusion-2-base` en una revisión concreta; un cambio de revisión puede romper la compatibilidad.
- Solo funciona a 512 × 512 de forma nativa; a otras resoluciones la calidad puede degradarse sin ajuste.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia cuantitativa de mejora frente a la base.
- Riesgo de alucinación visual: puede generar criaturas inexistentes o fusiones incorrectas entre especies, especialmente con prompts ambiguos.
- Sin soporte documentado de idiomas ni de prompts en castellano más allá de lo que permita el codificador de texto del pipeline base.
- Cero descargas y nula tracción comunitaria: sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugeson0235/creativegen-pokemon-gen1-sd2-base-100k
- Modelo base: https://huggingface.co/Manojb/stable-diffusion-2-base
- Revisión fijada del modelo base: https://huggingface.co/Manojb/stable-diffusion-2-base/tree/64bf7b4f10eee35494b38d55c06c0c78cf8b44d0
- Aviso de licencia del repositorio de sprites upstream: https://github.com/PokeAPI/sprites/blob/c0542f7c51215d9672439012838c99f520596cbd/LICENCE.txt
- Recibo de entrenamiento: `training.json` en el repositorio del modelo (enlace relativo citado en la model card, no verificado)
