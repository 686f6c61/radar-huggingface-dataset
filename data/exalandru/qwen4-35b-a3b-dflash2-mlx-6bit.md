# exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit

## Resumen

Qwen4-35B-A3B-Dflash2-MLX-6bit es un modelo borrador (drafter) para decodificacion especulativa, publicado por el usuario exalandru en Hugging Face. No es un modelo de lenguaje autonomo: es un acelerador que se empareja con el modelo objetivo Qwen4-35B-A3B para predecir bloques de tokens que el modelo grande verifica en una sola pasada. El resultado es una decodificacion mas rapida manteniendo exactamente las mismas respuestas que el modelo objetivo sin especulacion.

El checkpoint deriva de RadixArk/Qwen4-35B-A3B-Dflash2 (revision cb9d9b21), un drafter DFlash2 de 395 millones de parametros que consta de 5 capas GQA con ventana deslizante. Esta version concreta aplica cuantizacion afina de 6 bits con grupo de 64 sobre las 47 capas lineales, reduciendo el peso de 790 MB (BF16) a 472 MB, y se distribuye en formato MLX para su uso en Apple Silicon a traves de oMLX 0.8.6 o superior.

Su relevancia es practica: la decodificacion especulativa es una de las tecnicas mas eficaces para reducir la latencia en inferencia de modelos grandes, y este drafter permite obtener aceleraciones de entre 1,3x y 2,9x segun el tipo de prompt. La ficha siguiente documenta exclusivamente los datos publicados por el autor; muchos campos estandar de una ficha de modelo (licencia, idiomas, benchmarks propios) no estan disponibles para este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 drafter: 5 capas GQA con ventana deslizante, lectura de capas 19, 23, 27, 31 y 35 del modelo objetivo, propuesta de bloques de 8 tokens (1 ancla + 7 propuestas) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo Qwen4-35B-A3B) |
| Tipos de cuantizacion | Afina 6 bits, grupo de 64, sobre 47 capas lineales; codebooks del selector y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repo | 0,5 GB (checkpoint cuantizado de 472 MB) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 |
| Version minima de runtime | oMLX 0.8.6 |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en la arquitectura DFlash2. Consta de 5 capas de atencion GQA con ventana deslizante que leen las activaciones de las capas 19, 23, 27, 31 y 35 del modelo objetivo Qwen4-35B-A3B. En cada paso de verificacion propone un bloque de 8 tokens: un token ancla mas 7 propuestas. El modelo objetivo verifica el bloque completo en una sola pasada y conserva el prefijo de tokens con el que esta de acuerdo, garantizando que la salida final sea identica a la del modelo objetivo sin especulacion. El drafter reutiliza los embeddings, la cabeza de salida y el tokenizador del modelo objetivo, lo que explica su reducido tamano.

El entrenamiento se realizo sobre el Qwen4-35B-A3B original, segun indica el autor. RadixArk reporta una longitud media de aceptacion de 4,35 tokens por paso de verificacion (4,66 en modo greedy) medida en SGLang sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan publicados en la informacion disponible. La innovacion tecnica principal es el uso de un selector de candidatos con codebooks (2 x 248.320 x 256) que se mantienen en BF16 para preservar la precision de la seleccion, mientras el resto de capas se cuantiza a 6 bits.

## Capacidades

- Prediccion especulativa de bloques de 8 tokens (ancla mas 7 propuestas) para acelerar la decodificacion del modelo objetivo Qwen4-35B-A3B.
- Verificacion exacta: la salida final coincide palabra por palabra con la del modelo objetivo sin especulacion.
- Compatibilidad con las variantes cuantizadas del objetivo: oQ8h, oQ6h, oQ5h y oQ4h del modelo Qwen4-35B-A3B-Uncensored.
- Integracion con oMLX 0.8.6 o superior mediante el modo DFlash.
- No genera texto de forma autonoma: requiere siempre un modelo objetivo Qwen4-35B-A3B.
- No soporta tool calling, agentes ni razonamiento multi-paso por si mismo; hereda las capacidades del modelo objetivo.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo y de su tokenizador).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: desplegar el drafter junto al objetivo en oMLX permite reducir el tiempo de decodificacion de 64 a 139 tok/s con objetivo oQ8h, o de 85 a 154 tok/s con objetivo oQ4h, en pruebas de una sola peticion en modo greedy.
- Asistentes de codigo en local: con prompts de codigo se observan aceleraciones de hasta 2,9x, lo que hace viable la generacion de fragmentos largos en portatiles con memoria unificada.
- Razonamiento matematico interactivo: los prompts de matematicas son los que mas se benefician de la especulacion, lo que resulta util en herramientas de resolucion paso a paso donde la latencia percibida importa.
- Generacion de documentacion y explicaciones: aunque en prosa la ganancia baja a aproximadamente 1,3x, sigue siendo una mejora apreciable para tareas de redaccion tecnica de varios cientos de tokens.
- Servicio de chat multi-turno autoalojado: al mantener exactamente las respuestas del objetivo, se puede sustituir el objetivo sin especulacion por el par objetivo mas drafter sin cambiar la calidad de las respuestas.
- Evaluacion comparativa de metodos de especulacion: el checkpoint permite comparar MTP integrado frente a DFlash con distintos niveles de cuantizacion del drafter (4, 5, 6 y 8 bits) sobre el mismo hardware.

