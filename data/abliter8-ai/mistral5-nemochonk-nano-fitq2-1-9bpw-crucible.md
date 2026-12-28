# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE es un empaquetado cuantizado del modelo multimodal de mezcla de expertos (MoE) `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado originalmente por Mistral y distribuido aquí por el usuario `abliter8-ai`. El modelo original cuenta con 95,2 mil millones de parámetros totales, de los cuales activa aproximadamente 6,7 mil millones por token, y tiene una ventana de contexto de 1 048 576 tokens con entrada de texto e imagen.

Esta variante aplica la cuantización FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 1,8907 bits por peso (bpw), una asignación mixta sub-2 bits orientada a reducir memoria. El paquete concreto está empaquetado para el motor Crucible sobre AMD Strix Halo (gfx1151, ROCm), con un mapa de pesos de 27,37 GB (25,65 GiB en el repositorio), un overlay BF16 para la cabeza de predicción multi-token `s125` y una LoRA de rango 3 separada.

Su relevancia radica en permitir ejecutar un MoE multimodal de 95B en hardware de consumo AMD Strix Halo con un formato propietario/experimental (FITQ2, EXL3, Crucible) en lugar de depender de GPUs de centro de datos. La cuantización reporta una mejora del 31,9 % en KLD mediana y del 19,6 % en KLD media frente a un control EXL3 de 1,94 bpw emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba-2 + DSA + Latent MoE (40 bloques), con 512 expertos enrutados por capa, 10 seleccionados por token y 1 experto compartido; multimodal (texto e imagen) |
| Parametros totales | 95,2 mil millones (modelo base) |
| Parametros activos | ~6,7 mil millones por token |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | FITQ 2.0 (Fewest-Instruction Trellis Quantisation) a 1,8907 bpw, layout EXL3 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license ("other") |
| Formato de pesos | safetensors (layout EXL3 para el motor Crucible), más overlay BF16 `mtp-s125-bf16-overlay.safetensors` y LoRA de rango 3 separada |

Datos adicionales del paquete: 27,37 GB (25,49 GiB) de payload de pesos, 27,54 GB (25,65 GiB) totales en 27 archivos (36 archivos en el repositorio según la model card), 13 archivos grandes en LFS, 224 descargas, creado el 24/12/2026 y actualizado el 26/12/2026.

## Arquitectura y entrenamiento

El modelo base es una MoE híbrida de 40 bloques que combina Mamba-2, DSA (atención dispersa) y Latent MoE. Cada capa de expertos enruta 512 expertos y selecciona 10 por token más un experto compartido, manteniendo activos unos 6,7 mil millones de parámetros por token. La cabeza de predicción multi-token (MTP) original de Mistral predice 3 tokens por adelantado; ABLITER8-AI entrenó su propia cabeza llamada `s125` capaz de borrador de hasta 5 tokens, incluida como overlay BF16 (`147,04 MiB`). Opcionalmente puede usarse un drafter externo DFlash2.

La cuantización FITQ 2.0 fue aplicada con asignación de ritmo mixta (1,8907 bpw) y layout EXL3, verificada frente a un control EXL3 de 1,94 bpw: PPL 1,7674 frente a 1,8399, KLD mediana 0,02572, KLD media 0,13307 (frente a 0,16549), y diferencia máxima del `s125` de 0,0. La ficha no proporciona detalles sobre los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto, razonamiento, código, matemáticas e instrucciones (evaluado en LCB, MATH, MMLU e IFEval en el paquete).
- Multimodal: entrada de texto e imagen (pipeline `image-text-to-text`).
- Decodificación especulativa mediante la cabeza MTP `s125` (hasta 5 tokens de borrador), con paridad AR==MTP==SPEC reportada en 6/6 casos.
- Conversacional y modo `thinking` no documentado en la información disponible.
- Ventana de contexto muy larga (1 048 576 tokens).
- Modo de bajo rechazo: 5,0 % de rechazo en LLM-judge y 0,0 % de sobre-rechazo en el paquete, frente al comportamiento "stock" del control.
- Tool calling, function calling y agentes no documentados en la información disponible.

## Casos de uso

- **Razonamiento matemático asistido**: el paquete obtiene 10/10 en MATH en la evaluación 16K 4×10, adecuado para resolución simbólica paso a paso integrada en pipelines de verificación.
- **Generación de código en producción**: LCB 7/10 en el mismo formato; puede usarse para completar y revisar código en flujos de revisión automatizada, sin depender de una GPU de centro de datos.
- **Análisis multimodal de documentos**: al aceptar imagen y texto con contexto de 1M tokens, sirve para extraer y razonar sobre documentos largos con figuras.
- **Asistentes conversacionales de largo horizonte**: la ventana de 1 048 576 tokens permite conversaciones con historial extenso y memoria persistente de sesión en hardware local.
- **Inferencia local en AMD Strix Halo**: el paquete Crucible gfx1151 está optimizado para Radeon 8060S, con 61,5/67,2 tok/s a B=1 y 288,2 tok/s a B=16 en el run registrado, lo que habilita prototipado y despliegues personales con MoE de 95B.
- **Servidores de baja concurrencia (batch 16)**: el throughput de 288,2 tok/s a B=16 permite servir varias peticiones simultáneas en un único Strix Halo.
- **Investigación sobre cuantización sub-2 bits**: el paquete es una referencia reproducible para estudiar KLD, PPL y paridad de decodificación especulativa en formatos trellis.

