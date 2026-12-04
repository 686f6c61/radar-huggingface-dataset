# GALACTUS06/omniverse-design-sd3-lora

## Resumen

OMNIVERSE Design Studio — SD3 Medium LoRA es un adaptador LoRA de tipo estilo para Stable Diffusion 3 Medium, desarrollado por GALACTUS06 bajo la marca OMNIVERSE Labs. El adaptador se activa mediante el token `omnilab` y está pensado para generar imágenes con una estética de "laboratorio de diseño": dibujos arquitectónicos, estudios de fachadas, geometrías constructivas y representaciones técnicas sobre papel. No es un modelo de lenguaje ni un modelo fundacional, sino un complemento que se carga sobre los pesos base de Stability AI.

El adaptador se distribuye en formato Diffusers/PEFT (`transformer.*.lora_A` / `lora_B`) y se entrenó con 116 imágenes de 768 × 768 píxeles, rango 8 y 320 pasos sobre una RTX 4090 Laptop. Su relevancia es acotada: se trata de un LoRA de nicho, con 28 descargas y 0 likes en el momento de la consulta, orientado a investigación y docencia más que a producción comercial.

La licencia es la Stability AI Community License, que cubre uso no comercial y de investigación; cualquier uso comercial (incluido un servicio alojado o API) requiere registro en Stability AI, y las organizaciones con ingresos anuales superiores a 1.000.000 USD necesitan una licencia Enterprise.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de Stable Diffusion 3 Medium (difusión, MMDiT) |
| Parametros totales | no disponible (rango LoRA 8; el modelo base SD3 Medium tiene 2.000 millones de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el texto de prompt se procesa con los text encoders del modelo base) |
| Tipos de cuantizacion | no disponible para el LoRA; el modelo base admite fp16 y variantes GGUF/quantizadas de terceros |
| Idiomas soportados | no disponible (el prompt depende de los text encoders CLIP/T5 del modelo base) |
| Licencia | Stability AI Community License (uso no comercial e investigación; comercial con registro) |
| Formato de pesos | safetensors (`omniverse-expanded-style-sd3.safetensors`), formato Diffusers/PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las capas del transformer de Stable Diffusion 3 Medium, un modelo de difusión con arquitectura MMDiT (Multimodal Diffusion Transformer) que combina atención sobre texto e imagen. El LoRA se entrena con el pipeline de Diffusers y PEFT, y se carga sobre los pesos base dual-CLIP de SD3 Medium; el autor indica que para GPUs de 16 GB se puede cargar con `text_encoder_3=None` (solo CLIP dual), coincidiendo con el checkpoint de laboratorio.

El entrenamiento se realizó sobre 116 imágenes de 768 × 768 píxeles, con 320 pasos y rango 8, en una RTX 4090 Laptop. No se documenta composición del dataset, número de tokens de texto, ni si hubo etapas de refinamiento (RLHF/DPO no aplica en difusión). El SHA-256 del fichero de pesos es `ae60029b81b949fd01edde512c74d6b8c2766b974fb4ec37df2ed434794179b2`, y el SHA-256 de los pesos base dual-CLIP queda registrado en el run log del laboratorio, no en la model card.

## Capacidades

- Generación de imágenes text-to-image con estética de estudio de diseño y arquitectura (fachadas, geometrías, dibujos técnicos sobre papel).
- Activación de estilo mediante el token disparador `omnilab`.
- Compatible con el pipeline `StableDiffusion3Pipeline` de Diffusers y con carga de pesos LoRA vía `load_lora_weights`.
- Funciona en configuraciones de VRAM reducida cargando solo los dos primeros text encoders (`text_encoder_3=None`).
- Resoluciones recomendadas de 768 × 768 (o 512 para ahorrar VRAM).
- No soporta tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking: es exclusivamente un adaptador de generación de imágenes.

## Casos de uso

