# AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw

## Resumen
DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw es una cuantizacion de 3 bits por peso (3.0 bpw) del modelo MoE DeepSeek-V4.1-Flash-1214, publicada por AdrienBrault mediante el formato propietario FITQ 1.0 (`t3` en expertos enrutados, `t4` en atencion y `exact` en capas compartidas y normalizaciones). El objetivo es reducir el peso en GPU de los ~315,4 GiB del checkpoint oficial MXFP4/FP8 a 201,87 GiB, una reduccion del 36 %, preservando la fidelidad de distribucion del modelo original.

La relevancia practica es que permite servir el modelo en configuraciones de GPU mas modestas (3x80 GB, 4x64-80 GB u 8x32 GB con Engram en RAM de host) sin requerir los shards MXFP4 oficiales, ya que el repositorio es autocontenido con un unico `model.fitq`. La evaluacion held-out sobre 52.259 tokens reporta una KL forward media de 0,013428 nats/tok, un acuerdo top-1 del 96,57 % y un incremento de perplejidad del 0,16 % respecto al modelo oficial.

El modelo base pertenece a la familia DeepSeek (arquitectura MoE) y la cuantizacion hereda la licencia MIT del checkpoint original. El repositorio ocupa 472,17 GB en disco y esta etiquetado como `text-generation` y `conversational`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun tags `moe` y `deepseek_v41` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 `t3` (3.0 bpw) en expertos enrutados, `t4` en atencion, `exact` en compartidas y normas |
| Idiomas soportados | no disponible (la evaluacion incluye un dominio `multilingual`) |
| Licencia | MIT |
| Formato de pesos | `model.fitq` (formato propietario FITQ 1.0, autocontenido) |
| Tamano en disco | 472,17 GB (439,75 GiB) |
| Peso en GPU (texto) | 201,87 GiB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 8108c1f4) |
| Descargas / likes | 165 / 2 |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de la familia DeepSeek-V4.1, cuyos expertos enrutados se cuantizan aqui con el esquema FITQ 1.0 en precision `t3` (3.0 bits por peso). Las capas de atencion se mantienen en `t4`, y las capas compartidas, normas y cabezas se conservan en precision exacta, de modo que la degradacion se concentra en los expertos. El checkpoint es autocontenido: no requiere los shards MXFP4/FP8 oficiales ni un segundo repositorio. La evaluacion usa activaciones A8 rotadas para medir la fidelidad frente al checkpoint oficial.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La cuantizacion incluye verificacion de integridad (`fitq verify --write-sha256`): 48.660 hashes de payload, 919.902.402 escalas FP16 finitas, 0 expertos muertos, 0 re-ejecuciones por truncamiento y 0 discrepancias puntuales.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas: el dominio `stem` obtiene KL 0,00459 y top-1 97,44 %; `stem_math` alcanza top-1 97,99 %.
- Generacion y edicion de codigo: `code_gen` top-1 98,59 %, `code_edit` top-1 99,06 %.
- Tool calling y function calling: subdominios `tools_single`, `tools_parallel`, `tools_multistep` y `tools_nocall` evaluados, con top-1 entre 94,95 % y 98,95 %.
- Razonamiento agente multi-paso: dominio `agentic` con KL 0,00850 y top-1 96,69 %.
- Salida estructurada: `json_schema` top-1 99,60 % y `sql_tables` top-1 99,09 %.
- Capacidades multilingues: dominio `multilingual` evaluado con top-1 94,27 % (el listado de idiomas no esta disponible).
- Modo de razonamiento extendido (etiquetas think) y vision/audio: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con buena fidelidad en el dominio `chat` (top-1 95,54 %), adecuado para despliegues con contexto conversacional prolongado.
- Generacion de codigo en produccion: con top-1 98,79 % en `code` y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revision y edicion de codigo.
- Agentes autonomos con herramientas: los subdominios `tools_parallel` y `tools_multistep` (top-1 98,95 % y 97,46 %) respaldan flujos agenticos con llamadas encadenadas.
- Extraccion y conversion de datos estructurados: `json_schema` (99,60 %) y `sql_tables` (99,09 %) permiten generar JSON validado y consultas SQL a partir de texto.
- Asistencia matematica y cientifica: `stem_math` y `stem_science` con top-1 97,99 % y 96,96 % son adecuados para tutoria y resolucion de problemas tecnicos.
- Servicio en hardware limitado: al ocupar 201,87 GiB en GPU, permite desplegar el modelo en 3x80 GB o 4x64-80 GB en lugar de requerir la configuracion oficial de ~315,4 GiB.
- Procesamiento multilingue: el dominio `multilingual` (top-1 94,27 %) soporta tareas de traduccion y chat en varios idiomas, aunque el listado exacto no esta disponible.

