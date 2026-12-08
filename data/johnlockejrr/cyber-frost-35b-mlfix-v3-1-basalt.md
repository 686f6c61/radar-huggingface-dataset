# johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt

## Resumen

Cyber-Frost-35B-MLfix-v3.1-Basalt es un empaquetado monofichero del modelo Cyber-Frost-35B de Blackfrost-AI, un modelo de lenguaje y vision de arquitectura MoE (mezcla de expertos) derivado de la familia Qwen4-35B-A3B, al que se le ha fusionado el adaptador Multilingual Fix v3.1 de LPFchan sobre la matriz de salida (`lm_head.weight`). El resultado se distribuye como un unico archivo de 34,4 GB (32,0 GiB) en formato propietario `.basalt`, pensado para el motor de inferencia local Basalt sobre GPUs NVIDIA Blackwell (sm_120), con API compatible con OpenAI y Anthropic.

El modelo resuelve dos problemas concretos: por un lado, ofrece una via de despliegue local de un MoE de 35B parametros totales con cuantizacion NVFP4 en expertos, int8 en proyecciones densas y cabezal de salida, y FP8 en las filas de hiperconexion; por otro, corrige las fugas de caracteres chinos simplificados (Hanzi), las mezclas de alfabetos y las filtraciones de palabras en ingles en respuestas en mas de 60 idiomas, un problema tipico de los modelos Qwen en lenguas no chinas ni inglesas.

Es relevante ahora porque incluye el drafter especulativo propio del modelo (MTP actualizado por Alibaba el 7 de diciembre de 2026) y el drafter DFlash 2 de Blackfrost, ambos empaquetados en el mismo archivo, lo que permite decodificacion especulativa verificada sin perdida de calidad bit a bit en modo greedy. El contexto maximo alcanza 1.048.576 tokens y el modelo procesa imagenes de hasta 16.384 tokens fusionados y video de hasta 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen4-35B-A3B, con vision tower y drafter MTP/DFlash 2 |
| Parametros totales | 35B (aproximado por el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 en expertos, int8 en proyecciones densas y cabezal de salida, FP8 en filas de hiperconexion, IQ4_NL en tabla n-gram, drafter cuantizado (Q8_0 + BF16) |
| Idiomas soportados | en, ko, ja, zh, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 declarados; el adaptador trabaja sobre 60+) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo unico propietario del motor Basalt); repo de 34,4 GB |

## Arquitectura y entrenamiento

El modelo base es Cyber-Frost-35B, un MoE de la familia Qwen4-35B-A3B con torre de vision para tareas image-text-to-text. Sobre ese checkpoint BF16, que ya incorporaba la actualizacion oficial de pesos MTP de Alibaba del 7 de diciembre de 2026 (commit `e45bb95`, con los 31 tensores `mtp.*` reemplazados), se fusiono el adaptador LoRA Multilingual Fix v3.1 de rango 37 (alpha 37, escala 1.0) exclusivamente sobre `lm_head.weight` mediante `merge_lora_lmhead.py`. Solo se reescribio el shard que contiene ese tensor (`model-00032-of-00033.safetensors`); el resto de tensores permanecio identico bit a bit. El adaptador tiene SHA-256 `a263b723a09e4ba559f1a23d6640fe9700d2e7fb02449a5ae3a8e71b05d56229`.

La conversion al formato Basalt siguio la receta de cuatro pasos para Qwen4-35B-A3B: expertos en NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` con el drafter DFlash 2, y finalmente `--one-copy`. El paquete incluye el tokenizador, el protocolo de chat `qwen4`, la torre de vision, el drafter MTP propio y el drafter DFlash 2 (754 MB en BF16 original, almacenado aqui con proyecciones fc, atencion y MLP en Q8_0 y convoluciones y selector en BF16). DFlash 2 genera bloques de 8 tokens (7 nuevos por pasada) a partir de las capas objetivo 19, 23, 27, 31 y 35. La decodificacion especulativa es verificada, de modo que la salida greedy es identica bit a bit con o sin drafting. El adaptador Multilingual Fix es training-free y no requiere datos de entrenamiento adicionales; Basalt no carga adaptadores PEFT en tiempo de ejecucion, por lo que la correccion va horneada en el archivo.

## Capacidades

- Generacion de texto y razonamiento multilingue en 18 idiomas declarados, con correccion reforzada de fugas de Hanzi, mezclas de alfabetos y filtraciones de ingles en mas de 60 lenguas.
- Comprension de imagenes (image-text-to-text) de hasta 16.384 tokens fusionados por imagen.
- Comprension de video de hasta 12.288 tokens por defecto, ampliable a 262.144 con `--video-max-tokens`.
- Razonamiento multi-paso con modo de pensamiento (se recomienda `reasoning_effort: xhigh` segun la release de Cyber-Frost).
- Decodificacion especulativa integrada con dos drafters (DFlash 2 por defecto en una tarjeta, MTP en multi-tarjeta o con `--drafter mtp`).
- Soporte de API compatible con OpenAI y Anthropic a traves del motor Basalt, lo que facilita integracion con clientes existentes.
- Procesamiento concurrente de hasta 64 peticiones simultaneas en una sola GPU Blackwell.
- Especializacion en ciberseguridad segun las etiquetas del modelo (`cybersecurity`).

## Casos de uso

- Analisis de documentos tecnicos multilingues: el modelo puede procesar manuales, RFCs o informes en cualquiera de los 18 idiomas declarados y responder en el idioma del usuario sin fugas de caracteres de otros alfabetos, gracias al Multilingual Fix fusionado.
- Revision de codigo y asistencia en desarrollo: con contexto de hasta 1.048.576 tokens puede ingerir repositorios completos o grandes diffs y razonar sobre ellos en una sola pasada.
- Analisis de capturas de pantalla y diagramas de red: la torre de vision permite interpretar imagenes de hasta 16.384 tokens fusionados, util para auditorias de configuracion o triaje de incidencias.
- Procesamiento de video de vigilancia o demos tecnicas: con hasta 262.144 tokens de video el modelo puede resumir o describir secuencias largas en tareas de documentacion o analisis forense.
- Despliegue local en estaciones de trabajo con GPU Blackwell de 16 GB: los expertos que no caben permanecen en RAM del sistema, lo que permite ejecutar un MoE de 35B en hardware consumer de gama alta sin depender de la nube.
- Servicio de atencion al cliente multilingue: la API compatible con OpenAI y Anthropic y el soporte de 64 peticiones concurrentes permiten montar un endpoint propio con contexto largo para conversaciones multi-turno.
- Tareas de ciberseguridad: clasificacion de alertas, redaccion de informes de incidentes y analisis de logs con contexto extenso, aprovechando la especializacion declarada del modelo base.

## Benchmarks y rendimiento

La model card incluye mediciones del adaptador Multilingual Fix, pero corresponden a ejecuciones del autor del adaptador sobre `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, no sobre Cyber-Frost ni sobre este paquete Basalt. Se reproducen como referencia del efecto del adaptador, no como rendimiento de este modelo.

