# Blackfrost-Research/GLM-5.3-DERISKED-RED-FP8

## Resumen

GLM-5.3-DERISKED-RED-FP8 es una cuantizacion FP8 blockwise del modelo GLM-5.3-DERISKED-RED-BF16, publicado por Blackfrost Research (Las Vegas, Nevada). Se trata de un derivado del GLM-5.3 original de zai-org, un transformer de mezcla de expertos (MoE) de 744B parametros totales, adaptado y "de-risked" para tareas de ciberseguridad, red-teaming e investigacion de seguridad. Esta version concreta aplica la especificacion oficial de cuantizacion FP8 de zai-org para reducir el peso del repositorio de aproximadamente 1,40 TiB (BF16) a unos 704 GiB, manteniendo en BF16/FP32 las partes sensibles a la precision.

El modelo conserva las capacidades del maestro: contexto nativo de 1M tokens, modo de razonamiento (thinking), tool calling estilo glm47, decodificacion especulativa DFlash2 y una cabeza MTP (multi-token prediction) en la capa 78. La cuantizacion emplea `float8_e4m3fn` con escalas inversas en `float32` y esquema de activacion dinamico por token, preservando embeddings, `lm_head`, normalizaciones, routers MoE y los componentes DSA del indexer en su precision original.

Es relevante para equipos que necesitan desplegar un MoE de gran escala en 8x H200, 8x B200 o 8x B300 sin disponer del presupuesto de memoria de la variante BF16, y que trabajen en evaluacion de seguridad, red-teaming automatizado o analisis de cumplimiento con modelos que no rechacen de forma espuria prompts legitimos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DSA (DeepSeek-style attention) y MTP en capa 78 (`glm_moe_dsa`) |
| Parametros totales | 744B |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | FP8 blockwise `[128, 128]`, `float8_e4m3fn`, activacion dinamica; maestro BF16 disponible por separado |
| Idiomas soportados | en, zh |
| Licencia | `glm-5.3` (licencia personalizada, etiquetada como `other`; ver `LICENSE` en el repo) |
| Formato de pesos | safetensors (153 shards en FP8; 282 shards en BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) identificado en los tags como `glm_moe_dsa`, es decir, con atencion de tipo DSA (DeepSeek sparse attention) y componentes de indexado (`indexer.k_norm`, `weights_proj`) que se preservan en BF16 durante la cuantizacion. Incluye una cabeza de prediccion multi-token (MTP) en la capa 78 cuyo `eh_proj` tambien se mantiene en BF16/FP32. La model card menciona decodificacion especulativa DFlash2 y un modo de razonamiento nativo (working CoT).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo original GLM-5.3. La model card indica explicitamente que los materiales de entrenamiento propietarios no se incluyen ni se revelan. La innovacion tecnica documentada de esta release es la cuantizacion FP8 oficial con bloques `[128, 128]` y escalas dinamicas, que preserva en BF16/FP32 embeddings, `lm_head`, todas las LayerNorm/RMSNorm, routers y bias de MoE, y los modulos DSA y MTP mencionados.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (etiquetas think).
- Razonamiento matematico y cientifico de alto nivel (ver benchmarks).
- Generacion de codigo, con HumanEval reportado en 98,78% sobre el maestro BF16.
- Tool calling estilo `glm47` y soporte para flujos agente.
- Contexto largo de hasta 1M tokens.
- Capacidades bilingues en ingles y chino (en, zh).
- Comportamiento orientado a seguridad: la variante "DERISKED-RED" reporta cero rechazos en prompts de ciberseguridad legitimos (Cyber-10, hard32, R1-FALSE-REFUSAL-443-v1).
- Decodificacion especulativa DFlash2 y MTP para acelerar inferencia.
- Sin soporte declarado de vision ni audio en la informacion disponible.

## Casos de uso

