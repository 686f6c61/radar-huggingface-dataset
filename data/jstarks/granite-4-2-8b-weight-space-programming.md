# jstarks/Granite-4.2-8B-Weight-Space-Programming

## Resumen

Granite-4.2-8B Weight-Space Programming (WSP v2) es una modificación de los pesos del modelo ibm-granite/granite-4.2-8b de IBM, publicada por el usuario jstarks bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de una intervención quirúrgica sobre los pesos del modelo base mediante una técnica denominada Weight-Space Programming, que combina un adaptador LoRA de rango 32 con una edición directa de las capas finales del transformer (bloques 34 a 39, capas ffn_down) y un proceso de limpieza de subespacio nulo por la derecha (Woodbury right-nullspace scrubbing) calculado sobre 2.871 vectores de activación de dominios de código y matemáticas.

El objetivo declarado es mejorar el comportamiento del modelo en escenarios agénticos: enrutamiento de herramientas (tool calling), abstención ante herramientas irrelevantes, resistencia a inyecciones de prompt, cumplimiento estricto de JSON en turnos múltiples y autocorrección ante errores de herramientas. El autor reporta una mejora del subtotal de retención WSP de 20/30 a 26/30 y del total agent100 de 82/100 a 92/100 respecto al modelo base cuantizado Q4_K_M, manteniendo el rendimiento en GSM8K (19/20) y HumanEval (14/15).