| Medida | Stock UD-IQ3_S | + Multilingual Fix |
|---|---:|---:|
| Fugas de ingles en aleman por 1.000 palabras (v3.0) | 1,79 | 0,64 |
| Fugas de ingles en otras lenguas latinas de la UE (v3.0) | 5/13 | 0/14 |
| Palabras sueltas en ingles en texto cirilico (v3.1) | 69 | 4 |
| Empalmes de alfabetos mixtos (v3.1 cirilico/griego) | 6 | 1 |
| Terminos ingleses justificados en prompts dificiles DE/FR | — | 38/38 |
| Fugas de Hanzi en thai, tradicional TW, coreano, japones y griego | alto | 0 en esos held-outs |
| Todos los 24 grupos asiaticos · Hanzi | 48/271 | 0/269 |
| MMLU (300) | no disponible | no disponible |

No se han publicado resultados de benchmarks del modelo completo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 34,4 GB (32,0 GiB); en una tarjeta de 32 GB caben todos los expertos. En tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema, con la penalizacion de latencia correspondiente.
- GPU recomendadas: cualquier GPU NVIDIA Blackwell (sm_120) de 32 GB o 16 GB; el motor Basalt esta disenado especificamente para esta generacion.
- Cabe en GPU consumer Blackwell de 16 GB con desbordamiento a RAM; no hay soporte declarado para generaciones anteriores (Ampere, Ada) ni para otras marcas.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt`.
- Latencia y throughput: no disponibles. Se sabe que admite hasta 64 peticiones concurrentes y que la decodificacion especulativa con DFlash 2 genera bloques de 8 tokens (7 nuevos por pasada), lo que reduce el numero de pasos de decodificacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLfix-v3.1-Basalt | 35B (MoE) | 1.048.576 | Si (imagen y video) | Apache 2.0 | `.basalt` / Basalt (Blackwell) |
| Blackfrost-AI/Cyber-Frost-35B | 35B (MoE) | no disponible | Si | no disponible | safetensors BF16 |
| Qwen/Qwen4-35B-A3B | 35B (MoE, ~3B activos) | no disponible | no disponible | no disponible | safetensors |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA rango 37 | no aplica | no aplica | no disponible | PEFT |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El formato `.basalt` es propietario y solo lo carga el motor Basalt 0.7.0 o superior; no es portable a otras herramientas de inferencia.
- Requiere GPU NVIDIA Blackwell (sm_120); no funciona en generaciones anteriores ni en hardware AMD o Apple.
- En tarjetas de 16 GB parte de los expertos se ejecutan desde RAM del sistema, lo que degrada la latencia de forma significativa.
- El adaptador Multilingual Fix se valido sobre el modelo base Qwen4-35B-A3B en llama.cpp, no sobre Cyber-Frost ni sobre este paquete; su efecto en este empaquetado concreto no esta medido de forma independiente.
- Los benchmarks publicados corresponden al adaptador, no al modelo completo; no hay datos de MMLU, HumanEval ni GSM8K para este paquete.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas mas alla del modo de razonamiento.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cyber-Frost-35B y del adaptador, cuyas licencias no se detallan en la informacion disponible.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.
- La fecha de creacion (7 de diciembre de 2026) y la referencia a Qwen4 y Blackwell indican un ecosistema muy reciente; la compatibilidad futura del motor Basalt no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Cyber-Frost-35B-MLfix-v3.1-Basalt
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash 2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Adaptador Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusion del adaptador (credito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Write-up del adaptador: https://lost.plus/qwen4-lora?lang=en
- Motor Basalt: https://github.com/jesdga95/basalt
