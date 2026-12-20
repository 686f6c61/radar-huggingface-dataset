# Atlas3D/atlas-microfiche-fleas

## Resumen

`Atlas3D/atlas-microfiche-fleas` no es un modelo de lenguaje al uso, sino un paquete de artefactos atómicos empaquetados en INT4 (`uint8`, offset `+8`) derivados de ejecuciones en silicio real y verificados con SHA-256. El repositorio, publicado por Atlas3D el 20 de diciembre de 2026, agrupa tres bloques: una "microfiche" más reparación AWQ y router Belnap K6 asociada a `Qwen/Qwen3.5-4B`, un conjunto de "fleas" de destilación QR-SVD de un LoRA propio sobre `MiniMax-H3` para beatmatch reactivo al audio, y un módulo TTS clean-room bajo Apache-2.0 con alineador CTC y voces de altavoz.

El interés del paquete reside en la metodología de compresión: los artefactos se presentan como deltas o subespacios de bajo rango (r=1, r=2, r=4) que, según la model card, superan al FP16 limpio en NLL medio (2,0823 frente a 2,3787 en 6 dominios) con pesos INT4-g64 de tamaño 3,76 veces menor, y con error de ida y vuelta de empaquetado de 0,0. El pipeline declarado en Hugging Face es `text-to-speech`, la licencia es `mitnc-1.0` (etiquetada como `other`) y el tamaño del repositorio reportado es de 0,0 GB, lo que resulta consistente con artefactos del orden de kilobytes a unos pocos megabytes.

