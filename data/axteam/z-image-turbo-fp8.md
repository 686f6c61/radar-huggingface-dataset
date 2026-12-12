# axteam/Z-Image-Turbo-FP8

## Resumen

Z-Image-Turbo-FP8 es una version cuantizada en FP8 del transformer (DiT) del modelo de generacion de imagenes Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (Alibaba). Esta build concreta la publica el usuario axteam y su unico proposito es reducir el peso del componente principal del modelo para facilitar su despliegue en entornos con VRAM limitada, en particular dentro de flujos de trabajo de ComfyUI. No es un modelo nuevo ni un fine-tuning: es una conversion de formato de los pesos originales.

El modelo base es un difusion transformer (DiT) de tipo "turbo" o destilado, pensado para generar imagenes de alta calidad en muy pocos pasos de muestreo (9 pasos, guidance 0.0 en las pruebas del autor). La cuantizacion convierte las matrices de pesos 2D del transformer a `float8_e4m3fn` mediante un cast directo sin escalado, mientras que las capas de normalizacion y los sesgos se conservan en BF16. El resultado ocupa 6,2 GB, aproximadamente el 25 % del transformer original en FP32 (24,6 GB) y la mitad de una copia en BF16.

La relevancia de esta build es practica: permite ejecutar el transformer de Z-Image-Turbo en GPUs de consumo con 16 GB de VRAM, siempre que se anadan por separado el codificador de texto Qwen3 (8,0 GB) y el VAE del repositorio original. La licencia Apache-2.0 del modelo base se hereda en esta derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) destilado tipo turbo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; el contexto lo determina el codificador de texto Qwen3) |
| Tipos de cuantizacion | FP8 (`float8_e4m3fn`) en pesos 2D; normas y sesgos en BF16 |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el codificador Qwen3 es multilingue, pero la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`Z-Image-Turbo-transformer-fp8_e4m3fn.safetensors`, 6,2 GB) |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo es un diffusion transformer destilado: la model card de esta derivada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, por lo que esos datos deben consultarse en la model card del repositorio original de Tongyi-MAI. Lo que si se sabe es que el modelo esta optimizado para inferencia en pocos pasos (turbo), con configuracion recomendada de 9 pasos y guidance 0.0 a 1024x1024.

La innovacion tecnica de esta build es la cuantizacion: se aplica un cast plano de los tensores de pesos 2D del transformer a `float8_e4m3fn` sin escalas de calibracion, siguiendo la convencion habitual de ComfyUI para FP8. Las capas de normalizacion y los sesgos, que en el original estan en FP32, se almacenan en BF16 para preservar estabilidad numerica. El autor verifico la integridad de los tensores cargando el archivo en el pipeline original con diffusers 0.42.1 sobre una NVIDIA B200: 0 tensores faltantes y 0 inesperados. El VAE y el codificador de texto no estan incluidos en el repositorio.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural.
- Generacion en pocos pasos de muestreo (configuracion turbo: 9 pasos, guidance 0.0, 1024x1024).
- Estilos variados: el autor valida con prompts fotorrealistas ("A red apple on a wooden table, studio lighting, photorealistic") e ilustracion ("A cozy cafe street in Seoul at night with warm lights, illustration").
- Integracion con ComfyUI mediante el nodo Load Diffusion Model (`UNETLoader`).
- Compatibilidad con el pipeline de diffusers usando el codificador de texto Qwen3 y el VAE del modelo base.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo generativo de imagenes.
- No incluye capacidades de vision, audio ni modos de pensamiento.

## Casos de uso

- Generacion de ilustraciones para prototipos de producto: con 9 pasos y 1024x1024, el modelo produce imagenes de calidad suficiente para maquetas y presentaciones internas en pocos segundos por imagen en GPUs modernas.
- Despliegue en estaciones de trabajo con 16 GB de VRAM: al ocupar el transformer solo 6,2 GB en FP8, es viable ejecutarlo junto al codificador Qwen3 y el VAE en GPUs de consumo, algo inviable con el transformer en FP32 (24,6 GB).
- Creacion de assets para videojuegos y contenido editorial: la variante turbo permite iterar rapidamente sobre conceptos visuales con prompts descriptivos y estilos controlados (fotorrealismo, ilustracion).
- Integracion en pipelines de ComfyUI para automatizacion de generacion por lotes: el archivo unico se carga con `UNETLoader` y se encadena con los cargadores de VAE y text encoder del modelo base.
- Generacion de imagenes de referencia para equipos de diseno: la fidelidad respecto al modelo original en BF16 (PSNR de 37,4 dB en el caso del manzano) hace que las diferencias sean practicamente imperceptibles en escenas simples.
- Pruebas de concepto y evaluacion de modelos de difusion en investigacion: la build FP8 permite comparar el comportamiento del modelo base con menor coste de memoria, manteniendo la misma API de diffusers.
- Generacion de escenas urbanas y paisajes ilustrados: aunque en escenas detalladas la composicion puede variar respecto al original (PSNR de 19,2 dB en el caso de la calle de Seul), el sujeto y la calidad general se mantienen.

