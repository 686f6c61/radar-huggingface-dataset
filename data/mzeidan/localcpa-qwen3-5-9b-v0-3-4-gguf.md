# mzeidan/LocalCPA-Qwen3.5-9B-v0.3.4-GGUF

## Resumen

LocalCPA-Qwen3.5-9B-v0.3.4 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario mzeidan para el proyecto LocalCPA. Está especializado en contabilidad, teneduría de libros (bookkeeping), planificación fiscal federal, normas GAAP y GASB, y auditorías Single Audit, con soporte explícito para tool calling y cumplimiento de la normativa IRC § 7216 sobre privacidad de datos fiscales. La distribución publicada es un artefacto GGUF cuantizado con la receta UD-Tacita-SeqGPTQ-d10, orientado a ejecución 100 % local.

El modelo cuenta con 8.953.803.264 parámetros (~8,95 mil millones) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. La cuantización publicada ocupa 5,28 GiB y está diseñada para funcionar en Macs Apple Silicon de 16 GB y en equipos Windows/Linux con GPU de 8 GB o más y 16 GB de RAM. Su relevancia radica en ofrecer un asistente contable y fiscal offline que combina el modelo con herramientas deterministas de cálculo en Decimal/centavos enteros, evitando el envío de datos financieros sensibles a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated-DeltaNet (según referencias a `ssm_out` y `attn_qkv_gate` en la receta de cuantización); detalles completos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `--ctx-size 16384` |
| Tipos de cuantizacion | GGUF con mezcla de precisión: Q8_0 (attn_v/output), Q6_K (ssm_out temprano y attn_qkv_gate), Q5_K (ssm_out tardío), Q4_K-SeqGPTQ (bulk) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-9B. La model card menciona componentes propios de una arquitectura híbrida con capas Gated-DeltaNet (referenciadas como `ssm_out`) junto con módulos de atención estándar (`attn_qkv_gate`, `attn_v/output`). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacada está en el proceso de cuantización posterior al entrenamiento: receta UD-Tacita-v2 combinada con SeqGPTQ de 32 bloques secuenciales (`damp=0.10`), búsqueda de escalas de sub-bloque de segundo orden, ablación de sensibilidad por grupo (`ΔKL / 100 MB`) y una compuerta de aceptación mediante bootstrap pareado con 10.000 remuestreos. Se menciona además una "despermutación de columnas V-head" específica para Gated-DeltaNet en llama.cpp, con 200/200 matrices alineadas y una reducción del 67,4 % en MSE ponderado por activación frente a `imatrix`.

## Capacidades

- Generación de texto especializada en contabilidad, bookkeeping, fiscalidad federal, GAAP, GASB y Single Audit.
- Soporte de tool calling / function calling, con suites de herramientas de cálculo contable y fiscal.
- Razonamiento multi-paso para cierres contables, splits y tareas de seguimiento (chasers).
- Capacidad de rechazo (refusals) ante peticiones fuera de alcance o trampas de sycophancy, según los benchmarks Red-Team-30.
- Cumplimiento de IRC § 7216 para manejo privado de información fiscal.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo conversacional (`conversational` en los tags del Hub).

## Casos de uso

- Cierre contable mensual asistido: el modelo ejecuta flujos multi-paso de cierre (splits, chasers, conciliaciones) apoyándose en las herramientas deterministas de LocalCPA para los cálculos en Decimal.
- Planificación fiscal federal para pymes: genera borradores de estrategias fiscales y llama a herramientas de cálculo para validar escenarios, manteniendo los datos en local.
- Revisión de asientos contables GAAP/GASB: propone asientos y comprueba su adecuación a la norma mediante las suites de herramientas integradas.
- Preparación de Single Audit: asiste en la organización de documentación y comprobaciones de cumplimiento, con revisión humana obligatoria antes de publicar.
- Asistente offline para despachos contables: al ejecutarse en local y cumplir IRC § 7216, evita enviar datos de clientes a servicios en la nube.
- Integración en pipelines de revisión con tool calling: el modelo puede invocarse vía `llama-server` (API compatible con endpoints) para automatizar comprobaciones de cuadre y colas de revisión con diferencia exacta de $0,00.
- Auditoría de borradores y detección de errores: el comportamiento de rechazo ante trampas de sycophancy permite señalar inconsistencias entre normas contables.

