# LemonTea03/Qwen3.6-35B-A3B-swe-pivot-yoro

## Resumen

LemonTea03/Qwen3.6-35B-A3B-swe-pivot-yoro es un ajuste fino (finetune) publicado por el usuario LemonTea03 sobre el modelo base Qwen/Qwen3.6-35B-A3B, desarrollado por el equipo Qwen de Alibaba. Se trata de un modelo de lenguaje causal con codificador de vision (pipeline image-text-to-text), orientado a tareas de codigo agente y razonamiento sobre repositorios, segun se deduce de su nombre ("swe-pivot") y de las capacidades del modelo base.

El modelo base Qwen3.6-35B-A3B es una arquitectura MoE (Mixture of Experts) de 35.951.822.704 parametros totales con aproximadamente 3B parametros activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B pese a su capacidad total. Incorpora una disposicion hibrida de capas que combina Gated DeltaNet (atencion lineal) con Gated Attention clasica, y una ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000 tokens.

Su relevancia actual radica en que combina una ventana de contexto muy extensa, eficiencia computacional por su naturaleza MoE y licencia Apache 2.0, lo que lo hace atractivo para despliegues de agentes de programacion y analisis de repositorios completos. No obstante, la informacion disponible sobre este finetune concreto es muy limitada: la model card reproduce practicamente la del modelo base y no documenta el proceso de ajuste, los datos utilizados ni resultados propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; MoE hibrido con Gated DeltaNet y Gated Attention |
| Parametros totales | 35.951.822.704 (35B) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 71,9 GB) |

Otros datos tecnicos del modelo base: dimension oculta 2048, 40 capas, embedding de tokens 248.320 (con padding), 32 cabezas de atencion lineal para V y 16 para QK (dimension de cabeza 128), 16 cabezas de atencion para Q y 2 para KV (dimension de cabeza 256), dimension de RoPE 64, dimension intermedia de experto 512 y entrenamiento con MTP (multi-token prediction).

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida: por cada bloque de 10 repeticiones se intercalan 3 subcapas de (Gated DeltaNet -> MoE) seguidas de 1 subcapa de (Gated Attention -> MoE). La Gated DeltaNet es un mecanismo de atencion lineal que reduce el coste computacional en secuencias largas, mientras que la Gated Attention clasica preserva la capacidad de recuperacion precisa de informacion. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido por token, con una dimension intermedia de 512 por experto.

Segun la model card del modelo base, Qwen3.6-35B-A3B se entrena en dos fases (pre-entrenamiento y post-entrenamiento) y utiliza MTP (multi-token prediction) entrenado en varios pasos, una tecnica que puede acelerar la decodificacion especulativa. El modelo base destaca mejoras en "agentic coding" (razonamiento a nivel de repositorio y flujos de frontend) y una opcion de "thinking preservation" para retener el contexto de razonamiento de mensajes historicos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el finetune concreto empleo RLHF, DPO u otra tecnica de alineacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de pensamiento (etiquetas think) segun el modelo base.
- Generacion y edicion de codigo, con enfasis en flujos de trabajo agente a nivel de repositorio.
- Razonamiento sobre entradas de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision.
- Capacidad de agente de programacion (agentic coding): resolucion de issues, navegacion de repositorios y edicion de multiples ficheros.
- Ventana de contexto muy extensa (262.144 tokens nativos, hasta 1.010.000) para manejar repositorios o documentos largos.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible (el modelo base reporta resultados en SWE-bench Multilingual, pero no se detallan los idiomas).
- Capacidad de "thinking preservation" heredada del modelo base para desarrollo iterativo.

## Casos de uso

