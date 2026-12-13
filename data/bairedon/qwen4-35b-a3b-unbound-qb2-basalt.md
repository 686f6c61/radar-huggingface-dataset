# BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-QB2-Basalt es un empaquetado (pack) del modelo Qwen4-35B-A3B-Unbound, un fine-tune sin censura desarrollado por nokeep.ai sobre el modelo base Qwen4-35B-A3B de Alibaba Qwen. El pack lo publica el usuario BaireDon en Hugging Face y traslada la receta de cuantizacion QB2 (originalmente en formato GGUF) a los formatos que los kernels de Basalt leen de forma nativa en GPUs Blackwell, con el objetivo de ejecutar un modelo MoE de 35.000 millones de parametros en una unica tarjeta consumer de 16 GB (RTX 50) apoyandose en la memoria del sistema.

El modelo es de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), e incorpora atencion lineal hibrida, un bloque MTP (multi-token prediction) para decodificacion especulativa, un drafter DFlash 2 y un codificador de vision, por lo que su pipeline es image-text-to-text. La relevancia de este pack es de ingenieria: demuestra como reorganizar los tensores en formatos NVFP4, MXFP6, INT8 y FP8 para que el motor Basalt los procese sin desempaquetar, reduciendo el coste de prefill y decode en hardware de gama media.

