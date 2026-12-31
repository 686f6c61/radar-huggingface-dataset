# ferpb/compact-moe-pointer-minigolfo

## Resumen

Compact MoE + Pointer-Generator (MiniGolfo) es un modelo de lenguaje desarrollado por el usuario de Hugging Face @ferpb, presentado como contribución al proyecto Parametro Golfo de Cervantes Labs. Se trata de un Transformer de 12 capas con arquitectura de mezcla de expertos (MoE) de 16 expertos enrutados con top-2 y un experto compartido, combinado con un mecanismo Pointer-Generator causal. El modelo se entrenó sobre 500 millones de tokens del dataset MiniGolfo y está orientado a las cuatro lenguas cooficiales del Estado: español, catalán, gallego y euskera.

El modelo es relevante en el contexto del desarrollo de LLMs de código abierto en lenguas peninsulares, donde la disponibilidad de modelos específicos para catalán, gallego y euskera sigue siendo limitada. Su diseño compacto (12 capas) y el uso de una arquitectura MoE con Pointer-Generator buscan ofrecer un modelo eficiente en parámetros activos para generación de texto en contextos de recursos limitados.

El repositorio ocupa 6,5 GB e incluye pesos en formato safetensors, tokenizador oficial y un adaptador de Transformers que requiere `trust_remote_code=True`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y Pointer-Generator causal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (16 expertos enrutados, top-2, un experto compartido) |
| Longitud de contexto | 1.000 tokens (ventana utilizada en la evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Transformer de 12 capas que incorpora una capa de mezcla de expertos con 16 expertos enrutados, selección top-2 por token y un experto compartido adicional. Sobre esta base se añade un mecanismo Pointer-Generator causal, que permite copiar tokens del contexto de entrada, una técnica habitual en tareas de generación con copia (resumen, reescritura, transformación de texto).

El entrenamiento se realizó sobre 500 millones de tokens del dataset MiniGolfo (disponible en Hugging Face bajo el identificador `rubenfb23/parametro-golfo-train`). El optimizador empleado fue NorMuon con una tasa de aprendizaje de matriz de 0,012 y un tamaño de lote global de 96. No se detalla en la información disponible si se aplicaron fases de instrucción, RLHF o DPO, ni la composición exacta del dataset.

## Capacidades

- Generación de texto en español, catalán, gallego y euskera.
- Mecanismo Pointer-Generator para copiar tokens del contexto, adecuado para tareas de transformación y resumen.
- Contexto de hasta 1.000 tokens, verificado en la evaluación de BPB.
- No constan capacidades de razonamiento explícito, tool calling, agentes, visión, audio ni modo de pensamiento en la información disponible.
- Soporte de carga mediante Transformers con `trust_remote_code=True`.

## Casos de uso

- Generación de texto en catalán, gallego y euskera: el modelo cubre las cuatro lenguas peninsulares con un mismo checkpoint, lo que simplifica el despliegue multilingüe en aplicaciones para administraciones y medios regionales.
- Resumen extractivo y reescritura: el Pointer-Generator causal permite copiar fragmentos del texto de entrada, útil para resúmenes o normalización de documentos con fidelidad léxica.
- Evaluación comparativa de arquitecturas en lenguas minoritarias: sirve como línea base para experimentar con arquitecturas MoE y Pointer-Generator en el marco del proyecto Parametro Golfo, donde se publican checkpoints por etapa de entrenamiento.
- Investigación sobre eficiencia en parámetros activos: al emplear 16 expertos enrutados con top-2, el modelo permite estudiar el equilibrio entre parámetros totales y activos en modelos pequeños.
- Prototipado de asistentes de escritura en lenguas locales: con ventanas de 1.000 tokens se puede integrar como backend de autocompletado o sugerencia en aplicaciones ligeras.
- Base para fine-tuning en dominios específicos de cada lengua: la licencia Apache 2.0 y el formato safetensors facilitan el ajuste con datasets propios o la generación de versiones cuantizadas.

## Benchmarks y rendimiento

Resultados de bits per byte (BPB) sobre `spanislm_bpb_heldout` v1.2, con contexto de 1.000 tokens y `prefix_token_id=1`. Menor es mejor.

| Checkpoint | Español | Catalán | Gallego | Euskera | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,2831 | 1,4464 | 1,5086 | 1,6601 | 1,4363 |
| `ck_025` | 1,1284 | 1,2702 | 1,3294 | 1,4732 | 1,2659 |
| `ck_050` | 1,0539 | 1,1783 | 1,2358 | 1,3660 | 1,1776 |
| `ck_075` | 0,9984 | 1,1111 | 1,1707 | 1,2893 | 1,1136 |
| `ck_100` | 0,9526 | 1,0563 | 1,1127 | 1,2182 | **1,0585** |

El BPB ponderado se calcula con un 40 % de español y un 20 % para cada una de las otras tres lenguas. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,5 GB en safetensors; con cuantización a 8 bits o 4 bits el requisito podría reducirse aproximadamente a la mitad o a un cuarto, aunque no hay datos oficiales de cuantización.
- GPU recomendadas: no disponibles en la información del modelo. Por tamaño del repo, es viable en GPUs con 8-16 GB de VRAM en carga en FP32/BF16 según la longitud de contexto y el batching.
- GPU de consumo: probablemente cabe en tarjetas como RTX 3090 o RTX 4090 en FP16/BF16, y en tarjetas de 8-12 GB con cuantización.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; no consta soporte oficial para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables directamente documentados en la información disponible. Por categoría (modelos pequeños multilingües para lenguas peninsulares), se podrían considerar familiares de modelos como BERTin (gallego), MarIA (español y catalán) o Latxa (euskera), pero no se dispone de datos comparativos en esta ficha y no se aportan cifras sin fuente.

## Limitaciones y advertencias

- Solo se han publicado métricas de BPB; no hay evaluación en tareas downstream (clasificación, QA, generación libre) en la información disponible.
- La ventana de contexto es de 1.000 tokens, limitada para aplicaciones de conversación o documentos largos.
- El euskera presenta el peor BPB de las cuatro lenguas (1,2182 en `ck_100` frente a 0,9526 en español), lo que sugiere menor calidad relativa en esa lengua.
- No consta si el modelo ha recibido ajuste por instrucciones, por lo que su uso como asistente conversacional no está garantizado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio del autor; conviene auditarlo antes de desplegar.
- Riesgo de alucinación inherente a modelos de lenguaje entrenados solo con objetivo de modelado del lenguaje; no hay datos de mitigación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar si los datos de entrenamiento (MiniGolfo) imponen condiciones adicionales.
- El modelo está en fase inicial (0 descargas en el momento de la consulta); no hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ferpb/compact-moe-pointer-minigolfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Repositorio del optimizador NorMuon: https://github.com/zichongli5/NorMuon/tree/c6989a8354730695d9f5a9faa6c55eeb24865209
- Contribución al proyecto Parametro Golfo (submission #205): https://github.com/cervanteslabs/parametro-golfo/pull/205
- Código de la contribución (#204): https://github.com/cervanteslabs/parametro-golfo/pull/204
- Perfil del autor: https://huggingface.co/ferpb
