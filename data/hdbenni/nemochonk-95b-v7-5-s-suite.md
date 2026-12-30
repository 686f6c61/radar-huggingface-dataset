# hdbenni/NemoChonk-95B-v7.5-S-Suite

## Resumen

NemoChonk-95B-v7.5-S-Suite es un paquete modular de artefactos complementarios (adaptadores, cabezas de borrador especulativo, indexadores de contexto largo y proyector de visión) para la pila NemoChonk 95B v7.5-S, publicada por el usuario hdbenni en Hugging Face. No es un modelo de pesos completos: el repositorio contiene únicamente los companions no-cassette que se acoplan al tronco base `hdbenni/NemoChonk-95B-Core-v7.5-S-EXL3` (22,94 GiB), declarado como requisito obligatorio.

El paquete cubre cuatro bloques funcionales: bucle adaptativo V4 con halt head (8,59 M de parámetros), puentes de velocidad LC-DMoE / CD-DAB / pre-block-2 gate (3,66 MB, 1,42 MB y 0,39 MB respectivamente), cabezas de decodificación especulativa MTP-4b en formato EXL3 (27,03 MB y 47,51 MB) y el indexador de contexto largo mFlashKV-L4 (25,17 MB). El proyector de visión OpticPak 756×756 en BF16 aporta 3,34 GB y se ejecuta en RAM del host, lo que explica que el total del repositorio (3,47 GB decimales) esté dominado por ese artefacto.

Su relevancia ahora es acotada y muy específica: el repositorio se publica con etiquetas orientadas a inferencia en AMD RX 7900 XTX con cuantización EXL3 y decodificación especulativa, e incluye una política explícita de exclusión de LoRA privadas. Varios artefactos están marcados como pendientes de una ejecución nocturna ("Session 2"), por lo que el conjunto no está completo en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle adaptativo anidado (looped-transformer, config `trueloop_v4_nested_v1`), atencio NoPE-DSA, indexador mFlashKV y cabezas especulativas MTP; el paquete incluye proyector de visión ViT. Arquitectura del tronco base: no disponible |
| Parametros totales | No disponible para el modelo completo. El adaptador de halt declarado suma 8.593.241 parámetros (393.473 entrenables en la halt head) |
| Parametros activos | No disponible (el nombre del modelo base sugiere configuración A7B, sin datos confirmados en la información proporcionada) |
| Longitud de contexto | No disponible (el indexador mFlashKV-L4 declara un subgrafo de 8 hubs y 25.167.200 bytes, sin ventana máxima explicitada) |
| Tipos de cuantizacion | EXL3 (cabezas MTP `model-mtp-exl3-*`, tronco base en EXL3); adaptadores y proyector de visión en BF16 |
| Idiomas soportados | en, de |
| Licencia | `mistral-5-ecosystem-open-weight` (campo `license: other`, enlace a la página del modelo base) |
| Formato de pesos | Safetensors (BF16 y EXL3), más manifiestos JSON y reportes SHA-256 |

## Arquitectura y entrenamiento

El artefacto se organiza como un *companion suite* alrededor de un tronco base externo. El componente principal es el bucle adaptativo V4 (`v4_looper/stage15_halt_adapter.safetensors`, 17.209.626 B, 208 tensores, BF16), con configuración `trueloop_v4_nested_v1`: `span="full36"`, `mode="nested_exact"`, `kv_policy="per_loop"`, `max_k_macro=4`, `max_k_micro=3`, `sink_pin_tokens=4`, `reentry_rank=16`, `dsa_qo_rank=8`, `marlin_rank=32`, `micro_rank=8`, además de las banderas `enable_pass_attnres`, `fix_marlin_readout` y `fix_osc_scale_parity`. A ello se añaden puentes de velocidad: `v4_lc_dmoe` (3.656.192 B, variante silu; existe alternativa relu2 de 3.656.208 B), `v4_cd_dab` (1.422.168 B, puente cross-depth de rango 64/16) y `v4_pre_block2_gate` (394.932 B, compuerta causal pre-block-2).

