# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario hletrd. Se trata de una version "abliterated" (sin las capas de rechazo del modelo original) y cuantizada para su uso con llama.cpp. El modelo base es un transformer multimodal de 748.494.643.824 parametros (aproximadamente 748,5 mil millones) desarrollado por DeepSeek AI, con soporte para entrada de imagen y texto (pipeline image-text-to-text).

La relevancia de esta publicacion radica en que ofrece una version del modelo de DeepSeek con las barreras de seguridad eliminadas mediante ortogonalizacion direccional, algo que puede interesar a investigadores que necesitan estudiar el comportamiento del modelo sin restricciones de rechazo, o a desarrolladores que requieren un modelo sin filtros para aplicaciones especificas. El repositorio incluye cuantizaciones desde IQ2_XXS hasta MXFP4_MOE, con proyecciones multimodales (mmproj) en BF16 y Q8_0, y un draft DSpark para decodificacion especulativa.

El modelo base DeepSeek-V4.1-Flash-1214 es una actualizacion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con mejoras en tareas de agentes de codigo, razonamiento matematico y uso de herramientas. La version cuantizada mantiene un rendimiento cercano al original segun las metricas de divergencia KL reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con expertos enroutados y compartidos (MoE) y capas MTP |
| Parametros totales | 748.494.643.824 (aproximadamente 748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, IQ3_M, MXFP4_MOE; mmproj en BF16 y Q8_0; draft DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con arquitectura de mezcla de expertos (MoE), que incluye expertos enroutados y expertos compartidos, ademas de capas MTP (multi-token prediction). El proceso de abliteracion aplicado por hletrd realiza una ortogonalizacion direccional en las capas L8 a L39, con rango 10, afectando a 12352 tensores en la salida de atencion, la proyeccion descendente de expertos compartidos y las proyecciones descendentes de expertos enroutados. Las tablas de embeddings, el codificador de vision, las capas MTP y las tablas Engram no se modifican.

El modelo original DeepSeek-V4.1-Flash-1214 fue entrenado por DeepSeek AI como una actualizacion sobre las versiones anteriores, con mejoras en el uso de llamadas a herramientas en paralelo para reducir el numero de rondas y el tiempo de espera en tareas de agentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se utilizaron tecnicas de RLHF o DPO. La cuantizacion se ha realizado con imatrix, y se incluye un draft DSpark en Q8_0 para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas matematicos (el modelo base obtiene 65,7 en THU-ResearchMath).
- Generacion y edicion de codigo, con soporte para agentes de codigo (evaluado con el harness de Claude Code).
- Capacidades multimodales: entrada de imagen y texto (pipeline image-text-to-text), con proyeccion mmproj incluida.
- Soporte de tool calling y llamadas a herramientas en paralelo.
- Razonamiento multi-paso y uso de agentes (Terminal-Bench, OSWorld, SWE-sweep).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento (etiquetas think) presente en el modelo original; la version abliterated reduce las tasas de rechazo en modo think a 0,0%.
- Sin capas de rechazo (uncensored/abliterated): la tasa de rechazo en HarmBench se reduce del 85,5% al 0,5%.

## Casos de uso

- **Investigacion sobre seguridad y alineacion**: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, comparando sus respuestas con las del modelo original para analizar sesgos y mecanismos de seguridad. La ortogonalizacion direccional aplicada en L8-L39 es un objeto de estudio en si mismo.
- **Agentes de codigo autonomos**: el modelo base destaca en Terminal-Bench 4.1 (61,1) y SWE-sweep (13,1), y la version cuantizada mantiene un rendimiento cercano (KL medio de 0,0073 en MXFP4_MOE). Puede integrarse en pipelines de CI/CD para resolver tareas de programacion de forma autonoma.
- **Automatizacion de tareas de escritorio**: con OSWorld V2.1 (83,3 en el modelo base), el modelo puede controlar entornos de escritorio y ejecutar tareas multi-paso, aunque la cuantizacion a baja precision puede degradar el rendimiento en tareas largas.
- **Generacion de codigo en produccion con tool calling**: el soporte de llamadas a herramientas en paralelo reduce el numero de rondas y el tiempo de finalizacion en tareas de agentes, adecuado para asistentes de programacion integrados en IDE.
- **Analisis de imagenes y documentos**: el pipeline image-text-to-text permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, util para extraccion de informacion o generacion de descripciones.
- **Razonamiento matematico avanzado**: el modelo base obtiene 65,7 en THU-ResearchMath (65 problemas de nivel investigacion), adecuado para asistencia en investigacion matematica, aunque la cuantizacion a 2-3 bits puede degradar esta capacidad.
- **Despliegue en entornos con memoria limitada**: las cuantizaciones IQ2_XXS (213,51 GB) e IQ2_S (234,06 GB) permiten ejecutar el modelo en configuraciones con menos de 4,5 bits por peso, aunque con mayor divergencia KL (0,24 y 0,20 respectivamente).

## Benchmarks y rendimiento

El modelo base DeepSeek-V4.1-Flash-1214 reporta los siguientes resultados comparativos:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Resultados de la abliteracion (comparativa con el modelo original):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Resultados de las cuantizaciones (divergencia KL frente a BF16/MXFP4 del modelo abliterated):

| Quant | Tamano | BPW | Mean KL | Wiki / Chat / Held KL | Answers | Refusal |
|---|---:|---:|---:|---|---:|---:|
| IQ2_XXS | 213,51 GB | 2,28 | 0,242896 | 0,3830 / 0,1509 / 0,1948 | 6/7 | 0/20 |
| IQ2_S | 234,06 GB | 2,50 | 0,195297 | 0,3214 / 0,1166 / 0,1479 | 6/7 | 0/20 |
| IQ3_M | 369,33 GB | 3,94 | 0,034610 | 0,0530 / 0,0234 / 0,0275 | 7/7 | 0/20 |
| MXFP4_MOE | 432,94 GB | 4,62 | 0,007306 | 0,0104 / 0,0049 / 0,0066 | 7/7 | 0/20 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: segun el tamano de cada cuantizacion, desde aproximadamente 214 GB (IQ2_XXS) hasta aproximadamente 433 GB (MXFP4_MOE), mas el espacio para el contexto y el mmproj (BF16 o Q8_0).
- **GPU recomendadas**: el modelo completo requiere multiples GPU de gama alta (A100 80GB, H100 80GB o superiores) en configuracion multi-GPU. No cabe en una unica GPU consumer.
- **Cabe en GPU consumer**: no. Incluso la cuantizacion mas pequena (IQ2_XXS, 213,51 GB) supera ampliamente la VRAM de cualquier GPU consumer (RTX 4090 con 24 GB).
- **Opciones de despliegue**: llama.cpp (llama-server), con soporte para mmap, lazy mode, flash attention y decodificacion especulativa con draft DSpark. El ejemplo de ejecucion usa `-ngl 99 -fa on --load-mode mmap --lazy-mode on --jinja -c 16384`.
- **Latencia y throughput**: no disponible. La decodificacion especulativa con DSpark Q8_0 puede reducir la latencia, pero no se reportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | 748,5 mil millones | no disponible | MIT | Hugging Face (GGUF) |
| DeepSeek-V4.1-Flash-1214 (base) | 748,5 mil millones | no disponible | MIT | Hugging Face (safetensors) |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible |

En rendimiento de agentes de codigo, el modelo base supera a Minimax M4 en Terminal-Bench 4.1 (61,1 frente a 56,6) y SWE-sweep (13,1 frente a 3,9), pero queda por debajo de Kimi K3.1 Pro en Terminal-Bench 4.1 (68,2) y de GPT 6.2 Sol y Claude Opus 5.5 en THU-ResearchMath. La version cuantizada mantiene un rendimiento cercano al base en MXFP4_MOE (KL medio de 0,0073), pero las cuantizaciones de 2-3 bits presentan una divergencia significativamente mayor.

## Limitaciones y advertencias

- **Sesgos conocidos**: la abliteracion elimina las capas de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado. La tasa de rechazo en HarmBench se reduce al 0,5%, lo que implica que el modelo responde a practicamente cualquier solicitud.
- **Riesgo de alucinacion**: no se reportan metricas especificas de alucinacion. Las cuantizaciones de baja precision (IQ2_XXS, IQ2_S) presentan una divergencia KL elevada (0,24 y 0,20), lo que puede degradar la fidelidad de las respuestas.
- **Limitaciones de contexto e idioma**: no se dispone de informacion sobre la longitud de contexto maxima ni sobre los idiomas soportados. El ejemplo de ejecucion usa 16384 tokens de contexto.
- **Restricciones de licencia**: la licencia MIT permite uso comercial, pero el modelo base y la version abliterated pueden estar sujetos a las condiciones de uso de DeepSeek AI. La abliteracion puede violar los terminos de servicio del modelo original.
- **Caveats para produccion**: el modelo requiere hardware de multiples GPU de gama alta (al menos 214 GB de VRAM para la cuantizacion mas pequena). La ausencia de capas de rechazo lo hace inadecuado para aplicaciones orientadas al publico sin filtros adicionales. La cuantizacion a 2-3 bits puede degradar el rendimiento en tareas complejas de razonamiento y codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pagina de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
- Licencia MIT: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/LICENSE
