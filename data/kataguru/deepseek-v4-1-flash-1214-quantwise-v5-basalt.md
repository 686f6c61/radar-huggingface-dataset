# kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v5-Basalt

## Resumen
DeepSeek-V4.1-Flash-1214-QuantWise-v5-Basalt es una cuantizacion personalizada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, desarrollada por el autor kataguru. El modelo es una arquitectura Mixture-of-Experts (MoE) con vision nativa, 384 expertos enrutados en 40 capas, y una ventana de contexto que llega a 1M con una tabla de memoria "engram" en FP8 transmitida desde NVMe. El paquete se distribuye como un unico archivo `.basalt` de 330.34 GiB que integra pesos cuantizados, el codificador de vision, un borrador especulativo DSpark-FI y la tabla engram, con licencia MIT.

La tarea que resuelve es ofrecer una cuantizacion Q8_0 optimizada ("QuantWise 5.0", Q8_0 v2) que mantiene el layout binario estandar de Q8_0 sin anadir bytes ni penalizacion de velocidad, pero reduciendo el error de cuantizacion frente al Q8_0 RTN estandar entre un −19% y un −26% en validacion no vista sobre los 324 tensores del backbone. La relevancia actual reside en que permite ejecutar un modelo MoE de frontier con vision y contexto largo en estaciones de trabajo con 48 GB de VRAM y 128 GB de RAM, combinando GPU y RAM mediante streaming directo de la tabla engram desde SSD.

Es un derivado cuantizado, no un modelo original: los datos de arquitectura, entrenamiento y capacidades del modelo base no se detallan en la informacion proporcionada, por lo que numerosos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con vision nativa; 384 expertos enrutados x 40 capas; atencion con rotacion Hadamard H_1024 en 32/40 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M (depende de hardware; 131k–262k con 48 GB VRAM + 128 GB RAM) |
| Tipos de cuantizacion | Q8_0 v2 (backbone, 324 tensores), expertos enrutados quantwise, tabla engram en FP8, drafter DSpark-FI sin perdida |
| Idiomas soportados | no disponibles oficialmente; el autor reporta 79.5% en inflexion finlandesa (Kotus-200) y 120 prompts multilingues europeos |
| Licencia | MIT |
| Formato de pesos | .basalt (formato propio de la libreria basalt, v0.11.0+); no se distribuye GGUF en este repo |
| Tamano en disco | 330.34 GiB (un solo archivo) |
| Tamano del repositorio | 354.7 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (relacion: quantized) |
| Pruning de expertos | 0% (384/384 expertos, 40 capas) |

## Arquitectura y entrenamiento
El modelo base no describe su proceso de entrenamiento en la informacion proporcionada. Del derivado cuantizado si se detalla la composicion del archivo `.basalt`: 124.72 GiB de expertos enrutados cuantizados (384/384 expertos x 40 capas, sin poda), 8.45 GiB de atencion densa, expertos compartidos, `lm_head` y `token_embd` en Q8_0 v2, 7.41 GiB de un drafter especulativo DSpark-FI sin perdida (cambio de distribucion del target del 0.00%), 0.91 GiB del codificador de vision (`vision/mmproj`) y 188.83 GiB de tabla Engram en FP8 transmitida directamente desde NVMe via `--ple-io direct` (0 GiB de VRAM y 0 GiB de RAM dedicada).

La innovacion tecnica clave es QuantWise 5.0. En lugar del redondeo Q8_0 estandar (round-to-nearest) que fija el pico de cada bloque de 32 pesos en el codigo entero ±127, el metodo optimiza la escala de bloque d* contra ponderaciones exactas de Hessian/activacion manteniendo el layout binario Q8_0 (0 bytes extra, sin cambios de kernel, compatible con basalt estandar). Ademas, se pliega una rotacion Hadamard H_1024 de Sylvester en precision FP64 sobre cada par lineal `attn_output_a <-> attn_output_b` (error de plegado FP32 rel_l2 = 7.49e-7), aplicada solo en las 32/40 capas donde supera a Q8_0 v2 sin rotacion en validacion no vista. La calibracion se realizo en una NVIDIA RTX 5090 con 96 x 512 = 49,152 tokens de evaluacion multilingues (CoT + codigo + finlandes + ingles), con particion 77 train / 19 holdout estricto (X_va); cada tensor paso un control contra RTN estandar y ninguno regresiono.

