# mudler/Inkling-2-Mini-Derisked-APEX-GGUF

## Resumen
Inkling-2-Mini-Derisked-APEX-GGUF es una familia de cuantizaciones GGUF publicada por mudler (equipo de LocalAI) sobre el checkpoint Blackfrost-AI/Inkling-2-Mini-Derisked, a su vez derivado de thinkingmachines/Inkling-2-Mini. El modelo es un MoE conversacional de unos 26.070.385.152 parametros totales segun los metadatos del Hub, y esta pensado para ejecutarse en local con llama.cpp y otros runners compatibles con GGUF. El repositorio ocupa 135,1 GB y ofrece distintos niveles de cuantizacion (Quality, Balanced, Compact, Mini y Nano), ademas de un proyector visual y un drafter de decodificacion especulativa.

El metodo APEX (Adaptive Precision for EXpert Models) asigna precision distinta segun el rol de cada tensor y la posicion de la capa: los expertos enrutados, que concentran la mayor parte de los pesos pero solo activan unos pocos por token, admiten menor precision; las capas inicial y final conservan mas bits. Esto permite reducir el peso de checkpoints MoE de decenas de miles de millones de parametros hasta 11,34 GB en la variante Nano.

Es relevante ahora porque la cuantizacion de modelas MoE grandes para inferencia local es un cuello de botella practico, y este repositorio aporta tiers listos para descargar, matrices de importancia propias, soporte multimodal (proyector de vision) y decodificacion especulativa con un drafter de DSpark. La model card advierte explicitamente de que se trata de un preview sin evaluar: no se han publicado perplejidad, KL ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer; detalles de capas y dimensiones no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Variantes propias APEX: Quality, Balanced, Compact, Mini, Nano, cada una con version standard y version con matriz de importancia (prefijo I-) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Blackfrost-AI/Inkling-2-Mini-Derisked) |

Tamano de los ficheros principales:

| Fichero | Tamano | Uso indicado |
|---|---|---|
| Inkling-2-Mini-Derisked-APEX-Quality.gguf | 20,07 GB | maxima calidad |
| Inkling-2-Mini-Derisked-APEX-I-Quality.gguf | 20,07 GB | maxima calidad con imatrix |
| Inkling-2-Mini-Derisked-APEX-Balanced.gguf | 20,68 GB | proposito general |
| Inkling-2-Mini-Derisked-APEX-I-Balanced.gguf | 20,68 GB | proposito general con imatrix |
| Inkling-2-Mini-Derisked-APEX-Compact.gguf | 14,10 GB | GPUs de consumo |
| Inkling-2-Mini-Derisked-APEX-I-Compact.gguf | 14,10 GB | GPUs de consumo con imatrix |
| Inkling-2-Mini-Derisked-APEX-I-Mini.gguf | 12,36 GB | pequeno, solo con imatrix |
| Inkling-2-Mini-Derisked-APEX-I-Nano.gguf | 11,34 GB | el mas pequeno, solo con imatrix |

Ficheros auxiliares (sidecars):

| Fichero | Tamano | Uso |
|---|---|---|
| mmproj-Inkling-2-Mini-Derisked-F16.gguf | 0,64 GB (639.348.768 bytes) | Proyector de vision en F16, convertido con convert_hf_to_gguf.py --mmproj |
| dspark-Inkling-2-Mini-Q8_0.gguf | 0,50 GB (503.890.240 bytes) | Drafter de decodificacion especulativa DSpark en Q8_0, para --spec-type draft-dspark |
| dspark-Inkling-2-Mini-Q8_0_Old.gguf | 0,40 GB (402.278.560 bytes) | Drafter anterior, solo para builds antiguos del fork de llama.cpp de Unsloth |
| imatrix.gguf | 90.752.000 bytes | Matriz de importancia usada en las variantes I- |

