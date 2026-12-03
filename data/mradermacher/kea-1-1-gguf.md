# mradermacher/Kea-1.1-GGUF

## Resumen

Kea-1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) con arquitectura de transformer con bucles (looped transformer), desarrollado por myjellylabs. La versión aquí documentada es una cuantización GGUF estática realizada por mradermacher a partir de los pesos originales en formato transformers. El modelo cuenta con 26.070.385.152 parámetros totales según los datos de safetensors y está orientado a tareas de razonamiento, generación de código, tool calling y salida estructurada (JSON).

La relevancia de esta ficha radica en que la cuantización GGUF permite ejecutar un modelo de aproximadamente 26.000 millones de parámetros en hardware de consumo mediante llama.cpp y Ollama, algo inviable con los pesos completos en precisión nativa. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y declara soporte multimodal mediante los ficheros mmproj incluidos en el repositorio.

La información disponible sobre el modelo base es limitada: la model card de la cuantización remite a los pesos originales y no detalla la longitud de contexto, la composición exacta del dataset ni resultados de benchmarks. Los datos que se presentan a continuación proceden de los tags, la tabla de cuantizaciones y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer con bucles (looped transformer), segun tags del repositorio |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es una mezcla de expertos (MoE) construida sobre un transformer con bucles, es decir, un transformer en el que determinados bloques se reaplican varias veces sobre el estado oculto. Los tags también indican capacidades multimodales (ficheros mmproj separados) y de razonamiento. No se dispone de información sobre el número de expertos, el número de parámetros activos por token, la dimensión de los estados ocultos ni el número de capas o iteraciones del bucle.

En cuanto al entrenamiento, la model card del modelo base lista los datasets empleados: openbmb/UltraData-SFT-2605, HuggingFaceTB/smoltalk2, nvidia/Nemotron-Instruction-Following-Chat-v1, nvidia/Nemotron-SFT-Agentic-v4 y nvidia/OpenCodeInstruct. Se trata, por tanto, de un ajuste supervisado (SFT) sobre datos de instrucciones, agentes y código, sin que se documente en la información disponible si hubo etapas de RLHF o DPO, ni el número total de tokens de entrenamiento. El tag "unsloth" sugiere que el ajuste se realizó con las herramientas de Unsloth, aunque no se detalla la configuración.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat (tag "conversational").
- Razonamiento multi-paso, indicado por el tag "reasoning".
- Generación de código, respaldado por el dataset OpenCodeInstruct y el tag "code".
- Tool calling y function calling, según el tag "tool-calling".
- Salida estructurada y JSON, según los tags "structured-output" y "json".
- Capacidades multimodales, con ficheros mmproj separados para el proyector visual.
- Capacidades de agente, derivadas del dataset Nemotron-SFT-Agentic-v4.
- Soporte multilingüe limitado al inglés según el campo language.

## Casos de uso

- Asistentes de código en local: el modelo puede generar y completar código en inglés dentro de entornos de desarrollo integrados, ejecutándose mediante llama.cpp u Ollama con cuantizaciones Q4_K_M o Q5_K_M que caben en GPUs de consumo.
- Generación de JSON estructurado en pipelines de datos: gracias al tag de salida estructurada, puede emplearse para extraer campos de documentos y emitir respuestas JSON validadas por esquema en procesos ETL.
- Agentes con tool calling: el modelo puede orquestar llamadas a funciones en flujos de automatización, usando el formato de chat y las capacidades de agente reflejadas en los datos de entrenamiento.
- Razonamiento asistido en documentación técnica: con su modo de razonamiento declarado, puede emplearse para descomponer problemas y redactar explicaciones paso a paso en inglés.
- Análisis de imágenes con el proyector multimodal: cargando el fichero mmproj junto con el GGUF, puede procesar imágenes y responder preguntas sobre ellas en entornos con llama.cpp.
- Prototipado e investigación en hardware de consumo: al ser una cuantización GGUF de un MoE de 26.000 millones de parámetros, permite experimentar con arquitecturas MoE y looped transformer en estaciones de trabajo sin GPUs de datacenter.
- Despliegue en servidores de inferencia compatibles con endpoints: el tag "endpoints_compatible" indica que puede servirse a través de infraestructuras de inferencia estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB para Q2_K, 16-18 GB para Q4_K_S y Q4_K_M, 20 GB para Q5_K_M, 24 GB para Q6_K y 28 GB para Q8_0, a los que hay que sumar la memoria del contexto y, en su caso, el proyector multimodal (0,4-0,7 GB).
- GPUs recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M o Q5_K_M; A100 o H100 para Q8_0 y contextos largos; GPUs de 16 GB como RTX 4080 para Q4_K_S con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más con cuantizaciones Q4 o inferiores; las de 12 GB quedan limitadas a Q2_K o a descarga parcial de capas en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; los pesos originales en transformers requieren vLLM o TGI.
- Latencia y throughput estimados: no disponible; al ser un MoE, el rendimiento depende del número de parámetros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kea-1.1 (esta ficha) | 26.070.385.152 | no disponible | Apache 2.0 | GGUF, safetensors | MoE con looped transformer, multimodal, solo ingles |
| Alternativas de ~24-27B densas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la informacion proporcionada |
| Otros MoE de ~26B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa fiable con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado ni documentado.
- No se han publicado benchmarks, por lo que no es posible evaluar su calidad frente a alternativas con datos objetivos.
- Al ser una cuantización, las versiones Q2_K y Q3_K introducen pérdida de calidad respecto a los pesos originales; se recomienda Q4_K_M o superior para producción.
- La model card no documenta sesgos conocidos, comportamiento ante alucinaciones ni políticas de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datasets de entrenamiento y de los pesos originales del modelo base.
- El repositorio ocupa 190,5 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo la cuantización necesaria.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.
- El proyector multimodal debe cargarse por separado; sin él, el modelo no procesa imágenes.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/mradermacher/Kea-1.1-GGUF
- Modelo base: https://huggingface.co/myjellylabs/Kea-1.1
- Página de descargas del cuantizador: https://hf.tst.eu/model#Kea-1.1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
