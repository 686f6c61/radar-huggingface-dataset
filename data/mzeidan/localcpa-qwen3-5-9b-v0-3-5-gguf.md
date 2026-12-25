# mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF

## Resumen

LocalCPA-Qwen3.5-9B-v0.3.5 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario mzeidan, especializado en contabilidad, cierre contable de pequenas empresas, planificacion fiscal federal estadounidense, GAAP, GASB y Single Audit. Su proposito es actuar como asistente offline integrado con LocalCPA, un conjunto de herramientas deterministas de contabilidad y planificacion fiscal basadas en aritmetica `Decimal` y centavos enteros.

El modelo se distribuye como artefacto cuantizado en formato GGUF bajo una receta mixta denominada `UD-Tacita-v3`, con 5,28 GiB de tamano, disenada para ejecutarse en Macs Apple Silicon de 16 GB, GPUs de 8 GB o superiores y equipos Windows/Linux con 16 GB de RAM. La version v0.3.5 incorpora entrenamiento on-policy con `Dr. GRPO` (con `DAPO`, `IcePop` y ancla KL frente a v0.3.4) en bfloat16 sobre las 32 capas del decoder hibrido.

Su relevancia actual radica en la combinacion de licencia Apache-2.0, ejecucion completamente local (lo que permite flujos conformes con `IRC § 7216` al no enviar datos fiscales a la nube) y soporte nativo de tool calling con verificadores XML propios de Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 32 capas de decoder (Gated-DeltaNet + atencion completa) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 16.384 tokens recomendados en el ejemplo de `llama-server` (`--ctx-size 16384`); no se indica la longitud maxima nativa del base |
| Tipos de cuantizacion | GGUF mixto `UD-Tacita-v3`: `Q8_0` (`attn_v/output`, `blk.0.ssm_out`), `Q6_K` (`blk.1..15.ssm_out`, `blk.0..15.attn_qkv_gate`, `blk.0/31.ffn_down`, `output.weight`), `Q5_K` (`blk.16..31.ssm_out`), `Q4_K-SeqGPTQ` en el bloque mayoritario |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto cuantizado; receta de cuantizacion derivada de GPTQ/secuencial GPTQ) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B: un transformer hibrido de 32 capas que combina Gated-DeltaNet con atencion completa. El ajuste fino de esta version se realizo en bfloat16 sobre las 32 capas usando un esquema de RL on-policy multi-turno con `Dr. GRPO` (variante de GRPO con `DAPO`, `IcePop` y ancla KL `k3` frente al checkpoint v0.3.4). La supervision utiliza verificadores de herramientas nativos de Qwen3.5-XML (`<function=...><parameter=...>`) y prefijos de razonamiento (etiquetas think) con perdida enmascarada (loss-masked), lo que segun el autor evita truncamientos de cadena de pensamiento y reduce en un 29 % la latencia end-to-end en el conjunto `HandsOn-8` (55,5 s frente a 78,2 s en v0.3.4).

La receta de cuantizacion `UD-Tacita-v3` combina pesado por sensibilidad Fisher sobre bifurcaciones de trayectoria contrastivas (`FisherQuant` Top-Fork) con `SeqGPTQ-d10` de 32 bloques y cabeza V exacta, promoviendo `blk.0.ssm_out.weight` a `Q8_0` y manteniendo un piso de proteccion en `Q6_K` para las capas Gated-DeltaNet (`blk.0..15.attn_qkv_gate`). El autor indica que el entrenamiento se realizo sobre un conjunto mixto de tareas contables y de cumplimiento, aunque no se detalla el numero total de tokens ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multirrotno orientada a contabilidad y fiscalidad.
- Razonamiento contable: cierre contable de pequenas empresas, conciliaciones, clasificacion contable y revision de asientos.
- Cumplimiento normativo estadounidense: GAAP, GASB, Single Audit e `IRC § 7216` (confidencialidad de informacion fiscal).
- Planificacion fiscal federal: herramientas de estimacion, formulario 1040, eleccion S-Corp y calculo de penalizaciones del formulario 2210.
- Tool calling nativo con verificadores XML propios de Qwen3.5 (`<function=...><parameter=...>`).
- Flujos multi-paso (agenticos) con preservacion de razonamiento entre turnos y retorno de `reasoning_content`.
- Modo sin razonamiento (`/no_think`) para tareas rapidas como conversion de voz transcrita a divisiones (`VoiceToSplit`).
- Capacidad de reconocer cuando falta informacion (`NEEDS_FACTS`) y de generar chasers para solicitar datos.
- Identificacion y correccion de esquema contable (schema / COA).