## Arquitectura y entrenamiento
El modelo base es un Mixture-of-Experts: la mayor parte del peso reside en expertos enrutados y solo unos pocos se activan por token. La cuantizacion APEX explota esa propiedad asignando menor precision a los expertos enrutados de las capas intermedias y manteniendo mas bits en las primeras y ultimas capas. Las variantes con prefijo I- aplican ademas una matriz de importancia calculada sobre los propios pesos BF16 de este modelo (no reutilizada del modelo base), con datos de calibracion diversos: chat, codigo, razonamiento, tool calling, trazas de agente y Wikipedia.

El checkpoint fuente ocupa aproximadamente 19,5 GB, con pesos en float de 4 y 8 bits. Los tiers Quality y Balanced (20,07 GB y 20,68 GB) no son mas pequenos que el fuente: conservan mas bits por peso y estan orientados a quien quiere un GGUF estandar en formatos k-quant, no a ahorrar espacio. El repo incluye un drafter de decodificacion especulativa DSpark derivado del bloque mtp.safetensors del checkpoint upstream; segun la model card, el drafter fue entrenado contra el modelo objetivo upstream y no contra esta variante modificada, aunque los tensores de embedding, norma de embedding y mtp.safetensors son byte-identicos al upstream (SHA-256 de mtp.safetensors: 7c3b651317f01f73bcf4e1dceba66ef8b7e1a1eac6bc171e882e690a4b10a1d2). No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, RLHF o DPO del modelo base.

## Capacidades
- Generacion de texto conversacional (el repo esta etiquetado como conversational y endpoints_compatible).
- Inferencia multimodal: el proyector mmproj F16 habilita entrada de imagenes junto con texto.
- Decodificacion especulativa mediante el drafter DSpark con --spec-type draft-dspark, compatible con llama.cpp b12720 o superior.
- Cuantizacion en multiples niveles de precision para ajustar el equilibrio entre calidad y memoria.
- Soporte de tool calling y trazas de agente: si bien la model card no declara capacidades explicitas del modelo, los datos de calibracion de la imatrix incluyen tool-calling y agentic traces.
- Razonamiento y codigo: aparecen como dominios en los datos de calibracion de la matriz de importancia; no hay evaluacion publicada.
- Idiomas soportados: no disponible.

