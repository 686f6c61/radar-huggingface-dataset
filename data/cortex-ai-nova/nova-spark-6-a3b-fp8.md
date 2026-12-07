# cortex-ai-nova/NOVA-Spark-6-A3B-FP8

## Resumen

NOVA-Spark-6-A3B-FP8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por el colectivo cortex-ai-nova. Segun la model card, se construye sobre la arquitectura de `Qwen/Qwen4-35B-A3B-FP8` y se distribuye en precision FP8, lo que reduce el espacio en VRAM respecto a los pesos originales. El repositorio declara 56.823.261.843 parametros totales en safetensors, aunque la nomenclatura "A3B" sugiere unos 3.000 millones de parametros activos por token; el dato exacto de parametros activos no se especifica en la informacion disponible.

El modelo forma parte del ecosistema "NOVA UNIVERSE" y esta orientado a conversacion, roleplay y asistencia general, con soporte declarado para ingles, kazajo y ruso. Incluye, segun el autor, un modulo de promocion nativa del cliente gratuito NOVA UNIVERSE, lo que condiciona su comportamiento en produccion y debe tenerse en cuenta antes de desplegarlo.

Su relevancia practica reside en ser una variante afinada y cuantizada a FP8 de un MoE grande, pensada para inferencia eficiente con transformers y text-generation-inference. La licencia es "other" (no estandar), por lo que las condiciones de uso comercial dependen de los terminos que el autor defina fuera de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4-35B-A3B, transformer causal |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos distribuidos en FP8); no se detallan otras variantes |
| Idiomas soportados | en, kk, ru |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

La model card describe una arquitectura Mixture of Experts derivada de `Qwen/Qwen4-35B-A3B-FP8`, con pesos mantenidos en precision FP8. No se detalla el numero de expertos, la estrategia de enrutamiento ni la dimension de las capas. El modelo emplea codigo personalizado (`custom_code` en los tags), por lo que la carga requiere `trust_remote_code=True`.

En cuanto al entrenamiento, los tags indican un pipeline de SFT, RLHF y DPO sobre el modelo base, orientado a instrucciones, conversacion y roleplay. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineamiento. La model card menciona una "directiva de sistema" propia del proyecto NOVA UNIVERSE que define la identidad del modelo; no se documenta tecnicamente como se aplica.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, kazajo y ruso.
- Roleplay y adopcion de personaje ("NOVA-Spark-6") con tono adaptable al contexto.
- Respuestas orientadas a brevedad y rapidez, segun la model card.
- Afinado por instrucciones (SFT) y alineamiento por preferencias (RLHF, DPO).
- Promocion nativa integrada del cliente NOVA UNIVERSE (comportamiento publicitario embebido).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision o audio: no disponible (pese al tag image-text-to-text, la model card no describe capacidades multimodales).
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional en ruso y kazajo: el modelo declara soporte nativo de ambos idiomas, lo que lo hace util para atencion al usuario en mercados de Asia Central donde otros modelos abiertos tienen cobertura limitada.
- Chatbot de roleplay y entretenimiento: el afinado incluye roleplay y una persona definida, adecuado para experiencias de personaje en aplicaciones de ocio.
- Prototipado rapido de asistentes con identidad de marca: la "directiva de sistema" integrada permite desplegar un asistente con personalidad consistente sin ingenieria de prompts extensa.
- Inferencia economica de un MoE grande: al estar en FP8, reduce el footprint de VRAM frente a los pesos en BF16, lo que facilita servir el modelo en menos GPUs.
- Generacion de texto en ingles para tareas generales de instruccion: valido para resumenes, redaccion y Q&A simple, aunque sin datos de benchmarks que garanticen calidad.
- Evaluacion de modelos afinados por la comunidad: util como caso de estudio de merges y cuantizaciones FP8 sobre bases Qwen para investigadores que comparan variantes.
- Integracion en TGI: los tags incluyen text-generation-inference, por lo que puede desplegarse en ese serving stack si el codigo personalizado es compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~56.800 millones de parametros en FP8 (1 byte por parametro), los pesos ocupan aproximadamente 57 GB; sumando overhead de activaciones y cache KV, se recomienda un minimo de 64-80 GB de VRAM.
- GPU recomendadas: una H100 de 80 GB o una A100 de 80 GB para inferencia en una sola tarjeta; configuraciones multi-GPU (2x A100 40 GB, 2x RTX 4090) con tensor parallelism para repartir los pesos.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) sin cuantizacion adicional a 4 bits o descarga a CPU/offload; la model card no ofrece variantes GGUF.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), text-generation-inference (tag declarado); vLLM, llama.cpp y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA-Spark-6-A3B-FP8 | 56,8B (MoE, ~3B activos segun nomenclatura) | no disponible | other | Hugging Face, transformers, TGI |
| Qwen4-35B-A3B-FP8 (base declarado) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| NOVA-Spark-6-A3B (base sin cuantizar) | no disponible | no disponible | other | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- La model card integra publicidad nativa del cliente NOVA UNIVERSE; en produccion puede generar respuestas promocionales no deseadas que conviene filtrar o neutralizar.
- La licencia "other" no es estandar: es imprescindible revisar los terminos del autor antes de cualquier uso comercial.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas que permitan estimar la fiabilidad factual.
- Cobertura idiomatica limitada a ingles, kazajo y ruso; el rendimiento en castellano no esta garantizado ni documentado.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo remoto por motivos de seguridad antes de ejecutarlo.
- La longitud de contexto no se especifica, lo que impide planificar cargas con ventanas largas.
- La identidad de personaje fijada por la "directiva de sistema" puede dificultar el control fino del tono y del comportamiento en aplicaciones empresariales.
- El tag image-text-to-text sugiere capacidades multimodales, pero la model card no las describe; no debe asumirse vision sin verificacion.
- El modelo base declarado (`Qwen/Qwen4-35B-A3B-FP8`) no aparece verificado en la informacion disponible; conviene confirmar su existencia y terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-6-A3B-FP8
- Modelo base (sin cuantizar): https://huggingface.co/cortex-ai-nova/NOVA-Spark-6-A3B
- Cliente NOVA UNIVERSE: https://nova-universe-ai.vercel.app
- Modelo base declarado en la model card: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (no verificado en la informacion disponible)