## Benchmarks y rendimiento

El autor publica una tabla de velocidad medida en oMLX 0.8.6rc1 sobre Apple Silicon, peticion unica, modo greedy, 3 prompts (codigo, explicacion, matematicas), media de tok/s de decodificacion sobre 448 tokens, una ejecucion por configuracion:

| Configuracion | Objetivo oQ8h (tok/s) | Objetivo oQ6h (tok/s) | Objetivo oQ4h (tok/s) |
|---|---:|---:|---:|
| Sin especulacion | 64 (1,0x) | 81 (1,0x) | 85 (1,0x) |
| MTP integrado | 99 (1,55x) | 112 (1,4x) | 129 (1,5x) |
| DFlash, drafter BF16 | 117 (1,8x) | 140 (1,7x) | 156 (1,8x) |
| DFlash, drafter 8 bits | 132 (2,1x) | 148 (1,8x) | 157 (1,85x) |
| DFlash, drafter 6 bits | 139 (2,2x) | 139 (1,7x) | 154 (1,8x) |
| DFlash, drafter 5 bits | 140 (2,2x) | 134 (1,65x) | 157 (1,85x) |
| DFlash, drafter 4 bits | 143 (2,2x) | 135 (1,65x) | 158 (1,85x) |

RadixArk reporta ademas una longitud media de aceptacion de 4,35 tokens por paso de verificacion (4,66 en greedy) sobre GSM8K, MATH-500, AIME 2026, HumanEval, MBPP y MT-Bench, medida en SGLang. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este checkpoint en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 472 MB en disco y debe residir junto al modelo objetivo Qwen4-35B-A3B, cuyo requisito de memoria depende de su cuantizacion (oQ4h, oQ5h, oQ6h u oQ8h).
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4 y superiores con memoria unificada suficiente para el objetivo mas el drafter).
- Cabe en GPU de consumo: si, el drafter por si solo cabe en cualquier Mac con Apple Silicon; el conjunto objetivo mas drafter requiere memoria unificada para ambos.
- Opciones de despliegue: oMLX 0.8.6 o superior con el modo DFlash activado, MTP desactivado y la cuantizacion del drafter desactivada (el checkpoint ya viene cuantizado). No esta previsto para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: segun la tabla del autor, entre 134 y 158 tok/s de decodificacion con el drafter de 6 bits, frente a 64-85 tok/s sin especulacion, en peticion unica y modo greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-MLX-6bit (este) | 395 M | no disponible | Drafter DFlash2 cuantizado 6 bits para MLX | no disponible | Hugging Face, formato MLX |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 395 M | no disponible | Drafter DFlash2 original en BF16 | no disponible | Hugging Face |
| MTP integrado en Qwen4-35B-A3B | no disponible | no disponible | Especulacion nativa del objetivo | no disponible | Integrado en el modelo objetivo |
| Drafters MLX de otras familias (p. ej. EAGLE) | variable | no disponible | Decodificacion especulativa en MLX | variable | Hugging Face |

La comparacion directa con otros drafters MLX no esta disponible en la informacion proporcionada. La unica comparacion cuantitativa publicada es frente al MTP integrado del objetivo, con ganancias de 1,4x-1,55x para MTP frente a 1,65x-2,2x para DFlash con drafter de 6 bits.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B no puede generar texto.
- La ganancia depende fuertemente del prompt: aproximadamente 1,3x en prosa y hasta 2,9x en matematicas, segun el autor.
- Las diferencias entre niveles de cuantizacion del drafter (4, 5, 6 y 8 bits) estan dentro del ruido entre ejecuciones, por lo que no debe interpretarse como una jerarquia de calidad.
- El drafter se entreno sobre el Qwen4-35B-A3B original; con fine-tunes (como las variantes uncensored) la tasa de aceptacion puede ser menor que las cifras de RadixArk.
- Solo es compatible con oMLX 0.8.6 o superior y con el modo DFlash; no funciona en otros runtimes.
- Requiere desactivar MTP en el objetivo (oMLX ejecuta un solo metodo de especulacion a la vez) y dejar la cuantizacion del drafter desactivada.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; dependen del tokenizador y del modelo objetivo.
- Riesgo de alucinacion y sesgos: heredados del modelo objetivo, no del drafter, que solo propone tokens verificados.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/exalandru/Qwen4-35B-A3B-Dflash2-MLX-6bit
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Objetivo oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Objetivo oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Objetivo oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Objetivo oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Runtime oMLX: https://github.com/jundot/omlx
