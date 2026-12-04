# ericlewis/herb-150m

## Resumen

Herb-150M es un modelo de decisión de tipo "System One" desarrollado por ericlewis sobre el encoder `dmis-lab/UltraBERT-150M`. En lugar de generar texto de forma autorregresiva, evalúa preguntas tipadas (`noul`, `choice`, `score` y, mediante adaptadores LoRA con compuerta, `span` y `router`) sobre un estado de entrada en formato JSON estructurado o texto libre, todo en un único paso forward paralelo. El modelo no emite tokens de salida: devuelve decisiones tipadas, lo que elimina la latencia asociada a la decodificación autoregresiva.

Con 151 millones de parámetros, 32K de contexto y licencia Apache-2.0, Herb-150M está pensado como componente de enrutamiento, clasificación y extracción de spans en pipelines de agentes: detección de jailbreak, PII, NER, alucinación y evidencia, entre otras señales. Su propuesta de valor es la latencia: decisiones en torno a 2,3-3,7 ms en una GPU NVIDIA L4 con CUDA Graphs en BF16, con cero tokens de salida.

El modelo se distribuye con adaptadores LoRA específicos por tarea (`router`, `span_pii`, `span_ner`, `span_hallucination`, `span_evidence`) y con variantes cuantizadas FP8 e INT8. La versión documentada es la v1.1.4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (UltraBERT-150M) con cabezas de decisión tipadas y adaptadores LoRA con compuerta |
| Parámetros totales | 151.032.576 (152,9M según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K |
| Tipos de cuantización | BF16 (302,1 MiB), FP8 W8A16 (189,4 MiB), INT8 W8A16 (189,4 MiB, con ONNX para CPU) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; adaptadores LoRA en safetensors; variante INT8 con ONNX |

## Arquitectura y entrenamiento

Herb-150M parte del encoder `dmis-lab/UltraBERT-150M` y añade un sistema de decisión tipada que sustituye la generación de tokens por la evaluación de preguntas estructuradas. Las primitivas base son `noul` (clasificación binaria o de etiqueta), `choice` (selección entre criterios) y `score` (puntuación calibrada); sobre ellas se añaden las primitivas `span` y `router`, implementadas mediante adaptadores LoRA con compuerta que se activan por petición. El modelo procesa el estado de entrada en un único forward pass paralelo, sin decodificación autoregresiva.

El repositorio incluye cinco adaptadores LoRA empaquetados (`router_lora`, `span_pii`, `span_ner`, `span_hallucination`, `span_evidence`) con 351 tensores BF16 y 17,90 MB en total. La model card indica que los adaptadores producen una diferencia nula (`0.000000`) sobre las decisiones base cuando no se activan. El entrenamiento se realizó sobre el modelo base UltraBERT; la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal es el uso de CUDA Graphs en el servidor `herb-serve` (Rust/Candle, Wave 7) para reducir la latencia de inferencia, junto con soporte de FP8 nativo en Blackwell (sm_121) mediante cuBLASLt.

## Capacidades

- Clasificación y decisión tipada: preguntas `noul`, `choice` y `score` sobre texto libre o JSON estructurado, con salida calibrada y sin generación de tokens.
- Enrutamiento de agentes: adaptador `router` que clasifica diez señales (dominio, fact-check, feedback, alucinación, hazard, jailbreak, modalidad, PII, seguridad y necesidad de herramienta).
- Detección de PII: extracción de spans de información personal identificable.
- Reconocimiento de entidades nombradas (NER): extracción de spans de entidades.
- Detección de alucinación: identificación de afirmaciones no sustentadas en el contexto.
- Extracción de evidencia: localización de spans verbatim que sustentan una afirmación, con abstención calibrada.
- Detección de prompt injection y jailbreak mediante la señal `jailbreak` del router.
- Sin capacidad de generación de texto libre, visión, audio ni tool calling generativo; su función es decidir, no conversar.
- Multilingüe: solo inglés.

## Casos de uso

- Enrutamiento en pipelines de agentes: el adaptador `router` clasifica cada turno de entrada en una de las diez señales para decidir qué subsistema debe atenderlo, con latencias de 2,32 ms p50 en L4 que permiten colocarlo en la ruta caliente sin penalización perceptible.
- Filtro de seguridad previo a un LLM generativo: la señal `jailbreak` y `safety` detectan prompt injection y contenido peligroso antes de que la petición llegue al modelo grande, con 0,8264 y 0,8472 de rendimiento respectivamente en el suite de router.
- Redacción de PII en logs y trazas: el adaptador `span_pii` extrae spans de información personal con F1 de 1,0000 en el conjunto sellado y 3,72 ms p50, adecuado para sanitizar registros en tiempo real.
- Verificación de alucinaciones en respuestas RAG: el adaptador `span_hallucination` compara la afirmación con la evidencia recuperada y marca los fragmentos no sustentados, con 0,7838 de F1 y 3,59 ms p50.
- Extracción de evidencia para citas: el adaptador `span_evidence` localiza el fragmento verbatim que respalda una afirmación, con paridad UTF-16 del 100% y AUROC de abstención de 1,0000, útil para generar citas verificables en asistentes documentales.
- NER ligero en ingesta de documentos: el adaptador `span_ner` etiqueta entidades en flujos de extracción masiva con 3,65 ms p50, lo que permite procesar documentos a escala sin un modelo generativo.
- Clasificación de dominio y modalidad: las señales `domain` y `modality` del router permiten dirigir consultas al modelo o herramienta adecuados (texto, imagen, código) con 0,6018 y 0,9404 de rendimiento respectivamente.

## Benchmarks y rendimiento

Decision Index 0.3 (`apolinario/decision-index`, 140.178 filas completadas):

| Configuración | Public DI 0.3 | Raw | Breadth |
|---|---:|---:|---:|
| herb-150m v1.1.4 (o1) | 42,94 (43,03 con calibración) | 57,20 | 38,56 |
| herb-150m v1.1.4 (o2, m=2.0) | 43,33 | — | — |
| Sealed Negation Suite (`negation_noul_v1`) | 99,06% (-29% Brier) | — | — |

Router de diez señales (`vllm-sr/router-signal-suite`, 41 splits `hold-*`):

| Señal | Splits | Zero-shot | + router_lora | Decision-1.0-Route-0.6B | Vela 2.0 |
|---|---:|---:|---:|---:|---:|
| domain | 5 | 0,4904 | 0,6018 | 0,6515 | 0,6350 |
| fact_check | 4 | 0,8095 | 0,9280 | 0,9123 | 0,8644 |
| feedback | 1 | 0,5020 | 0,2134 | 0,3520 | 0,3100 |
| hallucination | 4 | 0,7332 | 0,7723 | 0,7436 | 0,7132 |
| hazard | 4 | 0,6445 | 0,8169 | 0,9021 | 0,8520 |
| jailbreak | 6 | 0,8412 | 0,8264 | 0,8215 | 0,8167 |
| modality | 5 | 0,8497 | 0,9404 | 0,9408 | 0,6503 |
| pii | 3 | 0,8710 | 0,9505 | 0,9360 | 0,8920 |
| safety | 7 | 0,8208 | 0,8472 | 0,8415 | 0,8367 |
| tool_need | 2 | 0,9377 | 0,9245 | 0,9046 | — |

Latencia en producción (AWS NVIDIA L4, `herb-serve` Rust/Candle Wave 7, BF16 CUDA Graph, n=15 + 3 warmup):

| Workload | p50 infer (p95) | p50 total servidor | Tokens salida | F1 exact-text sellado |
|---|---:|---:|---:|---:|
| Base (choice/score/noul) | 2,49-2,51 ms (2,50-2,53 ms) | 2,86-2,93 ms | 0 | — |
| Router | 2,32 ms (2,33 ms) | 2,64 ms | 0 | — |
| Span Evidence | 3,37 ms (3,53 ms) | 3,59 ms | 0 | 0,9123 |
| Span Hallucination | 3,59 ms (3,89 ms) | 3,93 ms | 0 | 0,7838 |
| Span NER | 3,65 ms (4,15 ms) | 3,96 ms | 0 | 0,8667 |
| Span PII | 3,72 ms (3,96 ms) | 4,04 ms | 0 | 1,0000 |

En Blackwell GB10 (sm_121) con FP8 nativo y CUDA Graph se alcanzan 1,96 ms y 593,5 QPS en `burst_c16`.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 302 MiB en BF16 y 189,4 MiB en FP8 o INT8, sin contar overhead del runtime.
- GPU recomendadas: NVIDIA L4 (mediciones oficiales), Blackwell GB10 (soporte FP8 nativo), A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1-2 GB de VRAM libre; también existe variante INT8 con ONNX para CPU.
- Opciones de despliegue: servidor propio `herb-serve` (Rust/Candle, con CUDA Graphs y FP8 nativo), endpoint alojado en `https://herb.ericlewis.ai/v1/systemone`, y variante ONNX para CPU. La librería `transformers` no es la vía principal de despliegue.
- Latencia y throughput: 2,32-3,72 ms p50 en L4 según primitiva; 1,96 ms y 593,5 QPS en GB10 con `burst_c16`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Herb-150M | 152,9M | 32K | Decisiones tipadas, sin tokens de salida | Apache-2.0 | Hugging Face + endpoint alojado |
| Decision-1.0-Route-0.6B | 0,6B | no disponible | Router de señales | no disponible | no disponible |
| Vela 2.0 | no disponible | no disponible | Router de señales | no disponible | no disponible |
| Cloudflare/clairic-flash | 9B | no disponible | Extracción autoregresiva | no disponible | no disponible |

En el suite de router, Herb-150M con `router_lora` supera a Decision-1.0-Route-0.6B en `fact_check` (0,9280 frente a 0,9123), `hallucination` (0,7723 frente a 0,7436), `jailbreak` (0,8264 frente a 0,8215), `pii` (0,9505 frente a 0,9360), `safety` (0,8472 frente a 0,8415) y `tool_need` (0,9245 frente a 0,9046), y queda por debajo en `domain` (0,6018 frente a 0,6515) y `hazard` (0,8169 frente a 0,9021). Frente al extractor autoregresivo de 9B `Cloudflare/clairic-flash`, la model card reporta aceleraciones de 1.812× a 6.241× y mejoras de F1 de hasta 70,38 puntos en las tareas de span.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en pipelines multilingües.
- No genera texto: no puede sustituir a un LLM conversacional; su función es decidir y extraer, no redactar.
- Riesgo de calibración deficiente en señales concretas: la señal `feedback` obtiene 0,2134 con el adaptador router, por debajo del zero-shot (0,5020) y de los modelos comparados, lo que desaconseja su uso en producción sin validación adicional.
- La señal `domain` (0,6018) y `hazard` (0,8169) quedan por debajo de los competidores en el suite publicado.
- Riesgo de alucinación en las decisiones: al ser un clasificador, puede producir falsos positivos y negativos; la model card reporta 0 violaciones de contrato y 0 NaN en las mediciones, pero no garantiza comportamiento fuera de la distribución evaluada.
- Dependencia del runtime `herb-serve`: el despliegue principal requiere el servidor Rust/Candle y no la pila estándar de `transformers`, lo que añade complejidad operativa.
- Las latencias publicadas corresponden a hardware concreto (L4, GB10) y configuraciones específicas (CUDA Graphs, BF16); no deben extrapolarse sin medir en el hardware objetivo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias del modelo base UltraBERT y de los datasets de evaluación citados.
- El endpoint alojado requiere clave de API (`HERB_API_KEY`), lo que introduce una dependencia de servicio externo si no se despliega localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ericlewis/herb-150m
- Variante FP8: https://huggingface.co/ericlewis/herb-150m-fp8
- Variante INT8: https://huggingface.co/ericlewis/herb-150m-int8
- Modelo base: https://huggingface.co/dmis-lab/UltraBERT-150M
- Documentación de la API: https://herb.ericlewis.ai/docs
- Especificación OpenAPI 3.1: https://herb.ericlewis.ai/docs/openapi.json
- Laboratorio de router: https://herb.ericlewis.ai/language/omni-studio?tab=router
- Laboratorio de extracción de spans: https://herb.ericlewis.ai/language/omni-studio?tab=span
- Dataset Decision Index: https://huggingface.co/datasets/apolinario/decision-index
- Suite de router: `vllm-sr/router-signal-suite` (no se proporciona URL directa)
