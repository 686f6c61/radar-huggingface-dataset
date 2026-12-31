# abooka8/ITER-5-Qwen3-4B-Unified-v2.5

## Resumen

ITER-5-Qwen3-4B-Unified-v2.5 es un checkpoint experimental de generacion de texto publicado por el usuario abooka8 en Hugging Face, construido sobre el backbone congelado Qwen/Qwen3-4B. El modelo mantiene intacto el transformer de Qwen3 (4.076.154.956 parametros en un unico `model.safetensors`) y anade, mediante codigo de Transformers personalizado en `modeling_iter5.py`, una serie de adaptadores de bucle, un sidecar de recall, cabezas aritmeticas y, como novedad de la version 2.5, un planificador semantico neuronal (`Planner25`) junto a un banco de adaptadores Python congelado.

El problema que aborda es la ejecucion exacta de operaciones aritmeticas y de reglas sobre problemas expresados en lenguaje natural: en lugar de dejar que el modelo genere la respuesta libremente, el planificador predice una secuencia de operaciones (suma, resta, multiplicacion, division, comparaciones, etc.) que se ejecuta de forma determinista con `fractions.Fraction` y se inyecta en los logits durante la decodificacion. Esto permite obtener coincidencias exactas y terminacion con EOS en conjuntos de evaluacion propios del autor, donde el Qwen3-4B sin ajustar obtiene cero bajo ese protocolo estricto.

Es relevante ahora porque muestra una via hibrida poco comun: combinar un LLM de 4B con modulos ejecutores simbolicos y adaptadores condicionales (activados cuando el prompt comienza con lineas de codigo Python) para logar fiabilidad aritmetica sin reentrenar el backbone. Se trata de un artefacto experimental, sin descargas ni likes en el Hub, con fecha de creacion 2026-12-31.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (8 bloques pre + 24 core repetidos dos veces + 4 post) con adaptadores de bucle rank-32, sidecar de recall, cabezas aritmeticas y planificador semantico `Planner25` |
| Parametros totales | 4.076.154.956 |
| Parametros activos | No disponible (no es un MoE; usa vistas de parametros no mutantes para el banco de adaptadores Python) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo indica FP16 para inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) con codigo personalizado en `modeling_iter5.py` |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3-4B, que permanece congelado. Sobre el se montan varias piezas entrenadas: 8 bloques pre, 24 bloques core aplicados dos veces y 4 bloques post de Qwen3 con adaptadores de bucle de rango 32; un sidecar de recall con 16 cabezas y 8 KV; una cabeza de traza sobre un vocabulario de 35 tokens; cabezas semanticas (intencion, relativo, operando, columna, carry, fusion); y un router con tres puertas. La version 2.5 incorpora un planificador semantico `Planner25` de 2.546.358 parametros: un transformer de 3 bloques y dimension 128 que lee los embeddings de tokens de la pregunta con los numeros sustituidos por un placeholder comun (`0`) y predice una de 19 acciones (`LOAD`, `ADD`, `SUB`, `MUL`, `DIV`, `RSUB`, `RDIV`, `AVG`, `HALF`, `DOUBLE`, `LT`, `GT`, `LE`, `GE`, `EQ`, `NE`, `NONE`, `IGNORE`). Tres cabezas con semillas independientes votan por softmax promediado y el plan solo se acepta si la confianza minima por posicion es igual o superior a 0,75 y no aparece `NONE`.

