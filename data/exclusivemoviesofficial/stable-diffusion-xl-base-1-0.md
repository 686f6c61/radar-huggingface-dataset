# ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0

## Resumen

Repositorio de réplica (mirror) de los pesos de `stabilityai/stable-diffusion-xl-base-1.0` en su revisión `462165984030d82259a11f4367a4eed129e94a7b`, republicado por el usuario `ExclusiveMoviesOfficial` (EXCLUSIVE MOVIES LTD) el 6 de diciembre de 2026. Según la propia model card, los 55 ficheros compartidos con el repositorio original son idénticos byte a byte verificado por sha256, y el publicador declara explícitamente que no ha entrenado, ajustado, evaluado ni modificado nada.

El modelo subyacente es SDXL 1.0-base, un modelo de difusión latente texto-a-imagen desarrollado por Stability AI que combina dos codificadores de texto congelados (OpenCLIP-ViT/G y CLIP-ViT/L) con una U-Net y un VAE. Emplea el esquema de "ensemble of experts": el modelo base genera los latentes ruidosos y un modelo refiner opcional completa los pasos finales de desruido. El repositorio ocupa 96,2 GB e incluye pesos en `safetensors` y una exportación `onnx`.

Es relevante sobre todo por dos motivos prácticos: primero, la licencia declarada en los metadatos de Hugging Face (`proprietary-exclusive-movies-ltd`) contradice la licencia `openrail++` que la propia card reconoce como la del modelo original, lo que exige precaución antes de usarlo en producción; segundo, al tratarse de una copia sin cambios del modelo oficial, conviene descargarlo directamente del repositorio de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion latente (Latent Diffusion Model) con U-Net y VAE, inspirado en el esquema "ensemble of experts"; dos codificadores de texto congelados (OpenCLIP-ViT/G y CLIP-ViT/L) |
| Parametros totales | no disponible (la model card no publica el recuento y el alcance del contador de parametros del Hub no esta verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no maneja contexto de tokens en el sentido de los LLM) |
| Tipos de cuantizacion | no disponibles en la informacion proporcionada; el repo incluye variantes `fp16` en `safetensors` |
| Idiomas soportados | no disponibles (las peticiones de texto se procesan mediante los codificadores CLIP y OpenCLIP) |
| Licencia | Metadatos del repo: `proprietary-exclusive-movies-ltd` (license: other). La model card declara que los pesos subyacentes son `openrail++` (CreativeML Open RAIL++-M) |
| Formato de pesos | `safetensors`, `onnx`, `diffusers` |

## Arquitectura y entrenamiento

SDXL 1.0-base es un modelo de difusión latente que opera en el espacio comprimido del VAE. Los prompts se codifican con dos codificadores de texto fijos: OpenCLIP-ViT/G y CLIP-ViT/L, lo que aporta condicionamiento textual más rico que las versiones anteriores de Stable Diffusion. La U-Net base predice el ruido a lo largo de los pasos iniciales de difusión y, opcionalmente, un refiner dedicado (Repositorio separado `stabilityai/stable-diffusion-xl-refiner-1.0`) completa los pasos finales mediante SDEdit o mediante el esquema de ensemble of experts con un reparto de pasos configurable (por ejemplo, 80/20 con `high_noise_frac = 0.8`). El modelo base puede usarse de forma autónoma.

Según la card, el entrenamiento, la evaluación y las afirmaciones de rendimiento corresponden a Stability AI y son verificables en el repositorio original; este mirror no añade información sobre tokens de entrenamiento, composición del dataset ni técnicas de RLHF/DPO. Tampoco se documentan innovaciones adicionales en esta copia. El repositorio original referencia los papers de SDXL (arXiv:2307.01952), el esquema de ensemble of experts (arXiv:2211.01324), SDEdit (arXiv:2108.01073) y Latent Diffusion (arXiv:2112.10752).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en una única etapa o en dos etapas con el refiner.
- Modificación de imágenes mediante img2img (SDEdit) si se integra en el pipeline correspondiente.
- Condicionamiento con prompts complejos gracias a la doble codificación textual (OpenCLIP-ViT/G y CLIP-ViT/L).
- Ejecución en `diffusers` con `StableDiffusionXLPipeline`, así como mediante la exportación ONNX incluida en el repo.
- Aceleración con `torch.compile` (mejora de 20-30 % de velocidad con torch ≥ 2.0, según la card) y con `enable_xformers_memory_efficient_attention` en versiones antiguas de torch.
- Descarga de memoria mediante `enable_model_cpu_offload` para GPUs con poca VRAM.
- Interfaz gratuita de prueba en Clipdrop.
- No se documentan capacidades de vídeo, audio, agentes, tool calling ni razonamiento multi-paso, por tratarse de un modelo generativo de imagen.

## Casos de uso

