# DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un finetune comunitario desarrollado por DavidAU sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de una variante "abliterated" (sin censura) que combina una arquitectura de mezcla de expertos (MoE) con un extenso sistema de prompts y modos de razonamiento etiquetados por el autor: 27 modos de razonamiento, 27 modos instruct, 15 constructos de IA y 5 superconstructos, entre otros.

El modelo resuelve el problema de la rigidez de los modelos alineados, ofreciendo una alternativa sin filtros de contenido para tareas creativas, roleplay, escritura de ficcion y generacion de codigo sin restricciones. Con 26.388.641.280 parametros totales (~26,4 mil millones) y licencia Apache 2.0, esta pensado para usuarios que necesitan control total sobre el comportamiento del modelo mediante system prompts estructurados.

Es relevante ahora porque demuestra la tendencia de finetunes comunitarios que exprimen modelos base mediante tecnicas de abliteration y sistemas de prompts complejos, aunque su acceso esta restringido (gated) y su adopcion es todavia muy baja (4 descargas frente a 38 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tag `inkling2_loop` |
| Parametros totales | 26.388.641.280 (~26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo se basa en thinkingmachines/Inkling-2-Mini, un transformer con arquitectura de mezcla de expertos (MoE) segun los tags del repositorio (`moe`, `mixture of experts`, `inkling2_loop`). El finetune de DavidAU aplica tecnicas de abliteration ("heretic", "uncensored", "abliterated") para eliminar los mecanismos de rechazo del modelo base, junto con un entrenamiento adicional (menciona "unsloth" y "NEO Imatrix" en los tags) orientado a potenciar el razonamiento y la creatividad.

La innovacion principal no reside en la arquitectura sino en el sistema de prompts integrado: el autor define 27 modos de razonamiento, 27 modos instruct, 15 constructos de IA (Brainstorm, Business, Universal Teacher, Agent, Coder) y 5 superconstructos, ademas de 9 modos de razonamiento "Xhigh". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el finetune.

## Capacidades

- Generacion de texto y razonamiento con modos etiquetados como "thinking" y "reasoning" (etiquetas think).
- Generacion de codigo con un constructo especifico ("Coder AI Construct").
- Escritura creativa en todos los generos: ficcion, relatos, roleplay, poesia.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`).
- Soporte de agentes mediante el "Agent AI Construct".
- Modos de razonamiento extendido ("9 Xhigh reasoning modes").
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin censura ("uncensored", "abliterated") para contenido que otros modelos rechazarian.
- System prompts estructurados para cambiar el comportamiento del modelo segun la tarea.

## Casos de uso

- Escritura creativa sin restricciones: el modelo puede generar ficcion, relatos y guiones sin los filtros de contenido habituales, gracias a su naturaleza abliterated, lo que lo hace adecuado para autores que trabajan con tematicas sensibles.
- Roleplay y narrativa interactiva: los modos de razonamiento e instruct permiten mantener personajes y tramas coherentes en conversaciones multi-turno, con un system prompt que define el personaje y el tono.
- Generacion de codigo en entornos controlados: el "Coder AI Construct" permite invocar un modo especializado en programacion, util para prototipado rapido y generacion de scripts en pipelines internos.
- Agentes autonomos de investigacion: el "Agent AI Construct" y los modos de razonamiento extendido permiten descomponer tareas complejas en pasos y ejecutar razonamiento multi-etapa, adecuado para automatizacion de flujos internos.
- Asistencia docente y explicaciones: el "Universal Teacher AI Construct" esta disenado para generar explicaciones pedagogicas adaptadas al nivel del usuario, util en plataformas de formacion.
- Brainstorming de negocio: el "Brainstorm Business AI Construct" facilita la generacion de ideas, analisis de mercado y propuestas estrategicas en sesiones de ideacion.
- Procesamiento de documentos con imagenes: al aceptar entrada imagen-texto, puede extraer informacion de capturas, diagramas o documentos escaneados y generar resumenes o descripciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 53 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x RTX 4090 24 GB con tensor parallelism).
- En cuantizacion de 8 bits: ~27 GB, cabe en una RTX 4090 24 GB solo con cuantizacion de 4 bits (~14 GB), aunque la calidad puede degradarse.
- Consumer GPU: posible en RTX 4090 o RTX 3090 unicamente con cuantizacion agresiva (4 bits) y contexto reducido.
- Opciones de despliegue: al ser un MoE con pesos safetensors, es compatible con vLLM, TGI y llama.cpp (previa conversion a GGUF); Ollama requeriria conversion manual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| Inkling-2-Mini-26B-The-DECKARD (este) | ~26,4 B (MoE) | no disponible | Apache 2.0 | Gated |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible |
| Finetunes abliterated comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria para establecer una comparativa rigurosa de rendimiento.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": puede generar contenido ofensivo, ilegal o danino; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de alucinacion, especialmente en los modos de razonamiento extendido y constructos de IA.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Adopcion muy baja (4 descargas): poca validacion comunitaria y posible inestabilidad en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el usuario asume la responsabilidad legal.
- El sistema de 27 modos y constructos depende de prompts especificos del autor; su comportamiento fuera de esos prompts no esta documentado.
- No se dispone de informacion sobre la longitud de contexto real ni sobre el numero de parametros activos, lo que dificulta estimar costes de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del autor: https://huggingface.co/DavidAU