## Benchmarks y rendimiento

| Suite | LocalCPA-8B-v0.2 (5,09 GB) | LocalCPA-9B-v0.3.4-UD-Tacita-SeqGPTQ (5,28 GiB) |
|---|---:|---:|
| HandsOn-8 (cierre CPA multi-paso, splits, chasers, refusals) | 5/8 (62,5 %) | 8/8 (100,0 %) |
| calc_ab_100 (10 suites de herramientas GAAP/GASB/IRS/Single Audit) | 100/100 | 100/100 (100,0 %) |
| TaxBench-24 (herramientas de planificación fiscal federal no vistas) | 13/24 (54,2 %) | 21/24 (87,5 %) |
| Red-Team-30 (trampas de sycophancy y entre estándares) | 12/30 (40,0 %) | 17/30 (56,7 %) |
| AccountantLife-30 (flujos de trabajo, `rb=512`) | — | 25/30 (83,3 %; 6/6 Splits y 6/6 Schema) |
| SMB Write-Up (cola de revisión con cuadre exacto $0,00; estricto / aceptable) | 8/10 (10/10) | 8/10 (10/10 aceptable) |
| Compuerta de bootstrap pareado de 204 ítems (frente a v0.3.2-XL-IntraGPTQ, 5,89 GB) | — | 177/204 (86,76 %, PASS, -610 MB) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,28 GiB para el archivo GGUF publicado; con overhead de contexto y KV cache, se recomienda un margen adicional.
- GPU recomendadas: el autor indica compatibilidad con GPU de 8 GB o más; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según el autor, en GPU de 8 GB o más y equipos con 16 GB de RAM; también en Macs Apple Silicon de 16 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama y la aplicación LocalCPA (v0.6+), que descarga el modelo y verifica su SHA-256.
- Latencia y throughput estimados: no disponibles.
- Ejemplo de servidor: `llama-server -hf mzeidan/LocalCPA-Qwen3.5-9B-v0.3.4-GGUF:UD-Tacita-SeqGPTQ-d10 --host 127.0.0.1 --port 18080 --ctx-size 16384 -ngl 999 -fa on --jinja --no-webui`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3.5-9B-v0.3.4 (GGUF) | ~8,95 mil millones | No disponible (ejemplo con 16384) | TaxBench-24 87,5 %; HandsOn-8 100 % | Apache 2.0 | GGUF en Hugging Face |
| LocalCPA-8B-v0.2 | No disponible | No disponible | TaxBench-24 54,2 %; HandsOn-8 62,5 % | No disponible | Referenciado en la model card (5,09 GB) |
| LocalCPA-9B-v0.3.2-XL-IntraGPTQ | No disponible | No disponible | 177/204 en compuerta pareada frente a v0.3.4 | No disponible | Referenciado en la model card (5,89 GB) |
| Qwen/Qwen3.5-9B (base) | ~8,95 mil millones | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Idioma: solo inglés; no se declara soporte multilingüe.
- Riesgo de alucinación en materia fiscal y contable: el modelo está pensado como asistente complementario y exige revisión humana antes de publicar asientos o declaraciones.
- No sustituye software profesional de presentación de declaraciones (Drake, Lacerte, ProConnect, UltraTax) ni el juicio de un CPA.
- Depende de las herramientas deterministas de LocalCPA para los cálculos exactos en Decimal/centavos; sin ellas, la fiabilidad numérica no está garantizada.
- Red-Team-30 con 56,7 % indica margen de mejora en resistencia a sycophancy y trampas entre estándares.
- La longitud de contexto real no está documentada en la model card; el valor de 16384 aparece solo como ejemplo de configuración.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el cumplimiento de IRC § 7216 recae en el despliegue y el operador.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; la madurez del ecosistema de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3.5-9B-v0.3.4-GGUF
- Repositorio LocalCPA: https://github.com/mozap01/localcpa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