## Benchmarks y rendimiento
Los datos disponibles son de fidelidad de cuantizacion frente al checkpoint oficial, no benchmarks estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica | FITQ t3 (este repo) | Oficial 1214 (referencia) |
|---|---:|---:|
| Peso en GPU | 201,87 GiB | ~315,4 GiB |
| KL forward media | 0,013428 | 0,0000 |
| KL forward macro | 0,010685 | 0,0000 |
| KL reverse | 0,013713 | 0,0000 |
| Acuerdo top-1 | 96,57 % | 100,00 % |
| Acuerdo top-5 | 99,95 % | 100,00 % |
| Flips alta confianza (p>=0,90) | 0,0096 % (3/31.235) | 0,0000 % |
| Perplejidad | 2,554 (+0,16 %) | 2,549 |

Desglose por dominio (KL media / top-1 / flips HC):

| Dominio | KL media | Top-1 | Flips HC |
|---|---:|---:|---:|
| code | 0,00370 | 98,79 % | 0 |
| stem | 0,00459 | 97,44 % | 0 |
| agentic | 0,00850 | 96,69 % | 0 |
| structured | 0,01233 | 98,38 % | 2 |
| chat | 0,01901 | 95,54 % | 1 |
| multilingual | 0,02525 | 94,27 % | 0 |

## Requisitos de hardware
- VRAM estimada: 201,87 GiB para los pesos de texto en GPU; con Engram en RAM de host puede ejecutarse en 8x32 GB.
- Configuraciones soportadas: 3x80 GB, 4x64-80 GB u 8x32 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, CMP 170HX (receta de 4x CMP 170HX publicada por el autor).
- No cabe en GPU de consumo individual (RTX 4090 con 24 GB no es suficiente para los pesos completos).
- Opciones de despliegue: el formato `model.fitq` es propietario; no se indica soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La configuracion hibrida `10-split` en 3x80 + 1x64 GiB reporta 4,59M tokens de KV en GPU frente a 3,17M de la variante `17 MXFP4`.

## Comparativa con modelos similares

| Modelo | Formato | Peso GPU | KL media | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| Oficial DeepSeek-V4.1-Flash-1214 | MXFP4 + FP8 | ~315,4 GiB | 0,0000 | 100,00 % | MIT |
| FITQ t3 (este repo) | FITQ 1.0 | 201,87 GiB | 0,013428 | 96,57 % | MIT |
| Hibrido 10-split | MXFP4 + FITQ t3 | 238,32 GiB | 0,009739 | 97,05 % | MIT |
| Hibrido 17 | MXFP4 + FITQ t3 | 251,80 GiB | 0,007855 | 97,34 % | MIT |

## Limitaciones y advertencias
- La cuantizacion introduce una perdida medible: KL forward de 0,013428 y top-1 del 96,57 % frente al 100 % del oficial; el dominio `multilingual` es el mas afectado (top-1 94,27 %, KL 0,02525).
- Se registran 3 flips de alta confianza (p>=0,90) sobre 31.235 tokens, dos en `structured` (subdominio `extraction_conversion`) y uno en `chat` (`chat_general`).
- El formato `model.fitq` es propietario y no se documenta compatibilidad con motores de inferencia estandar; requiere el tooling FITQ.
- El listado de idiomas soportados no esta disponible, lo que limita evaluar cobertura linguistica real.
- No hay datos de sesgos, riesgo de alucinacion ni resultados en benchmarks estandar.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1214.
- El repositorio ocupa 472,17 GB en disco, lo que exige almacenamiento considerable.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Receta 4x CMP 170HX: https://github.com/adrienbrault/deepseek-v4.1-flash-4x-cmp170hx