El programa aceptado se ejecuta exactamente con `fractions.Fraction` de Python (las comparaciones eligen una de las dos operaciones siguientes), y el ejecutor escribe la respuesta exacta en los logits durante la decodificacion, de modo que la generacion sigue la respuesta calculada y termina con EOS. Se añade un banco de adaptadores Python de 18.960.865 parametros: cuando el prompt empieza con lineas de codigo (`def`, `class`, `import`, `from ... import`), se sustituye mediante una vista no mutante el conjunto de parametros congelado entrenado para codigo en v2.3 (paso 1800); en caso contrario se usan los pesos de v2.5. Sobre v2.4 hereda un ejecutor exacto de reglas basado en la tabla aprendida de transiciones de digitos `Cell24` (MLP 39→192→192→20 compilado en una tabla de 9·10·10·10), aritmetica binaria y fracciones, y un lenguaje restringido de registros decimales (`x = (a op b) % 10`, `**`, `print`, `if/else` indentado de un nivel y preguntas sobre "before/after/first/last/Nth value"). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat de Qwen3 (`apply_chat_template`, con `enable_thinking=False` en el ejemplo de la model card).
- Razonamiento aritmetico exacto sobre problemas verbales: sumas, restas, multiplicaciones, divisiones, fracciones, promedios, doblado y comparaciones, ejecutadas de forma determinista con `fractions.Fraction`.
- Ejecucion de reglas condicionales: expresiones "si el numero es menor que X, suma Y, si no resta Z", con ramificacion de un nivel.
- Generacion de codigo Python evaluada en HumanEval (164/164 segun la model card, identico a v2.3 mediante el banco de adaptadores Python).
- Soporte de un lenguaje de registro decimal restringido con `print` y preguntas sobre el primer, ultimo o N-esimo valor.
- Capacidad de traza mediante una cabeza sobre vocabulario de 35 tokens.
- No se documentan tool calling, function calling, agentes, vision, audio ni capacidades multilingues explicitas en la informacion disponible.

## Casos de uso

- Resolucion exacta de problemas aritmeticos en lenguaje natural: el planificador `Planner25` traduce la pregunta a un programa de operaciones y el ejecutor lo resuelve con `fractions.Fraction`, por lo que una consulta como "un panel marca 31; si es menor que 15 suma 7, si no resta 7; multiplica el resultado por 4" devuelve el numero exacto en lugar de una tokenizacion libre.
- Automatizacion de calculos en asistentes conversacionales: al inyectar la respuesta calculada en los logits y forzar EOS, el modelo encaja en flujos donde se necesita un numero final limpio y con terminacion controlada, sin barrido de tokens posteriores.
- Asistencia en completado de codigo Python: el banco de adaptadores Python activa parametros entrenados especificamente para codigo cuando el prompt empieza por lineas como `def`, `class` o `import`, lo que permite usarlo en tareas de autocompletado o generacion de funciones evaluadas en HumanEval.
- Evaluacion de tecnicas de ejecucion simbolica sobre LLM: sirve como banco de pruebas para investigadores que quieran replicar el protocolo del autor (decodificacion greedy, sin cache KV, un unico prompt sin padding, `max_new_tokens=24`) y comparar con el Qwen3-4B base.
- Procesamiento de problemas de inventario, tiempo y fracciones: la model card reporta 16/16 en format, fraction, branch, time y prose en el conjunto Fresh 96, lo que lo hace util en pipelines de ejercicios numericos estructurados.
- Deteccion de distractores y cadenas de comparacion: el conjunto de evaluacion incluye control de planes numericos espurios (0 de 32 activaciones) y distractor (24/24 en el conjunto Paired), por lo que resulta adecuado para tareas de filtrado de informacion irrelevante antes de calcular.

## Benchmarks y rendimiento

Datos publicados en la model card, correspondientes al protocolo del proyecto (decodificacion greedy, sin cache KV, un prompt sin padding, `max_new_tokens` 24 para conjuntos emparejados y nuevos).

| Conjunto | Qwen3-4B | ITER-5 v2.4 | ITER-5 v2.5 |
|---|---:|---:|---:|
| Fresh 96 (6 tipos x 16), coincidencia exacta + EOS | 0 | 66 | 89 |
| Paired paraphrase 144 (salida exacta) | 0 | 40 | 132 |
| Paired: programa predicho exacto | — | — | 138 |
| Paired: programa aceptado (respuesta producida) | — | — | 126 |
| Controls 32 — planes numericos espurios | — | — | 0 |
| Unsupported 400 — activaciones de ejecutor/traza | — | — | 0 (puerta maxima 0,0016) |
| Sealed controls 240 — activaciones | — | — | 0 |

Desglose de Fresh por tipo (v2.5): format 16/16, fraction 16/16, branch 16/16, time 16/16, prose 16/16, word_fraction 9/16. Desglose de Paired por grupo (v2.5, sobre 24 por grupo): order 22, liquid 24, condition 24, inventory 24, reverse 14, distractor 24.

