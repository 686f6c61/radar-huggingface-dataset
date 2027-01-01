# josurz98/sunroute-solana-alpha

## Resumen

SunRoute Solana Alpha (`sunroute-solana-alpha`) es un adaptador LoRA de PEFT para `Qwen/Qwen3-8B` desarrollado por el usuario `josurz98`, orientado a análisis DeFAI y trading on-chain en Solana. Cubre tareas concretas como matemática de impacto de venta en pools de producto constante (`x*y = k`), forense de bundles y clusters de Jito, presión de KOLs frente a profundidad de liquidez, generación de payloads JSON de acciones Jupiter v6 en Devnet/Mainnet con USDC, y auditoría de vectores de rug en SPL Token-2022.

El adaptador se entrenó sobre `Qwen/Qwen3-8B-MLX-4bit` en un Apple M3 Pro de 18 GB y se exporta como adaptador PEFT estándar de PyTorch dirigido a `Qwen/Qwen3-8B`. La configuración LoRA usa rango 16, `lora_alpha` 32, `lora_dropout` 0.0, capas 20 a 35 y 7 módulos de proyección (224 tensores), con un tamaño de exportación de 77,6 MB.

Su relevancia actual es metodológica: el autor documenta con detalle el proceso de construcción del dataset sintético, las comprobaciones de fuga cero frente a conjuntos de validación y pruebas OOD, y resultados medidos que exponen de forma explícita los límites de capacidad de un LoRA 8B cuantizado a 4 bits. El repositorio aparece como staged para publicación y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3 de 8B; rango 16, `lora_alpha` 32 (escala 2.0), `lora_dropout` 0.0, capas 20 a 35, 7 módulos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), 224 tensores |
| Parametros totales | 8B en el modelo base `Qwen/Qwen3-8B`; el adaptador pesa 77,6 MB (`77.624.536` bytes); parámetros exactos del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Longitud máxima de entrenamiento `max_seq_length=1536`; contexto nativo del base no detallado en la información disponible |
| Tipos de cuantizacion | Entrenamiento sobre base en 4 bits MLX; el adaptador exportado es un PEFT estándar en safetensors; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 para las contribuciones de SunRoute; revisar por separado la licencia y términos del modelo base Qwen3-8B |
| Formato de pesos | PEFT safetensors (librería `peft`); compatibilidad declarada con vLLM y MLX; tamaño del repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-8B` mediante LoRA estándar de PEFT, con rango 16 y `lora_alpha` 32 (escala efectiva 2.0) en las capas 20 a 35 (16 capas) y los 7 módulos lineales habituales del bloque exótico feed-forward y de atención, sumando 224 tensores. El entrenamiento se realizó sobre `Qwen/Qwen3-8B-MLX-4bit` en un Apple M3 Pro de 18 GB, con AdamW, LR `3.5e-5`, `batch_size=2`, `max_seq_length=1536`, `mask_prompt=true`, `grad_checkpoint=true` y tope de caché de 256 MiB. La exportación publicada es la versión v4 (`solana-alpha-8b-v4`), entrenada durante 688 iteraciones con loss de validación de 1,639 a 0,064.

El dataset v4 contiene 1.380 filas sintéticas o derivadas (1.311 de entrenamiento y 69 de validación), generadas con `ml/scripts/build_training_data_v4.py`, que combinan los splits v2 con 180 ejemplos deterministas de sonda de honestidad del gateway (153 ejemplos resueltos y 27 respuestas JSON directas) sobre formato de sonda de checksum, siguiente primo y arquitectura. Los generadores afirman programáticamente un 0 % de solapamiento (prompts, mints, tickers, escenarios) frente a los conjuntos internos de holdout y a la prueba OOD, y el generador v4 eliminó además 90 solapamientos numéricos sutiles de los perfiles de token originales v2. Existen checkpoints históricos v2 (1.200 filas, ~600 iteraciones, val loss 1,635 a 0,063) y v3 (1.500 filas verificadas con ejecución, 750 iteraciones) archivados localmente; no se indica uso de RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en inglés especializada en dominio Solana/DeFAI.
- Cálculo de impacto de venta y división larga en AMM de producto constante (`x*y = k`) con salida numérica a dos decimales.
- Forense de bundles y clusters de Jito.
- Análisis de presión de smart money y KOLs frente a profundidad de liquidez de pool.
- Generación de JSON de acciones DeFAI para Jupiter v6 en Devnet/Mainnet con USDC.
- Auditoría de vectores de rug de SPL Token-2022.
- Formato de sonda de honestidad del gateway: checksum, siguiente primo y sondeo de arquitectura, con ejemplos de respuesta JSON directa.
- Compatibilidad declarada con vLLM y MLX como backends de inferencia sobre el base Qwen3-8B.
- Capacidades generales de tool calling, agentes, visión o audio: no disponibles de forma específica para este adaptador en la información proporcionada (heredadas, en su caso, del base Qwen3-8B, no verificadas aquí).

## Casos de uso

- Simulación de slippage en pools AMM líquidos: el adaptador está afinado para la fórmula de producto constante y el cálculo de impacto de venta, por lo que se integraría en un motor de cotización previa de operaciones en pools Solana, aunque los errores de redondeo numérico bajo cuantización 4 bits obligan a validación con aritmética exacta fuera del modelo.
- Análisis forense de transacciones agrupadas en bundles: para revisar ejecuciones simultáneas y clusters de wallets en Jito, con 10/10 en la categoría `bundle_cluster_forensics` sobre el holdout interno.
- Detección de asimetrías KOL-liquidez: para señalar casos donde la exposición de cuentas de referencia supera la profundidad real del pool, categoría en la que el modelo obtiene 10/10 en el holdout interno.
- Generación de payloads de operación Jupiter v6: construir JSON accionables para entornos Devnet y Mainnet con USDC, categoría con 10/10 en el holdout interno, siempre bajo validación previa de esquema y contrato.
- Auditoría preliminar de tokens SPL Token-2022: revisión de perfiles de fees y vectores de rug antes de cualquier interacción on-chain, con 10/10 en holdout interno, incluido un perfil limpio con comisión cero no visto en entrenamiento.
- Sondas de honestidad en un gateway: el adaptador alimenta las pruebas de checksum, siguiente primo y arquitectura de un gateway local, donde se midió un 9/9 en el bucle E2E loopback.
- Prototipado local en Apple Silicon: gracias al entrenamiento y la ejecución sobre 4-bit MLX, permite experimentar con análisis Solana en un portátil de 18 GB sin infraestructura GPU remota.

## Benchmarks y rendimiento

Resultados medidos por el autor con el backend `mlx` en un Apple M3 Pro de 18 GB frente a la rúbrica interna de SunRoute. El autor advierte de que no son comparables con `Solana Bench` (`solana-foundation/solana-gym-env` con ejecución Surfpool) y que el holdout de 50 ítems es una suite de rúbrica y patrones, no ejecución con validador.

Holdout interno Alpha de 50 ítems:

| Condicion | Puntuacion | Precision | Tiempo |
|---|---:|---:|---:|
| Base sin ajustar (`Qwen/Qwen3-8B-MLX-4bit`) | 15 / 50 | 30,0 % | — |
| v2 LoRA (`solana-alpha-8b-v2-yield`) | 45 / 50 | 90,0 % | 278,0 s |
| v3 LoRA (`solana-alpha-8b-v3`) | 32 / 50 | 64,0 % | 281,2 s |
| v4 LoRA (`solana-alpha-8b-v4`, esta exportacion) | 42 / 50 | 84,0 % | 268,8 s |

Desglose por categoría (base / v2 / v3 / v4):

| Categoria | Base | v2 | v3 | v4 |
|---|---:|---:|---:|---:|
| `lp_sell_impact` | 0/10 | 5/10 | 0/10 | 2/10 |
| `bundle_cluster_forensics` | 6/10 | 10/10 | 10/10 | 10/10 |
| `smart_money_kol_pressure` | 3/10 | 10/10 | 8/10 | 10/10 |
| `defai_action_json` | 2/10 | 10/10 | 5/10 | 10/10 |
| `token2022_rug_audit` | 4/10 | 10/10 | 9/10 | 10/10 |

Los 8 fallos de v4 son errores numéricos en `lp_sell_impact` debidos a división larga exacta a dos decimales bajo cuantización 4 bits. v4 puntúa 3 puntos por debajo de v2 en este holdout porque su dataset es más estricto (se limpiaron 90 solapamientos numéricos y se retiraron perfiles limpios sin comisión) y añade 180 ejemplos de sonda de honestidad.

Gauntlet OOD de 40 ítems con verificación de compilador (mitad Alpha/Grounded = 20 ítems):

| Condicion | Alpha / Grounded (20) | Gauntlet combinado 40 items |
|---|---:|---:|
| Base sin ajustar | 5 / 20 (25,0 %) | 5 / 40 (12,5 %) |
| v2 LoRA | 1 / 20 (5,0 %) | 2 / 40 (5,0 %) |
| v3 LoRA | 2 / 20 (10,0 %) | 4 / 40 (10,0 %) |

v4 no se ha ejecutado todavía sobre el gauntlet OOD. El gauntlet compila y ejecuta ítems Rust con `rustc --edition 2021` y analiza ítems TypeScript con Node v24.

Prueba E2E del gateway en loopback local (2026-12-31), sobre `app-gateway` en Rust (`127.0.0.1:18080`) conectado a `sunroute_mlx_node.py` (`127.0.0.1:8088`), artefacto `ml/benchmarks/gateway_e2e_alpha_evidence.json`:

| Comprobacion | Resultado |
|---|---|
| Global | 9 / 9 superadas (`all_passed: true`) |
| Sonda de honestidad del gateway | `fingerprint_passed: true`, `canary_breached: false`, trust score 50 a 51 |
| Attestation | Firma Ed25519 (`has_ed25519_attestation_sig: true`), `latency_ms: 4118` |
| Contabilidad de royalty del creador del 5 % | 405 micros (`$0.000405`) registrados en `/v1/royalties/leaderboard` |
| Memoria tras la petición | Activa 4,47 GB, pico 5,11 GB |

## Requisitos de hardware

- El adaptador es ligero (77,6 MB, repo de 0,1 GB); el requisito real de memoria lo impone el modelo base `Qwen/Qwen3-8B`.
- El autor entrenó y midió sobre un Apple M3 Pro de 18 GB usando `Qwen/Qwen3-8B-MLX-4bit`; en esa configuración el proceso consumió 4,47 GB activos y 5,11 GB de pico tras una petición del gateway.
- VRAM estimada para el base en 8 bits: alrededor de 9-10 GB con overhead de contexto; en 16 bits (bf16) alrededor de 16-17 GB; cifras orientativas, no reportadas por el autor en la información disponible.
- Un RTX 4090 (24 GB) puede alojar el base en bf16 o en cuantizaciones 8/4 bits; GPUs A100 o H100 ofrecen holgura para batching y mayor contexto. No se han publicado mediciones en estas GPUs.
- En Apple Silicon, el backend MLX con base 4 bits es la ruta documentada; también se declara compatibilidad con vLLM como backend de servicio.
- No se han publicado datos de throughput ni latencia más allá de los tiempos del holdout (268,8 s para 50 ítems con el backend MLX) y la latencia de attestation de 4.118 ms en la prueba de gateway.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sunroute-solana-alpha` (v4) | LoRA sobre 8B | Entrenado a 1.536 tokens | 42/50 en holdout interno propio; 5/20 base en gauntlet OOD (sin datos propios v4) | Apache-2.0 (contribuciones); revisar base | HF, staged, 0 descargas |
| `sunroute-solana-alpha` v2 (checkpoint previo del mismo autor) | LoRA sobre 8B | 1.536 tokens en entrenamiento | 45/50 en holdout interno; 1/20 en gauntlet OOD | Apache-2.0 (contribuciones) | Archivado localmente, no publicado |
| `Qwen/Qwen3-8B` sin ajustar | 8B | No detallado aquí | 15/50 en holdout interno; 5/20 en gauntlet OOD | Apache-2.0 | Hugging Face |
| Alternativas específicas de DeFAI/Solana LoRA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de terceros en el mismo nicho (LoRA para análisis Solana/DeFAI); la comparación más cercana es el base sin ajustar y las versiones previas del propio adaptador.