## Benchmarks y rendimiento

El autor publica una comparacion de calidad frente al pipeline original en BF16, con la misma semilla y prompt, a 1024x1024, 9 pasos y guidance 0.0, usando diffusers 0.42.1 en una NVIDIA B200:

| Prompt | PSNR de pixel vs original (BF16) | Diferencia absoluta media de pixel |
|---|---|---|
| A red apple on a wooden table, studio lighting, photorealistic | 37,4 dB | 2,4 / 255 |
| A cozy cafe street in Seoul at night with warm lights, illustration | 19,2 dB | 13,7 / 255 |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el transformer FP8 ocupa 6,2 GB; hay que sumar el codificador de texto Qwen3 (8,0 GB) y el VAE. La model card del modelo base indica que el conjunto cabe en 16 GB de VRAM.
- GPU recomendadas: NVIDIA B200 (usada por el autor para la verificacion); cualquier GPU con 16 GB o mas de VRAM deberia ser suficiente segun la model card del base.
- GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo, gama RTX x080 o superior con 16 GB); no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: ComfyUI (nodo `UNETLoader` / Load Diffusion Model, `weight_dtype` en `default`); diffusers 0.42.1 con el pipeline del modelo base.
- Latencia y throughput: no disponibles. El autor no publica tiempos de inferencia, solo la calidad de las imagenes generadas.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Z-Image-Turbo-FP8 (este) | Transformer 6,2 GB en FP8 | no disponible | Apache-2.0 | safetensors FP8 | Requiere VAE y Qwen3 aparte |
| Tongyi-MAI/Z-Image-Turbo (original) | Transformer 24,6 GB en FP32 | no disponible | Apache-2.0 | safetensors | Referencia de calidad; mayor consumo de VRAM |
| Copia BF16 del original | Transformer ~12,3 GB (mitad del FP32) | no disponible | Apache-2.0 | safetensors BF16 | Compromiso entre tamano y fidelidad |
| Otros modelos text-to-image turbo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se cuantiza el transformer: el VAE y el codificador de texto Qwen3 (8,0 GB) deben descargarse del repositorio original; el repositorio no es autocontenido.
- La cuantizacion es un cast plano sin escalas de calibracion, lo que puede introducir diferencias en escenas complejas: el autor documenta una PSNR de 19,2 dB en una escena urbana detallada, con cambios en el texto de los letreros y posibles variaciones de composicion.
- La calidad de generacion depende del codificador de texto y del VAE originales; no se ha verificado el funcionamiento dentro de ComfyUI en el servidor del autor (solo con diffusers).
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base: no se documentan en la informacion disponible los sesgos del dataset de entrenamiento ni las limitaciones de representacion.
- No se especifican limitaciones de idioma en los prompts; el codificador Qwen3 es multilingue, pero la model card no detalla el rendimiento por idioma.
- Licencia Apache-2.0: permite uso comercial, pero los derechos de los pesos originales pertenecen a Tongyi-MAI (Alibaba) y la licencia del modelo base se aplica a esta derivada.
- No hay garantias de soporte ni mantenimiento por parte de axteam; el repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/axteam/Z-Image-Turbo-FP8
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Descarga directa del archivo: `hf download axteam/Z-Image-Turbo-FP8 Z-Image-Turbo-transformer-fp8_e4m3fn.safetensors --local-dir ComfyUI/models/diffusion_models`
- Diffusers (runtime verificado por el autor): no se proporciona enlace especifico en la informacion disponible.
- ComfyUI (runtime de destino): no se proporciona enlace especifico en la informacion disponible.
