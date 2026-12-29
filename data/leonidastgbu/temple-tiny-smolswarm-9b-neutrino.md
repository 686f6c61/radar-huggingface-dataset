# LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Neutrino

## Resumen

Temple-Tiny-SmolSwarm-9B-Neutrino (v2) es un ajuste fino derivado de HuggingFaceSwarms/SmolSwarm-9B con arquitectura `qwen3_5_text` (transformer de texto) y aproximadamente 3,82 mil millones de parámetros, publicado por el usuario LeonidasTGBU. Resuelve problemas de generación de texto conversacional y razonamiento en inglés sobre una base comprimida y cuantizada, reduciendo el footprint del checkpoint original en BF16 (17,9 GB) hasta 5,92 GB mediante la variante SuperTern-v3.5 (`vq4d_256`).

La relevancia inmediata del modelo es su doble objetivo: mantener el rendimiento del padre (`p3_wsp_dual_3r`, ARC-C 59,04 %, PIQA 80,20 %, WinoGrande 71,90 %, GSM8K 84,00 %) mientras reduce el tamaño del repo un 3,03x y añade sidecars de inferencia (drafters DFlash-2, WS-Loop k=3 y KV-QAT r18) que habilitan decodificación especulativa y estabilidad de contexto largo.

El ecosistema de etiquetas (`runa-os`, `temple-models`, `supertern-v3.5`, `dflash2`, `engram-v2`, `ws-loop`, `kv-qat`) revela que el modelo está pensado para un stack de serving propio del autor más que para uso genérico, aunque es compatible con `transformers` y `safetensors`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`) |
| Parámetros totales | 3.823.849.984 (≈3,82 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | SuperTern-v3.5 `vq4d_256` (5,92 GB, 200 lineales cuantizadas, mean_cos 0,94736); NVFP4A16 / Super NVFP4 (10,29 GB, 128 lineales, mean_cos 0,99552); BF16 base de 17,91 GB |
| Idiomas soportados | No disponible en la model card (los benchmarks son en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea el backbone `qwen3_5_text` del repositorio base HuggingFaceSwarms/SmolSwarm-9B, un transformer de texto puro con aproximadamente 3,82 B de parámetros en los metadatos del Hub. El ajuste se realizó mediante un LoRA BF16 de rango 16 sobre `Riemann-8K-SFT` con anclaje KL (`kl_beta=0.15`, mejor paso 15) y un *soup merge* FP32 con alpha óptimo de 0,55, partiendo del checkpoint canónico `LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete` (`p3_wsp_dual_3r`).

Sobre esa base se aplicaron técnicas de compresión y componentes auxiliares propios: cuantización SuperTern-v3.5 (`vq4d_256` sobre 200 lineales), una variante NVFP4A16 por separado, un drafter oculto DFlash-2 (`dflash_drafter.pt`, MSE de 3,48103 a 0,06055), un sidecar WS-Loop k=3 (`ws_loop_sidecar.safetensors`, NLL de 0,45779 a 0,37187) y un sidecar KV-QAT `r18` de 13,15 MB con 71 tensores. Además, la compuerta causal en vivo de Engram-v2 reporta valores L2 de 0,12902 / 0,45790 / 0,39961 en modo on/off/shuf, lo que confirma causalidad estricta con 446 aciertos. No se documenta composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en turnos múltiples sobre la base `SmolSwarm-9B`.
- Razonamiento de sentido común y conocimiento general (ARC-Challenge, PIQA, WinoGrande).
- Razonamiento matemático de nivel escolar (GSM8K, 84,00 % en smoke de 50 casos).
- Seguimiento de instrucciones evaluado en el padre (IFEval 46,77 %, no reevaluado en v2).
- Múltiples variantes cuantizadas (SuperTern-v3.5 y NVFP4A16) para reducir memoria sin retrain.
- Sidecars opcionales de decodificación especulativa (DFlash-2) y estabilidad de memoria (KV-QAT, WS-Loop).
- Tool calling, agentes, visión y audio: no disponibles en la información proporcionada.
- Multilingüe: no disponible, no se documentan idiomas.

## Casos de uso

- Chat conversacional ligero en local: gracias a un checkpoint cuantizado de 5,92 GB, puede ejecutarse en una RTX 3090/4090 con margen para contexto y batch moderado, cubriendo diálogos en turnos cortos en inglés.
- Asistentes embebidos en dispositivos de borde: la variante SuperTern-v3.5 reduce un 3,03x el tamaño BF16 y permite despliegue en GPUs de 8-12 GB mediante llama.cpp u Ollama si se generan GGUF compatibles (no se ofrecen de serie).
- Razonamiento matemático asistido: con 84,00 % en GSM8K (smoke de 50 casos) puede servir de corrector y generador de soluciones paso a paso en herramientas educativas de baja latencia.
- Evaluación de pipelines de cuantización: útil como caso de estudio para desarrolladores que comparan SuperTern-v3.5 frente a NVFP4A16 (mean_cos 0,94736 frente a 0,99552) en la misma arquitectura.
- Generación especulativa acelerada: el drafter DFlash-2 permite integrar decodificación especulativa en servicios propios con vLLM/HF transformers, reduciendo la latencia en tareas repetitivas.
- Investigación sobre text-generation con coherencia controlada: la compuerta P2 Coherency (8/8 PASS, 0 leaks) y el test held-out de Riemann-8K-SFT (NLL 1,81638) permiten reproducciones reproducibles para estudios de SFT con anclaje KL.

## Benchmarks y rendimiento

| Benchmark / métrica | Gen-0 base (`SmolSwarm-9B`) | Padre (`p3_wsp_dual_3r`) | v2 (Neutrino) | Delta v2 vs Padre |
|---|---:|---:|---:|---:|
| ARC-Challenge (`acc_norm`) | 56,66 % | 59,04 % | 59,13 % | +0,09 pp |
| ARC-Challenge (`acc`) | 54,86 % | 58,36 % | 57,51 % | −0,85 pp |
| PIQA (`acc_norm`) | No disponible | 80,20 % | 80,30 % | +0,10 pp |
| WinoGrande (`acc`) | No disponible | 71,90 % | 71,98 % | +0,08 pp |
| Macro 3 benchmarks | No disponible | 70,38 % | 70,47 % | +0,09 pp |
| GSM8K smoke (`limit=50`, flex) | No disponible | 84,00 % | 84,00 % | +0,00 pp (padre full: 81,65 %) |
| Riemann-8K-SFT Test NLL | No disponible | 1,90525 | 1,81638 | −0,08887 NLL (KL 0,03704, alpha 0,55) |
| Engram-v2 L2 causal (on / shuf / off) | No disponible | No disponible | 0,12902 / 0,39961 / 0,45790 | 446 hits; orden causal estricto |
| DFlash-2 Drafter MSE | No disponible | No disponible | 3,48103 → 0,06055 | Converge |
| WS-Loop k=3 NLL | No disponible | No disponible | 0,45779 → 0,37187 | Sidecar calibrado, `passed=True` |
| NVFP4A16 tamaño | 17,908 GB (BF16) | — | 10,287 GB | 1,74x menor, mean_cos 0,99552 |
| SuperTern-v3.5 (`vq4d_256`) tamaño | 17,908 GB (BF16) | — | 5,920 GB | 3,03x menor, mean_cos 0,94736 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB para la variante SuperTern-v3.5 (`vq4d_256`, 5,92 GB de pesos), ~10,3 GB para NVFP4A16, ~17,9 GB para BF16; añadir 1-2 GB de overhead para KV-cache y activaciones.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090 (variante `vq4d_256` sin problemas); L40S, A6000 y A100-40GB para BF16 o batch grande; NVFP4A16 requiere soporte nativo NVFP4 para máximo rendimiento.
- Compatibilidad con GPU de consumo: sí en RTX 4090/3090 (24 GB) y en tarjetas de 16 GB; en 12 GB solo con la cuantización SuperTern y contexto corto; en 8 GB con cuantizaciones adicionales no oficiales.
- Opciones de despliegue: `transformers` (safetensors es el formato nativo), vLLM/TGI como backends generales de safetensors; llama.cpp/Ollama solo si se generan GGUF a partir de los pesos (no publicados en el repo).
- Latencia y throughput: no publicados; el drafter DFlash-2 sugiere soporte de decodificación especulativa, pero no se reportan tokens por segundo ni ms por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Temple-Tiny-SmolSwarm-9B-Neutrino (v2) | ≈3,82 B | No disponible | ARC-C 59,13 %; PIQA 80,30 %; WinoGrande 71,98 %; GSM8K 84 % (smoke) | Apache 2.0 | Hugging Face |
| SmolSwarm-9B (Gen-0 base) | ≈3,82 B | No disponible | ARC-C 56,66 %; GSM8K no disponible | Apache 2.0 (según repo base) | Hugging Face |
| Temple-Tiny-SmolSwarm-9B-Complete (`p3_wsp_dual_3r`) | ≈3,82 B | No disponible | ARC-C 59,04 %; PIQA 80,20 %; WinoGrande 71,90 %; GSM8K 81,65 % full | Apache 2.0 | Hugging Face |
| Alternativas de tamaño parecido (Qwen3-4B, Gemma 3 4B, Llama 3.2 3B) | 3-4 B | 8K-128K | no disponible en la información suministrada | Varía por modelo | Hugging Face |

Las alternativas comerciales solo se citan como referencia de categoría; no hay cifras comparables verificadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo base es conversacional en inglés y su dataset de entrenamiento no se describe, así que el riesgo de sesgo no está caracterizado.
- Alucinación: sin datos de evaluación de fidelidad ni de calibración; los resultados ARC/PIQA/WinoGrande moderados (69-80 %) no garantizan fiabilidad en producción.
- Idiomas: la model card no declara idiomas soportados; los benchmarks son en inglés y no hay resultados multilingües.
- Contexto: la longitud máxima no se especifica en los metadatos ni en la card; asumir ventanas cortas hasta verificación empírica.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no acompaña carta de exención de responsabilidad ni evaluación de seguridad; revisar los sidecars (`kv_qat_fhead_sidecar.safetensors`, `ws_loop_sidecar.safetensors`, `dflash_drafter.pt`) como artefactos experimentales.
- Variantes cuantizadas: SuperTern-v3.5 (`mean_cos` 0,94736) degrada más que NVFP4A16 (0,99552); usar la variante `vq4d_256` con cautela en tareas sensibles a exactitud.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin señales de uso comunitario ni pruebas independientes; el modelo está recién publicado (creado y actualizado el 2026-12-29).
- El nombre del repo indica "9B" pero los metadatos del Hub reportan 3,82 B de parámetros totales; interpretar las referencias a "9B" del autor como etiqueta del proyecto, no como cifra real de parámetros.
- Riesgo de drifting entre checkpoints: v2 se basa en `p3_wsp_dual_3r`, un checkpoint derivado; conviene anclar las evaluaciones a los receipts incluidos (`smolswarm_9b_v2_complete_receipt.json`, `coherency_v2_merged.json`, `h2h_eval_summary.json`).

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Neutrino
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Checkpoint padre completo: https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Complete
- Receipts citados en la card: `smolswarm_9b_v2_complete_receipt.json`, `coherency_v2_merged.json`, `coherency_v2_merged.md`, `h2h_eval_summary.json` (archivos del repo del modelo)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