La decodificación especulativa se apoya en dos cabezas MTP: `model-mtp-exl3-4b` (27.034.752 B, 10 tensores, K=4 base) y `model-mtp-exl3-6b5b4b` (47.511.272 B, 12 tensores, con TVP Box-Cox). El contexto largo usa `mflashkv_l4_idx_wq_b` (25.167.200 B, 8 hubs). El bloque multimodal OpticPak incluye `vision_mmproj_ema_bf16` (3.339.268.144 B, Stage-1 `c2b_756`), `opticpak_anchored_reentry_ema_bf16` (528.712 B), `vision_twin_heads` (1.575.868 B) y una compuerta `ey_gate` de rango 64. La model card no declara número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO; el autor anota una leyenda de procedencia de métricas que distingue valores medidos (`[MEASURED]`) de valores pendientes de la ejecución de Session 2.

## Capacidades

- Generación de texto y adaptación mediante bucle adaptativo (looping) con halt head entrenable que decide cuándo detener las iteraciones.
- Decodificación especulativa con cabezas MTP (K=4 base y variante 6b5b4b con transformación Box-Cox).
- Contexto largo con indexador mFlashKV-L4 (8 hubs) y soporte Declarado de NoPE-DSA.
- Multimodalidad: pipeline declarado `any-to-any` con proyector ViT OpticPak de 756×756 ejecutado en RAM del host.
- Puentes de velocidad orientados a latencia (LC-DMoE, CD-DAB, compuerta pre-block-2).
- Capacidad multilingüe limitada a inglés y alemán según los metadatos.
- Compatibilidad declarada con cuantización EXL3 y con hardware AMD RX 7900 XTX.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; las etiquetas mencionan "speculative-decoding" y "looped-transformer", sin confirmar uso agéntico.

## Casos de uso

- Servir un tronco base Mistral/NemoChonk en una RX 7900 XTX con cuantización EXL3 y cabezas MTP para reducir la latencia de decodificación en cumplimiento interactivo; el paquete está etiquetado específicamente para esa GPU.
- Ajuste fino ligero con adaptadores: los ficheros `v4_looper`, `v4_bridges` y `ey_gate` permiten modificar el comportamiento del tronco base sin licenciar un conjunto de pesos completo, con huella de 126,1 MB en companions de texto.
- Evaluación de contexto largo con el indexador `mflashkv_l4_idx_wq_b` en cargas de documentos extensos, gracias al esquema de 8 hubs y metadatos JSON de configuración.
- Demostraciones multimodales con el proyector OpticPak de 756×756 sobre imágenes en un laboratorio interactivo (espacio `hdbenni/NemoChonk-95B-v7.5-S-Lab`), aceptando el coste de 3,34 GB en RAM del host.
- Investigación sobre bucles adaptativos: el paquete incluye manifiestos, calibraciones (`stage15_halt_calibration.json`), reportes (`LCDMOE_V4_REPORT.md`, `MFLASHKV_L4_REPORT.md`) y hashes SHA-256, útil para reproducir experimentos de *looping* con número variable de iteraciones.
- Integración en pipelines de investigación de decodificación especulativa, comparando las cabezas MTP-4b (K=4) y MTP-6b5b4b sobre el mismo tronco para medir tasas de aceptación.
- Pruebas de cuantización EXL3 en hardware AMD mediante los ficheros `model-mtp-exl3-*` y el tronco base `NemoChonk-95B-Core-v7.5-S-EXL3`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente una leyenda de procedencia de métricas con valores `[MEASURED]` y `[PENDING — Session 2 Overnight Run]`, pero los únicos valores medidos que aparecen son tamaños de fichero, recuentos de parámetros y hashes; no se incluyen puntuaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Tronco base obligatorio: `hdbenni/NemoChonk-95B-Core-v7.5-S-EXL3`, 22,939880 GiB en disco; no cabe en GPU de consumo sin cuantización adicional o descarga de capas.
- Proyector de visión OpticPak: 3,34 GB en RAM del host (ViT BF16 a 756×756); no requiere VRAM si se ejecuta según lo descrito.
- Companions de texto, looper, MTP e indexador: 126,1 MB en total (126.102.578 B), con el mayor `model-mtp-exl3-6b5b4b` en 47,5 MB.
- GPU objetivo declarada: AMD Radeon RX 7900 XTX (etiqueta `rx-7900-xtx` y referencia a "live RX 7900 XTX silicon"). Compatibilidad con A100, H100 o RTX 4090: no documentada.
- Opciones de despliegue: la librería declarada es `megaslot`; vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles (las mejoras de velocidad se describen cualitativamente mediante los puentes LC-DMoE y CD-DAB, sin cifras publicadas).
- Espacio adicional en disco: 3,47 GB decimales (3,23 GiB) para este repositorio, más el tronco base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-95B-v7.5-S-Suite | Companions de 8,6 M a 3,34 GB sobre tronco 95B (A7B sugerido, no confirmado) | No disponible | Sin benchmarks publicados | `mistral-5-ecosystem-open-weight` | Público en HF, con artefactos pendientes |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (tronco base) | 95B totales (A7B por nombre) | No disponible | No disponible | Licencia Mistral del ecosistema | Público |
| `hdbenni/NemoChonk-95B-Core-v7.5-S-EXL3` (tronco requerido) | No disponible | No disponible | No disponible | No disponible | Público |
| Otros suelos comparables de 90-100B en formato EXL3 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas de terceros no está soportada por los datos proporcionados; solo pueden contrastarse los tres artefactos de la misma familia.

