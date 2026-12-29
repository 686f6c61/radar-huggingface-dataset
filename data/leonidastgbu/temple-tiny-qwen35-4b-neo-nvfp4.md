# LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-NVFP4

## Resumen

Temple-Tiny-Qwen35-4B-Neo-NVFP4 (v2) es una variante cuantizada en NVFP4A16 del modelo Jackrong/Qwen3.5-4B-Neo, publicada por el usuario LeonidasTGBU dentro de la familia Temple-Models. El objetivo de esta versión es reducir el peso del checkpoint en memoria (de 8,412 GB en BF16 a 4,734 GB, un 1,78x de compresión) manteniendo una fidelidad numérica alta respecto al modelo original, con un coseno medio de 0,99732 en la cuantización de 128 capas lineales y una verificación de ida y vuelta bit-exacta.

El modelo base es de tipo transformer con el identificador de arquitectura `qwen3_5_text` y etiqueta `qwen3.5-4b-neo` bajo transformers, orientado a generación de texto y conversación (etiqueta `conversational`). La contribución principal de esta variante no es el entrenamiento desde cero, sino la corrección de un fallo de coherencia en la plantilla de chat (`chat_template.jinja`) y en la configuración de generación del repositorio upstream: el modelo base inyectaba la etiqueta de apertura de razonamiento de forma incondicional, provocando fugas de la etiqueta de cierre (`5` fugas en base y `7` en la versión v1) e invalidando 1 o 2 de las 8 sondas de coherencia.

