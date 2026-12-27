# ibyteohdear/qwen3_vl_32b_bnb_nf4_v3

## Resumen
qwen3_vl_32b_bnb_nf4_v3 es una version cuantizada en 4 bits del modelo multimodal mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic, publicada por el usuario ibyteohdear en Hugging Face el 24 de diciembre de 2026. Se trata de un cuantizado con bitsandbytes en formato NF4 con doble cuantizacion (nested absmax), pensado para reducir la huella de memoria de un modelo de vision-lenguaje de 32.000 millones de parametros sin salir del ecosistema transformers.

El modelo resuelve el problema de ejecutar inferencia image-text-to-text sobre una base Qwen3-VL de gran tamano en GPUs con VRAM limitada, manteniendo en bfloat16 las partes mas sensibles (el torre visual, los embeddings, las normas y el lm_head). Su relevancia es practica: permite desplegar el backbone Qwen3-VL con transformers>=4.57 y sin configuracion manual de cuantizacion.

No se dispone de informacion detallada sobre arquitectura interna, longitud de contexto, idiomas soportados ni licencia mas alla de las etiquetas y datos de la model card; esta ficha recoge lo disponible y marca explicitamente lo que no lo esta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, image-text-to-text); no disponible mas detalle |
| Parametros totales | no disponible (la model card no declara cifra verificada; el nombre sugiere 32B, recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit bitsandbytes NF4 con doble cuantizacion (nested absmax); almacenamiento uint8; compute dtype bfloat16; modulos en bf16: model.visual, model.language_model.embed_tokens, model.language_model.norm, lm_head |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 76,8 GB) |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura interna ni el proceso de entrenamiento. Por las etiquetas se trata de un Qwen3-VL orientado a image-text-to-text, es decir, un modelo multimodal capaz de procesar imagenes y texto. El checkpoint deriva del modelo base mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic, que a su vez es una variante abliterated (uncensored) de un Qwen3-VL instruct; no hay informacion sobre el proceso de abliteracion, la naturaleza del ajuste, el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica concreta de este repo es la estrategia de cuantizacion: 4 bits NF4 con doble cuantizacion (cuantizar tambien las constantes de escala absmax), manteniendo en bfloat16 los modulos criticos para la calidad (torre visual, embed_tokens, norm y lm_head). Se carga directamente con Qwen3VLForConditionalGeneration.from_pretrained y device_map="auto" sin pasar quantization_config. La model card indica requisitos de bitsandbytes, accelerate y transformers>=4.57.

## Capacidades
- Generacion de texto condicionada a imagen (image-text-to-text).
- Cuantizado 4-bit con carga directa en transformers sin configuracion manual.
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidades de razonamiento, codigo y matematicas: no verificables a partir de la informacion disponible; el nombre hereda las de Qwen3-VL-Instruct, pero la model card no las detalla.
- Tool calling / function calling y soporte de agentes: no disponible en la documentacion facilitada.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso
- Asistente visual conversacional en GPU de 24-32 GB: al cargar con device_map="auto" y NF4, el modelo de 32B puede desplegarse en GPUs consumer si el total de memoria lo permite; la torre visual en bf16 anade overhead, por lo que conviene validar el encaje real.
- Subtitulado y descripcion de imagenes: pipeline image-text-to-text de Qwen3-VL para generar descripciones o etiquetas a partir de imagenes en un endpoint compatible.
- Chat multimodal en entornos con transformers>=4.57: integracion directa con AutoProcessor y Qwen3VLForConditionalGeneration dentro de scripts existentes.
- Prototipado rapido de aplicaciones de vision-lenguaje: la ausencia de quantization_config simplifica el script de carga para pruebas.
- Experimentos de alineacion / abliteration: interesa a investigadores que estudian modelos sin censura; no apto para produccion sin re-evaluacion de seguridad.
- Evaluacion de cuantizacion NF4 en modelos Qwen3-VL: comparar calidad frente al base bf16 para calibrar perdida de rendimiento.
- Despliegue en entornos de investigacion de un solo nodo con tarjetas como RTX 4090 (24 GB) o A6000 (48 GB), dependiendo de la memoria efectiva del cuantizado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada. El repo pesa 76,8 GB, pero parte de los modulos se mantienen en bf16 (torre visual, embeddings, norm, lm_head), por lo que la VRAM en inferencia es superior a lo que el peso cuantizado de los bloques sugiere; debe medirse.
- GPUs recomendadas: no disponible explicitamente; por tamano del modelo, GPUs de 24-32 GB como RTX 4090 o A6000 son candidatas a probar, y A100/H100 para mayor margen.
- Cabe en GPU consumer: no determinado; el modelo se publica explicitamente como build 4-bit para reducir huella, pero la parte bf16 anade overhead a validar.
- Opciones de despliegue: transformers (con bitsandbytes y accelerate, transformers>=4.57) es el metodo documentado; compatibilidad con llama.cpp, Ollama o vLLM para cuantizados bitsandbytes no esta confirmada en la documentacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|
| this model | no disponible (nombre sugiere 32B, sin verificar) | no disponible | bitsandbytes NF4, doble cuantizacion | no disponible |
| mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic | no disponible | no disponible | no disponible | no disponible |
| Qwen3-VL-32B-Instruct (Qwen, no en la informacion) | no disponible | no disponible | no disponible | no disponible |

No disponible comparativa de rendimiento: no hay benchmarks proporcionados para ninguno de los modelos.

## Limitaciones y advertencias
- Modelo marcado como uncensored y abliterated: se recomienda re-evaluar seguridad y alineacion antes de cualquier uso en produccion.
- Etiqueta not-for-all-audiences: contenido no apto para todos los publicos; no usar en contextos sensibles sin filtros.
- Riesgo de alucinacion: no disponible medicion cuantitativa; la cuantizacion 4-bit puede degradar la calidad respecto al base bf16.
- Licencia no disponible: no se puede asumir uso comercial permitido; verificar con el autor del base y con Qwen antes de distribuir.
- Idiomas y contexto no documentados: no asumir soporte multilingue ni ventanas largas sin pruebas.
- Repo reciente (24 de diciembre de 2026) y con 74 descargas, 0 likes: poca validacion comunitaria.
- Recuento de parametros sin verificar: no inferir tamano de pesos ni VRAM a partir del nombre.

## Enlaces
- Hugging Face: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v3
- Modelo base: https://huggingface.co/mbhdev/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- Pajaro/autores: ibyteohdear (https://huggingface.co/ibyteohdear), mbhdev (https://huggingface.co/mbhdev)
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