Es relevante ahora porque propone un formato de distribución de adaptaciones y subespacios cuantizados (microfiches y fleas) que no redistribuye checkpoints base ni LoRA de terceros, y porque incluye un mecanismo de detección de manipulación de pesos (Plato Key) con AUROC declarado de 1,0000, además de un libro de fallos y callejones sin salida documentado. Todo ello debe leerse con cautela: el repositorio tiene 0 descargas y 0 likes, no declara idiomas y no publica benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo completo: artefactos INT4 (microfiches, fleas de destilación QR-SVD, router Belnap K6, Plato Key) sobre `Qwen/Qwen3.5-4B` y `MiniMax-H3`; el bloque TTS usa Conv1D acústico + alineador CTC |
| Parametros totales | No disponible (los artefactos pesan entre ~0,6 KB y 3,9 MB; el modelo base `Qwen/Qwen3.5-4B` no se redistribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 empaquetado en `uint8` con offset `+8`; grupo de 64 (`INT4-g64`); reparación AWQ amortiguada (`0.04*mean(Sx^2)`) con `sqrt(Sm)`-balanceo y SVD fina de rango r=4 |
| Idiomas soportados | No disponibles (la model card menciona pruebas OOD en francés, español e italiano con abstención `[00]`) |
| Licencia | `mitnc-1.0` (campo `license: other`); el sub-repositorio `tts_cleanroom_apache2_v5` se declara explícitamente Apache-2.0 |
| Formato de pesos | `safetensors` (tensores `pA`, `sA`, `pB`, `sB`), JSON (`belnap_router_k6_nnls.json`, `export_verification_receipt.json`), `SHA256SUMS.txt` |
| Libreria declarada | `minimax-h3` |
| Tamano del repositorio | 0,0 GB (según Hugging Face) |
| Modelo base | `Qwen/Qwen3.5-4B` (finetune) |

## Arquitectura y entrenamiento

El bloque `llm_qwen35_4b/` (3,4 MB en total) contiene cuatro piezas: una hoja Microfiche de 6 dominios sobre `o_proj@r1` en INT4 empaquetado (`157 KB`, forma `[6, 8, 1, 2048/1280]`), una reparación AWQ de rango 4 con SVD fina y amortiguación (`1,2 MB`, sobrecoste del 0,066%), una base de subespacio limpia Plato Key de doble toma `L15+L31` con `k=48` más offsets medios por tile (`576 KB`), y un índice de router Belnap K6 con hash Blake2b HashTrace, separación por script Unicode y velas NNLS de 16 dimensiones en L3 (`1,5 MB`). El tamaño exacto de cable declarado es de 26.656 B por tile (26,03 KB/tile, es decir, 26,03 MB por cada 1.024 tiles residentes).

El bloque `video_minimax_h3_b3atmatch/` se obtiene destilando por QR-SVD un LoRA propio de 240,7 MB (`H3_B3ATMATCH_V5A_BRANCH_B_FRESH200`) a dos variantes INT4: r=4 (3,9 MB, compresión 62,9×, 93,17 % de energía de Frobenius retenida, `aud_cos=0,9645`) y r=2 (2,0 MB, compresión 123,6×, 90,45 % de energía, `aud_cos=0,9264`). El bloque TTS clean-room Apache-2.0 incluye esqueleto Conv1D de 4 bits (~206 KB), alineador CTC forzado con MAE de 81,75 ms frente a 197,62 ms del uniforme recortado, y dos fleas de voz de ~0,6 KB (barítono masculino y voz femenina) con compuerta de sonoridad. No se documenta número de tokens de entrenamiento ni composición del dataset; sí se menciona verificación en vivo sobre Tesla V100-32GB con recibo por dominio.

## Capacidades

- Enrutado sin oráculo con router Belnap K6: precisión declarada de 47/48 en dominio y abstención `[00]` en 24/24 casos OOD de prosa en francés, español e italiano, con deriva Microfiche de 0,000000.
- Compresión y reconstrucción INT4 con error de ida y vuelta de empaquetado de 0,0 (verificado por SHA-256).
- Detección de manipulación de pesos y adaptadores mediante Plato Key (AUROC declarado de 1,0000).
- Destilación de LoRA locales a formato flea mediante `examples/distill_any_lora.py`.
- Generación de audio TTS y canto: WAV a 24 kHz, con `fresh_spk1272_v5_singing_melody.wav` reportado con 0,00 % de WER de Whisper y 0 recortes.
- Generación de vídeo reactivo al audio en el ecosistema `MiniMax-H3`: clips de 5,17 s (124 fotogramas, 768×448, 4 pasos) con WAV estéreo de 32 kHz sin comprimir en el dataset de demos.
- Capacidades de LLM (generación de texto, código, matemáticas, tool calling, agentes) no verificables en este repositorio: los artefactos son deltas y subespacios, no un modelo autónomo.

## Casos de uso

- Auditoría de integridad de pesos en producción: aplicar Plato Key (`L15+L31`, `k=48`) sobre un checkpoint servido para detectar modificaciones no autorizadas de pesos o adaptadores, con el caveat de que no cubre inyección de prompt en texto puro.
- Distribución de adaptaciones de bajo coste: publicar deltas de rango bajo en INT4 (decenas o cientos de KB) en lugar de LoRA completos de cientos de MB, reduciendo el ancho de banda de despliegue en un factor declarado de hasta 123,6×.
- Enrutado de dominio con abstención: usar el router Belnap K6 para decidir si una consulta pertenece al dominio cubierto o debe derivarse, aprovechando la abstención `[00]` observada en 24/24 casos OOD.
- Compresión de adaptaciones de vídeo reactivo al audio: destilar LoRA de `MiniMax-H3` a fleas r=4 o r=2 según el presupuesto de fidelidad (`aud_cos` 0,9645 frente a 0,9264) para pipelines de generación de vídeo con latencia y almacenamiento restringidos.
- Síntesis de voz y canto en productos con requisitos de licencia permisiva: emplear el bloque `tts_cleanroom_apache2_v5` (Apache-2.0, sin dependencias GPL) para TTS a 24 kHz con alineación forzada de fonemas.
- Verificación reproducible de artefactos en CI: integrar `sha256sum -c SHA256SUMS.txt` y la comprobación de ida y vuelta INT4 en pipelines de publicación para garantizar que los artefactos distribuidos son bit-exactos.
- Investigación en cuantización extrema: reproducir los límites documentados (no bajar de `INT4-g64` en Gemma-4 por el acantilado de `+6,06` nats en INT3, no aplicar destilación QR-SVD a diffs SFT de peso completo) como línea base para experimentos de compresión.

## Benchmarks y rendimiento

| Metrica | Resultado declarado | Referencia |
|---|---|---|
| NLL medio, 6 dominios (INT4-g64, 3,76× menor) | 2,0823 | 2,3787 en FP16 limpio (−0,2964 nats) |
| Dominios que superan a FP16 limpio | 6/6 | — |
| Precision de enrutado en dominio | 47/48 | — |
| Abstención OOD (fr/es/it) | 24/24 con `[00]` | Deriva Microfiche 0,000000 |
| Error de ida y vuelta de empaquetado INT4 | 0,0 | — |
| AUROC de detección de manipulación (Plato Key) | 1,0000 | 0,1736 en inyección de prompt en texto puro |
| Energía de Frobenius retenida, flea r=4 | 93,17 % | 62,9× de compresión |
| Energía de Frobenius retenida, flea r=2 | 90,45 % | 123,6× de compresión |
| `aud_cos` en triple apilamiento de 5,17 s | 0,9645 (r=4) / 0,9264 (r=2) | — |
| MAE del alineador CTC | 81,75 ms | 197,62 ms del uniforme recortado |
| WER de Whisper en `fresh_spk1272_v5_singing_melody.wav` | 0,00 % | 0 recortes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible para los artefactos en sí; dependen del modelo base sobre el que se apliquen (`Qwen/Qwen3.5-4B` o `MiniMax-H3`), cuyos requisitos no se detallan.
- GPU utilizada para verificación: Tesla V100-32GB, según `export_verification_receipt.json`.
- GPU recomendadas: no disponibles; el paquete no impone requisitos propios más allá de los del modelo base.
- Cabe en GPU de consumo: no disponible; el tamaño de los artefactos (hasta 3,9 MB) es despreciable, pero la inferencia requiere cargar el modelo base.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` y la librería `atlas_microfiche_fleas` (`MicroficheSheet`); descarga con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los únicos datos temporales son la duración del clip de vídeo (5,17 s, 124 fotogramas, 4 pasos) y el MAE del alineador CTC (81,75 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Atlas3D/atlas-microfiche-fleas` | Paquete de artefactos INT4 (microfiches, fleas, router, TTS) | No disponible (artefactos de 0,6 KB a 3,9 MB) | No disponible | `mitnc-1.0` / Apache-2.0 en el bloque TTS | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen3.5-4B` | LLM base | 4B (según nombre) | No disponible en la información | No disponible en la información | Hugging Face (modelo base referenciado) |
| `MiniMax-H3` | Modelo de vídeo/audio referenciado | No disponible | No disponible | No disponible | Ecosistema referenciado por la librería `minimax-h3` |
| LoRA `H3_B3ATMATCH_V5A_BRANCH_B_FRESH200` | LoRA de vídeo reactivo al audio | No disponible (240,7 MB en disco) | No aplica | No disponible | Propiedad de Atlas3D, no redistribuido |

La comparación directa con alternativas de la misma categoría (herramientas de cuantización INT4 o de destilación de LoRA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base `Qwen/Qwen3.5-4B` o `MiniMax-H3` los artefactos no generan texto, vídeo ni audio por sí solos.
- El repositorio reporta 0 descargas y 0 likes, sin idiomas declarados y con tamaño de repo de 0,0 GB; la validación externa es inexistente en el momento de la ficha.
- Las cifras de rendimiento (NLL, AUROC, `aud_cos`, WER) proceden únicamente de la model card del autor y de un recibo de verificación propio; no hay benchmarks estándar ni evaluación independiente.
- Plato Key detecta manipulación de pesos y adaptadores (AUROC 1,0000) pero no inyección de prompt en texto puro (AUROC 0,1736): no debe presentarse como defensa frente a prompt injection.
- Límites de cuantización documentados por el autor: no cuantizar por debajo de `INT4-g64` en Gemma-4 (acantilado de `+6,06` nats en INT3) ni a INT2 en modelos de 4B; no aplicar destilación QR-SVD a diffs SFT de peso completo (solo 2,03 % de energía capturada).
- La licencia `mitnc-1.0` está etiquetada como `other` en Hugging Face y su texto no se reproduce en la información disponible; verificar `LICENSE` antes de uso comercial. Solo el sub-repositorio TTS se declara Apache-2.0.
- La model card menciona la etiqueta `text-to-speech` como pipeline, pero el paquete incluye también artefactos de LLM y de vídeo: el pipeline declarado no refleja la totalidad del contenido.
- No se documentan sesgos, riesgos de alucinación ni cobertura lingüística más allá de las pruebas OOD en francés, español e italiano.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/atlas-microfiche-fleas
- Dataset de demos (vídeo 24 fps y WAV PCM): https://huggingface.co/datasets/Atlas3D/atlas-microfiche-fleas-demos
- Repositorio GitHub (herramientas Python, ejemplos CLI y libro de compromisos): https://github.com/Atlas3DSS/atlas-microfiche-fleas
- Libro de fallos y callejones sin salida: https://github.com/Atlas3DSS/atlas-microfiche-fleas/blob/main/TRADE_OFFS_AND_NOGOODS.md
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-4B
