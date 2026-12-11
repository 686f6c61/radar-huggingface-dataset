# Nekodeus/neko-korean3-sd15-v1

## Resumen

`neko-korean3-sd15-v1` es un adaptador LoRA de personaje para Stable Diffusion 1.5, publicado por el usuario Nekodeus en Hugging Face. No es un modelo de lenguaje ni un modelo fundacional: es un ajuste fino ligero (network dim 8, alpha 8) que se carga sobre la base `stable-diffusion-v1-5/stable-diffusion-v1-5` para generar imágenes del actor Kim Soo-hyun mediante la etiqueta de activación `korean3`. El repositorio tiene un tamaño de 0.0 GB, lo que es coherente con un LoRA de dimensión baja, y el pipeline declarado es text-to-image.

El modelo se entrenó con 21 imágenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas de forma uniforme con la cadena `a photo of korean3 person`. Forma parte de un conjunto mayor denominado Korean Top-10, cuyo dataset público de entrenamiento se publica en el subdirectorio `korean3/` del repositorio `nekodeus/korean-top10-v2`. El entrenamiento se realizó en GPU de Kaggle, de forma completamente offline y sin tokens externos.

Su relevancia es acotada y práctica: sirve como ejemplo reproducible de entrenamiento de un LoRA de personaje con recursos mínimos (una sola GPU de Kaggle, 1500 pasos, resolución 512) y como pieza lista para usar en flujos de generación de retratos con identidad consistente en ComfyUI o en la librería diffusers. No aporta capacidades nuevas de razonamiento ni de comprensión del lenguaje; su utilidad se limita a la generación de imágenes condicionada por texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parámetros totales | no disponible (el LoRA usa network dim 8 / alpha 8; no se publica el recuento exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el prompt de texto se trunca al máximo del tokenizador CLIP de SD 1.5, 77 tokens) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors, presumiblemente fp16; la base admite fp16 y otras cuantizaciones) |
| Idiomas soportados | no disponible (las etiquetas de entrenamiento están en inglés; el tokenizador CLIP de SD 1.5 está orientado al inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`korean3.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (network dim 8, alpha 8) inyectado en las capas de atención del UNet de Stable Diffusion 1.5. La base es un modelo de difusión latente con un UNet, un VAE y un text encoder CLIP; el LoRA modifica únicamente un subconjunto de pesos para sesgar la generación hacia la identidad del personaje sin alterar el resto del modelo. El entrenamiento se hizo con la herramienta `train_network.py` de kohya-ss, en precisión fp16, con gradient checkpointing y atención sdpa, optimizador AdamW de 8 bits y batch de 2.

Los datos de entrenamiento son 21 imágenes del actor Kim Soo-hyun, verificadas con OpenCV para asegurar que el rostro aparece correctamente y etiquetadas con una cadena uniforme (`a photo of korean3 person`). Se entrenó a 512 píxeles durante 1500 pasos con una tasa de aprendizaje de 1e-4. No se documenta el número de tokens de texto (no aplica en un modelo de difusión), ni composición del dataset más allá del recuento, ni uso de RLHF/DPO. La innovación técnica destacable es la reproducibilidad: todo el proceso cabe en una GPU de Kaggle y se ejecuta sin conexión ni tokens de terceros.

## Capacidades

- Generación de imágenes text-to-image condicionada por la etiqueta de activación `korean3`.
- Reproducción de la identidad facial de Kim Soo-hyun en retratos y escenas, con la fidelidad que permite un LoRA de dimensión 8 entrenado con 21 imágenes.
- Integración con la librería diffusers mediante `load_lora_weights` y con ComfyUI mediante un nodo LoRA loader.
- Compatibilidad con el ecosistema de Stable Diffusion 1.5: controlnet, img2img, inpainting y otros adaptadores, siempre que se respete la base.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking; no es un modelo de lenguaje.
- No soporta visión, audio ni comprensión multimodal; solo genera imágenes a partir de texto.
- Capacidades multilingües: no disponibles; el prompt debe formularse preferentemente en inglés por el tokenizador CLIP de SD 1.5.

## Casos de uso

- Retratos de identidad consistente: usar `korean3 Kim Soo-hyun, portrait photo, studio lighting` con `width=512, height=512` para generar retratos del actor en distintos encuadres manteniendo el rostro estable entre iteraciones.
- Creación de storyboards y fan art: generar escenas con el personaje en contextos variados (interiores, exteriores, iluminación dramática) combinando la etiqueta con modificadores de estilo.
- Prototipado de personajes para narrativa visual: emplear el LoRA como base para una serie de viñetas o un cómic corto, aprovechando la coherencia de identidad que aporta el ajuste.
- Pruebas de pipelines de difusión: servir como caso de prueba reproducible en ComfyUI o diffusers para validar la carga de LoRA, el escalado de pesos y la composición con otros adaptadores.
- Docencia y aprendizaje de ajuste fino: usar el repositorio y su configuración (dim 8, 1500 pasos, 21 imágenes, Kaggle) como ejemplo mínimo de entrenamiento de un LoRA de personaje.
- Composición con img2img e inpainting: aplicar el LoRA sobre una imagen base para sustituir o reforzar el rostro del personaje en una escena ya generada, controlando la fuerza del adaptador.
- Generación por lotes para selección de material: producir varias imágenes a 512x512 con semillas distintas y filtrar por parecido facial antes de un refinado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA en sí ocupa muy poco (del orden de decenas de MB); el consumo lo determina la base Stable Diffusion 1.5, que en fp16 requiere aproximadamente 4-6 GB de VRAM para 512x512.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas y sobradas para la base.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 2070). En GPUs con menos VRAM puede requerir atención eficiente o resolución reducida.
- Opciones de despliegue: diffusers (con `load_lora_weights`), ComfyUI (nodo LoRA loader), y en general cualquier frontend que cargue LoRA sobre SD 1.5 (por ejemplo, AUTOMATIC1111 o Forge). El adaptador se distribuye como `korean3.safetensors` para colocarlo en `models/loras/`.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del número de pasos de muestreo, no del LoRA.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean3-sd15-v1 | LoRA de personaje | SD 1.5 | 21 imágenes, 1500 pasos, dim 8 | apache-2.0 | Hugging Face |
| LoRA de personaje típico sobre SD 1.5 | LoRA de personaje | SD 1.5 | variable (decenas de imágenes, cientos a miles de pasos) | variable | Hugging Face / Civitai |
| Modelo fundacional de difusión (por ejemplo, SD 1.5 base) | Difusión completa | — | miles de millones de pares imagen-texto | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a tipo, base, proceso de entrenamiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con 21 imágenes de una sola persona produce un modelo muy especializado; puede sobrerrepresentar rasgos concretos del actor y fallar en variaciones de edad, expresión o iluminación no vistas.
- Riesgo de alucinación visual: al ser un LoRA de dimensión baja, la identidad puede degradarse en prompts complejos, escenas con varias personas o resoluciones distintas de 512; es esperable cierta inconsistencia facial.
- Limitaciones de contexto e idioma: el prompt se limita al tokenizador CLIP de SD 1.5 (77 tokens) y funciona mejor en inglés; no hay soporte multilingüe documentado.
- Restricciones de licencia: la licencia apache-2.0 del adaptador no exime del cumplimiento de la licencia de la base Stable Diffusion 1.5 (CreativeML OpenRAIL-M), que impone restricciones de uso; conviene revisarlas antes de un uso comercial.
- Caveat para producción: el modelo representa a una persona real; su uso comercial o difamatorio puede vulnerar derechos de imagen y normativa aplicable. No se documentan evaluaciones de seguridad ni filtros de contenido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB; conviene verificar la integridad de los archivos antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean3-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2 (subcarpeta `korean3/`)
- Herramienta de entrenamiento: https://github.com/kohya-ss/sd-scripts
- Librería diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