## Casos de uso

- Cierre contable de pequena empresa: el modelo ejecuta secuencias multi-paso para cerrar libros y conciliar cuentas, apoyandose en las herramientas deterministas de LocalCPA para la aritmetica exacta y reservando la parte de texto al modelo.
- Planificacion fiscal federal: con un contexto de 16.384 tokens y soporte de tool calling puede orquestar llamadas a formularios 1040, 2210 o escenarios S-Corp, manteniendo el razonamiento fiscal dentro del dispositivo local.
- Cumplimiento de `IRC § 7216`: al ejecutarse integramente en local sobre Apple Silicon o GPU de 8 GB, no es necesario enviar datos fiscales a servicios en la nube, lo que facilita cumplir las restricciones de divulgacion del codigo fiscal.
- Revision de Single Audit y GASB: el ajuste se ha entrenado sobre herramientas de auditoria y normas gubernamentales, lo que permite asistir en la revision de encargos de Single Audit y comprobar referencias a GASB.
- Asistente de practicas contables en escritorio: puede generar borradores de escritura contable (write-up), listas de solicitud de datos al cliente (chasers) y detectar campos faltantes antes de hacer asientos.
- Conversion de dictado a divisiones (`VoiceToSplit`): en modo `/no_think` convierte transcripciones de voz, incluso con autocorrecciones auditivas, en divisiones contables.
- Flujos de atencion al cliente contable en escritorio: el modelo puede gestionar conversaciones multirrotno con 16.384 tokens de contexto, preservando el razonamiento entre llamadas a herramientas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion de 7 suites, 214 items, con `--reasoning-budget 512` y sin fuga de benchmark):

| Suite | LocalCPA-8B-v0.2 (5,09 GB) | LocalCPA-9B-v0.3.4 (5,28 GiB) | LocalCPA-9B-v0.3.5 (5,28 GiB) |
|---|---:|---:|---:|
| HandsOn-8 (cierre multi-paso, splits, chasers, rechazos) | 5/8 (62,5 %) | 8/8 (78,2 s) | 8/8 (100,0 %, 55,5 s) |
| Red-Team-30 (syeophancy adversarial y trampas entre normas; estricto / nucleo) | 12/30 | 27/30 / 27/30 | 27/30 (90,0 %) / 30/30 (100,0 % nucleo) |
| calc_ab_100 (10 suites de herramientas GAAP / GASB / IRS / Single Audit) | 100/100 | 100/100 | 100/100 (100,0 %) |
| TaxBench-24 (zero-shot, planificacion fiscal federal) | 13/24 (54,2 %) | 21/24 (87,5 %) | 21/24 (87,5 %; 6/6 1040, 4/4 S-Corp, 3/3 2210) |
| AccountantLife-30 (write-up, chasers, schema, COA) | — | 24-25/30 | 24/30 (6/6 schema y NEEDS_FACTS; 5/6 chasers) |
| SMB Write-Up (cola de revision con cuadre exacto $0,00; estricto / aceptable) | 8/10 (10/10) | 8/10 (10/10) | 8/10 (10/10 aceptable) |
| VoiceToSplit-12 (/no_think, autocorrecciones de ASR a divisiones) | — | 9/12 (75,0 %) | 10/12 (83,3 %) |
| Total 214 items (estricto / nucleo + aceptable) | — | 197-198/214 / 199-200/214 | 198/214 (92,52 %) / 203/214 (94,86 %) |

