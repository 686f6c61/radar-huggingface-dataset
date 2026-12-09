# lvladikov/MOSS-PiD-SuperFast-HighRes

## Resumen

MOSS-PiD-SuperFast-HighRes es un paquete de flujos de trabajo (workflows) para ComfyUI que combina dos modelos de difusion en cascada para generar imagenes de alta resolucion en muy pocos pasos. No es un modelo de pesos unico, sino una receta reproducible que encadena MOSS-Image SFT (un modelo de difusion texto-a-imagen de OpenMOSS) con el decodificador PiD (Pixel Diffusion Decoder) de NVIDIA, que amplia la imagen pequena generada por MOSS hasta 4 veces su ancho y alto sin usar VAE ni upscaler separado.

El flujo por defecto parte de un borrador de 704x384 pixeles generado en 4 pasos por MOSS-Image con el LoRA de 4 pasos de akhaliq, y lo convierte en una imagen de 2816x1536 en 4 pasos adicionales mediante PiD. La clave del rendimiento es que el modelo grande solo procesa 1/16 de los pixeles finales (1.056 tokens de imagen frente a 16.896), mientras que PiD, mucho mas pequeno, asume el trabajo a resolucion completa.

El repositorio (0,5 GB) incluye cuatro workflows JSON (local y Comfy Cloud, con y sin refinador opcional), un script Python basado en diffusers y 100 imagenes de ejemplo con sus prompts. Esta pensado para desarrolladores que ya trabajan con ComfyUI y quieren producir imagenes de alta resolucion con un coste computacional bajo, usando unicamente nodos core de ComfyUI y modelos con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de difusion: MOSS-Image SFT (modelo de difusion latente) + PiD Pixel Diffusion Decoder (difusion en espacio de pixeles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el text encoder Qwen3.5-9B define la ventana de prompt) |
| Tipos de cuantizacion | bf16 (por defecto), int8 (`moss_image_sft_int8_convrot`, `qwen3.5_9b_int8_convrot`), fp8 escalado (`gemma_2_2b_it_elm_fp8_scaled`) |
| Idiomas soportados | no disponibles (prompts en lenguaje natural via Qwen3.5-9B y Gemma 2 2B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (workflows JSON; script Python con diffusers) |

## Arquitectura y entrenamiento

La receta combina dos etapas de difusion. La primera es MOSS-Image SFT, un modelo de difusion texto-a-imagen de OpenMOSS que, con el LoRA de 4 pasos de akhaliq (`moss_image_sft_4step_v2.0.safetensors`, 1,2 GB), genera un borrador a un cuarto del ancho y alto de la salida final. La segunda es PiD 1.5 (Pixel Diffusion Decoder) de NVIDIA, un decodificador de difusion en espacio de pixeles (`pid_1.5_flux2_1024_to_4096_4step_bf16.safetensors`, 2,8 GB) que, guiado por el latente pequeno y el prompt, dibuja directamente la imagen a resolucion completa en 4 pasos, sin decodificacion VAE ni upscaler separado.

Los text encoders son Qwen3.5-9B en bf16 (19,3 GB, o 9,8 GB en int8) para MOSS-Image y Gemma 2 2B IT (5,2 GB en bf16, 2,6 GB en fp8) para PiD. El VAE FLUX.2 (0,3 GB) solo se usa para decodificar la vista previa del borrador; PiD utiliza el VAE `pixel_space` integrado en ComfyUI. Los workflows opcionales con refinador anaden una tercera etapa con Qwen-Image-2.1 y su LoRA Lightning (o Krea 2 Turbo con LoRA de 3 pasos) que redibuja el detalle fino en 2 pasos a baja denoising. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta resolucion (por defecto 2816x1536 desde un borrador de 704x384).
- Generacion en muy pocos pasos: 4 pasos para el borrador MOSS y 4 pasos para el decodificado PiD.
- Escalado 4x de ancho y alto sin VAE ni upscaler externo, con PiD dibujando la imagen completa guiado por el latente pequeno y el prompt.
- Tamanos flexibles: cualquier resolucion de salida es valida modificando el nodo "0 · Size".
- Refinado opcional de detalle fino (textura de piel, por ejemplo) con Qwen-Image-2.1 + Lightning LoRA o Krea 2 Turbo en 2 pasos.
- Integracion nativa con ComfyUI mediante nodos core y soporte de Comfy Cloud.
- Ejecucion via Python con diffusers y el codigo de PiD de NVIDIA (`moss-pid-generate.py`).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un pipeline de generacion de imagen.

## Casos de uso

- Prototipado rapido de imagenes de alta resolucion: un desarrollador puede generar un borrador de 704x384 en 4 pasos y obtener 2816x1536 en 4 pasos mas, lo que reduce drasticamente el tiempo frente a generar directamente a resolucion completa.
- Generacion de material grafico para marketing: posters, banners y creatividades en formato grande con prompts controlados, usando los 100 ejemplos incluidos como referencia de estilo y composicion.
- Iteracion de conceptos visuales: el borrador MOSS se muestra como vista previa en ComfyUI antes del decodificado PiD, lo que permite descartar ideas rapidamente sin pagar el coste de la resolucion final.
- Retrato y fotografia de producto: los workflows plus-refiner recuperan la textura de piel y el detalle fino que PiD tiende a suavizar, usando Qwen-Image-2.1 o Krea 2 Turbo como tercera etapa.
- Despliegue en Comfy Cloud: equipos sin GPU local pueden importar el LoRA de 4 pasos y el decodificador PiD una sola vez y ejecutar el workflow en la nube.
- Automatizacion de pipelines de contenido: el script `moss-pid-generate.py` permite integrar las dos etapas en scripts Python con diffusers para generar lotes de imagenes desde una lista de prompts.
- Investigacion sobre decodificadores de difusion: util para comparar la calidad de PiD frente a decodificacion VAE tradicional en tareas de superresolucion generativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos en bf16 suman aproximadamente 10,2 GB (MOSS-Image) + 19,3 GB (Qwen3.5-9B) + 2,8 GB (PiD) + 5,2 GB (Gemma 2 2B) + 1,2 GB (LoRA) + 0,3 GB (VAE FLUX.2), lo que excede la VRAM de GPUs de consumo en configuracion completa.
- Alternativas int8/fp8: `moss_image_sft_int8_convrot` (5,4 GB), `qwen3.5_9b_int8_convrot` (9,8 GB) y `gemma_2_2b_it_elm_fp8_scaled` (2,6 GB) reducen el footprint y facilitan el ajuste en GPUs con menos memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, se requiere una GPU profesional (A100, H100) o una consumer de gama alta con suficiente VRAM para la configuracion bf16.
- Cabe en GPU consumer: solo con las variantes cuantizadas y dependiendo de la VRAM disponible; no se especifica que GPU concreta.
- Opciones de despliegue: ComfyUI (local o Comfy Cloud), Python con diffusers y el codigo de PiD de NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion).
- Latencia y throughput: no disponibles. El autor destaca que el modelo grande procesa 1/16 de los pixeles finales (1.056 tokens de imagen frente a 16.896 en el tamano por defecto), lo que explica la velocidad, pero no se aportan cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion por defecto | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-PiD-SuperFast-HighRes | Cascada MOSS-Image + PiD | 2816x1536 (4x de 704x384) | 4 + 4 (+2 refiner) | Apache 2.0 | Hugging Face (workflows) |
| MOSS-Image SFT + LoRA 4 pasos | Difusion latente | la del modelo base | 4 | no disponible en la informacion | Hugging Face |
| PiD 1.5 (NVIDIA) | Decodificador de difusion en pixeles | 4x del latente de entrada | 4 | no disponible en la informacion | Hugging Face / Comfy-Org |
| Qwen-Image-2.1 + Lightning LoRA | Difusion latente con refiner | la del modelo base | 2 (refiner) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparado (calidad, FID, CLIP score) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de pesos unico: es un conjunto de workflows que depende de modelos externos (MOSS-Image, PiD, Qwen3.5-9B, Gemma 2 2B, FLUX.2 VAE) descargados por separado; la licencia Apache 2.0 del repositorio no cubre necesariamente esos componentes.
- Requiere una version reciente de ComfyUI con soporte para MOSS-Image y PiD; versiones antiguas no cargaran los workflows.
- El refinador es necesario para recuperar textura de piel y detalle fino: PiD tiende a suavizar superficies, lo que puede ser inaceptable en retrato o fotografia de producto sin la tercera etapa.
- El borrador MOSS se genera a un cuarto de la resolucion final; errores de composicion o de prompt en el borrador se amplifican en la salida de PiD.
- El VAE FLUX.2 solo decodifica la vista previa del borrador; no debe confundirse con el decodificador final.
- Riesgo de alucinacion visual y de artefactos en prompts complejos o con multiples sujetos, comun en pipelines de difusion en cascada; no se documentan sesgos especificos.
- Idiomas soportados no declarados: el comportamiento multilingue depende de los text encoders (Qwen3.5-9B y Gemma 2 2B) y no esta validado en la informacion disponible.
- Uso comercial: el repositorio declara Apache 2.0, pero deben verificarse las licencias de cada modelo componente antes de produccion.
- No se aportan cifras de latencia, throughput ni benchmarks de calidad, por lo que la evaluacion de rendimiento en produccion requiere pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lvladikov/MOSS-PiD-SuperFast-HighRes
- MOSS-Image SFT (OpenMOSS): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de 4 pasos de akhaliq: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- PiD de NVIDIA: https://huggingface.co/nvidia/PiD
- Pesos MOSS-Image en Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Pesos PiD en Comfy-Org: https://huggingface.co/Comfy-Org/PixelDiT
- LoRA 4 pasos (descarga directa): https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps/resolve/main/moss_image_sft_4step_v2.0.safetensors
- Decodificador PiD (descarga directa): https://huggingface.co/Comfy-Org/PixelDiT/resolve/main/diffusion_models/pid_1.5_flux2_1024_to_4096_4step_bf16.safetensors