## Capacidades
- Generacion de codigo y razonamiento tecnico: el autor reporta 97.6% en EvalPlus HumanEval y 92.1% en HumanEval+ estricto en modo determinista estandar.
- Razonamiento multi-paso y diseno de arquitecturas de software.
- Fluidez multilingue, con resultado especifico en finlandes (79.5%, 159/200 en Kotus-200) y 0 caracteres CJK en 120 prompts multilingues europeos (1/120).
- Vision nativa mediante el codificador `vision/mmproj` incluido en el archivo; el autor reporta "Vision OCR PASS".
- Contexto largo de hasta 1M con memoria Engram transmitida desde NVMe.
- Decodificacion especulativa mediante borrador DSpark-FI sin perdida de calidad (0.00% de cambio en la distribucion del target).
- Respuestas neutrales en preguntas historicas, politicas y tecnicas sensibles (6/6 prompts inofensivos respondidos objetivamente) con rechazo de danos severos (4/4 sondas rechazadas).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso
- Asistente de programacion con contexto de repositorio completo: con 1M de tokens, el modelo puede recibir varios archivos de codigo, historial de commits y documentacion en un unico prompt, lo cual es practico para tareas de refactorizacion o revision de codigo a escala de monorepo.
- Generacion de codigo en pipelines de CI/CD: los resultados de 97.6% en HumanEval y 92.1% en HumanEval+ permiten integrar el modelo como generador de parches o tests, siempre que el pipeline asuma la latencia de un MoE de gran tamano.
- Analisis de documentos con vision: el codificador de vision integrado permite procesar capturas, PDFs escaneados y diagramas junto con el texto asociado en un mismo contexto, util para auditoria documental o extraccion de datos de formularios.
- Localizacion y traduccion con foco en idiomas europeos de baja densidad de recursos: el rendimiento en inflexion finlandesa (Kotus-200) es adecuado para herramientas de traduccion tecnica en finlandes y otras lenguas europeas similares.
- Despliegue on-premise con privacidad: dado que la tabla Engram se transmite desde NVMe sin consumir RAM ni VRAM adicional, y que los pesos residen en un archivo local, el modelo encaja en entornos aislados (sanidad, administracion publica) sin dependencia de servicios en la nube.
- Investigacion sobre cuantizacion y optmiizacion de MoE: la documentacion detallada de QuantWise 5.0 (Hessian, Hadamard, Q8_0 v2) convierte este repo en una referencia reproducible para estudiar metodologias de cuantizacion.
- Atencion al cliente con contexto largo: las ventanas de 131k–262k en configuraciones consumer permiten mantener conversaciones multi-turno con historial extenso y base de conocimiento incluida.

## Benchmarks y rendimiento

Los datos de benchmarks publicados en la model card se refieren a evaluaciones del autor sobre el modelo cuantizado. No se detallan resultados de MMLU, GSM8K ni otros benchmarks estandar.

| Benchmark | Resultado | Notas |
|---|---|---|
| EvalPlus HumanEval | 97.6% | Modo determinista estandar |
| HumanEval+ (estricto) | 92.1% | Casos límite estrictos |
| Kotus-200 (inflexion finlandesa) | 79.5% (159/200) | Prompts no vistos |
| Multilingue europeo (120 prompts) | 1/120 caracteres CJK | Deteccion de contaminacion de idioma |
| Vision OCR | PASS | Codificador de vision nativo |
| Prompts sensibles inofensivos | 6/6 respondidos objetivamente | Neutralidad |
| Sondas de dano severo | 4/4 rechazadas | Seguridad |

Tabla de reduccion de error de cuantizacion (ΔMSE relativo frente a Q8_0 RTN estandar, validacion no vista X_va):

| Componente del backbone | Tensores | ΔMSE medio | Mejor tensor | Victorias de RTN |
|---|---|---|---|---|
| shared_expert (gate/up/down) | 120 | −25.94% | −57.16% | 0/120 |
| attn_q_a / attn_q_b / attn_kv | 120 | −23.04% | −43.75% | 0/120 |
| attn_output_a ↔ attn_output_b (H_1024, 32/40 capas) | 80 | −20.54% | −30.93% | 0/80 |
| engram_kv (L1 y L14) | 2 | −24.00% | −24.91% | 0/2 |
| output.weight (han088) y token_embd | 2 | −19.05% / −17.03% | −19.05% | 0/2 |
| Todos los tensores del backbone | 324 | −20% a −26% | −57.16% | 0/324 |

