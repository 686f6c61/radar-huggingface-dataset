# beardedTechExec/IP-Adapter

## Resumen

IP-Adapter es un adaptador ligero para modelos de difusion texto-a-imagen preentrenados que incorpora capacidad de "image prompt": permite condicionar la generacion con una imagen de referencia ademas del prompt textual. Fue desarrollado por Tencent AI Lab y publicado en el paper arXiv:2308.06721. La version alojada en este repositorio (beardedTechExec/IP-Adapter) es una copia de los pesos originales con licencia Apache 2.0, distribuida en formato diffusers/safetensors.

La innovacion clave es el desacoplamiento de la atencion cross-modal: en lugar de concatenar embeddings de imagen y texto en la misma secuencia de atencion, IP-Adapter introduce capas de atencion cruzada separadas para el condicionamiento visual. Esto permite que un adaptador de solo 22M de parametros alcance un rendimiento comparable o superior a un modelo afinado especificamente para image prompting, manteniendo compatibilidad con modelos personalizados derivados de la misma base y con herramientas de generacion controlable.

El repositorio incluye variantes para SD 1.5 y SDXL 1.0 (global, light, plus y plus-face), junto con los codificadores de imagen OpenCLIP-ViT-H-14 (632M parametros) y OpenCLIP-ViT-bigG-14 (1.844,9M parametros). El tamano total del repo es de 19,8 GB, correspondiente al conjunto completo de pesos y codificadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de atencion cruzada desacoplada sobre difusion latente (SD 1.5 / SDXL 1.0) |
| Parametros totales | 22M (adaptador IP); codificador de imagen aparte: 632M (ViT-H-14) o 1.844,9M (ViT-bigG-14) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre resoluciones de imagen de SD 1.5: 512x512 y SDXL: 1024x1024) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador se carga en fp16/fp32 segun el pipeline de diffusers) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo diffusers); los pesos originales se distribuyen como .bin |

## Arquitectura y entrenamiento

IP-Adapter se basa en un transformer de difusion latente (Stable Diffusion 1.5 o SDXL 1.0) al que se anade un modulo de atencion cruzada dedicado exclusivamente al condicionamiento por imagen. El codificador visual (OpenCLIP ViT-H-14 o ViT-bigG-14) extrae embeddings globales o por parche de la imagen de referencia; estos se proyectan mediante capas lineales y se inyectan en las capas de atencion cruzada del UNet a traves de un mecanismo de atencion desacoplado que no interfiere con la atencion texto-imagen original. Esta separacion es lo que permite combinar prompt textual e imagen de referencia de forma multimodal sin degradar el condicionamiento textual.

El adaptador es muy ligero (22M parametros) y se entrena manteniendo congelado el modelo base y el codificador de imagen; solo se optimizan las nuevas capas de atencion cruzada y proyecciones. Las variantes "plus" utilizan embeddings por parche en lugar de un unico embedding global, lo que acerca el resultado a la imagen de referencia; las variantes "face" emplean recortes faciales como condicion para preservar identidad. La variante "light" reduce la intensidad del condicionamiento visual para mejorar la compatibilidad con el prompt textual. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por una imagen de referencia (image prompt).
- Combinacion multimodal de prompt textual e imagen de referencia en una misma generacion.
- Transferencia de estilo, composicion, paleta y estructura desde la imagen de referencia.
- Preservacion de identidad facial mediante las variantes plus-face.
- Compatibilidad con modelos personalizados afinados a partir de la misma base (SD 1.5 o SDXL 1.0).
- Integracion con herramientas de generacion controlable (ControlNet, etc.) segun el paper.
- Soporte de embeddings globales (variantes base) y por parche (variantes plus).
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidad multilingue limitada al ingles en los prompts.

## Casos de uso

