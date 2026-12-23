# Ilya626/DeepSeek-V4.1-Flash-1017-Maya-S-Refine-Kiwi-GGUF

## Resumen
Repositorio de cuantizacion GGUF en formato sharded del modelo DeepSeek-V4.1-Flash-1017-Maya-S, publicado por el usuario Ilya626. Se trata de una variante "Refine + Kiwi" que combina un refinamiento de expertos enrutados (routed-expert refinement) del autor con ediciones de pesos densos procedentes del modelo de Kiwimaker (abliterated). El repositorio contiene unicamente 4 de los 6 shards del modelo; los shards 5 y 6 deben descargarse del repositorio original de peasantsmith y colocarse junto a los demas sin renombrar los ficheros.

El modelo base es DeepSeek-V4.1-Flash-1017-Maya-S, del que no se dispone de especificaciones oficiales en la informacion proporcionada. El repositorio ocupa 178,2 GB, lo que sugiere un modelo de gran tamano cuantizado en IQ2_XXS (2 bits aproximadamente) repartido en 6 shards. La licencia, los idiomas y los parametros exactos no estan documentados en la model card.

Este repositorio es relevante para usuarios que quieran ejecutar una version modificada (refinada y abliterated) del modelo Maya-S en hardware con memoria limitada mediante llama.cpp u otros motores compatibles con GGUF, aunque requiere montar manualmente los 6 shards desde dos repositorios distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1017-Maya-S; presumiblemente transformer con expertos enrutados, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (segun nombre de ficheros de los shards originales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (sharded, 6 ficheros, tamano total del repo 178,2 GB) |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura del modelo base DeepSeek-V4.1-Flash-1017-Maya-S en la informacion proporcionada. La model card indica que este repositorio aplica un "routed-expert refinement" propio sobre el modelo Maya-S y, posteriormente, ediciones de pesos densos procedentes de la variante abliterated de Kiwimaker ("Kiwi's dense-weight edits, applied after refinement"). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO.

El proceso de publicacion es un merge de pesos en formato GGUF cuantizado a IQ2_XXS y dividido en 6 shards. El autor solo distribuye los shards 1 a 4 (modificados); los shards 5 y 6 proceden del repositorio original de peasantsmith y contienen el resto de los pesos (Engram). Tambien se menciona un componente opcional "pinned upstream DSpark" en la carpeta dspark del repositorio original.

## Capacidades
- Generacion de texto en formato GGUF, ejecutable en motores compatibles (llama.cpp y derivados).
- Capacidades de razonamiento, codigo y matematicas: no documentadas en la informacion disponible; dependen del modelo base Maya-S.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la model card.
- Modificacion "abliterated" heredada de Kiwimaker, orientada a reducir rechazos en las respuestas (no se detalla el metodo).

## Casos de uso
- Ejecucion local en hardware con VRAM limitada: al estar cuantizado en IQ2_XXS y repartido en shards, permite cargar el modelo en equipos con menos de 200 GB de memoria combinada (RAM + VRAM) usando llama.cpp con offloading por capas. Requiere montar manualmente los 6 shards.
- Investigacion sobre tecnicas de refinamiento de expertos: el repositorio documenta una combinacion concreta de routed-expert refinement y ediciones densas, util como referencia reproducible para estudiar merges de pesos en modelos MoE cuantizados.
- Estudio de modelos "abliterated": la variante Kiwi permite analizar el efecto de las ediciones de pesos densos sobre el comportamiento de rechazo del modelo base, comparando con la version original de peasantsmith.
- Despliegue en entornos aislados o air-gapped: al ser ficheros GGUF estaticos, se pueden distribuir por copia local sin dependencias de API externas, siempre que se respete la licencia (no disponible en la ficha).
- Prototipado de pipelines de inferencia con llama.cpp: util para validar integraciones con servidores compatibles con la API de OpenAI antes de pasar a versiones de mayor precision.
- Evaluacion comparativa de cuantizaciones IQ2_XXS: permite medir la degradacion de calidad frente a cuantizaciones superiores del mismo modelo base en tareas de generacion de texto y codigo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. El repo ocupa 178,2 GB en disco para los 6 shards completos (4 shards en este repo mas 2 shards externos), por lo que se requiere al menos ~180 GB de almacenamiento y una cantidad similar de memoria total (VRAM + RAM) para cargar el modelo completo.
- GPU recomendadas: no disponibles. Por el tamano, encajan configuraciones multi-GPU de gama alta (A100 80GB, H100 80GB) o combinaciones de varias RTX 4090 24GB con offloading a RAM.
- GPU consumer: no cabe en una unica GPU consumer (24 GB o menos) sin offloading agresivo a RAM del sistema; el rendimiento dependera del ancho de banda de la RAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, soporte de sharded models), y servidores derivados compatibles (llama-server, Ollama con importacion manual, LM Studio). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles. En IQ2_XXS con offloading a RAM se espera throughput bajo (unos pocos tokens por segundo), aunque no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ilya626/DeepSeek-V4.1-Flash-1017-Maya-S-Refine-Kiwi-GGUF (este) | no disponible | no disponible | GGUF IQ2_XXS, 6 shards | no disponible | 4 de 6 shards en este repo; 2 externos |
| peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF | no disponible | no disponible | GGUF IQ2_XXS, 6 shards | no disponible | Repositorio original completo |
| Kiwimaker/DeepSeek-V4.1-Flash-1017-Maya-S-abliterated-GGUF | no disponible | no disponible | GGUF | no disponible | Variante abliterated sin refinement |
| Ilya626/DeepSeek-V4.1-Flash-1017-Maya-S-Refine-Delta-20261201 | no disponible | no disponible | no disponible | no disponible | Modelo base del refinement (sin ediciones Kiwi) |

