# GALACTUS06/omniverse-design-sd21-lora

## Resumen

OMNIVERSE Design Studio SD 2.1 LoRA es un adaptador de estilo (LoRA) para Stable Diffusion 2.1 Base, entrenado por OMNIVERSE Labs y publicado por el usuario GALACTUS06 en Hugging Face. No es un modelo generativo independiente: es un conjunto de pesos de bajo rango que se cargan sobre el checkpoint base `sd2-community/stable-diffusion-2-1-base` para inducir un estilo visual concreto orientado a diseño (arquitectura, producto, composición geométrica). Su función es reutilizar la capacidad text-to-image de SD 2.1 Base sin reentrenar el modelo completo, con un coste de almacenamiento mínimo.

El adaptador se distribuye en dos formatos: una conversión para Diffusers (solo capas Linear de atención, proyección y feed-forward) y el export original del entrenador TrainLoraNode de ComfyUI, que incluye además diferencias de bias y adaptadores convolucionales. Esta distinción es relevante en producción: la versión Diffusers es la que funciona con `load_lora_weights`, mientras que la versión ComfyUI reproduce con exactitud el aspecto del entrenamiento original.

El entrenamiento fue ligero (116 imágenes, rango 8, 320 pasos, 512 × 512 sobre una RTX 4090 Laptop), lo que sitúa el modelo en la categoría de adaptadores de estilo pequeños y experimentales más que en la de un modelo de propósito general. La relevancia actual es acotada: sirve como ejemplo reproducible de un pipeline LoRA completo (entrenamiento en ComfyUI, conversión a Diffusers, publicación con notebook y Space de demostración) y como recurso didáctico para quienes quieran replicar el flujo con sus propios datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 2.1 Base, UNet con atención de difusión latente |
| Parametros totales | No disponible (adaptador LoRA de rango 8; el recuento de parámetros del adaptador no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no hay ventana de contexto de tokens de texto) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors sin cuantización declarada; el base admite fp16/fp32) |
| Idiomas soportados | No disponible (el prompt se procesa con el text encoder CLIP de SD 2.1, predominantemente inglés) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (dos variantes: Diffusers y ComfyUI) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Stable Diffusion 2.1 Base, un modelo de difusión latente con UNet, VAE y text encoder CLIP. El LoRA inyecta matrices de bajo rango en las capas Linear de atención, proyección y feed-forward del UNet; el archivo para Diffusers omite deliberadamente las diferencias de bias y los adaptadores convolucionales presentes en el export de ComfyUI, de modo que la carga con `load_lora_weights` sea compatible. El archivo `-comfy` conserva esos componentes adicionales y es el que reproduce el resultado exacto del entrenamiento.

El entrenamiento se realizó con ComfyUI 0.46.0 (nodo TrainLoraNode) sobre una RTX 4090 Laptop, con 116 imágenes de entrenamiento, rango 8, 320 pasos y resolución 512 × 512. El checkpoint de origen declarado es `v2-1_512-ema-pruned.safetensors`. No se documenta composición del dataset, uso de RLHF/DPO ni técnicas de decodificación especulativa; se trata de un ajuste supervisado de estilo sobre pares imagen-texto. La palabra de activación es `omnilab`.

## Capacidades

- Generación de imágenes text-to-image a 512 × 512 sobre SD 2.1 Base, con estilo de diseño (fachadas arquitectónicas, producto, composiciones geométricas).
- Inducción de estilo consistente mediante la palabra de activación `omnilab` y una fuerza de LoRA recomendada de 0,85.
- Composición con el prompt del usuario: el adaptador modula el estilo, no sustituye la semántica del texto.
- Integración en Diffusers mediante `load_lora_weights` y en ComfyUI mediante el archivo de export original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento: es exclusivamente un generador de imágenes.
- Capacidades multilingües: no documentadas; el text encoder subyacente es CLIP, con mejor rendimiento esperado en inglés.

## Casos de uso