- Resolucion automatica de issues en repositorios (SWE-bench style): el modelo puede recibir el contenido de un repositorio y una descripcion de issue, razonar sobre los ficheros relevantes y proponer un parche. Su contexto de 262.144 tokens permite incluir grandes porciones del codigo fuente en una sola pasada.
- Asistente de programacion en IDE con contexto de proyecto completo: al soportar ventanas de contexto muy largas, puede mantener en memoria varios ficheros y el historial de conversacion, reduciendo la necesidad de recuperacion externa.
- Revision de codigo automatizada en pipelines de CI/CD: el modelo puede analizar diffs y ficheros completos para detectar errores, regresiones o problemas de estilo antes de fusionar cambios.
- Agentes de terminal y automatizacion de tareas de desarrollo: con el modelo base entrenado en Terminal-Bench 2.0, se puede integrar en agentes que ejecutan comandos y validan resultados de forma iterativa.
- Analisis de documentacion tecnica con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de diagramas de arquitectura, capturas de pantalla de errores o esquemas incluidos en documentacion.
- Migracion y refactorizacion de codigo a gran escala: su contexto extensible hasta 1.010.000 tokens permite procesar bases de codigo grandes en tareas de renombrado, actualizacion de APIs o traduccion entre lenguajes.
- Generacion de pruebas unitarias a partir de codigo existente: el modelo puede leer modulos completos y proponer casos de prueba coherentes con las interfaces detectadas.

## Benchmarks y rendimiento

Los unicos datos de benchmarks disponibles corresponden al modelo base Qwen3.6-35B-A3B (no al finetune concreto). Se presentan a continuacion tal como aparecen en la model card del modelo base:

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | (dato truncado) | (dato truncado) | (dato truncado) | (dato truncado) | (dato truncado) |

No se han publicado resultados de benchmarks especificos del finetune LemonTea03/Qwen3.6-35B-A3B-swe-pivot-yoro en la informacion disponible. La fila de Terminal-Bench 2.0 aparece truncada en la model card proporcionada, por lo que no se incluyen sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de ~71,9 GB (probablemente en BF16/FP16), se requiere al menos ~72 GB de VRAM para cargar el modelo completo sin cuantizar. Con cuantizacion a 8 bits se estima ~36 GB y a 4 bits ~18-20 GB, aunque no se confirman formatos de cuantizacion disponibles.
- GPU recomendadas: para BF16 completo, configuraciones multi-GPU como 2x A100 80GB, 1x H100 80GB o 1x H200. Para cuantizacion 4 bits, una RTX 4090 (24 GB) o RTX 5090 podrian ser suficientes, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: previsiblemente si con cuantizacion de 4 bits en GPUs de 24 GB o superiores, pero no esta confirmado en la informacion disponible.
- Opciones de despliegue: la model card indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers. No se menciona llama.cpp ni Ollama de forma explicita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B | 3B | 262.144 (ext. 1.010.000) | 73,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-35BA3B | 35B | 3B | no disponible | 70,0 | no disponible | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | no disponible | 75,0 | no disponible | Hugging Face |
| Gemma4-31B | 31B | no disponible | no disponible | 52,0 | no disponible | Hugging Face |
| Gemma4-26BA4B | 26B | 4B | no disponible | 17,4 | no disponible | Hugging Face |

La comparativa se basa en los datos de la model card del modelo base. El finetune concreto no aporta metricas propias, por lo que su rendimiento relativo frente a estas alternativas no puede evaluarse con los datos disponibles.

## Limitaciones y advertencias

- El finetune no documenta su proceso de entrenamiento, datos utilizados ni hiperparametros, lo que dificulta evaluar su comportamiento real frente al modelo base.
- No hay resultados de benchmarks propios del finetune; los datos mostrados pertenecen al modelo base Qwen3.6-35B-A3B.
- La model card del finetune es practicamente una copia de la del modelo base, sin informacion especifica sobre el ajuste "swe-pivot-yoro".
- Riesgo de alucinacion en generacion de codigo: como todo modelo de lenguaje, puede producir APIs o funciones inexistentes, especialmente en repositorios poco representados en el entrenamiento.
- Idiomas soportados no disponibles: aunque el modelo base reporta resultados en SWE-bench Multilingual, no se detalla la cobertura linguistica del finetune.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el finetune respete las condiciones del modelo base y de los datos de ajuste (no documentados).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un ajuste reciente y sin validacion comunitaria.
- El tamano del repositorio (71,9 GB) implica requisitos de almacenamiento y ancho de banda considerables para su despliegue.
- Para produccion, se recomienda validar el comportamiento del finetune frente al modelo base en las tareas objetivo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LemonTea03/Qwen3.6-35B-A3B-swe-pivot-yoro
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Qwen Chat: https://chat.qwen.ai