## Limitaciones y advertencias
- La cuantizacion IQ2_XXS (aproximadamente 2 bits por peso) degrada notablemente la calidad frente a cuantizaciones de mayor precision; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El repositorio no es autocontenido: faltan los shards 5 y 6, que deben descargarse del repositorio de peasantsmith en un commit concreto (276e0bad...). Si los ficheros no se colocan junto a los shards 1-4 con los nombres exactos, el modelo no cargara.
- La variante "abliterated" modifica el comportamiento de rechazo del modelo; puede producir respuestas no filtradas en dominios sensibles, lo que supone un riesgo para despliegues en produccion.
- Licencia no disponible: no se puede confirmar si se permite uso comercial. Antes de usar en produccion, hay que consultar la licencia del modelo base Maya-S y de los repositorios de origen.
- Riesgo de alucinacion: no documentado, pero inherente a modelos de lenguaje; se agrava con cuantizaciones de baja precision.
- Sin datos de benchmarks, idiomas ni contexto: no se puede garantizar el rendimiento en tareas concretas.
- El proceso de merge de pesos (refinement + ediciones densas) no esta detallado tecnicamente en la model card, lo que dificulta auditar su reproducibilidad.
- El autor del repositorio (Ilya626) no es el desarrollador original del modelo base; se trata de una modificacion de terceros sin soporte oficial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Ilya626/DeepSeek-V4.1-Flash-1017-Maya-S-Refine-Kiwi-GGUF
- Modelo base del refinement: https://huggingface.co/Ilya626/DeepSeek-V4.1-Flash-1017-Maya-S-Refine-Delta-20261201
- Variante abliterated de Kiwimaker: https://huggingface.co/Kiwimaker/DeepSeek-V4.1-Flash-1017-Maya-S-abliterated-GGUF
- Repositorio original Maya-GGUF (shards 5 y 6): https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF
- Shard 5 (commit fijado): https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF/resolve/276e0badcfb4a6d8f6c2b9d4da1b468cd339c221/Maya-S/DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-00005-of-00006.gguf
- Shard 6 (commit fijado): https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF/resolve/276e0badcfb4a6d8f6c2b9d4da1b468cd339c221/Maya-S/DeepSeek-V4.1-Flash-1017-Maya-S-IQ2_XXS-00006-of-00006.gguf
- DSpark opcional (commit fijado): https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1017-Maya-GGUF/tree/276e0badcfb4a6d8f6c2b9d4da1b468cd339c221/dspark