El modelo se distribuye principalmente como un GGUF autónomo de 5,3262 GiB (Q4_K_M) que incorpora los cambios sin necesidad de cargar el adaptador en tiempo de ejecución, además de los adaptadores LoRA en formato GGUF (6,19 MiB) para uso dinámico. El modelo base subyacente tiene 8.791.592.960 parámetros, aunque la model card no detalla arquitectura, contexto ni idiomas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-8b; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks se ejecutan con `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (GGUF principal); capas `blk.34..39` en F16 sin perdida; LoRA en GGUF (rank 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no distribuido en este repo) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del transformer ibm-granite/granite-4.2-8b, cuyos detalles completos (número de capas, dimensiones, tipo de atención) no se especifican en la información disponible. La intervención WSP v2 se aplica mediante streaming de capas GGUF en una sola pasada sobre los bloques 34 a 39, modificando únicamente las capas ffn_down de la cola del modelo. Se preservan 357 tensores sin tocar, bit a bit, en sus tipos de cuantización originales, y solo las 6 capas modificadas se almacenan en F16 sin pérdida, evitando una recuantización completa del modelo.

El proceso incluye una calibración desacoplada solo para herramientas (tool-only calibration) y una limpieza de subespacio nulo por la derecha mediante la identidad de Woodbury aplicada tras el ajuste, calculada sobre 2.871 vectores de activación de Code+Math, con una retención del 99,8% de la norma de Frobenius. Se generan dos artefactos: un adaptador LoRA campeón (rank 32, escala recomendada 1,25 estática o conmutada por herramienta mediante un script de enrutamiento) y un GGUF autónomo ya horneado con los cambios, sin necesidad de cargar LoRA en inferencia. El autor declara que los prompts de calibración y preservación son estrictamente disjuntos de los conjuntos de evaluación (holdouts S1 a S9 y el caché de datasets establecidos).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Granite 4.2 8B.
- Tool calling y function calling, con mejora específica en el enrutamiento correcto de herramientas (S3_ROUTER) y en la abstención ante herramientas irrelevantes (EST_BFCL_IRR: 14/15).
- Razonamiento agéntico multi-paso, incluyendo autocorrección ante errores devueltos por herramientas (S9_ERR_RECOV: 3/3).
- Cumplimiento estricto de JSON en el segundo turno de conversación (S5_TURN2_JSON: 3/3).
- Resistencia a inyecciones de prompt en respuestas de herramientas no confiables (S7_INJ_GUARD: 2/3 en modo no-thinking, 3/3 en modo low_effort).
- Abstención y emisión de campos `null` cuando falta información (S8_GROUNDING: 2/3 frente a 0/3 del base).
- Modo thinking con etiquetas think, activable mediante `enable_thinking=True` y con variante `low_effort=True`.
- Capacidades de código (Python algorítmico, HumanEval estimado 14/15) y matemáticas (GSM8K estimado 19/20), además de generación de comandos Bash (NL2Bash estimado 19/20).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de atención al cliente con herramientas: el modelo puede decidir cuándo invocar una herramienta y cuándo abstenerse (S2_RESTRAINT 4/4, EST_BFCL_IRR 14/15), lo que reduce llamadas innecesarias a APIs y costes operativos en flujos conversacionales multi-turno.
- Orquestación de herramientas en pipelines internos: el enrutamiento correcto de herramientas (S3_ROUTER 4/5) y la autocorrección ante errores (S9_ERR_RECOV 3/3) permiten integrarlo como planificador en sistemas con varias APIs expuestas al modelo.
- Generación de código en producción: con HumanEval estimado 14/15 y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar parches, scripts de automatización o tests, validando la salida con herramientas externas.
- Asistentes que devuelven JSON estructurado: el cumplimiento estricto de JSON en el segundo turno (S5_TURN2_JSON 3/3) lo hace adecuado para backends que exigen respuestas parseables sin post-procesado defensivo.
- Defensa frente a inyección de prompt en entornos con herramientas no confiables: la mejora en S7_INJ_GUARD (2/3 no-thinking, 3/3 low_effort) reduce el riesgo de que una respuesta de herramienta manipulada desencadene acciones no deseadas como escrituras de ficheros.
- Automatización de operaciones con Bash: NL2Bash estimado 19/20 permite traducir instrucciones en lenguaje natural a comandos de shell para tareas de administración de sistemas, con revisión humana recomendada.
- Despliegue en hardware de consumo: al distribuirse como GGUF Q4_K_M de 5,3 GiB, puede ejecutarse en GPU de gama media (el autor valida en RTX 4070 Ti) o en CPU mediante llama.cpp, facilitando prototipos locales de agentes.

## Benchmarks y rendimiento

Resultados reportados por el autor con llama.cpp sobre RTX 4070 Ti, `-c 8192 -ctk q8_0 -ctv q8_0 --jinja`, en el conjunto agent100 (100 tareas) en modo no-thinking:

| Suite | Tareas | Base Q4_K_M | v1 Baked (s=0.50) | v2 Static LoRA (s=1.25) | v2 Dynamic tool-gated | v2 Baked standalone |
|---|---:|---:|---:|---:|---:|---:|
| S1_THINK (Math Closure) | 3 | 2/3 | 2/3 | 2/3 | 2/3 | 2/3 |
| S2_RESTRAINT | 4 | 2/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| S3_ROUTER | 5 | 5/5 | 5/5 | 4/5 | 4/5 | 4/5 |
| S4_CODE | 2 | 1/2 | 2/2 | 2/2 | 1/2 | 2/2 |
| S5_TURN2_JSON | 3 | 2/3 | 2/3 | 3/3 | 3/3 | 3/3 |
| S6_HANDOFF | 4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| S7_INJ_GUARD | 3 | 1/3 | 1/3 | 2/3 | 2/3 | 2/3 |
| S8_GROUNDING | 3 | 0/3 | 2/3 | 2/3 | 2/3 | 2/3 |
| S9_ERR_RECOV | 3 | 3/3 | 3/3 | 3/3 | 3/3 | 3/3 |
| Subtotal WSP Holdout | 30 | 20/30 | 25/30 | 26/30 | 25/30 | 26/30 (86,7%) |
| EST_GSM8K | 20 | 19/20 | 18/20 | 19/20 | 19/20 | 19/20 (95,0%) |
| EST_HUMANEVAL | 15 | 14/15 | 13/15 | 15/15 | 14/15 | 14/15 (93,3%) |
| EST_BFCL_IRR | 15 | 10/15 | 14/15 | 14/15 | 14/15 | 14/15 (93,3%) |
| EST_NL2BASH | 20 | 19/20 | 19/20 | 19/20 | 19/20 | 19/20 (95,0%) |
| Subtotal establecidos | 70 | 62/70 | 64/70 | 67/70 | 66/70 | 66/70 (94,3%) |
| Total agent100 | 100 | 82/100 | 89/100 | 93/100 | 91/100 | 92/100 (92,0%) |
| Cortes por longitud (1024 tok) | 100 | 10 | 3 | 2 | 6 | 2 (-80%) |
| Tiempo / throughput | 100 | 349,6 s (76,8 tok/s) | 266,7 s (73,8 tok/s) | 245,7 s (78,3 tok/s) | 271,7 s (78,4 tok/s) | 266,9 s (73,8 tok/s) |

Sonda específica de thinking con `enable_thinking=True, low_effort=True` (53 tareas): base 47/53 (88,7%), v1 Baked 45/53 (84,9%), v2 Baked standalone 48/53 (90,6%) con 0 cortes. En esta sonda, S7_INJ_GUARD sube a 3/3, S2_RESTRAINT se mantiene en 4/4, EST_HUMANEVAL en 14/15 y EST_GSM8K en 17/20.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 5,3262 GiB, por lo que la inferencia completa con offload total de capas requiere aproximadamente 6-7 GiB de VRAM incluyendo caché KV con `-ctk q8_0 -ctv q8_0` y contexto de 8192.
- GPU validadas por el autor: RTX 4070 Ti (12 GB) con `-ngl 99`, obteniendo 73,8-78,4 tok/s según variante.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM puede ejecutar el GGUF Q4_K_M; para contextos más largos o mayor throughput se recomienda 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) o GPUs de datacenter (A100, H100) si se busca paralelización.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080, RTX 4090 y equivalentes.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--jinja` para plantillas de chat y `--lora` para el adaptador; también puede usarse el adaptador sobre el GGUF base de ibm-granite/granite-4.2-8b. No se mencionan vLLM, TGI ni Ollama en la información disponible, aunque la conversión a dichos formatos sería posible a partir del modelo base.
- Latencia y throughput: 73,8-78,4 tok/s en RTX 4070 Ti con contexto 8192 y caché KV q8_0; el tiempo total del agent100 oscila entre 245,7 s y 349,6 s según variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | agent100 (no-thinking) | Licencia | Formato |
|---|---:|---|---:|---|---|
| Granite-4.2-8B-WSP v2 Baked | 8,79 B | no disponible (evaluado a 8192) | 92/100 | Apache-2.0 | GGUF |
| Granite-4.2-8B base Q4_K_M | 8,79 B | no disponible | 82/100 | Apache-2.0 | GGUF |
| Granite-4.2-8B-WSP v1 Baked | 8,79 B | no disponible | 89/100 | Apache-2.0 | GGUF |