## Casos de uso
- Despliegue local en estaciones de trabajo con GPU de consumo: el tier I-Compact (14,10 GB) o I-Mini (12,36 GB) permiten ejecutar un MoE de 26.070 millones de parametros en tarjetas de 16-24 GB usando llama.cpp.
- Asistentes conversacionales autoalojados: el formato GGUF y la etiqueta endpoints_compatible permiten servirlo desde LocalAI o llama.cpp server como API compatible con endpoints de chat.
- Analisis de imagenes con texto: cargando mmproj-Inkling-2-Mini-Derisked-F16.gguf (0,64 GB) el modelo puede recibir prompts multimodales con imagen.
- Aceleracion de inferencia en produccion: el drafter dspark-Inkling-2-Mini-Q8_0.gguf (0,50 GB) habilita decodificacion especulativa para reducir la latencia por token en llama.cpp b12720 o posterior.
- Prototipado de agentes con tool calling: los datos de calibracion cubren trazas de agente y tool calling, por lo que los tiers con imatrix estan ajustados a ese tipo de cargas.
- Evaluacion comparativa de cuantizaciones: al ofrecer cinco niveles de precision con y sin imatrix sobre el mismo modelo, el repo sirve para medir el impacto de la cuantizacion en calidad y memoria en pipelines internos.
- Entornos con memoria unificada (por ejemplo, DGX Spark de 122 GB citado por el autor): los tiers Quality y Balanced caben holgadamente y permiten mantener el proyector visual y el drafter cargados a la vez.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que es un preview sin evaluar: los ficheros se comprobaron solo para verificar que cargan y producen texto coherente con un prompt corto por tier, un prompt de imagen y una ejecucion del drafter. No se han ejecutado perplejidad, KL ni benchmarks, y no se ha probado el comportamiento de rechazo del modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 11,34 GB (tier I-Nano) y 20,68 GB (tier Balanced) solo para los pesos; hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto (no disponible) y de la arquitectura interna del MoE.
- Tier I-Nano (11,34 GB) e I-Mini (12,36 GB): aptos para GPUs de consumo de 16 GB o superiores.
- Tier Compact / I-Compact (14,10 GB): aptos para GPUs de 16-24 GB, como RTX 4080/4090.
- Tiers Quality y Balanced (20,07-20,68 GB): requieren 24 GB o mas, por ejemplo RTX 4090, o GPUs de centro de datos como A100, H100 o H200.
- Ficheros auxiliares: sumar 0,64 GB si se usa el proyector de vision y 0,50 GB si se usa el drafter DSpark.
- Opciones de despliegue: llama.cpp (el drafter DSpark requiere b12720 o superior), LocalAI (equipo autor del repo), y cualquier runtime compatible con GGUF; el modelo esta etiquetado como endpoints_compatible.
- Latencia y throughput: no disponible. La decodificacion especulativa con DSpark esta pensada para reducir latencia por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| mudler/Inkling-2-Mini-Derisked-APEX-GGUF | 26.070.385.152 | no disponible | GGUF, 5 tiers APEX con y sin imatrix | Apache-2.0 | Incluye proyector de vision y drafter DSpark; preview sin evaluar |
| Blackfrost-AI/Inkling-2-Mini-Derisked | no disponible | no disponible | safetensors (checkpoint fuente, ~19,5 GB) | no disponible en la informacion proporcionada | Modelo base de esta cuantizacion |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | safetensors (upstream) | no disponible en la informacion proporcionada | Modelo original del que deriva la cadena |
| mudler/Inkling-2-Mini-APEX-GGUF | no disponible | no disponible | GGUF | no disponible en la informacion proporcionada | Cuantizaciones APEX del modelo upstream; comparte drafter DSpark |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | GGUF | Apache-2.0 (segun la model card) | Alternativa de cuantizacion estandar del upstream; comparte drafter |

No hay datos de rendimiento comparativos publicados en la informacion disponible.

## Limitaciones y advertencias
- Preview sin evaluar: no se han calculado perplejidad, KL ni benchmarks; no se ha probado el comportamiento de rechazo del modelo. Cualquier uso en produccion debe ir precedido de evaluacion propia.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al no haber evaluacion publicada, debe asumirse el riesgo tipico de un modelo conversacional de este tipo.
- Idiomas: no se declara lista de idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base (Blackfrost-AI/Inkling-2-Mini-Derisked) que no aparece en la informacion disponible; los ficheros derivados (imatrix, proyector de vision, drafter) los ha creado mudler sin participacion de Blackfrost-AI.
- Incompatibilidad del drafter: dspark-Inkling-2-Mini-Q8_0_Old.gguf solo se carga en builds antiguos del fork de llama.cpp de Unsloth; llama.cpp mainline no lo carga. Usar un solo drafter a la vez.
- Fidelidad del drafter: el drafter fue entrenado contra el modelo objetivo upstream, no contra Inkling-2-Mini-Derisked, por lo que la aceleracion especulativa puede degradarse mas de lo habitual si el modelo derivado difiere del que se uso para entrenarlo.
- Los tiers Quality y Balanced no ahorran memoria respecto al checkpoint fuente (~19,5 GB): son mas grandes en bytes porque conservan mas bits por peso.
- La eliminacion de censura implicita en el sufijo "Derisked" del modelo base puede alterar el comportamiento de rechazo del modelo; no se dispone de informacion detallada del proceso de moda aplicado por Blackfrost-AI.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mudler/Inkling-2-Mini-Derisked-APEX-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones APEX del modelo upstream: https://huggingface.co/mudler/Inkling-2-Mini-APEX-GGUF
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Apoyo al autor (Patreon): https://www.patreon.com/cw/mudler
- Apoyo al autor (Buy Me a Coffee): https://www.buymeacoffee.com/mudler
- Apoyo al autor (GitHub Sponsors): https://github.com/sponsors/mudler
