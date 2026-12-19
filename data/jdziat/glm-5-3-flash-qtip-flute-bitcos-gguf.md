# jdziat/GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF

## Resumen

GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF es una coleccion de builds GGUF cuantizados en ultra-bajo bit de GLM-5.3-Flash, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zai-org. El modelo base cuenta con 314B parametros totales (205.386.449.990 parametros segun los metadatos del Hub) y una arquitectura no podada de 288 expertos con atencion hibrida GDN/DSA. Esta ficha publica, mantenida por el usuario jdziat, ofrece cuatro variantes: FLUTE 4-bit (159.71 GiB), QTIP 2-bit con healing (99.31 GiB), BITCOS Hybrid para GPU unica de 96 GB (83.72 GiB) y una cabeza MTP de decodificacion especulativa en Q8_0 (8.62 GiB).

La relevancia de estos builds radica en que permiten ejecutar un modelo de 314B parametros en hardware mucho mas modesto que el requerido por los pesos completos (377.3 GB en el repositorio). La variante BITCOS Hybrid cabe en una unica GPU de 96 GB con 86.8 GiB de VRAM usando `-ngl 99 -fa on`, y la variante QTIP 2-bit se ejecuta en configuraciones de 128-192 GB de memoria unificada o dos GPU de 64-96 GB. Todo ello con un pipeline de post-entrenamiento que incluye SFT, RLVR con DAPO, WiSE-FT y tecnicas de healing post-cuantizacion.