| Tarea | Preguntas | Qwen3-4B | ITER-5 v2.4 | ITER-5 v2.5 |
|---|---:|---:|---:|---:|
| Probe (diagnostico del proyecto) | 426 | 175 | 424 | 426 |
| Competing chains (finalpair) | 960 | 481 | 933 | 933 |
| Algo-672 (generacion) | 672 | 226 | 590 | 590 |
| Sealed800 (tareas objetivo) | 560 | 118 | 499 | 499 |
| Transfer-240 | 240 | 19 | 240 | 240 |

La model card señala que Qwen3-4B no termina con EOS en los prompts estrictos de Fresh y Paired, motivo por el que obtiene 0; cuando su salida larga se puntua numericamente (320 tokens, ultimo numero) alcanza 132/133 en Paired frente a 132/144 de v2.5 y 23/23 frente a 25/32 en el subconjunto Fresh chat, mientras v2.4 obtiene 40/144 y 2/32. Los datos de Multi-hop aparecen truncados en la model card citada, por lo que no se recogen.

## Requisitos de hardware

- VRAM estimada: los pesos completos suman 4.076.154.956 parametros y el repo ocupa 8,2 GB; en FP16 la inferencia requiere aproximadamente 8 GB de VRAM mas el material extra de los modulos personalizados, por lo que una GPU de 16 GB deja margen amplio.
- GPUs recomendadas: la model card indica que el desarrollo y la evaluacion se hicieron en NVIDIA Tesla V100 (y tres V100 para la ejecucion de la version local); una A100 40/80 GB, H100 o RTX 4090 resultan sobredimensionadas pero compatibles.
- Compatibilidad con GPU de consumo: con 8 GB de pesos en FP16 cabe en RTX 4080/4090 y, con margen ajustado, en GPUs de 12 GB; no se publican datos de cuantizacion.
- Despliegue: el modelo requiere `trust_remote_code=True` en Transformers y funciona con `torch.float16`. La model card indica que no soporta inputs con padding ni decodificacion con cache; debe usarse un unico prompt sin padding y `use_cache=False`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: Python 3.12, PyTorch 2.14.1+cu126 y Transformers 5.27.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Rendimiento en el protocolo del autor | Disponibilidad |
|---|---|---|---|---|---|
| ITER-5-Qwen3-4B-Unified-v2.5 | 4.076.154.956 | No disponible | apache-2.0 | Fresh 89/96, Paired 132/144 | Hugging Face, 0 descargas |
| Qwen3-4B (modelo base) | No disponible en la informacion | No disponible | No disponible en la informacion | Fresh 0/96, Paired 0/144 bajo el protocolo estricto | Base de referencia, backbone congelado |
| ITER-5 v2.4 | No disponible | No disponible | apache-2.0 (misma linea) | Fresh 66/96, Paired 40/144 | Version anterior de la misma linea |

No se dispone de informacion sobre otros modelos comparables fuera de los reportados en la model card (Qwen3-4B y versiones anteriores de ITER-5).

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el editor del Hub, creado y actualizado el 2026-12-31; no ha sido validado por terceros.
- Codigo personalizado: es obligatorio `trust_remote_code=True`; la model card recomienda revisar `modeling_iter5.py` antes de habilitarlo.
- No soporta inputs con padding ni decodificacion con cache KV; toda la generacion debe hacerse con `use_cache=False` y un unico prompt sin padding, lo que limita el rendimiento en produccion.
- Alcance funcional restringido: el ejecutor exacto cubre aritmetica binaria, fracciones y un lenguaje de registros decimales limitado, con condicionales de un solo nivel; no es un sustituto general de capacidades de razonamiento.
- Riesgo de alucinacion reducido solo cuando el planificador acepta un programa (confianza minima mayor o igual a 0,75 y sin `NONE`); fuera de ese dominio, la generacion vuelve al comportamiento del backbone Qwen3-4B.
- El banco de adaptadores Python se activa de forma heuristica por el inicio del prompt (`def`, `class`, `import`, `from ... import`); prompts mixtos o mal formados pueden no disparar el viewer de parametros correcto.
- Idiomas soportados no declarados; la model card incluye un ejemplo en ruso, pero no se documenta cobertura multilingue.
- Longitud de contexto desconocida: no se puede garantizar el manejo de entradas largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0: no se enumeran restricciones adicionales para uso comercial en la model card, pero el estado experimental y la dependencia de codigo remoto desaconsejan su uso directo en produccion sin auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ITER-5-Qwen3-4B-Unified-v2.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
