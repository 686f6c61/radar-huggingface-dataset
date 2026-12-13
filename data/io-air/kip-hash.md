# IO-AIR/kip-hash

## Resumen

kip-hash-v9 es un componente de preprocesamiento semantico, no un modelo generativo. Desarrollado por IO-AIR, codifica cada documento en un unico bloque aprendido de 128 bits (16 bytes) del que se derivan tres lecturas sin campos auxiliares: deduplicacion por banding de Hamming con confirmacion popcount, una puntuacion de calidad continua decodificada de los bits y un sketch de tokens top-k para destilacion de conocimiento. La version v9.1 (29 de noviembre de 2026) es la release de produccion "settled" de la campana v8->v9.

El cambio estructural respecto a v8.x es la vista de entrada aumentada del trunk: `[features proyectadas (4096) | sem-bag (96)]`, donde el sem-bag es un mapa PPMI-SVD de vectores de token interno al corpus (vocabulario de 7.906, rango 96) entrenado solo con textos del split TRAIN, sin modelo externo ni fuga de etiquetas. Este cambio eleva el techo de puntuacion continua del bloque de 0.7845 a 0.8209.

Es relevante para equipos que construyen pipelines de curacion de datos a gran escala: ofrece deduplicacion, scoring de calidad y sketch semantico en una sola pasada de 16 bytes por documento, a un coste de ~46,7 documentos por segundo en el motor de codificacion. No es un LLM: no genera texto libre ni responde instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de bloque aprendido (trunk sobre vista aumentada `[4096 features | 96 sem-bag]`), con lectores de dedup, score y KD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos completos como unidad) |
| Tipos de cuantizacion | no disponible (pesos en `v9_state.npz`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NPZ (`v9_state.npz`) + codigo Python (`kip_code_v9.py`) |

## Arquitectura y entrenamiento

El modelo aprende un unico bloque de 128 bits por documento. La entrada del trunk es la concatenacion de 4096 features proyectadas y un sem-bag de 96 dimensiones derivado de un mapa PPMI-SVD de tokens (vocabulario 7.906, rango 96) entrenado exclusivamente sobre textos del split TRAIN. Sobre ese bloque operan tres lectores independientes: deduplicacion (multi-probe Hamming banding + confirmacion popcount de bloque completo), score de calidad continuo (ensemble congelado de 5 semillas, receta round-9) y sketch KD (decodificador top-k de tokens).

El sidecar "real-KD" (v9.1, opt-in) se entrena sobre los propios codigos del bloque v9 con receta pre-registrada r13b (Adam 1e-3, batch 32, 60 epocas, hard-sign; banco de 24 shards con 2.784 documentos objetivo reales de DeepSeek-V3 mas 545 pseudo). Las anotaciones del lado de entrenamiento usan kimi-k3.1-pro (adj_hard 2.5). Se documenta un evento de restauracion (numero 5): el primer entrenamiento v9v1 se perdio por un bug de desalojo interno y se reentreno con receta identica desde la semilla pristina, reproduciendo la trayectoria RNG paso a paso.

## Capacidades

- Deduplicacion de documentos: banding multi-probe de Hamming con confirmacion popcount de bloque completo; recall_post_guard 0.9053, f1_post_guard 0.9442.
- Scoring de calidad continuo: decodificacion del score desde los bits del bloque; rho 0.7827 con ensemble de 5 semillas sobre 3.605 filas de evaluacion, MAE 0.099.
- Sketch KD de tokens top-k: `decode_kd(b, k=8)` para lane pseudo (bigram-PMI) y `decode_kd_real(b, k=8)` para lane real (top-k de DeepSeek-V3).
- Codificacion de 16 bytes por documento con throughput medido de 46,7 documentos por segundo.
- Sin dependencia de modelo externo en el front-end semantico (sem-bag entrenado solo con TRAIN).
- No soporta generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Curacion de datasets a gran escala: codificar cada documento en 16 bytes y aplicar deduplicacion por banding Hamming antes de entrenar, reduciendo el coste de almacenamiento frente a embeddings densos.
- Filtrado por calidad en pipelines de preentrenamiento: usar `decode_score_ens` para puntuar documentos y descartar los de baja calidad sin invocar un modelo grande.
- Deduplicacion near-duplicate en ingesta web: el esquema 4x16/L=64/tau=16/bp=2 permite detectar duplicados con confirmacion popcount, con 11 fusiones falsas post-guard en la configuracion de produccion.
- Destilacion de conocimiento ligera: `decode_kd` genera sketches top-k de tokens para lane pseudo, utiles para preetiquetado barato de documentos.
- Auditoria de corpus: el registro de gates y el `eval/report.json` permiten reproducir las mediciones y verificar la procedencia de cada decision.
- Indexacion semantica de bajo coste: el sem-bag de 96 dimensiones sirve como firma semantica compacta para busqueda o clustering aproximado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Score readout (n=3.605, ensemble 5 semillas) | rho 0.7827 / same-rows 0.7833 (single 0.7768), MAE 0.099 |
| recall_post_guard (config tier) | 0.9053 (empate exacto con v8.8/v8.9) |
| f1_post_guard | 0.9442 (empate exacto) |
| Fusiones falsas post-guard | 11 (empate exacto) |
| Fusiones verified-neg pre-guard | 1.197 (v8.9: 378; regresion divulgada) |
| KD readout val pmi-recall64 | 0.2715 (v8.9: 0.2656) |
| Real-KD recall64 (sidecar, ext lane) | 0.8178 (n 844, prior 0.8429) |
| Real-KD recall64 (sidecar, old lane) | 0.8224 (n 412, prior 0.8386) |
| Decoder v9 shipped, real lane | 0.6284 / 0.6323 |
| Techo H2 continuo (same-rows) | 0.8242 vs barra NV 0.8642 |
| Throughput de codificacion | 46,7 dps (v8.9: 64,9 dps; coste del sem row ~28,1%) |

## Requisitos de hardware

- No se especifican requisitos de VRAM; el modelo se distribuye como `v9_state.npz` (repo de 0,1 GB) y codigo Python, por lo que cabe en CPU y memoria RAM convencional.
- No requiere GPU para inferencia segun la informacion disponible; el throughput de 46,7 dps se midio en el harness del motor sin especificar hardware.
- Despliegue mediante la clase `KipCodeV9` del modulo `kip_code_v9.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un codificador de este tipo).
- Latencia y throughput: 46,7 documentos por segundo en codificacion; el resto de lecturas no reporta cifras.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoria (codificadores de bloque para deduplicacion y scoring). La unica referencia interna es la propia linea v8.x: v9.1 mantiene paridad exacta en recall_post_guard, f1_post_guard y fusiones falsas post-guard, con regresion divulgada en fusiones verified-neg pre-guard (1.197 frente a 378) y menor throughput (46,7 frente a 64,9 dps).

## Limitaciones y advertencias

- Los gates de adopcion pre-registrados de v9 fallaron en las clausulas de dedup (0.9053 < 0.9143; fmv 1.197 > 378); la release se publica por decision explicita del propietario (owner-override), divulgada en el artefacto.
- Regresion de fusiones verified-neg pre-guard: el guard hace ~3x mas trabajo en la configuracion tier (1.197 frente a 378 de v8.9; 522 en la config pinned de v88).
- El sidecar real-KD se entrega con veredicto `adopt: false`: no supera el prior de frecuencia en ejecucion (brecha estructural de ~0,02 medida en dos bloques).
- Techo H2 continuo de 0,8242 frente a la barra honesta NV de 0,8642: la brecha restante es comprension de texto que las features bag-of-anything no alcanzan.
- Las palancas de velocidad (sparsificacion c4-gram) se midieron como NO-GO y no se enviaron.
- El eje de vocabulario esta cerrado: la sem map enviada (top-8k-tf, df>=5, rango 96) es el optimo de su clase en ambos readouts.
- No es un modelo generativo: no debe usarse para generacion de texto, razonamiento, codigo ni对话; su uso previsto es curacion y deduplicacion de datos.
- Sesgos conocidos: no disponibles. Riesgo de alucinacion: no aplica en el sentido generativo, pero las lecturas decodificadas (score, KD) son aproximaciones con error medido (MAE 0.099 en score).
- Licencia MIT: permite uso comercial sin restricciones adicionales segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/IO-AIR/kip-hash
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