Es importante destacar que estos formatos requieren un runtime especifico: el autor indica que el `llama.cpp` upstream no soporta estas cuantizaciones y que deben ejecutarse con la ultima release de Newt, un fork propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida GDN/DSA (glm-dsa), 288 expertos sin podar, con MTP |
| Parametros totales | 314B (205.386.449.990 parametros en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 16384`) |
| Tipos de cuantizacion | FLUTE 4-bit, QTIP 2-bit, BITCOS ternary, SpQR, IQ2_XXS/Q2_K, Q4_K, Q6_K, Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (multi-shard, shards < 45 GB) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura MoE sin podar de 288 expertos con atencion hibrida GDN/DSA. Los builds GGUF anaden mecanismos propios: bypass de Super-Expert (Top-8 en la variante BITCOS), KBVQ con sesgo de canal plegado, y una cabeza MTP hermana para decodificacion especulativa multi-token. La variante FLUTE4 usa 42 capas en FLUTE 4-bit mas capas densas en Q8_0; la QTIP2-Healed combina 2 capas FLUTE-4b, 40 capas QTIP-2b, SE4 y SpQR; la BITCOS Hybrid reparte 3 capas en Q4_K, 19 capas en BITCOS ternary (~1.48 bpw), 20 capas en IQ2_XXS/Q2_K, densas en Q8_0 y GDN en Q6_K.

El pipeline de entrenamiento documentado incluye: Stage 3 con SFT EP=8 y DQ-OPD/EOPD (400 pasos, perplejidad 1.6365 → 1.6255); Stage 4 con RLVR on-policy y DAPO (160 × G=8 = 1.280 rollouts, 377 aprobados = 29.45%, 76 grupos activos, 608 retenidos), seguido de DAPO de 200 pasos y WiSE-FT con alpha = 0.75; y Stage 5-Heal con 80 pasos de healing post-cuantizacion sobre 1.14B parametros densos/norm/router, recuperando el +70.81% de la brecha KL de la cuantizacion a 2 bits (0.21189 → 0.06184). La variante BITCOS Hybrid se entreno con QAT secuencial, destilacion JSD E2E sobre latentes vivos, SFT multilingue descontaminado con LoRA de healing en FP32 y RLVR DAPO verificado por ejecucion.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles y chino.
- Generacion de codigo: los benchmarks publicados se centran en tareas de programacion (LiveCodeBench v6, HumanEval, MBPP).
- Decodificacion especulativa mediante la cabeza MTP Q8_0 acoplada (`-md`), que acelera el drafting multi-token.
- Control de presupuesto de razonamiento mediante `--reasoning-budget N` (el ejemplo usa 768).
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Soporte de cuantizacion agresiva: 4-bit, 2-bit y ternary con tecnicas de healing y bypass de expertos.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- **Generacion de codigo en produccion**: la variante FLUTE4-RLVR alcanza 66.86% en LiveCodeBench v6 y 93.30% en HumanEval, por lo que es adecuada para asistentes de codigo integrados en pipelines de revision o autocompletado con verificacion posterior.
- **Despliegue en una unica GPU de 96 GB**: la variante BITCOS Hybrid ocupa 86.8 GiB con `-ngl 99 -fa on`, dejando ~9 GiB libres en una RTX PRO 6000 de 96 GB, lo que permite servir el modelo en una sola tarjeta sin sharding de red.
- **Inferencia en memoria unificada de 128-192 GB**: la variante QTIP2-Healed (99.31 GiB) encaja en equipos con memoria unificada grande o dos GPU de 64-96 GB, con calidad de 2 bits recuperada mediante healing (58.86% en LCB v6).
- **Aceleracion de inferencia con decodificacion especulativa**: acoplar la cabeza MTP Q8_0 (8.62 GiB) a FLUTE4 o QTIP2-Healed mediante `-md` reduce la latencia de generacion multi-token en entornos de servidor.
- **Investigacion en cuantizacion extrema**: las tecnicas documentadas (QTIP, BITCOS, SpQR, Super-Expert, KBVQ) sirven como referencia reproducible para estudiar el compromiso calidad/tamano en modelos MoE de 314B.
- **Entornos multilingues en/zh**: el modelo soporta ingles y chino, adecuado para aplicaciones bilingues de atencion al cliente o generacion de contenido en esos dos idiomas.
- **Evaluacion offline con presupuesto de razonamiento acotado**: el parametro `--reasoning-budget N` permite limitar el coste computacional en tareas de razonamiento controlado.

## Benchmarks y rendimiento

Los datos publicados en la model card (pass@1, ROCm gfx942):

| Metrica | FLUTE4-RLVR (159.71 GiB) | QTIP2-Healed-RLVR (99.31 GiB) | BITCOS-Hybrid-RLVR (83.72 GiB) |
|---|---|---|---|
| LiveCodeBench v6 | 66.86% (117/175) | 58.86% | no disponible |
| LCB Easy | 97.67% | no disponible | no disponible |
| LCB Medium | 80.77% | no disponible | no disponible |
| LCB Hard | 41.25% | no disponible | no disponible |
| HumanEval | 93.30% | 91.50% | no disponible |
| HumanEval+ | 90.90% | 88.40% | no disponible |
| MBPP | 91.50% | 91.00% | no disponible |
| MBPP+ | 79.90% | 77.80% | no disponible |
| Coding-26 High | no disponible | 25/26 (96.2%) | 22/26 |
| Tier B | no disponible | no disponible | 6/6 |

Adicionalmente, el healing de 2 bits recupera el +70.81% de la brecha KL (0.21189 → 0.06184). No se han publicado resultados de benchmarks para la cabeza MTP Q8_0 en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: FLUTE4-RLVR 159.71 GiB; QTIP2-Healed 99.31 GiB; BITCOS Hybrid 83.72 GiB (86.8 GiB en ejecucion con `-ngl 99 -fa on`); MTP Q8_0 8.62 GiB adicionales.
- **GPU recomendadas**: FLUTE4 en 3× Strix Halo, 2× GPU de 96 GB, 1× H200 o 256 GB+ de RAM; QTIP2-Healed en 2× 64-96 GB, 128-192 GB de memoria unificada o 1× H200; BITCOS Hybrid en una unica GPU de 96 GB (RTX PRO 6000 96 GB con ~9 GiB libres).
- **Cabe en consumer GPU**: no en GPU de consumo convencionales; la variante mas pequena (BITCOS Hybrid) requiere 96 GB, fuera del rango de RTX 4090 (24 GB).
- **Opciones de despliegue**: Newt (runtime obligatorio segun el autor), `llama-cli` y `llama-server` del propio ecosistema Newt. El `llama.cpp` upstream no soporta estos formatos.
- **Latencia y throughput**: no disponibles; el ejemplo de arranque usa contexto de 16384 y `--reasoning-budget 768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF (FLUTE4-RLVR) | 314B (MoE, 288 expertos) | no disponible | MIT | GGUF, 159.71 GiB |
| GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF (QTIP2-Healed) | 314B (MoE, 288 expertos) | no disponible | MIT | GGUF, 99.31 GiB |
| GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF (BITCOS Hybrid) | 314B (MoE, 288 expertos) | no disponible | MIT | GGUF, 83.72 GiB |
| zai-org/GLM-5.3-Flash (base) | 314B (MoE, 288 expertos) | no disponible | no disponible | pesos completos, 377.3 GB en repo |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo y al modelo base.

## Limitaciones y advertencias

- **Runtime no estandar**: los formatos FLUTE, QTIP, BITCOS, SpQR y Super-Expert no son compatibles con `llama.cpp` upstream; es obligatorio usar Newt, lo que limita la portabilidad y el soporte de la comunidad.
- **Hardware exigente**: incluso la variante mas pequena requiere 96 GB de VRAM; no es desplegable en GPU de consumo.
- **Idiomas**: solo ingles y chino; no se documenta soporte de castellano.
- **Contexto**: la longitud de contexto no esta documentada; el ejemplo usa 16384 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- **Riesgo de alucinacion**: no se documentan evaluaciones de factualidad ni de seguridad; como modelo de codigo, los benchmarks son de ejecucion, pero no hay datos de robustez conversacional.
- **Licencia MIT**: permisiva para uso comercial, pero conviene verificar la licencia del modelo base zai-org/GLM-5.3-Flash, no disponible en la informacion proporcionada.
- **Repositorio con 0 descargas y 0 likes**: no hay evidencia de uso comunitario ni validacion independiente de los resultados publicados.
- **Cuantizacion extrema**: las variantes de 2 bits y ternary implican perdida de calidad; el propio autor documenta la brecha KL y el porcentaje de recuperacion, lo que debe considerarse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