## Limitaciones y advertencias

- El repositorio no contiene pesos completos: sin el tronco base `NemoChonk-95B-Core-v7.5-S-EXL3` (22,94 GiB) los ficheros son inservibles por sí solos.
- Varios artefactos están marcados como `[PENDING — Session 2 Overnight Run]`, incluidos `v4_3x2_rtr_ro`, el refit Fisher-Rao de MTP-4b, `nope_fas_u_v75s` y el refit Web-GUI Stage 2 de OpticPak; la configuración completa no está disponible en el momento de la ficha.
- El fichero de visión `vision_mmproj_ema_bf16.safetensors` lleva la anotación explícita "REVIEW BEFORE PUBLIC!" y pertenece a Stage-1 (`c2b_756`), que según la model card queda retenido hasta ser sustituido por el refit Stage-2 con licencias Apache-2.0/MIT/ODC-BY.
- Licencia `mistral-5-ecosystem-open-weight` con campo `license: other`: las condiciones de uso comercial y redistribución deben consultarse en la página del modelo base; no están transcritas aquí.
- Soporte idiomático limitado a inglés y alemán según metadatos; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos: no documentados por el autor; en un paquete sin benchmarks publicados no hay evidencia cuantitativa de calidad.
- Compromiso de cuantización: las cabezas MTP están en EXL3, cuantización de baja precisión que puede degradar la tasa de aceptación especulativa; no se publican mediciones de aceptación.
- Los LoRA personales, privados o no licenciados (Slot 0/1/2/3A/3B) se excluyen por política y residen en un repositorio privado; no forman parte de esta release.
- No hay soporte declarado de tool calling, agentes, audio ni otras capacidades que suelen requerirse en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha, creado y actualizado el mismo día: no existe validación comunitaria del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hdbenni/NemoChonk-95B-v7.5-S-Suite
- Modelo base (adapter): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tronco base requerido: https://huggingface.co/hdbenni/NemoChonk-95B-Core-v7.5-S-EXL3
- Espacio interactivo de laboratorio: https://huggingface.co/spaces/hdbenni/NemoChonk-95B-v7.5-S-Lab
- Repositorio de cassettes privadas (no público): hdbenni/nemochonk-v75s-cassettes-private
- Enlace de licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
