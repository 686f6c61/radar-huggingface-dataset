# kefallrain/AniMos-v1.0

## Resumen

AniMos-v1.0 es un ajuste fino (finetune) completo en BF16 del modelo de generacion de imagenes MOSS-Image-Base, desarrollado por OpenMOSS-Team. Lo publica el usuario kefallrain en Hugging Face y esta especializado en ilustracion anime y estilo comercial japones. El modelo base es una arquitectura DiT (Diffusion Transformer) de 5.080 millones de parametros, y AniMos se entrena durante 600 pasos sobre ilustraciones anime comerciales de autoria humana mezcladas con fotografia real como replay, sin imagenes sinteticas.

La relevancia de esta ficha es doble. Por un lado, demuestra el flujo de trabajo de ajuste fino sobre MOSS-Image-Base, un modelo de difusion reciente. Por otro, el autor extrae mediante SVD del delta de pesos dos LoRAs PEFT de rango 128 y rango 64 compatibles con ComfyUI, pensadas para tarjetas de 16 GB que ejecutan la base en INT8 sin tener que intercambiar checkpoints completos. El modelo se distribuye bajo licencia Apache-2.0 heredada del modelo base.

El repositorio tiene un tamano de 0,0 GB en el momento de la consulta, lo que sugiere que los pesos no estan subidos o que el repo solo contiene metadatos. Las descargas y likes son cero. Toda la informacion tecnica procede de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer), derivada de MOSS-Image-Base |
| Parametros totales | 5.080 millones (5,08B) en el checkpoint completo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 (checkpoint completo); INT8 para la base (moss_image_base_int8_convrot); LoRAs en BF16 |
| Idiomas soportados | No disponible (prompts en ingles natural segun la model card) |
| Licencia | Apache-2.0 (heredada de OpenMOSS-Team/MOSS-Image-Base) |
| Formato de pesos | safetensors (checkpoint completo DiT y LoRAs PEFT); workflow en JSON para ComfyUI |

## Arquitectura y entrenamiento

AniMos-v1.0 se construye sobre MOSS-Image-Base, un modelo de difusion con backbone DiT de 5,08B parametros. El ajuste es un finetune completo en BF16 durante 600 pasos sobre un dataset de ilustraciones anime comerciales de autoria humana, mezclado con fotografia real como replay para preservar capacidades del modelo base. El autor declara explicitamente cero imagenes sinteticas en el entrenamiento. No se especifica el numero total de tokens ni la composicion exacta del dataset mas alla de esa descripcion.

La innovacion tecnica destacable es la extraccion de LoRAs PEFT mediante descomposicion SVD del delta de pesos entre el modelo base y el finetune. Se generan dos variantes, de rango 128 (567,1 MiB) y rango 64, que permiten aplicar el ajuste sobre la base INT8 o BF16 en ComfyUI con `LoraLoaderModelOnly` a fuerza entre 1,05 y 1,15. El autor tambien documenta un esquema de muestreo en dos etapas ("Speed35") que reduce el coste de inferencia de 100 a 60 NFEs dividiendo el proceso entre dos nodos `KSamplerAdvanced`.

## Capacidades

- Generacion de imagenes text-to-image en estilo ilustracion anime, con enfasis en lineas de tinta finas, reflejos en iris y sombreado de piel mate-satinado.
- Renderizado nativo en 2K (resoluciones 1408x2048, 1536x2048 y 2048x1344) sin upscaling ni inpainting posteriores.
- Mezcla de entornos fotograficos realistas con sujetos 2D anime mediante prompting que combina lenguaje de camara y de iluminacion con descripciones de estilo.
- Integracion con ComfyUI mediante nodos integrados (sin nodos personalizados) y workflow JSON incluido.
- Aplicacion como LoRA PEFT sobre base INT8 o BF16, o como checkpoint completo independiente en `UNETLoader`.
- No dispone de tool calling, agentes, vision de entrada ni modo de razonamiento; es exclusivamente generacion de imagen a partir de texto.
- Capacidades multilingues no documentadas; la model card recomienda prompts en ingles natural.

## Casos de uso