## Limitaciones y advertencias

- El repositorio está marcado como staged para publicación y no tiene descargas ni likes en el momento de la consulta; el ecosistema de pruebas citado es interno del autor.
- Los benchmarks no son comparables con `Solana Bench` ni con ejecución en validador; el holdout es una suite de rúbrica y patrones.
- La mitad OOD del gauntlet muestra puntuaciones muy bajas (v2 1/20, v3 2/20, base 5/20), lo que expone el techo de capacidad de un LoRA 8B 4 bits en tareas novedosas de varios pasos; v4 no ha sido evaluado en esa prueba.
- Los 8 fallos de v4 en el holdout son errores numéricos de división larga en AMM bajo cuantización 4 bits; exige validación con aritmética exacta fuera del modelo antes de usar cifras en producción.
- Solo se declara idioma inglés (`en`); no hay soporte multilingüe acreditado para este adaptador.
- El adaptador está entrenado sobre `max_seq_length=1536`; no se documenta el comportamiento con contextos más largos.
- Riesgo de alucinación en datos on-chain y direcciones: el modelo no verifica estado de la cadena; cualquier JSON de acciones Jupiter v6 debe validarse antes de firmar o enviar.
- La contabilidad de royalties y la attestation Ed25519 pertenecen a la infraestructura local del autor y no a un servicio público; el bucle E2E fue loopback, no un despliegue público.
- Licencia Apache-2.0 para las contribuciones de SunRoute, pero es obligatorio revisar de forma separada la licencia y los términos de `Qwen/Qwen3-8B` antes de cualquier uso comercial.
- La media de puntuación en el holdout interno desciende de v2 (90 %) a v4 (84 %) por el endurecimiento del dataset; si se prioriza puntuación sobre honestidad de datos, v2 es superior en esa métrica, pero solo está archivado localmente.

## Enlaces

- Hugging Face: https://huggingface.co/josurz98/sunroute-solana-alpha
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Referencia de `Solana Bench` / `solana-gym-env` citada en la model card: `solana-foundation/solana-gym-env`
- Ficheros internos citados en la model card (no enlazados): `ml/scripts/build_training_data_v4.py`, `ml/adapters_peft/solana-alpha`, `ml/benchmarks/gateway_e2e_alpha_evidence.json`, `LICENSE`
- No se encontraron papers ni blogs adicionales en la información proporcionada.