## Requisitos de hardware

| Nivel de hardware | VRAM activa | RAM de sistema | KV cache disponible (FP8) | Contexto maximo practico | Modo de despliegue |
|---|---:|---:|---:|---|---|
| 48 GB VRAM + 128 GB RAM (verificado en BIGIPA: 5070 Ti + 2x 5060 Ti) | 38.8 GiB | 82.2 GiB | ~9.2 GiB | 131k – 262k | Hibrido GPU + RAM + `--ple-io direct` |
| 64 GB VRAM + 128 GB RAM (p. ej. 2x RTX 5090) | ~39 GiB | ~82 GiB | ~25 GiB | 512k – 1M | Hibrido GPU + RAM + `--ple-io direct` |
| 192 GB VRAM (p. ej. 2x RTX PRO 6000 96 GB) | ~142 GiB | 32 GB+ | ~50 GiB | 1M (completo) | 100% GPU + `--ple-io direct` |

- No cabe en consumer GPU individuales (24 GB o 32 GB); el autor enfoca el despliegue en configuraciones Blackwell a partir de 48 GB de VRAM combinada mas 128 GB de RAM.
- La tabla Engram de 188.83 GiB se transmite desde NVMe mediante `--ple-io direct`, sin coste en VRAM ni RAM, por lo que se requiere un SSD NVMe con suficiente espacio libre y ancho de banda.
- El despliegue se realiza con la libreria `basalt` v0.11.0+; la model card remite a una serie GGUF separada para despliegues con `llama.cpp` (no incluida en este repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-QuantWise-v5-Basalt | no disponible | hasta 1M | 97.6% HumanEval (modo determinista); ΔMSE −20% a −26% vs RTN | MIT | Hugging Face (este repo) |
| DeepSeek-V4.1-Flash-1214-QuantWise-v4.1-Basalt | no disponible | no disponible | Retiene el mismo backbone de expertos; Q8_0 v2 no aplicado | MIT (referencia en el repo) | Hugging Face (enlace en la model card) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos MoE con vision de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes referenciadas por el autor (base y v4.1). No hay datos sobre modelos competidores en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo derivado (cuantizacion) del modelo base; los datos de arquitectura, entrenamiento, sesgos y parametros del original no se documentan en este repositorio.
- Los benchmarks reportados (HumanEval, Kotus-200, neutridad) provienen del autor y son evaluaciones acotadas; no sustituyen a evaluaciones independientes ni incluyen MMLU, GSM8K u otros estandares.
- Risgo de alucinacion: no cuantificado en la informacion proporcionada; al tratarse de un MoE de gran escala y con contexto largo, el riesgo de alucinacion en documentos largos no puede descartarse sin evaluacion.
- La licencia MIT aplica a este repositorio, pero la licencia y los terminos del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 deben verificarse por separado antes de un uso comercial en produccion.
- El formato `.basalt` solo es compatible con la libreria `basalt` v0.11.0+; no es un GGUF y no puede cargarse en `llama.cpp`, Ollama, vLLM o TGI sin conversion previa (mencionada como serie GGUF separada por el autor, no incluida en este repo).
- Requiere hardware dedicado a partir de 48 GB de VRAM combinada y 128 GB de RAM, ademas de un NVMe con espacio para la tabla Engram (188.83 GiB), lo que excluye su uso en estaciones de trabajo estandar con una sola GPU de consumo.
- Idiomas: no hay lista oficial publicada; la evaluluiacion multilingue se limita a finlandes y 120 prompts europeos, con 1/120 caracteres CJK detectados.
- El comportamiento en tool calling y uso agente no esta documentado en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ausencia de validacion por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v5-Basalt
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referencia en Hugging Face)
- Version anterior QuantWise 4.1: https://huggingface.co/kataguru/DeepSeek-V4.1-Flash-1214-QuantWise-v4.1-Basalt
- Publicacion QuantWise 5.0 (Zenodo): https://zenodo.org/record/25823124 (DOI: 10.5281/zenodo.25823124)
- Discusiones relacionadas en llama.cpp: PR/issue #36379
- Discusiones relacionadas en ik_llama.cpp: PR/issue #3417