Con la corrección aplicada, esta versión v2 pasa la prueba de coherencia 8/8 con 0 fugas y mantiene métricas equivalentes al original en ARC-Challenge, PIQA y WinoGrande (macro de 3 benchmarks: 67,95% frente a 68,10% del base). El repo tiene un tamaño total de 4,8 GB y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (familia Qwen3.5-4B-Neo) |
| Parametros totales | 4B (según identificador `Qwen3.5-4B-Neo`; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16 (4-bit NVFP4 con 16-bit de activación/escala), 8-bit en tags, `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4,8 GB |
| Tamano del checkpoint cuantizado | 4,734 GB (NVFP4A16) |
| Modelo base | Jackrong/Qwen3.5-4B-Neo |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo `qwen3_5_text` con 4B de parámetros según el identificador de la familia Qwen3.5-4B-Neo. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO en el modelo base.

Esta variante v2 no se ha entrenado desde cero: parte del checkpoint `LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete` (`p3_wsp_dual_3r`), sobre el que se aplicó un SFT `Riemann-8K-SFT` en BF16 con LoRA (`r=16`, `kl_beta=0.12`, mejor paso KL-guardado en el paso 20) seguido de un merge conservador `alpha=0.50` en FP32 ("Soup Merge"). Sobre el modelo resultante se aplicó una cuantización NVFP4A16 que comprime 128 capas lineales a 4-bit, con un coseno medio de 0,99732 y verificación de ida y vuelta bit-exacta.

La corrección técnica destacable es la del gate de coherencia: el `chat_template.jinja` upstream inyectaba la etiqueta de apertura de razonamiento sin respetar `enable_thinking=False`, causando fugas de la etiqueta de cierre. La v2 añade una rama explícita para `enable_thinking is defined and enable_thinking is false`, estandariza `eos_token_id` a `[248046, 248044]` (<|im_end|>, <|endoftext|>) y `pad_token_id` a `248055`, y activa `use_cache: true` en `config.json` y `generation_config.json`.

El repo incluye además sidecars opcionales junto al checkpoint: `dflash_drafter.pt` (borrador de estados ocultos DFlash-2), `ws_loop_sidecar.safetensors` (sidecar WS-Loop `k=3` con CLR calibrado a cero inicial) y `kv_qat_fhead_sidecar.safetensors` (sidecar KV-QAT). También hay una variante hermana SuperTern-v3.5 (`...-Neutrino`, `vq4d_256`) de 2,229 GB con coseno medio 0,94707.

## Capacidades

- Generación de texto y conversación multi-turno (etiqueta `conversational`).
- Razonamiento con modo de pensamiento desactivable mediante `enable_thinking=False` (corregido en v2).
- Razonamiento de sentido común y comprensión lectora: evaluado en ARC-Challenge (52,82% `acc` / 55,55% `acc_norm`), PIQA (78,45% `acc_norm`) y WinoGrande (69,85% `acc`).
- Resolución de problemas matemáticos y seguimiento de instrucciones: la parent checkpoint reporta 71,72% en IFEval y 82,26% en GSM8K flex (datos heredados del checkpoint padre, no verificados directamente en esta versión cuantizada).
- Cuantización 4-bit compatible con `compressed-tensors` y tags `8-bit` / `endpoints_compatible`.
- Compatible con infraestructura de servidor de Hugging Face (`endpoints_compatible`).
- No hay evidencia de soporte de tool calling, agentes, visión, audio ni otras modalidades en la información disponible.

## Casos de uso

- **Atención al cliente automatizada**: conversaciones multi-turno con razonamiento interno desactivable (`enable_thinking=False`), lo que evita consumir presupuesto de tokens dentro de la fase de pensamiento y reduce latencia en producción. El modelo pasa la prueba de coherencia 8/8 con 0 fugas.
- **Despliegue en GPUs de consumo**: la cuantización NVFP4A16 reduce el checkpoint a 4,734 GB (frente a 8,412 GB en BF16), lo que permite cargar el modelo en GPUs de consumo con 8-12 GB de VRAM siempre que exista soporte NVFP4 (tarjetas NVIDIA Blackwell, por ejemplo RTX 50-series o B200).
- **Evaluación de sentido común y razonamiento**: el modelo mantiene prácticamente las métricas del base en ARC-Challenge, PIQA y WinoGrande (diferencia de -0,15 pp en el macro), lo que permite usarlo como línea base en pruebas de razonamiento de sentido común con menor huella de memoria.
- **Generación de código y matemáticas**: dado que el checkpoint padre reporta 71,72% en IFEval y 82,26% en GSM8K flex, es adecuado para tareas de generación de código y resolución de problemas matemáticos en producción, integrado en pipelines transformers.
- **Decodificación especulativa con DFlash-2**: el repo incluye `dflash_drafter.pt`, un borrador de estados ocultos que convergió de MSE 8,88961 a 0,02974 sobre los estados ocultos fusionados de la v2, utilizable para acelerar la decodificación.
- **Servidores compatibles con endpoints de Hugging Face**: el tag `endpoints_compatible` permite desplegar el modelo en infraestructura gestionada de Hugging Face sin adaptar el pipeline, aprovechando el formato `safetensors` y la librería `transformers`.

## Benchmarks y rendimiento

Los datos publicados comparan el base oficial (Jackrong/Qwen3.5-4B-Neo), la versión padre (`v1`, `p3_wsp_dual_3r`) y esta versión `v2`:

| Benchmark / metrica | Base (`Jackrong/Qwen3.5-4B-Neo`) | v1 (padre) | v2 (esta version) | Delta v2 vs Base |
|---|---:|---:|---:|---:|
| P2 Coherency Gate | 2/8 FAIL (5 fugas) | 1/8 FAIL (7 fugas) | 8/8 PASS (0 fugas) | +6/8 sondas |
| ARC-Challenge (`acc_norm`) | 54,95% | 55,55% | 55,55% | +0,60 pp |
| ARC-Challenge (`acc`) | 51,88% | 52,90% | 52,82% | +0,94 pp |
| PIQA (`acc_norm`) | 78,94% | 78,56% | 78,45% | -0,49 pp |
| WinoGrande (`acc`) | 70,40% | 70,17% | 69,85% | -0,55 pp |
| Macro 3 benchmarks | 68,10% | 68,09% | 67,95% | -0,15 pp |
| Held-out `Riemann-8K-SFT` Test NLL | — | 1,87543 | 1,77025 | -0,10518 NLL (KL de test = 0,09216) |
| Engram-v2 `L2` Causal Gate (on/off/shuf) | — | — | 0,12473 / 0,46163 / 0,28248 | Causal estricto (446 hits) |
| DFlash-2 Drafter MSE | — | — | 8,88961 -> 0,02974 | Convergencia sobre estados ocultos v2 |
| WS-Loop k=3 CLR Sidecar NLL | — | — | 0,46362 -> 0,41099 | Calibrado a cero inicial |
| KV-QAT Sidecar KL | — | — | 0,269 -> 0,178 | `expected_accept_len = 2,073` |
| Super NVFP4A16, tamano | 8,412 GB (BF16) | — | 4,734 GB | 1,78x menor, coseno medio 0,99732 |
| SuperTern-v3.5 `vq4d_256` (hermano) | 8,412 GB (BF16) | — | 2,229 GB | 3,77x menor, coseno medio 0,94707 |

Nota: IFEval 71,72% y GSM8K flex 82,26% se reportan para el checkpoint padre (`Temple-Tiny-Qwen35-4B-Neo-Complete`), no verificados de forma independiente sobre esta variante cuantizada.

## Requisitos de hardware

- **VRAM estimada**: el checkpoint NVFP4A16 ocupa 4,734 GB en disco, por lo que la inferencia requiere aproximadamente 5-7 GB de VRAM incluyendo overhead de activaciones, caché KV y contexto (según longitud de contexto, no disponible). El original en BF16 ocupa 8,412 GB.
- **GPUs recomendadas para NVFP4**: NVIDIA Blackwell (RTX 50-series, B200) o GPUs con soporte nativo NVFP4. En GPUs Ampere (A100) o Hopper (H100) el soporte NVFP4 puede requerir kernels específicos, por lo que conviene consultar la compatibilidad con `compressed-tensors`.
- **GPU de consumo**: sí cabe en tarjetas de consumo con 8 GB o más de VRAM (por ejemplo RTX 4060 Ti 8 GB o superiores) siempre que el hardware soporte NVFP4; en GPUs sin soporte NVFP4 habría que descomprimir a BF16 y usar el modelo en ~8,4 GB.
- **Opciones de despliegue**: `transformers` (librería declarada), servidores compatibles con endpoints de Hugging Face (tag `endpoints_compatible`); otros motores no se mencionan en la información disponible.
- **Latencia y throughput**: no disponibles. El repo incluye sidecars de decodificación especulativa (`dflash_drafter.pt`, WS-Loop, KV-QAT) que el autor declara calibrados para acelerar los turnos, pero no se publican cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Qwen35-4B-Neo-NVFP4 (v2) | 4B (recuento sin verificar) | no disponible | ARC-C acc_norm 55,55%; PIQA 78,45%; WinoGrande 69,85% | Apache-2.0 | Hugging Face |
| Jackrong/Qwen3.5-4B-Neo (base BF16) | 4B | no disponible | ARC-C acc_norm 54,95%; PIQA 78,94%; WinoGrande 70,40% | Apache-2.0 (según base) | Hugging Face |
| LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete (padre, BF16) | 4B | no disponible | IFEval 71,72%; GSM8K flex 82,26% | Apache-2.0 | Hugging Face |
| SuperTern-v3.5 `...-Neutrino` (hermano, `vq4d_256`) | 4B | no disponible | Coseno medio 0,94707; 2,229 GB | Apache-2.0 | Hugging Face |

No se disponen de otros modelos externos comparables en la información proporcionada; las alternativas cercanas son variantes del mismo linaje.

## Limitaciones y advertencias

- **Recuento de parámetros sin verificar**: la etiqueta indica 4B y la arquitectura `qwen3_5_text`, pero el recuento no está confirmado; no se deben inferir tamaños de VRAM más allá de lo que ocupa el checkpoint (4,734 GB) sin validación adicional.
- **Contexto e idiomas no disponibles**: no se publica longitud de contexto ni lista de idiomas soportados, por lo que no se pueden garantizar casos de uso multilingües ni ventanas largas.
- **Sesgos**: no hay análisis de sesgos del modelo base ni de esta variante; el modelo hereda los sesgos del dataset de entrenamiento de Qwen3.5-4B-Neo.
- **Riesgo de alucinación**: el modelo base es un transformer de lenguaje de 4B; no hay datos de mitigación específica de alucinaciones distintas del gate de coherencia (que solo valida formato, no veracidad).
- **Compatibilidad NVFP4**: requiere soporte del hardware y del stack de ejecución para NVFP4; en GPUs más antiguas la ventaja de memoria se pierde si hay que descomprimir.
- **Sidecars opcionales no integrados por defecto**: `dflash_drafter.pt`, `ws_loop_sidecar.safetensors` y `kv_qat_fhead_sidecar.safetensors` requieren cargarse explícitamente y calibración; su uso no está documentado fuera de los receipts incluidos.
- **Dependencia del template de chat corregido**: la corrección vive en `chat_template.jinja`; si un pipeline reemplaza la plantilla por la original, reaparecerán las fugas de la etiqueta de cierre y el fallo de coherencia.
- **Licencia Apache-2.0**: permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base `Jackrong/Qwen3.5-4B-Neo` y de la familia Qwen subyacente antes de producción.
- **Descargas y likes a cero**: el modelo se creó el 2026-12-28 y no tiene adopción comunitaria; no hay evidencia externa de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-NVFP4
- Modelo base: https://huggingface.co/Jackrong/Qwen3.5-4B-Neo
- Checkpoint padre: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete
- Receipts incluidos en el repo: `qwen35_4b_neo_v2_complete_receipt.json`, `coherency_v2_merged.json`, `coherency_v2_merged.md`, `h2h_eval_summary.json`
- Script de verificación citado: `bench/check_p2_coherency.py` (dentro del repo)
- No se han encontrado en la información disponible papers, blogs ni demos adicionales.