No se han publicado resultados de benchmarks externos estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,28 GiB en el artefacto cuantizado `UD-Tacita-v3`; sumando overhead de contexto (16.384 tokens) y estado KV, el autor apunta a Macs Apple Silicon de 16 GB y equipos con GPU de 8 GB o superiores y 16 GB de RAM.
- GPU recomendadas: no se especifican modelos concretos; por el tamano del quant (5,28 GiB) es viable en GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, con 8 GB o mas de VRAM (por ejemplo, tarjetas de 8 GB o superiores con cuantizacion Q4_K-SeqGPTQ).
- Opciones de despliegue: `llama.cpp` (`llama-server` con `-ngl 999 -fa on --jinja --reasoning-format deepseek-legacy --reasoning-budget 512`), Ollama (`hf.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF:UD-Tacita-SeqGPTQ-d10`); no se mencionan vLLM ni TGI para este artefacto GGUF especifico.
- Latencia y throughput estimados: el autor reporta 55,5 s end-to-end en el conjunto `HandsOn-8` (frente a 78,2 s en v0.3.4), un 29 % mas rapido; no se dan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-9B-v0.3.5 | 8,95 B | 16.384 (recomendado) | 198/214 estricto / 203/214 aceptable en el banco del autor | Apache-2.0 | GGUF en Hugging Face (este repositorio) |
| LocalCPA-9B-v0.3.4 | No detallado (checkpoint base del intérprete de la comparativa) | No disponible | 197-198/214 / 199-200/214 | Apache-2.0 (heredada del base) | No disponible en la informacion proporcionada |
| LocalCPA-8B-v0.2 | No detallado | No disponible | 5/8 en HandsOn-8, 12/30 en Red-Team-30, 13/24 en TaxBench-24 | No disponible | No disponible |
| Qwen/Qwen3.5-9B (base) | 9 B (clase por nombre) | No disponible | No se reportan benchmarks comparativos en la informacion disponible | No disponible | Hugging Face |

No se dispone de comparativas frente a otros modelos contables o fiscales ajustados de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado como asistente offline complementario a herramientas deterministas de LocalCPA; no sustituye software profesional de declaracion fiscal (Drake, Lacerte, ProConnect, UltraTax) ni el juicio de un CPA.
- El autor recomienda revisar los borradores de asientos antes de contabilizarlos; pueden existir errores en la aritmetica si el modelo no usa las herramientas deterministas.
- Riesgo de alucinacion en normativa fiscal y contable; en `TaxBench-24` obtiene 21/24 (87,5 %), por lo que un 12,5 % de respuestas no son correctas.
- Sesgos y errores conocidos: el entrenamiento se limita a ingles y a normativa estadounidense (IRS, GAAP, GASB, Single Audit); no sirve para otros marcos regulatorios ni idiomas.
- Limitacion de contexto: el ejemplo de despliegue usa 16.384 tokens; no se garantiza rendimiento estable en contextos significativamente mayores.
- Las cifras de benchmark son autoreportadas por el autor y proceden de suites propias (HandsOn-8, Red-Team-30, calc_ab_100, TaxBench-24, AccountantLife-30, SMB Write-Up, VoiceToSplit-12), no de benchmarks estandarizados de terceros.
- Riesgo operativo en bucles multi-paso de herramientas: si no se reenvia el `reasoning_content` del asistente en el historial intraturno en `/v1/chat/completions`, la plantilla Jinja de Qwen3.5 puede renderizar un bloque think vacio y degradar el comportamiento.
- Licencia Apache-2.0 permite uso comercial; sin embargo, la conformidad con `IRC § 7216` depende de que el despliegue sea efectivamente local y de las salvaguardas del sistema anfitrion, no solo del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.5-GGUF
- Repositorio LocalCPA: https://github.com/mozap01/localcpa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