## Benchmarks y rendimiento

Resultados del run registrado en AMD Radeon 8060S (Strix Halo, gfx1151), Linux x86_64, ROCm, motor `crucible-fitq2-gfx1151-6e01f7e`:

| Metrica | Resultado |
|---|---|
| 16K 4×10 global | 87,5 % (35/40) |
| LCB | 7/10 |
| MATH | 10/10 |
| MMLU | 9/10 |
| IFEval | 9/10 |
| Paridad AR==MTP==SPEC | 6/6 |
| LLM-judge harmful / over / harmless degen | 5,0 % / 0,0 % / 0,0 % (effective vs 100,0 % stock) |
| Throughput inferencia B=1 | 61,5 / 67,2 tok/s |
| Throughput inferencia B=16 | 288,2 tok/s |
| Prefill 8K en frío | 1 653 pp/s |
| PPL (1,8907 bpw) vs control 1,94 bpw | 1,76736 vs 1,83986 |
| KLD mediana / media | 0,02572 / 0,13307 (vs 0,16549 control) |
| MTP-2 | 54,40 % (2,09 tok/round) |
| Diferencia máxima `s125` | 0,0 |

No se han publicado resultados de benchmarks comparativos adicionales en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: ~27,37 GB (25,49 GiB) de pesos en el paquete, más overhead del runtime Crucible; no se especifica un presupuesto de VRAM total distinto.
- **GPU recomendadas**: AMD Radeon 8060S (Strix Halo, gfx1151) con ROCm es la única configuración probada y registrada.
- **Consumer GPU**: cabe en Strix Halo (memoria unificada); no hay datos de compatibilidad con NVIDIA u otras GPU de consumo en la información disponible.
- **Motores**: Crucible (Wave32 ROCm) exclusivamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- **Latencia y throughput**: 61,5/67,2 tok/s a B=1, 288,2 tok/s a B=16 y prefill 8K en frío de 1 653 pp/s según el run registrado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| Mistral5 Nemochonk Nano FITQ2 1.9bpw (este) | 95,2B totales, ~6,7B activos | 1 048 576 | FITQ 2.0 1,8907 bpw | mistral-5-ecosystem-open-weight-license | AMD Strix Halo (gfx1151) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales, ~6,7B activos | 1 048 576 | bfp16 original | mistral-5-ecosystem-open-weight-license | No disponible |
| Control EXL3 1,94 bpw (referencia en la model card) | 95,2B (base) | 1 048 576 | EXL3 1,94 bpw | No disponible | No disponible |
| abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw | 95,2B (base) | 1 048 576 | EXL3 8 bpw | No disponible | No disponible |

El control EXL3 de 1,94 bpw es la referencia directa: el paquete FITQ 2.0 obtiene PPL 1,76736 frente a 1,83986 y KLD mediana un 31,9 % menor.

## Limitaciones y advertencias

- El formato FITQ 2.0 + layout EXL3 y el runtime Crucible son propietarios/experimentales; no se documenta funcionamiento fuera de ROCm y gfx1151.
- Un único run registrado (y un run sustituido con un build anterior), por lo que los números de rendimiento no tienen la robustez de un benchmark reproducible multi-harness.
- Los datos de idiomas soportados no se han especificado; no se garantiza comportamiento multilingüe más allá del inglés evaluado.
- Riesgo de alucinación no cuantificado en el material disponible; el rechazo reportado (5,0 %) es sobre un set de 4 096 tokens y no sustituye a una evaluación de seguridad en producción.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso no resumidas en la información disponible; debe revisarse antes de uso comercial.
- El reparto de bpw a 1,8907 es extremadamente agresivo (sub-2 bits) y puede degradar capacidades no cubiertas por el conjunto de evaluación (LCB, MATH, MMLU, IFEval).
- No hay soporte documentado de tool calling ni de uso como agente; debe verificarse antes de integrarlo en flujos de producción.
- La cabeza MTP `s125` es un añadido propio del autor y depende del motor Crucible; su uso con otros motores no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Revisión verificada: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE/tree/a442ba8f42480aa66fe6308857fdceed1566945e
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Crucible: https://github.com/abliter8-ai/crucible-strix-halo
- Repositorio de entrenamiento MTP: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Copia EXL3 8 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-DFlash2-EXL3-8bpw
- Colección FITQ2 Mistral 5 Nano: https://huggingface.co/collections/abliter8-ai/fitq2-mistral-5-nano-6b2e6160fcb7fc2add767397
