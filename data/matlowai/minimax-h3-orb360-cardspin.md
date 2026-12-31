# MATLOWAI/MiniMax-H3-ORB360-CardSpin

## Resumen

MiniMax-H3-ORB360-CardSpin es una colección de LoRAs de rango 32 desarrollados por MATLOWAI sobre el modelo base MiniMaxAI/MiniMax-H3, en su variante Ref2VA (referencia a vídeo con audio). A partir de una única fotografía de referencia, los adaptadores generan un vídeo con un movimiento de cámara orbital de 360 grados en sentido horario alrededor del sujeto congelado (archivo ORB360), o bien convierten la fotografía en una tarjeta plana que gira en el espacio (archivos CardSpin).

El repositorio incluye tres adaptadores: `minimax_h3_orb360_step1500.safetensors` (orbit LoRA entrenado 1500 pasos sobre renders de Blender a alta resolución con alturas de cámara de abajo a arriba), `minimax_h3_orb360_cardspin_v2_step50.safetensors` (step 1500 más 50 pasos de card-spin) y `minimax_h3_orb360_cardspin_step50.safetensors` (la versión original v1, que parte de un orbit LoRA antiguo de 512 x 512). El repo ocupa 1,8 GB y acumula 3011 descargas y 67 likes.

Es relevante ahora porque resuelve un caso de uso concreto de control de cámara en image-to-video: la generación de vistas novedosas coherentes de un objeto a partir de una sola imagen, algo útil para pipelines de 3D, contenido para e-commerce y previsualización de productos, con adaptadores compatibles con musubi-tuner y ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre el modelo base MiniMax-H3 (Ref2VA); arquitectura interna del base no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango 32 sobre el modelo de vídeo MiniMax-H3, en la variante Ref2VA. El adaptador principal (`minimax_h3_orb360_step1500.safetensors`) se entrenó durante 1500 pasos sobre órbitas de Blender a alta resolución, con alturas de cámara que van desde por debajo del sujeto hasta por encima, y con entre 1 y 4 imágenes de referencia etiquetadas. Los archivos CardSpin parten del LoRA de órbita y añaden 50 pasos adicionales sobre un único clip de entrenamiento de card-spin; la versión v1 parte del antiguo LoRA de órbita de 512 x 512.

El autor documenta las herramientas de entrenamiento compatibles: musubi-tuner y ComfyUI. Los datos de entrenamiento del modelo base MiniMax-H3 (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de vídeo image-to-video a partir de una fotografía de referencia.
- Control de cámara: órbita completa de 360 grados en sentido horario alrededor de un sujeto congelado (prompt `ORB360_CW`).
- Efecto CardSpin: convierte la fotografía en una tarjeta fina que rota en el espacio (prompt `ORB360_CARDSPIN`).
- Generación de vistas novedosas (novel-view): cobertura de ángulos de cámara desde abajo hasta arriba del sujeto.
- Soporte de múltiples imágenes de referencia (1 a 4) en el entrenamiento del adaptador de órbita.
- Compatibilidad con flujos de musubi-tuner y ComfyUI.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni visión/audio en la información disponible.

## Casos de uso

- Reconstrucción y visualización de producto para e-commerce: a partir de una foto de producto, generar un vídeo orbital de 360 grados que muestre todos los ángulos, útil para fichas de producto y anuncios.
- Previsualización de vistas novedosas para pipelines 3D: generar coberturas de ángulo para alimentar herramientas de fotogrametría o como referencia visual antes de modelar.
- Creación de contenido para redes sociales: convertir una foto estática (mascota, retrato, objeto) en un vídeo con movimiento de cámara controlado y reproducible mediante seed.
- Efecto de tarjeta animada (CardSpin): animar fotografías como tarjetas físicas giratorias para intros, transiciones o piezas de vídeo cortas.
- Prototipado rápido de control de cámara en producción de vídeo: generar órbitas limpias con el LoRA step 1500 como base para composición posterior en edición.
- Investigación en generación de vistas novedosas: el repo incluye métricas objetivas (varianza laplaciana, energía de bordes, PSNR/SSIM) que permiten comparar adaptadores y reproducir experimentos con seeds fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor sí proporciona métricas de calidad de vídeo comparando cuatro LoRAs con la misma foto, prompt, seed, resolución 1024 x 768 y 124 frames:

| White cat 360 | Orbit step 750 (antiguo, no en repo) | CardSpin v1 (750 + 50) | ORB360 step 1500 | CardSpin v2 (1500 + 50) |
|---|---|---|---|---|
| Detalle fino (varianza laplaciana) | 30.2 | 19.8 | 56.1 | 20.7 |
| Detalle vs step 1500 | 0.54x | 0.34x | 1.00x | 0.35x |
| Energía de bordes (Tenengrad) | 1098 | 809 | 1343 | 841 |
| Proporción de alta frecuencia | 0.0035 | 0.0028 | 0.0050 | 0.0029 |
| Primer frame vs foto (PSNR / SSIM) | 28.0 dB / 0.87 | 24.5 dB / 0.85 | 28.5 dB / 0.87 | 22.5 dB / 0.77 |

El entrenamiento en alta resolución casi duplica el detalle fino respecto al step 750 (1.85x, superior en los 124 frames). Los 50 pasos de card-spin reducen el detalle a aproximadamente un tercio del de step 1500 y alejan el primer frame de la foto original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: musubi-tuner y ComfyUI (según los tags y la model card). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no aplica al ser un adaptador de vídeo.
- Latencia y throughput: no disponible. Se documenta un ejemplo con 1024 x 768, 124 frames y 20 pasos de muestreo (seed 20260926), sin tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-ORB360-CardSpin (este) | LoRA rango 32 sobre MiniMax-H3 | no disponible | no disponible | MiniMax-H3 Community License | Hugging Face, 3011 descargas |
| Orbit LoRA step 750 (antiguo) | LoRA de órbita 512 x 512 | no disponible | no disponible | no disponible | No incluido en este repo |
| Otros LoRAs de control de cámara para MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los archivos CardSpin (v1 y v2) pierden aproximadamente dos tercios del detalle fino respecto al LoRA de órbita step 1500 y se alejan más de la foto original en el primer frame; el autor recomienda usarlos solo para el efecto de tarjeta.
- El LoRA de órbita step 1500 se entrenó solo con renders de Blender sobre fondo gris; en fotos reales puede conservar la escena original alrededor del sujeto, con resultados variables.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación visual: no documentado, pero inherente a modelos generativos de vídeo.
- Limitaciones de idioma: no disponible.
- Restricciones de licencia: MiniMax-H3 Community License Agreement; revisar el archivo LICENSE del repo antes de uso comercial.
- Caveat de producción: el card-spin se originó a partir de un comportamiento inesperado del LoRA de órbita con un retrato de 1867 (Sir John Herschel), donde el modelo trató la fotografía como objeto en lugar de orbitar a la persona; el efecto no está garantizado de forma consistente.
- Los resultados dependen de la seed y del prompt; las métricas publicadas corresponden a una única configuración.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Vídeo CardSpin v2: https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin/resolve/main/assets/whitecat_cardspin_v2_step50.mp4
- Vídeo órbita step 1500: https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin/resolve/main/assets/whitecat_orbit_step1500.mp4
- Vídeo CardSpin v1: https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin/resolve/main/assets/whitecat_cardspin_step50.mp4
- Comparativa visual de detalle: https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin/resolve/main/assets/whitecat_orbit_detail_4way.jpg
- Licencia: https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin/blob/main/LICENSE