- Ilustracion editorial de estilo anime: el modelo genera piezas verticales a 1536x2048 con composicion de personaje, vestuario y manos bien definidas, adecuado para portadas de revista o articulos de cultura pop.
- Fondos de escritorio y arte promocional en 2K: la resolucion nativa 2048x1344 permite producir wallpapers sin reescalado, con detalle de lineas y reflejos oculares preservado.
- Prototipado rapido para estudios de animacion: generar keyframes o conceptos de personaje con descripcion de camara (35mm, 50mm, 85mm) y transporte de luz direccional para explorar direccion de arte antes de producir.
- Integracion en pipelines ComfyUI de produccion: el workflow JSON incluido y el esquema Speed35 (108,1 s frente a 179,5 s en RTX 4060 Ti 16 GB a 1408x2048) permiten lotes automatizados en estaciones de trabajo de 16 GB.
- Despliegue en hardware de consumo: la LoRA de rango 128 sobre base INT8 permite usar el ajuste en tarjetas de 16 GB sin intercambiar checkpoints completos, util para artistas independientes.
- Generacion de arte para videojuegos indie: ilustraciones de personajes y escenarios con estetica anime comercial, combinando entornos fotograficos con sujetos 2D para escenarios de estilo mixto.
- Creacion de contenido para comunidades de fan art: el modelo esta publicado en Civitai con galeria comunitaria, lo que facilita su uso en flujos de publicacion de arte derivado bajo Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de tiempo de inferencia en hardware concreto:

| Medicion | Valor |
|---|---|
| Resolucion de prueba | 1408x2048 |
| Hardware | RTX 4060 Ti 16 GB |
| Muestreo estandar (50 pasos, euler/simple, CFG 3.0, SLG bloque 22) | 179,5 s |
| Esquema Speed35 en dos etapas (60 NFEs) | 108,1 s |

## Requisitos de hardware

- VRAM estimada: el checkpoint completo BF16 pesa 10,16 GB, por lo que requiere al menos 12-16 GB de VRAM para cargarse; la LoRA r128 (567,1 MiB) sobre base INT8 reduce el requisito al de la base cuantizada.
- GPU recomendadas: RTX 4060 Ti 16 GB es el hardware de referencia del autor; se espera funcionamiento en RTX 4080, RTX 4090, A100 y H100 con mayor margen de VRAM y velocidad.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 4060 Ti usando base INT8 mas LoRA r128; el checkpoint completo BF16 tambien cabe en 16 GB pero con menos holgura para el text encoder y el VAE.
- Opciones de despliegue: ComfyUI (nodos integrados, version >= 0.42) con `UNETLoader`, `LoraLoaderModelOnly`, `ModelSamplingAuraFlow(shift=5.5)`, `SkipLayerGuidanceDiTSimple(single_layers="22")` y `VAEDecodeTiled(tile_size=512, overlap=64)`. Text encoder `qwen3.5_9b_w4a8_gptq.safetensors` (type="moss_image") y VAE `flux2-vae_small.safetensors`.
- Latencia y throughput: 179,5 s por imagen a 1408x2048 con 50 pasos en RTX 4060 Ti 16 GB; 108,1 s con el esquema Speed35 de dos etapas (60 NFEs).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (ajustes anime sobre modelos de difusion de gran tamano). El unico punto de referencia documentado es el modelo base OpenMOSS-Team/MOSS-Image-Base, del que AniMos hereda arquitectura, licencia y tamano (5,08B parametros DiT).

## Limitaciones y advertencias

- Deriva hacia fotografia: la model card advierte que MOSS-Image-Base tiende a generar imagenes fotograficas si el prompt no especifica explicitamente un estilo de ilustracion anime.
- Dataset de entrenamiento limitado: solo 600 pasos sobre un conjunto no cuantificado de ilustraciones; el autor no detalla numero de imagenes ni diversidad de estilos, lo que puede limitar la generalizacion.
- Riesgo de alucinacion visual: como modelo de difusion, puede generar anatomia incorrecta (manos, cruces de brazos) si el prompt no fija posiciones explicitas de ambas manos, segun recomienda el autor.
- Sin datos de benchmarks ni evaluaciones objetivas publicadas; no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio con 0,0 GB y cero descargas en el momento de la consulta: los pesos podrian no estar disponibles o el repo estar incompleto; conviene verificar antes de integrarlo en produccion.
- Idioma: no hay soporte multilingue documentado; los prompts deben redactarse en ingles natural para obtener resultados consistentes.
- Licencia Apache-2.0 permite uso comercial, pero al derivar de MOSS-Image-Base conviene revisar las condiciones del modelo base y de las imagenes de entrenamiento (ilustraciones comerciales de terceros) por posibles implicaciones de derechos.
- Requiere ComfyUI >= 0.42 y nodos integrados especificos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kefallrain/AniMos-v1.0
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Civitai (LoRA y galeria comunitaria): https://civitai.com/models/3072242