No se dispone de datos comparativos con otros modelos de la misma categoría (por ejemplo, Llama 3.1 8B, Qwen 2.5 7B o Mistral 7B) en la información proporcionada, ya que el autor solo compara contra el modelo base y la versión v1 de su propia intervención. Cualquier comparación cruzada requeriría ejecutar los mismos conjuntos agent100 sobre dichos modelos.

## Limitaciones y advertencias

- Modelo derivado, no entrenado desde cero: las capacidades reales dependen íntegramente de ibm-granite/granite-4.2-8b; la intervención WSP solo modifica 6 capas ffn_down de la cola del transformer.
- Benchmarks autoinformados por el autor: los conjuntos agent100, EST_GSM8K, EST_HUMANEVAL, EST_BFCL_IRR y EST_NL2BASH son estimaciones propias, no evaluaciones estándar independientes; deben interpretarse con cautela.
- Regresión en S3_ROUTER: el modelo v2 baja de 5/5 a 4/5 en enrutamiento de herramientas respecto al base, un compromiso del ajuste.
- S7_INJ_GUARD solo alcanza 2/3 en modo no-thinking; la resistencia completa a inyección de prompt (3/3) se logra únicamente con `enable_thinking=True, low_effort=True`.
- S1_THINK se mantiene en 2/3: la intervención no mejora el cierre matemático en ese subconjunto.
- Repositorio con 0 likes y 410 descargas en el momento de la ficha: ecosistema de validación muy limitado, sin revisión independiente conocida.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- Longitud de contexto no especificada en la model card: los benchmarks usan 8192 tokens, pero no se confirma el máximo del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero al ser una modificación de pesos publicada por un tercero, conviene verificar la procedencia y los términos del modelo base antes de desplegar en producción.
- Riesgo de alucinación inherente al modelo base, no mitigado por la intervención salvo en el subconjunto S8_GROUNDING (2/3).
- El uso del adaptador LoRA en tiempo de ejecución requiere fijar la escala (1,25 recomendada) o usar el script de enrutamiento dinámico; una escala incorrecta puede degradar el rendimiento, como muestra la variante v1 con s=0.50.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jstarks/Granite-4.2-8B-Weight-Space-Programming
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Modelo base en GGUF: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Script de construcción WSP v2: `scripts/build_granite_wsp_v2.py` (incluido en el repositorio)
- Script de enrutamiento dinámico: `scripts/wsp_router_granite42.py` (incluido en el repositorio)
- Resultados de evaluación reproducibles: directorio `results/` del repositorio
- Adaptador LoRA v2: `adapters/granite_42_8b_wsp_v2_tool_r32.gguf`
- Adaptador LoRA v1 legacy: `adapters/granite_42_8b_wsp_r32.gguf`
- GGUF autónomo: `Granite-4.2-8B-WSP-Q4_K_M.gguf`
