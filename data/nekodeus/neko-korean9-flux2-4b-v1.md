# Nekodeus/neko-korean9-flux2-4b-v1

## Resumen

neko-korean9-flux2-4b-v1 es un LoRA de personaje (character LoRA) para el modelo de difusion texto-a-imagen FLUX.2-klein-base-4B, desarrollado por el usuario Nekodeus. Su objetivo es fijar la identidad visual de una persona concreta (identificada en la model card como Han So-hee) dentro del espacio latente del modelo base, de modo que el modelo genere retratos consistentes de ese rostro al incluir el token disparador `korean9` en el prompt.

El adaptador se entrena sobre FLUX.2-klein-base-4B, un modelo de difusion de aproximadamente 4.000 millones de parametros que emplea un text encoder Qwen3-4B. El LoRA tiene rango 16 (dim/alpha 16/16), lo que lo mantiene ligero (el repositorio ocupa unos 0,1 GB) y facil de cargar junto al modelo base en pipelines de diffusers o ComfyUI.

Es relevante como ejemplo practico de personalizacion de modelos de generacion de imagen con recursos modestos: el entrenamiento se realizo en una unica GPU T4 con cuantizacion de 8 bits y 2.000 pasos, lo que demuestra que el ajuste fino de identidad es accesible en hardware de gama media. La licencia es Apache 2.0, aunque la naturaleza del contenido (retratos de una persona real) introduce consideraciones adicionales de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion FLUX.2-klein-base-4B (text encoder Qwen3-4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen) |
| Tipos de cuantizacion | base entrenado en fp16 con cuantizacion de 8 bits; pesos del LoRA en fp16 |
| Idiomas soportados | no disponible (prompts en ingles segun ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via diffusers); compatible con ComfyUI |
| Rango LoRA (dim/alpha) | 16 / 16 |
| Tamano del repositorio | ~0,1 GB |
| Token disparador | `korean9` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre FLUX.2-klein-base-4B, un modelo de difusion texto-a-imagen que combina un text encoder Qwen3-4B con el backbone de difusion. El entrenamiento se realizo con la herramienta ostris ai-toolkit usando la arquitectura `flux2_klein_4b`, con buckets de resolucion 512 y 768, 2.000 pasos, learning rate 1e-4, optimizador AdamW8bit y batch de tamano 1.

El dataset consta de 39 imagenes curadas de Han So-hee, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme ("a photo of korean9 person"). Forma parte del conjunto Korean Top-10, con el dataset publico `nekodeus/korean-top10-v2` (subcarpeta `korean9/`). El entrenamiento se ejecuto en una GPU T4 en Kaggle con fp16, gradient checkpointing y el modelo base cuantizado a 8 bits. No se documentan etapas de RLHF ni preferencias, algo esperable en un LoRA de difusion.

## Capacidades

- Generacion de retratos texto-a-imagen de una identidad concreta mediante el token `korean9`.
- Transferencia de identidad facial consistente a traves de distintos prompts de estilo, iluminacion y composicion.
- Integracion con pipelines diffusers y ComfyUI sobre el modelo base FLUX.2-klein-base-4B.
- Compatibilidad con prompts en ingles (los ejemplos de la model card estan en ingles).
- Composicion de escenas: el token fija el rostro mientras el resto del prompt controla pose, vestuario y entorno.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen, no de lenguaje).

## Casos de uso

- Generacion de retratos de personaje para proyectos creativos: usar `korean9` junto a descripciones de iluminacion y angulo para producir variaciones coherentes de un mismo rostro.
- Previsualizacion de vestuario o estilismo: mantener la identidad fija mientras se cambian prendas y accesorios en el prompt para iterar disenos.
- Creacion de storyboards o comics: generar multiples encuadres del mismo personaje manteniendo consistencia facial entre paneles.
- Prototipado de assets para videojuegos o narrativa visual: producir retratos de referencia de un personaje con una identidad estable.
- Pruebas de concepto de personalizacion de modelos: servir como ejemplo reproducible de entrenamiento de un character LoRA en una sola T4 con cuantizacion de 8 bits.
- Experimentacion con pipelines diffusers/ComfyUI: integrar el LoRA en flujos de generacion por lotes para evaluar la consistencia de identidad a distintas resoluciones (512 y 768).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en si ocupa ~0,1 GB; el requisito real lo marca el modelo base FLUX.2-klein-base-4B.
- VRAM estimada para inferencia: depende de la cuantizacion del modelo base; con el base en 8 bits y fp16 el entrenamiento cupo en una T4 (16 GB). Para inferencia en fp16 se recomienda al menos 16-24 GB de VRAM segun resolucion.
- GPU recomendadas: A100/H100 para produccion a alta resolucion; RTX 4090 (24 GB) para uso comodo en fp16; T4 (16 GB) viable con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (p. ej. RTX 4080/4090) usando cuantizacion; en 8 GB probablemente requiera cuantizacion agresiva y resoluciones reducidas.
- Opciones de despliegue: diffusers (Python), ComfyUI; el ecosistema de FLUX.2 admite pipelines por lotes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-korean9-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-klein-4B | ~4B (base) | no aplica | Apache 2.0 | Hugging Face |
| Otros LoRA de personaje del set Korean Top-10 | LoRA de personaje sobre FLUX.2-klein-4B | ~4B (base) | no aplica | Apache 2.0 (segun autor) | Hugging Face |
| LoRA de personaje sobre Stable Diffusion / SDXL | LoRA de personaje | ~1-3,5B (base) | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion objetiva con alternativas; la comparativa se limita a categoria, tamano y licencia.

## Limitaciones y advertencias

- El LoRA reproduce la identidad de una persona real (Han So-hee); su uso para suplantacion, contenido difamatorio o comercial sin consentimiento puede infringir derechos de imagen y normativa aplicable.
- Dataset muy pequeno (39 imagenes) y captions uniformes, lo que puede limitar la generalizacion a poses, angulos o expresiones poco representados.
- Riesgo de sobreajuste al estilo de las imagenes de entrenamiento y de artefactos en encuadres no vistos.
- El token `korean9` es necesario; sin el, el efecto de identidad no se activa de forma fiable.
- Idiomas de prompt no documentados; los ejemplos estan en ingles y no se garantiza el mismo comportamiento en castellano.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base y del contenido generado esta sujeto a las condiciones de FLUX.2 y a la legislacion sobre imagen de personas.
- Sin datos de benchmarks ni evaluaciones objetivas de fidelidad de identidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean9-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (ostris ai-toolkit): https://github.com/ostris/ai-toolkit
- diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