- Prototipado de conceptos visuales para productos: SDXL base permite generar bocetos de alta resolución con prompts detallados; el refiner opcional eleva la fidelidad de los pasos finales de desruido.
- Generación controlada de ilustraciones en pipelines de `diffusers`: el modelo es el bloque base estándar de una gran parte del ecosistema (LoRA, ControlNet, IP-Adapter) y se integra sin cambios en dichas herramientas.
- Investigación en difusión latente: la copia permite reproducir experimentos sobre SDXL 1.0-base sin ambigüedad, siempre que se verifique la licencia antes de publicar resultados.
- Entrenamiento de adaptadores y fine-tunes: al ser pesos idénticos al original, sirve como punto de partida para LoRA o DreamBooth en entornos donde el repositorio original no esté accesible.
- Despliegue ONNX en producción: la exportación `onnx` incluida facilita la inferencia con runtimes compatibles en servidores con GPU de perfil bajo.
- Aplicaciones de prueba con la demo pública de Clipdrop: útil para evaluar la calidad antes de invertir en infraestructura propia de GPU.
- Banco de pruebas de cuantización y optimización: el repo incluye `fp16` y ONNX, lo que permite comparar el rendimiento con distintas configuraciones en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card solo incluye una grafica de preferencia humana que compara SDXL (con y sin refiner) frente a SDXL 0.9, Stable Diffusion 1.5 y 2.1, afirmando que el modelo base obtiene una mejora significativa y que la combinacion base + refiner es la mejor. No se ofrecen cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card no publica cifras; el repo ocupa 96,2 GB en disco en total (incluye `fp16` y ONNX). Para una indicacion orientativa, la ejecucion en `fp16` suele requerir del orden de 8-10 GB de VRAM, pero no hay dato confirmado en la informacion disponible.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion proporcionada. La card menciona `*.to("cuda")` sin especificar tarjeta.
- Cabida en GPU de consumo: no determinada en la informacion disponible; la card sugiere usar `enable_model_cpu_offload` cuando la VRAM sea limitada.
- Opciones de despliegue: `diffusers` >= 0.19.0, `transformers`, `safetensors`, `accelerate`, `invisible_watermark` (para la marca de agua invisible) y `torch.compile`. Exportacion ONNX incluida en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de difusion).
- Latencia y throughput: no disponibles; la card solo indica que `torch.compile` sobre la U-Net mejora la velocidad un 20-30 % con torch >= 2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL 1.0-base (este mirror) | no disponible en la card | no disponible (difusion latente) | Mejora la preferencia humana sobre SD 1.5, SD 2.1 y SDXL 0.9 segun la grafica de la card | openrail++ (pesos) / metadatos del mirror: proprietary-exclusive-movies-ltd | Hub de Hugging Face, 1475 descargas |
| SDXL 1.0-refiner | no disponible | no disponible | Complementario al base; juntos logran el mejor resultado en la grafica de preferencia | openrail++ | `stabilityai/stable-diffusion-xl-refiner-1.0` |
| Stable Diffusion 1.5 | no disponible en la informacion | no disponible | Peor puntuacion de preferencia que SDXL segun la card | CreativeML OpenRAIL-M | Ampliamente distribuido |
| Stable Diffusion 2.1 | no disponible en la informacion | no disponible | Peor puntuacion de preferencia que SDXL segun la card | CreativeML OpenRAIL++-M | Ampliamente distribuido |

## Limitaciones y advertencias

- Contradiccion de licencia: los metadatos de Hugging Face indican `proprietary-exclusive-movies-ltd` (license: other), mientras que la propia model card reconoce que los pesos son `openrail++` (CreativeML Open RAIL++-M). No queda claro el regimen legal aplicable a esta copia; conviene consultar con el titular antes de cualquier uso comercial.
- Es un mirror, no una creacion propia: el publicador declara explicitamente que no ha entrenado, ajustado ni evaluado el modelo. Cualquier consulta de atribucion o soporte debe dirigirse a Stability AI.
- Riesgo de alucinacion visual: como todo modelo de difusion texto-a-imagen, puede producir contenido incoherente o no solicitado; la card original advierte sobre el uso responsable.
- Sesgos: no se documentan sesgos concretos en la informacion proporcionada, pero la propia licencia openrail++ impone restricciones de uso.
- Idiomas: no se indica la cobertura linguistica de los codificadores de texto; no se puede garantizar calidad uniforme en todos los idiomas.
- Marca de agua invisible: la card remite a `invisible_watermark`, lo que indica que el pipeline original inserta una marca de agua; si se usa ONNX conviene verificar si se mantiene.
- Se recomienda descargar directamente de `stabilityai/stable-diffusion-xl-base-1.0` para evitar ambiguedades de licencia y trazabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/stable-diffusion-xl-base-1.0
- Repositorio original: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo refiner: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Codigo fuente: https://github.com/Stability-AI/generative-models
- Demo publica (Clipdrop): https://clipdrop.co/stable-diffusion
- Paper SDXL: https://arxiv.org/abs/2307.01952
- Paper ensemble of experts: https://arxiv.org/abs/2211.01324
- Paper SDEdit: https://arxiv.org/abs/2108.01073
- Paper Latent Diffusion: https://arxiv.org/abs/2112.10752
- OpenCLIP: https://github.com/mlfoundations/open_clip
- CLIP: https://github.com/openai/CLIP
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
