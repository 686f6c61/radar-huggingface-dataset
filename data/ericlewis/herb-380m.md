# ericlewis/herb-380m

## Resumen

Herb-380M es un modelo de clasificación de texto y toma de decisiones estructuradas desarrollado por ericlewis, construido sobre el encoder `dmis-lab/UltraBERT-380M`. A diferencia de los modelos generativos, Herb-380M no produce tokens: emite decisiones tipadas (veredictos con etiqueta y probabilidad) a partir de un estado de entrada y una serie de preguntas tipadas. Se enmarca en lo que el autor denomina arquitectura "System One", orientada a decisiones rápidas y deterministas en lugar de razonamiento generativo.

El modelo cuenta con 377,5 millones de parámetros, una profundidad de 24 capas, dimensión oculta de 1024, FFN de 3072 y 8 cabezas de atención. Sobre esa base se añade una cabeza híbrida portable (`PortableHybridSetAttentionHead`) de anchura 512 con 8 cabezas de set-attention y FFN de 1024. El contexto declarado es de 32K tokens y la licencia es Apache-2.0.

Su relevancia práctica reside en la latencia y el coste: según la model card, sirve inferencia en 4,34 ms sobre una NVIDIA L4 en BF16 con CUDA Graph, ocupando unos 1.010 MiB de VRAM (aproximadamente el 4,2% de una L4). Está pensado como una capa de decisión verificable (soporte de afirmaciones, triaje de reparaciones, conciliación de facturas) que se ejecuta junto a modelos generativos, no en sustitución de ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (UltraBERT-380M) con cabeza híbrida PortableHybridSetAttentionHead (width=512, sab_heads=8, sab_ffn=1024) |
| Parametros totales | 377.537.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | BF16 (declarado); FP8 GEMM nativo desactivado en el despliegue de referencia (`HERB_NATIVE_FP8_GEMM=false`); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` 755.098.592 B y `joint_head.safetensors` 13.155.756 B) |

## Arquitectura y entrenamiento

Herb-380M parte de `dmis-lab/UltraBERT-380M`, un encoder de 24 capas (L=24, H=1024, I=3072, 8 cabezas, head_dim=128), y le superpone una cabeza de decisión híbrida de anchura 512 con 8 cabezas de set-attention, FFN de 1024, `scalar_mix_stride=4` y una `rank_gate` escalar vacía. El modelo no genera texto: recibe un estado (por ejemplo, una afirmación y una fuente) y un conjunto de preguntas tipadas, y devuelve respuestas tipadas con probabilidad asociada. La variante publicada corresponde al checkpoint `soup_h380_v3_top3_wise95` (v1.0.0), un "soup" de pesos.

El autor declara un conjunto de entrenamiento de 561.562 filas con cero violaciones del `eval_firewall_v1`, es decir, separación entre entrenamiento y evaluación. No se detallan en la información disponible el número total de tokens, la composición del dataset, ni si hubo RLHF o DPO; dado que no es un modelo generativo, esas técnicas no aplicarían del mismo modo. La innovación técnica destacable es la serving stack propia (`herb-serve`, con implementación en Rust/Candle y paridad verificada frente a PyTorch), el uso de CUDA Graph para reducir latencia y la emisión de decisiones tipadas sin generación de tokens.

## Capacidades

- Clasificación de texto y emisión de decisiones tipadas con probabilidad (preguntas de tipo `noul`, `choice`, `score`).
- Verificación de soporte de afirmaciones frente a una fuente (claim/source), con calibración específica en el benchmark `ex418`.
- Triaje y reparación de casos (`repair_triage`), con 98,33% declarado y 100% en pares decisivos.
- Conciliación y emparejamiento de facturas (`invoice_matching`).
- Detección de casos fuera de dominio mediante `other_sink` (0% de falsos positivos declarados en `o1`/`o2`).
- Razonamiento de tipo "System One": decisión directa sin cadena de pensamiento generada (cero tokens generados).
- Soporte de preguntas múltiples en una sola llamada (`mixed_2q`).
- No soporta tool calling, agentes autónomos ni generación de código de forma nativa; su rol es el de modelo de decisión invocado por un orquestador.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Verificación de afirmaciones en atención al cliente: dado un mensaje del usuario y la documentación de la cuenta, el modelo responde si la afirmación está soportada, con una latencia de milisegundos que permite evaluarlo en línea antes de responder.
- Conciliación de facturas en back office: comparar el estado declarado de una factura con el registro contable y emitir una decisión tipada (`paid`, `not_paid`, `outstanding`) con probabilidad calibrada.
- Triaje de incidencias y reparaciones: clasificar tickets en categorías decisivas y derivar solo los ambiguos a un modelo generativo o a un humano, reduciendo coste por consulta.
- Filtro previo a un LLM generativo: usar Herb-380M como capa de bajo coste (1.010 MiB de VRAM, 4,34 ms) que descarta o confirma casos antes de invocar un modelo mayor, con el consiguiente ahorro de tokens.
- Moderación y detección de fuera de dominio: el `other_sink` con 0% de falsos positivos permite rechazar entradas que no encajan en el esquema esperado antes de procesarlas.
- Enrutamiento de decisiones en pipelines de datos: clasificar registros estructurados por tipo de decisión dentro de un ETL, aprovechando el soporte de múltiples preguntas por llamada.
- Evaluación de transferencia entre dominios: usar el modelo como clasificador de pares en tareas de `paired_transfer` (78,33% declarado) para validar consistencia entre fuentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Decision Index 0.3, 140.620 peticiones):

| Configuracion | DI 0.3 publico | Raw | Breadth | arcC | nli4ct |
|---|---|---|---|---|---|
| `herb-150m` v1.1.4 (o1) | 42,94 | 57,20 | 38,56 | — | — |
| `herb-380m` Cluster H (o1) | 45,45 | 58,94 | 42,14 | — | — |
| `herb-380m` wise95 (o1) | 47,92 | 61,26 | 44,48 | 42,42 | 35,76 |
| `herb-380m` wise95 (o4) | 48,64 | 61,77 | 45,17 | 44,24 | 35,08 |

Puerta de liberación independiente (`grade_v115`, 5/6 PASS):

| Suite | `herb-150m` | `herb-380m` | Delta |
|---|---|---|---|
| `paired_transfer` | 38,33% | 78,33% | +40,00 pp |
| `repair_triage` | — | 98,33% | 100% en pares decisivos |
| `invoice_matching` | 66,25% | 77,50% | +11,25 pp |
| `other_sink_demo01_sealed` (o1/o2) | 22,22% / 16,67% FP | 100% / 100% | 0,00% Other-FP |
| `H2` holdout disjunto (n=1.200) | 66,58% | 82,33% macro | +15,75 pp |
| `ex418` calibración (unpaid) | 0,2127 | 0,0021 | 101× más limpio |
| `v11_val` | 86,01% | 84,57% | -1,44 pp |

Rendimiento de serving declarado en AWS L4 (Rust/Candle, CUDA Graph, warm x10): `noul_1q` 4,34 ms (p95 4,35 ms), `choice_1q` 4,34 ms, `score_1q` 4,36 ms, `mixed_2q` 5,46 ms (p95 5,55 ms). La información disponible se corta en la auditoría de paridad de 27 sondas HTTPS frente a PyTorch, por lo que el resto de esa sección no está disponible.

## Requisitos de hardware

- VRAM estimada: 1.010 MiB en BF16 con CUDA Graph (dato declarado por el autor), aproximadamente el 4,2% de una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 (referencia de serving), NVIDIA GB10 (usada en certificación), 8× RTX PRO 6000 para la evaluación del Decision Index.
- Cabe en GPU de consumo: sí, por el reducido consumo de VRAM (1.010 MiB), aunque no se han publicado cifras específicas para RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: `herb-serve` (librería propia), implementación Rust/Candle (`ericlewis/herb-380m-rs`), API alojada en `https://herb.ericlewis.ai/v1/systemone`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,34 ms por consulta simple y 5,46 ms para dos preguntas en L4; el autor indica +0,20 ms (+4,0%) sobre Herb-150M en GB10. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DI 0.3 (o4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ericlewis/herb-380m` | 377,5 M | 32K | 48,64 | Apache-2.0 | Hugging Face + API |
| `ericlewis/herb-150m` | ~150 M (no detallado) | no disponible | 42,94 (o1) | Apache-2.0 | Hugging Face + API |
| `dmis-lab/UltraBERT-380M` | ~380 M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de comparaciones con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- No es un modelo generativo: no produce texto libre, código ni razonamiento en cadena; requiere un orquestador que formule las preguntas tipadas.
- En `v11_val` queda 1,44 pp por debajo de `herb-150m` v1.1.4 (84,57% frente a 86,01%), por lo que el autor lo despliega como tier adicional y no como reemplazo.
- Riesgo de alucinación estructural: al emitir decisiones con probabilidad, una calibración deficiente en dominios no vistos puede producir falsos positivos; la calibración `ex418` está verificada solo para el caso de facturas.
- El conjunto de evaluación y el "eval firewall" son internos del autor; la reproducibilidad externa de los benchmarks no está garantizada.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base `dmis-lab/UltraBERT-380M` antes de producción.
- Dependencia de la serving stack propia (`herb-serve`): la integración con ecosistemas estándar (vLLM, TGI) no está documentada.
- Fecha de creación del repositorio (2026-12-02) y métricas de adopción muy bajas (40 descargas, 0 likes): madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ericlewis/herb-380m
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-380M
- Modelo predecesor: https://huggingface.co/ericlewis/herb-150m
- Implementación Rust/Candle: https://huggingface.co/ericlewis/herb-380m-rs
- Documentación de API: https://herb.ericlewis.ai/docs
- Especificación OpenAPI 3.1: https://herb.ericlewis.ai/docs/openapi.json
- Dataset de evaluación Decision Index: `apolinario/decision-index` (referenciado en la model card; no se proporciona URL directa)