- Docencia de arquitectura y diseño: generar estudios de fachada y dibujos técnicos con el token `omnilab` para ilustrar ejercicios de taller, aprovechando la estética de "laboratorio" del adaptador.
- Moodboards de estudio: producir variaciones de geometrías constructivas y materiales (piedra caliza plegada, cubiertas de cobalto) para presentaciones conceptuales.
- Prototipado rápido de lenguaje visual de marca: fijar un estilo gráfico consistente en series de imágenes mediante el trigger y una fuerza LoRA de 0.85.
- Investigación sobre adaptadores de estilo: usar el LoRA como caso de estudio reproducible (rango 8, 320 pasos, 116 imágenes) para analizar el efecto del sobreajuste en datasets pequeños.
- Generación de ilustraciones para material didáctico: dibujos arquitectónicos sobre papel para apuntes, guías y presentaciones no comerciales.
- Pruebas de pipelines Diffusers en hardware de consumo: validar cargas con `text_encoder_3=None` en GPUs de 16 GB y medir el impacto en VRAM y latencia antes de escalar a otros adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el LoRA en sí ocupa muy pocos megabytes; el coste real lo determina el modelo base SD3 Medium. Con `text_encoder_3=None` (dual CLIP) el autor indica que cabe en GPUs de 16 GB en fp16.
- GPU recomendadas: RTX 4090 (24 GB) para 768 × 768 sin recortes; RTX 4080/4070 Ti (16 GB) con `text_encoder_3=None`; A100/H100 para lotes grandes o despliegue concurrente.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con la configuración dual-CLIP; en 8-12 GB conviene bajar a 512 × 512 y considerar cuantización del modelo base.
- Opciones de despliegue: Diffusers (`StableDiffusion3Pipeline`), ComfyUI y A1111/Forge mediante carga de LoRA; llama.cpp/Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada. Los ajustes recomendados son 24 pasos, CFG 6.5 y fuerza LoRA 0.85.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio SD3 LoRA | LoRA de estilo sobre SD3 Medium | rango 8 (base 2.000 M) | 768 × 768 recomendado | Stability AI Community | Hugging Face, 28 descargas |
| OMNIVERSE Design Studio SD 1.5 LoRA | LoRA de estilo sobre SD 1.5 | no disponible (base ~860 M) | no disponible | no disponible | Hugging Face (mismo autor) |
| OMNIVERSE Design Studio SD 2.1 LoRA | LoRA de estilo sobre SD 2.1 | no disponible (base ~865 M) | no disponible | no disponible | Hugging Face (mismo autor) |
| Stable Diffusion 3 Medium (base) | Modelo de difusión MMDiT | 2.000 M | no disponible | Stability AI Community | Hugging Face (gated) |

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (116 imágenes) y solo 320 pasos: riesgo alto de sobreajuste y de reproducción de motivos concretos del conjunto de entrenamiento.
- El estilo está fuertemente sesgado hacia arquitectura y dibujo técnico; fuera de ese dominio el efecto del trigger `omnilab` puede degradar la coherencia de la imagen.
- No hay evaluación cuantitativa publicada (FID, CLIP score, benchmarks de preferencia), por lo que la calidad es difícil de comparar objetivamente.
- Riesgo de alucinación visual: geometrías imposibles, texto ilegible y detalles arquitectónicos incoherentes, habitual en modelos de difusión.
- El modelo base SD3 Medium está gated: es necesario aceptar la licencia en Hugging Face y pasar un token; el LoRA no funciona sin los pesos base.
- Licencia restrictiva para producción: el uso comercial requiere registro en Stability AI y, con ingresos anuales superiores a 1.000.000 USD, licencia Enterprise. Prohibido usar las salidas para entrenar o mejorar modelos generativos fundacionales fuera de lo permitido por el acuerdo.
- Las imágenes de entrenamiento no se redistribuyen, lo que limita la auditabilidad del dataset.
- Idiomas soportados no documentados: el comportamiento multilingüe del prompt depende de los text encoders del modelo base.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Modelo base SD3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium-diffusers
- Licencia del modelo base: https://huggingface.co/stabilityai/stable-diffusion-3-medium/blob/main/LICENSE.md
- Registro de licencia comunitaria: https://stability.ai/community-license
- Guía para principiantes (inglés): https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Notebook de Colab: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/OMNIVERSE_Design_Studio.ipynb
- Space de demostración: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- LoRAs para SD 1.5: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- LoRA para SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