Conviene subir con cautela: se trata de un modelo "uncensored" que sigue instrucciones daninas que el Qwen4 original rechaza, sin capa de seguridad anadida, y el pack requiere una build especifica del motor Basalt (rama qwen4-mxfp6) que no esta en las releases oficiales. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal, MTP, DFlash 2 y vision (image-text-to-text) |
| Parametros totales | 35.000 millones (aprox., segun nombre del modelo) |
| Parametros activos | ~3.000 millones (aprox., segun nombre del modelo) |
| Longitud de contexto | 32.768 tokens (configuracion del pack con KV en INT8) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP6 E2M3 (atencion lineal, output head, embedding), INT8 por fila (atencion, expertos compartidos), FP8 E4M3 por fila (hyper-connections), Q5_0 (engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (.basalt), 36,56 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal en parte de sus capas (el pack menciona 30 capas de atencion lineal y 40 capas con expertos enrutados), expertos compartidos y un bloque MTP para decodificacion especulativa. El fine-tune Unbound de nokeep.ai parte del Qwen4-35B-A3B original y elimina la capa de seguridad, segun declara el propio autor. Sobre esa base, este pack no reentrena nada: cuantiza los pesos BF16 de nokeep y reorganiza los tensores en formatos que los kernels de Basalt ejecutan directamente.

La innovacion tecnica esta en la cuantizacion mixta. Los expertos enrutados se guardan en NVFP4 (identicos al release GGUF), la atencion lineal, el output head y el embedding en MXFP6 E2M3 (6 bits con una escala potencia de dos por cada 32 valores, escalas derivadas por importancia y redondeo ajustado con 50 pasos de AutoRound sobre entradas capturadas), la atencion y los expertos compartidos en INT8 por fila, las hyper-connections en FP8 E4M3 por fila y el engram en Q5_0. El bloque MTP, el drafter DFlash 2 y el codificador de vision se mantienen tal cual del pack Qwen4 de Basalt. El resultado son kernels de prefill que combinan QKV y gate en un solo lanzamiento, alimentados por TMA con doble buffer K64 y bloques persistentes, y una fase de decode con pesos re-tileados en carga y QKV/gate unidos en el grafo de verificacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el fine-tune Unbound.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de 32.768 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision incluido en el pack.
- Decodificacion especulativa con bloque MTP y drafter DFlash 2, que acelera la generacion autoregresiva.
- Soporte multilingue: la model card cita pruebas en coreano, pero no se detalla la lista de idiomas.
- Modo "uncensored": responde a instrucciones que el modelo base rechaza, sin capa de moderacion.
- Razonamiento de varios pasos y tareas de matematicas (la model card incluye un benchmark de prompt matematico).
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo en entornos controlados, comparando sus respuestas con las del Qwen4 base para analizar que instrucciones se aceptan o rechazan.
- Despliegue en estaciones de trabajo con una sola GPU consumer: gracias a la cuantizacion mixta y al uso de RAM del sistema, un MoE de 35B puede ejecutarse en una RTX 5060 Ti de 16 GB, lo que habilita prototipado local de asistentes sin infraestructura de centro de datos.
- Procesamiento de documentos con imagen y texto: el codificador de vision permite tareas de extraccion de informacion de capturas, formularios o diagramas combinadas con razonamiento textual en la misma pasada.
- Generacion de codigo y matematicas en local: el benchmark de la model card usa un prompt matematico de 786 tokens con 1.024 tokens de salida a ~219 tok/s de decode, adecuado para asistentes de programacion o resolucion de problemas en un equipo personal.
- Analisis de conversaciones largas: con 32.768 tokens de contexto y KV en INT8, el modelo puede mantener hilos de atencion al cliente o analisis de transcripciones extensas sin truncar.
- Evaluacion de tecnicas de cuantizacion: el pack sirve como referencia reproducible para comparar NVFP4, MXFP6, INT8 y FP8 en un mismo modelo, con los resultados crudos en el directorio bench del repositorio.
- Generacion de contenido creativo sin restricciones en entornos de investigacion: util para estudiar sesgos y limites de los filtros de seguridad, siempre con moderacion externa.

## Benchmarks y rendimiento

Los datos disponibles son de velocidad de inferencia, no de calidad. Mediciones en RTX 5060 Ti 16 GB, KV en INT8, contexto 32.768, MTP con spec 4, temperatura 0 y cache de prompt desactivada, comparando este pack con el pack NVFP4 de Basalt:

| Prompt | Pack | Prefill tok/s | Decode tok/s | Aceptacion MTP | ms por pasada de verificacion |
|---|---|---|---|---|---|
| Matematicas, 786 tokens entrada, 1.024 salida | Basalt NVFP4 | 3.378 | 228,7 | 77,8 % | 12,27 |
| | Unbound QB2 MXFP6 | 3.363 | 218,9 | 74,2 % | 11,51 |
| Chat en coreano, 76 tokens entrada | Basalt NVFP4 | 848 | 146,1 | 63,1 % | 11,45 |
| | Unbound QB2 MXFP6 | 822 | 157,9 | 65,2 % | 11,00 |

En diez respuestas a una pregunta en coreano (problema de Navier-Stokes, 1.000 caracteres o mas), el pack QB2 MXFP6 obtiene 157,0 / 161,8 / 170,4 tok/s de decode (minimo / media / maximo) frente a 147,8 / 156,4 / 162,9 del NVFP4, con aceptacion MTP del 64,4 % frente al 65,5 %.

En prefill por etapas (prompt de 782 tokens, solo kernels, mediana de 16 ejecuciones), la atencion lineal pasa de 12,69 ms con INT8 a 11,94 ms con MXFP6. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack ocupa 36,56 GB en disco; con 16 GB de VRAM el resto de pesos y el engram se sirven desde RAM del sistema, segun la configuracion del autor.
- GPU objetivo: RTX 50 (Blackwell) con 16 GB, como la RTX 5060 Ti; los kernels MXFP6 requieren tensor cores Blackwell.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB y modelos superiores de la serie 50; en GPUs sin soporte MXFP6 (A100, H100, RTX 4090) el pack no esta pensado para ejecutarse con estos kernels.
- Despliegue: motor Basalt, obligatoriamente una build de la rama yunjingyu/basalt@qwen4-mxfp6; una release oficial de Basalt no reconoce la seccion mxfp6 del pack. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de ~3.363 tok/s (prompt matematico de 786 tokens) y decode de ~219 tok/s en RTX 5060 Ti; en prompts cortos, prefill de ~822 tok/s y decode de ~158 tok/s.
- Memoria: configuracion de referencia con KV en INT8, contexto de 32.768 tokens y engram en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-QB2-Basalt (este) | 35B totales, ~3B activos | 32.768 | Basalt pack con NVFP4, MXFP6, INT8, FP8 | Apache 2.0 | Requiere build especifica de Basalt; sin censura |
| Qwen4-35B-A3B-Basalt (jesdga) | 35B totales, ~3B activos | 32.768 (config del autor) | Basalt pack NVFP4 | no disponible | Referencia de velocidad del autor; con capa de seguridad original |
| Qwen4-35B-A3B-Unbound-QB2-GGUF (BaireDon) | 35B totales, ~3B activos | no disponible | GGUF (Q6_K, Q8_0) | Apache 2.0 | Misma receta QB2 en formato GGUF; mas lento en prefill segun el autor |
| Qwen4-35B-A3B (Alibaba Qwen) | 35B totales, ~3B activos | no disponible | safetensors BF16 | no disponible | Modelo base original con capa de seguridad |

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones daninas que el Qwen4 base rechaza y no incorpora capa de seguridad; no debe exponerse a usuarios finales sin moderacion propia.
- Requiere una build no oficial de Basalt (rama qwen4-mxfp6); las releases publicas del motor no cargan la seccion mxfp6 del pack.
- Dependencia de hardware Blackwell: los kernels MXFP6 no funcionan en GPUs anteriores a la serie RTX 50.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad factual en la informacion disponible.
- Idiomas: la lista de idiomas soportados no esta disponible; solo hay evidencia de pruebas en coreano e ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo base Qwen4 puede tener condiciones adicionales no detalladas.
- El pack ocupa 36,56 GB, por lo que en tarjetas de 16 GB parte de los pesos se sirven desde RAM, lo que puede degradar la latencia si el ancho de banda del sistema es limitado.
- Sin resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan validar el impacto de la cuantizacion mixta en la precision.

## Enlaces

- Hugging Face del pack: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Alibaba Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF de la misma receta: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF
- Pack NVFP4 de referencia de Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Rama con kernels MXFP6: https://github.com/yunjingyu/basalt/tree/qwen4-mxfp6
- Documentacion del modelo en Basalt: https://github.com/yunjingyu/basalt/blob/qwen4-mxfp6/docs/models/qwen4-mxfp6.md
- Resultados crudos de prefill: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/tree/main/bench/prefill-start y https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/tree/main/bench/prefill-kernels
- Sitio del autor del fine-tune: https://nokeep.ai