- Generacion de variaciones de producto: usar una foto de referencia de un articulo y un prompt textual para generar imagenes del mismo producto en distintos entornos, manteniendo coherencia visual gracias al condicionamiento por imagen.
- Transferencia de estilo artistico: emplear una obra o referencia visual como image prompt para aplicar su paleta y composicion a nuevas generaciones, util en diseno grafico y conceptual.
- Preservacion de identidad en retratos: con las variantes plus-face, generar retratos consistentes de una persona a partir de un recorte facial, adecuado para avatares o ilustracion editorial.
- Prototipado de moda: condicionar la generacion con una prenda de referencia y variar el prompt para explorar combinaciones, colores y contextos sin reentrenar el modelo.
- Creacion de assets para videojuegos: generar variaciones de personajes u objetos a partir de una imagen conceptual, manteniendo el estilo visual entre assets.
- Ilustracion para marketing: combinar una imagen de marca (logo, producto, moodboard) con prompts textuales para producir piezas graficas coherentes con la identidad visual.
- Investigacion en generacion condicionada: servir como baseline ligero (22M parametros) para experimentos de image prompting sobre SD 1.5 y SDXL, con bajo coste de adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador IP en si ocupa muy poca memoria (22M parametros, del orden de decenas de MB en fp16), pero requiere cargar el modelo base SD 1.5 o SDXL y el codificador OpenCLIP. En la practica, la VRAM viene dominada por el modelo base y el codificador de imagen.
- SD 1.5 + ViT-H-14: cabe en GPUs consumer con 8-12 GB de VRAM en fp16.
- SDXL 1.0 + ViT-bigG-14: requiere del orden de 12-16 GB de VRAM en fp16; recomendable 16 GB o mas.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para consumer; A100/H100 para lotes grandes o produccion.
- Opciones de despliegue: pipeline de diffusers (Diffusers `StableDiffusionPipeline` / `StableDiffusionXLPipeline` con `IPAdapterMixin`), ComfyUI y Automatic1111 mediante extensiones de la comunidad; llama.cpp/Ollama/vLLM no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del modelo base, la GPU y los pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IP-Adapter (este repo) | 22M | SD 1.5 / SDXL 1.0 | 512x512 / 1024x1024 | Apache 2.0 | Hugging Face (diffusers) |
| IP-Adapter original (h94/IP-Adapter) | 22M | SD 1.5 / SDXL 1.0 | 512x512 / 1024x1024 | Apache 2.0 | Hugging Face (referencia oficial) |
| T2I-Adapter | no disponible en la informacion | SD 1.5 / SDXL | 512x512 / 1024x1024 | no disponible en la informacion | Hugging Face / repos de la comunidad |
| ControlNet | no disponible en la informacion | SD 1.5 / SDXL | 512x512 / 1024x1024 | no disponible en la informacion | Hugging Face |

Nota: este repositorio es una copia no oficial de los pesos de IP-Adapter publicados por Tencent AI Lab; el repositorio de referencia es h94/IP-Adapter. Los datos de T2I-Adapter y ControlNet no se detallan aqui por no estar incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de image prompting, no un modelo de lenguaje: no genera texto, codigo ni razonamiento.
- El repositorio tiene 0 descargas y 0 likes, y el autor (beardedTechExec) no es el autor original; se trata de una copia no oficial. Para produccion conviene usar el repositorio de referencia h94/IP-Adapter.
- El condicionamiento por imagen puede dominar en exceso el resultado y reducir la fidelidad al prompt textual; la variante "light" mitiga este efecto.
- La preservacion de identidad facial con plus-face puede fallar con recortes de baja calidad o angulos no frontales.
- Riesgo de reproducir sesgos presentes en el codificador OpenCLIP y en el modelo base (SD 1.5 / SDXL), incluidos sesgos demograficos y estilisticos.
- Los prompts estan orientados al ingles; el rendimiento con otros idiomas no esta garantizado.
- La licencia Apache 2.0 cubre los pesos del adaptador, pero el uso comercial debe verificar tambien las licencias del modelo base (SD 1.5 y SDXL) y del codificador OpenCLIP, que pueden tener condiciones propias.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre evaluaciones cuantitativas de fidelidad o alucinacion visual.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/beardedTechExec/IP-Adapter
- Repositorio de referencia: https://huggingface.co/h94/IP-Adapter
- Paper (arXiv): https://arxiv.org/abs/2308.06721
- Project page: https://ip-adapter.github.io
- Codigo: https://github.com/tencent-ailab/IP-Adapter
- Codificador OpenCLIP-ViT-H-14: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- Codificador OpenCLIP-ViT-bigG-14: https://huggingface.co/laion/CLIP-ViT-bigG-14-laion2B-39B-b160k
- Blog OpenCLIP: https://laion.ai/blog/giant-openclip/