- Exploración de estilo arquitectónico: generar estudios de fachada y elevaciones con el estilo del adaptador usando prompts descriptivos y la palabra `omnilab`, útil en fases tempranas de diseño.
- Moodboards de producto: producir variaciones de fotografía de producto (por ejemplo, anillos o piezas escultóricas) con iluminación y composición coherentes para presentaciones internas.
- Docencia y talleres de difusión: el repositorio incluye guía para principiantes y notebook de Colab, lo que permite usar el LoRA como ejemplo práctico de entrenamiento y carga de adaptadores.
- Prototipado en ComfyUI: cargar el archivo `-comfy` en un flujo local para reproducir el aspecto exacto del entrenamiento dentro de un pipeline de nodos.
- Pruebas de integración en Diffusers: validar `load_lora_weights`, fuerza de LoRA y parámetros de muestreo (24 pasos, CFG 6,5, DPM++ 2M Karras o Euler Ancestral) antes de incorporar adaptadores propios.
- Generación de material visual para investigación: al ser una release no comercial, encaja en experimentos académicos y comparativas de adaptadores de estilo sobre la misma base.
- Despliegue en Spaces: el autor publica un Space de demostración, lo que facilita probar el adaptador sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa muy poco (el repositorio declara 0,0 GB); el coste real lo determina el checkpoint base SD 2.1 Base.
- Inferencia del base en fp16: aproximadamente 4-6 GB de VRAM para 512 × 512, según implementación y optimizaciones.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) para 512 × 512; A100/H100 no son necesarias para este tamaño.
- El entrenamiento documentado se hizo en una RTX 4090 Laptop, lo que indica que el flujo es viable en hardware consumer.
- Opciones de despliegue: Diffusers (Python), ComfyUI, y por extensión llama.cpp/Ollama no aplican (no es un modelo de lenguaje); para servir imágenes, un Space de Gradio o un endpoint con Diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design SD 2.1 LoRA | SD 2.1 Base | LoRA de estilo, rango 8 | 512 × 512 | OpenRAIL++-M | Hugging Face, 260 descargas |
| OMNIVERSE Design SD 1.5 LoRA (mismo autor) | SD 1.5 | LoRA de estilo | 512 × 512 | No disponible en la información | Hugging Face |
| OMNIVERSE Design SD3 LoRA (mismo autor) | SD3 | LoRA de estilo | No disponible | No disponible en la información | Hugging Face |
| SD 2.1 Base (modelo base) | — | Modelo completo text-to-image | 512 × 512 | OpenRAIL++-M | Hugging Face (mirror comunitario) |

No se dispone de datos de rendimiento comparado entre estos adaptadores; la comparación se limita a base, formato y licencia.

## Limitaciones y advertencias

- Entrenamiento muy pequeño (116 imágenes, 320 pasos): el estilo puede ser frágil y poco generalizable fuera de los motivos del dataset.
- Riesgo de sobreajuste y de reproducción de sesgos presentes en las imágenes de entrenamiento, que no se redistribuyen ni se documentan.
- Resolución fija de 512 × 512; no está pensado para resoluciones mayores sin upscaling posterior.
- El archivo Diffusers omite bias y adaptadores convolucionales, por lo que el resultado puede diferir del export de ComfyUI; para fidelidad exacta debe usarse el archivo `-comfy`.
- Licencia OpenRAIL++-M: permite uso comercial con restricciones de uso (Attachment A) que deben conservarse al redistribuir o alojar; la model card indica además que es una release no comercial/de investigación, lo que conviene verificar antes de un uso productivo.
- Idiomas no documentados; el prompt en inglés es la vía esperada.
- Sin garantías de calidad ni benchmarks publicados; no debe asumirse un rendimiento comparable a adaptadores con datasets mayores.
- Riesgo de alucinación visual (artefactos, geometrías incoherentes) inherente a los modelos de difusión de esta escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- Guía para principiantes: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Notebook de Colab: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/OMNIVERSE_Design_Studio.ipynb
- Ejecución local: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- Space de demostración: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRAs para SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA para SD3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Licencia: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora/blob/main/licenses/Stable-Diffusion-2-OpenRAIL-plus-plus-M.txt
