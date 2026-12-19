# huchukato/qwen35-9b-heretic-forge-GGUF

## Resumen

Qwen3.5-9B Heretic Forge (GGUF) es la version cuantizada en formato GGUF de un ajuste fino QLoRA realizado por el usuario huchukato sobre el modelo base DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP. El modelo esta orientado a la generacion y mejora de prompts, con soporte para respuestas en JSON estricto, sintaxis de wildcards y tareas de analisis y planificacion del sistema MiniMax H3 Director. El ajuste se realizo durante 282 pasos y 3 epocas, destilando conocimiento de un profesor de 27B y datos dorados escritos a mano.

Con 8.953.803.264 parametros de pesos completos (aproximadamente 9B), el modelo se distribuye en cinco niveles de cuantizacion GGUF que van desde Q3_K_M (4,7 GB) hasta Q8_0 (9,5 GB), lo que permite desplegarlo en GPUs de consumo. La relevancia actual radica en que ofrece una alternativa sin censura y especializada en ingenieria de prompts, compatible con cualquier runtime basado en llama.cpp, y con la posibilidad de anadir vision emparejando el proyector mmproj del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo torre de texto; vision via mmproj externo) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen3.5, con arquitectura transformer de aproximadamente 9B parametros. Sobre esa base se aplico un ajuste fino QLoRA de 282 pasos durante 3 epocas, combinando datos destilados de un modelo profesor de 27B con datos dorados escritos manualmente. El objetivo del ajuste es especializar al modelo en generacion y mejora de prompts, respuestas en JSON estricto, sintaxis de wildcards y tareas de analisis y planificacion del sistema MiniMax H3 Director.

La variante "Heretic" y "Uncensored" del modelo base indica que se ha reducido la censura o los rechazos del modelo original, aunque no se detallan las tecnicas concretas empleadas para ello. El ajuste no modifica los pesos de vision, por lo que el proyector mmproj del repositorio base sigue siendo valido para entrada de imagenes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Especializacion en generacion y mejora de prompts (prompt enhancement).
- Salida en JSON estricto, util para integraciones programaticas.
- Soporte de sintaxis de wildcards para generacion de prompts.
- Tareas de analisis y planificacion del sistema MiniMax H3 Director.
- Capacidad de vision opcional mediante el proyector mmproj del repositorio base (analisis de imagenes de referencia).
- Compatible con endpoints y runners basados en llama.cpp.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento ni capacidades de audio.

## Casos de uso

- Mejora de prompts para generacion de imagenes: el modelo puede reescribir y enriquecer prompts de usuario, anadiendo detalles descriptivos y sintaxis de wildcards, gracias a su ajuste especifico en prompt enhancement.
- Generacion de prompts estructurados en JSON: integrable en pipelines que requieren salida JSON estricta para alimentar APIs de generacion de imagenes o video.
- Analisis y planificacion de escenas con MiniMax H3 Director: el modelo puede analizar imagenes de referencia (con el mmproj) y planificar la composicion de escenas.
- Asistente de escritura creativa sin censura: util para guiones, ficcion y contenido creativo donde los modelos alineados suelen rechazar peticiones.
- Integracion en ComfyUI: mediante los nodos QwenVL-Mod con backend GGUF, el modelo puede actuar como nodo de generacion de prompts dentro de flujos de trabajo de difusion.
- Despliegue local en estaciones de trabajo: con cuantizaciones Q4_K_M (5,7 GB) o Q3_K_M (4,7 GB) puede ejecutarse en GPUs de consumo para prototipado y uso personal.
- Generacion de prompts con wildcards para herramientas de generacion procedural: el soporte de sintaxis de wildcards permite crear plantillas reutilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q8_0 ~9,5 GB; Q6_K ~7,4 GB; Q5_K_M ~6,5 GB; Q4_K_M ~5,7 GB; Q3_K_M ~4,7 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, Q8_0 requiere GPUs con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4090, A100, H100); Q4_K_M puede caber en GPUs de 8 GB con contexto reducido.
- Cabe en GPU de consumo: si, en configuraciones con 8-12 GB de VRAM segun cuantizacion y longitud de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, nodos QwenVL-Mod de ComfyUI con backend GGUF. No se menciona soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B Heretic Forge (este) | ~9B | No disponible | Apache 2.0 | GGUF | Ajuste QLoRA para prompts, sin censura |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP | ~9B | No disponible | No disponible | GGUF (IMATRIX) | Modelo base del ajuste |
| huchukato/qwen35-9b-heretic-forge | ~9B | No disponible | Apache 2.0 | Pesos originales (no GGUF) | Version sin cuantizar del mismo ajuste |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored" y "heretic": puede producir contenido sensible o inapropiado sin filtros, lo que supone un riesgo en entornos de produccion orientados al publico general.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- No se documentan los idiomas soportados; el ajuste se realizo presumiblemente en ingles, por lo que el rendimiento en castellano es incierto.
- La longitud de contexto no esta disponible, lo que dificulta planificar aplicaciones con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de destilacion podrian tener condiciones adicionales no detalladas.
- La vision requiere emparejar el mmproj del repositorio base; no es funcional solo con los GGUF de este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines complejos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/huchukato/qwen35-9b-heretic-forge-GGUF
- Repositorio del modelo sin cuantizar: https://huggingface.co/huchukato/qwen35-9b-heretic-forge
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-MAX-MTP
- GGUF del modelo base (para mmproj de vision): https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- ForgeHub (repositorio GitHub): https://github.com/huchukato/ForgeHub
- ForgeHub releases: https://github.com/huchukato/ForgeHub/releases/latest