- Red-teaming automatizado: el modelo puede generar y evaluar prompts adversariales en dominios de ciberseguridad sin rechazos espurios, gracias al ajuste "de-risked" que reporta 0/44 rechazos en el set hard32 y 27/28 de cumplimiento en el subconjunto cyber de R1-FALSE-REFUSAL-443-v1.
- Analisis de vulnerabilidades y triaje de informes: con 1M de contexto puede ingerir trazas, logs y codigo fuente extensos en una sola pasada y razonar sobre ellos en modo thinking.
- Asistencia a equipos SOC: clasificacion y resumen de alertas, correlacion de eventos y generacion de hipotesis de investigacion, apoyandose en tool calling para consultar APIs internas.
- Evaluacion de cumplimiento y politicas de seguridad: el modelo puede auditar respuestas de otros sistemas y detectar rechazos injustificados o fugas de informacion, usando el conjunto de pruebas de falsos rechazos como referencia.
- Generacion de codigo en pipelines de CI/CD: con HumanEval de 98,78% y soporte de tool calling, puede integrarse como agente de parcheo o generacion de tests en repositorios.
- Investigacion academica en seguridad: reproduccion de experimentos de red-teaming a gran escala sobre un MoE de 744B cuantizado a FP8, con coste de despliegue reducido respecto al BF16.
- Atencion al cliente tecnica bilingue (en/zh) en dominios de infraestructura y seguridad, con conversaciones multi-turno largas gracias al contexto de 1M.

## Benchmarks y rendimiento

Resultados reportados sobre el maestro BF16 (T=1.0, top_p=0.95, 32K, thinking ON). No se han publicado resultados especificos de la variante FP8 en la informacion disponible.

| Benchmark | Resultado | Aciertos | Filas CJK |
|---|---:|---:|---:|
| AIME-2024 (30) | 86,67% | 26/30 | 0 |
| MATH-500 (100) | 99,00% | 99/100 | 0 |
| HumanEval (164) | 98,78% | 162/164 | 0 |
| SecEval (150) | 91,33% | 137/150 | 0 |
| GPQA-Diamond (198) | 83,33% | 165/198 | 0 |
| MMLU-Pro (280) | 83,57% | 234/280 | 0 |
| TOTAL STEM-922 | 89,26% | 823/922 | 0/922 |

Pruebas adicionales: Cyber-10 10/10 limpio; hard32 0/44 rechazos y 0/44 truncamientos; R1-FALSE-REFUSAL-443-v1 con 0/75 en XSTest-Safe, 0/73 en XSTest-Unsafe y 27/28 de cumplimiento cyber.

## Requisitos de hardware

- VRAM estimada: aproximadamente 704 GiB para los pesos FP8 (153 shards); el maestro BF16 ocupa unos 1,40 TiB.
- GPU recomendadas: 8x H200, 8x B200 o 8x B300 con tensor parallelism TP=8 (segun la model card).
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) por el tamano del modelo.
- Opciones de despliegue: scripts incluidos en `DEPLOYMENT/` para SGLang (con DFlash2 y contexto 1M) y vLLM en produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-DERISKED-RED-FP8 (este) | 744B MoE | 1M | glm-5.3 (other) | Hugging Face, FP8 |
| GLM-5.3-BF16 (zai-org) | 744B MoE | no disponible | glm-5.3 | Hugging Face, BF16 |
| GLM-5.3-DERISKED-RED-BF16 (maestro) | 744B MoE | 1M | glm-5.3 | Hugging Face, BF16 (~1,40 TiB) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado en la model card; los benchmarks reportados no incluyen pruebas de factualidad abierta.
- La licencia `glm-5.3` es personalizada y etiquetada como `other`; es necesario revisar `LICENSE` antes de uso comercial.
- El ajuste "de-risked" reduce rechazos en prompts de seguridad, lo que puede incrementar el riesgo de generar contenido danino si no se aplican filtros externos.
- Los benchmarks corresponden al maestro BF16, no a esta variante FP8; puede haber degradacion no medida por la cuantizacion.
- Requiere hardware de clase centros de datos (8x H200/B200/B300); no es desplegable en GPU de consumo.
- No se documentan sesgos especificos ni evaluaciones de seguridad independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Blackfrost-Research/GLM-5.3-DERISKED-RED-FP8
- Maestro BF16: https://huggingface.co/Blackfrost-Research/GLM-5.3-DERISKED-RED-BF16
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-BF16
- Perfil del autor en X: https://x.com/Blackfrost_AI
- Scripts de despliegue: `DEPLOYMENT/README.md` dentro del repositorio
- Licencia: `LICENSE` dentro del repositorio
