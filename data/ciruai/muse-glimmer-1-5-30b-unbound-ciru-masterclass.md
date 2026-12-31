# ciruai/Muse-Glimmer-1.5-30B-Unbound-Ciru-MASTERCLASS

## Resumen

Muse Glimmer 1.5 30B Unbound · Ciru MASTERCLASS es una edición cuantizada y optimizada para hardware AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S) del modelo multimodal `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, un VLM de 30B parámetros con contexto nativo de hasta 1M tokens. La publica el usuario `ciruai` sobre el modelo base de nokeep y el drafter `meta-models/Muse-Glimmer-1.5-30B-assistant` (DFlash-2).

El problema que resuelve es ejecutar un modelo multimodal con la mitad de contexto de 1M en un SoC de memoria unificada con un motor propio en C++20/HIP (`muse15-halo` v2.3) que usa INT4 WMMA nativo (`IU4_G256_SYM`) y decodificación especulativa DFlash-2 con verificación sin pérdida (Coupled Gumbel-Max). Es relevante porque lleva el modelo a un `17.87 GiB` de footprint de texto + drafter, una huella muy inferior a la del modelo en BF16.

Es una variante "uncensored/abliterated": se ha eliminado el entrenamiento de rechazo del modelo original, por lo que responde a peticiones sensibles sin capas de seguridad. Además combina cuantizaciones mixtas: 4.06 bpw en las capas masivas L04–L51 y 6.25 bpw en las capas iniciales sensibles, KV cache y `lm_head`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM image-text-to-text) con codificador de visión ViT-G/14 de 50 capas; decodificación especulativa DFlash-2 |
| Parámetros totales | 30B (nominal; el repo pesa 23.1 GB) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens (contexto nativo); KV cache F16 paginada |
| Tipos de cuantización | Cuantización mixta: `IU4_G256_SYM` 4.0625 bpw (rotación H_256) en L04–L51 (`attn_qgate`, `mlp_gu`, `mlp_down`); `G6U_Fscale` 6.25 bpw en L00–L03, `attn_kv`, `attn_o` y `lm_head`; embeddings en BF16 exacto; visión BF16 bit-exacta; drafter en `IU4_G256_SYM` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Pesos propios del motor `muse15-halo` (IU4/G6U calibrados con GPTQ/LDLQ y rotación Hadamard); no se indica safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de 30B parámetros con un codificador de visión ViT-G/14 de 50 capas (3.58 GiB en BF16, 809/809 tensores verificados bit-exactos) y un decodificador de texto de 52 capas. El autor añade decodificación especulativa con el drafter DFlash-2 de Meta (`Muse-Glimmer-1.5-30B-assistant`), empaquetado en `IU4_G256_SYM`, con un `lm_head` de vocabulario completo (202.048 entradas) repackeado en IU4 y verificación lossless mediante Coupled Gumbel-Max, capturada en `hipGraph`.

No se realiza entrenamiento nuevo del modelo: la cuantización se calibra desde los pesos BF16 de `nokeepai/Muse-Glimmer-1.5-30B-Unbound` con hessianos Col-GPTQ/LDLQ de rango completo sobre 183K tokens limpios en BF16. La variante `Unbound` elimina el entrenamiento de rechazo del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El motor (`muse15-halo` v2.3) implementa doble modo de prefill: `W4A8` exacto por defecto y `W4A4` opcional más rápido.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de hasta 1M tokens.
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`), con codificador de visión ViT-G/14.
- Razonamiento y matemáticas (el autor reporta hasta 71.7 tok/s en el dominio `math` con decodificación especulativa).
- Generación de código (dominio `code` medido en los benchmarks del autor).
- Razonamiento de largo contexto: 9/9 needles de passkey hasta 131K tokens.
- Modo "Unbound" sin rechazos: 0/6 rechazos en la puerta de paridad de rechazo del autor.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio o function calling.

## Casos de uso

- Análisis de documentos extensos en local: con contexto nativo de 1M tokens y KV cache F16 paginada, el modelo puede procesar libros o expedientes completos en un único prompt en un Strix Halo de 128 GB.
- Extracción de información de imágenes y PDF escaneados: el codificador ViT-G/14 permite tareas image-text-to-text (OCR, descripción, preguntas sobre imágenes) sin depender de la nube.
- Asistentes de código en estación local: el dominio `code` rinde 31.4 tok/s en greedy con DFlash-2 sobre `muse15-halo`, suficiente para autocompletado y revisión en un equipo de escritorio.
- Investigación de seguridad y red-team sin restricciones de rechazo: el modo Unbound responde a peticiones sensibles directamente, útil para estudios de robustez (con salvaguardas propias).
- Evaluación de cuantizaciones en hardware AMD: el repo incluye recibos de benchmarks (KL, Top-1, latencia) que sirven para comparar `IU4` W4A8 frente a W4A4 y frente al hermano CROWN de 7.25 bpw.
- Despliegue de IA privada sin GPU dedicada: el paquete de 17.87 GiB de texto + drafter cabe en memoria unificada de 128 GB junto con el tower de visión (3.58 GiB) y el resto del sistema.
- Procesamiento batch en servidor: 199.2 tok/s agregados a B=16 con `hipGraph` permite servir múltiples usuarios concurrentes en un único equipo Strix Halo.

## Benchmarks y rendimiento

Datos reportados por el autor y medidos en Ciru (AMD Strix Halo 128 GB, `muse15-halo` v2.3) frente al oráculo BF16/FP32 de Unbound:

| Métrica | Unbound MASTERCLASS (este repo) | Unbound CROWN |
|---|---|---|
| Cuantización | L04–L51 `4.06 bpw` IU4; sensibles y head `6.25 bpw` G6U | 52L + `lm_head` `7.25 bpw` G7U_Fscale |
| Huella texto + DFlash-2 | `17.87 GiB` (`18.51 GiB` residente) | `27.16 GiB` (`27.80 GiB` residente) |
| KL 8 dominios (media / mediana) ↓ | `0.043987` / `0.007614` (W4A8) · `0.129986` (W4A4) | `0.006565` / `0.000098` |
| Top-1 match 8 dominios ↑ | `92.68%` (W4A8) · `84.95%` (W4A4) | `98.85%` (Top-10 `9.78/10`) |
| Decode B=1 (`hipGraph`) | `13.49 tok/s` (`74.1 ms/step`) | `9.02 tok/s` (`110.8 ms/step`) |
| Decode B=16 (`hipGraph`) | `199.2 agg tok/s` (`80.3 ms/step`) | `136.6 agg tok/s` (`117.1 ms/step`) |
| DFlash-2 pooled T=0 / T=1.0 | `35.7 tok/s` (`3.18 tok/rd`) / `33.3 tok/s` (`3.02 tok/rd`) | `25.9 tok/s` (`3.35 tok/rd`) / `25.1 tok/s` (`3.28 tok/rd`) |
| Prefill PP4096 en frío | `554.1 tok/s` exacto / `806.6 tok/s` W4A4 opcional | `548.9 tok/s` (`7.46 s`) |
| Passkey 8K / 32K / 131K | `9/9` (100%) | `9/9` (100%) |
| Paridad de chunks 8K | `KL 0.00000` / 100% Top-1 | `KL 0.00000` / 100% Top-1 |

Throughput por dominio DFlash-2 (160 tok/prompt, T=0 greedy / T=1.0, top_p 0.95, top_k 64):

| Dominio | Greedy (`tok/rd` · `tok/s`) | Muestreo (`tok/rd` · `tok/s`) |
|---|---|---|
| `code` | `2.81` · `31.4` | `2.76` · `30.4` |
| `math` | `6.40` · `71.7` | no disponible en la información |

Smoke y puertas de calidad: `6/6` smoke del servidor, visión PASS, `0/6` rechazos.

## Requisitos de hardware

- VRAM/memoria: `17.87 GiB` de texto + drafter (`18.51 GiB` residente con cabecera IU4 de draft) más `3.58 GiB` del tower de visión en BF16, con KV cache F16 paginada (crece con el contexto hasta 1M tokens).
- Plataforma objetivo: AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S) con 128 GB de memoria unificada y stack ROCm/HIP.
- GPU recomendadas: no se documentan otras; el motor `muse15-halo` v2.3 es específico para `gfx1151`.
- Cabe en consumer GPU: no disponible. El repositorio de 23.1 GB y el formato IU4 propietario no son directamente ejecutables en GPU NVIDIA/AMD de escritorio sin conversión.
- Opciones de despliegue: motor propio C++20/HIP `muse15-halo` v2.3 (servidor incluido); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: `13.49 tok/s` en decode B=1 (`74.1 ms/step`), `199.2 tok/s` agregados a B=16, `554.1 tok/s` de prefill PP4096 exacto y hasta `806.6 tok/s` con `--prefill-w4a4` opcional; `35.7 tok/s` con decodificación especulativa DFlash-2 (hasta `71.7 tok/s` en `math`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (según el autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Unbound · Ciru MASTERCLASS (este repo) | 30B | Hasta 1M | `35.7 tok/s` greedy, KL `0.043987` (W4A8), 92.68% Top-1 | apache-2.0 | Hugging Face, formato `muse15-halo` |
| Muse Glimmer 1.5 30B Unbound · Ciru CROWN | 30B | Hasta 1M | `25.9 tok/s` greedy, KL `0.006565`, 98.85% Top-1, footprint `27.16 GiB` | apache-2.0 | Hugging Face, formato `muse15-halo` |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (modelo base) | 30B | Hasta 1M (según el derivado) | Oráculo BF16/FP32 de referencia del repo | no disponible en la información | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (drafter DFlash-2) | no disponible | no disponible | Drafter especulativo (3.18 tok/rd en MASTERCLASS) | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Modelo `Unbound`/abliterated: se ha eliminado el entrenamiento de rechazo; responde a peticiones sensibles o potencialmente dañinas sin capas de seguridad. No debe desplegarse a usuarios finales sin salvaguardas propias.
- Licencia apache-2.0 declarada en el repo, pero el modelo deriva de pesos de nokeep y de un drafter de Meta; el NOTICE del repo debe revisarse antes de uso comercial.
- Mayor pérdida de fidelidad que CROWN: KL medio `0.043987` y 92.68% Top-1 frente a `0.006565` y 98.85% de CROWN, por lo que puede divergir más del modelo original en tareas sensibles a la precisión.
- El modo `W4A4` opcional baja el Top-1 a 84.95% y sube el KL a `0.129986`; no es equivalente al prefill `W4A8` exacto por defecto.
- Hardware muy restringido: el modelo está empaquetado para `muse15-halo` sobre Strix Halo (`gfx1151`); no se documenta compatibilidad con otras GPU ni con runtimes estándar (vLLM, llama.cpp, Ollama).
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe más allá de lo que el base soporte.
- Riesgo de alucinación no cuantificado en la información disponible; no se publican benchmarks estándar (MMLU, HumanEval, GSM8K).
- Los datos de rendimiento son mediciones del autor en un único equipo (Ciru, 128 GB), no replicados externamente; descargas y likes son 0 en el momento de la ficha.

## Enlaces

- Repo Hugging Face: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Unbound-Ciru-MASTERCLASS
- Modelo base Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Commit base Unbound: `fb6492c5`
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant (commit `f8417c12`)
- Hermano 7-bit Unbound CROWN: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Unbound-Ciru-CROWN
- Hermano stock MASTERCLASS: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-MASTERCLASS
- Guía del motor y CLI: `engine/README.md` (en el repo)
- Recibos de benchmarks: `benchmarks/` (en el repo)
- Checksums SHA-256: `SHA256SUMS` (en el repo)
- Créditos y licencias: `NOTICE.md` (en el repo)
- Sitio de nokeep: https://nokeep.ai
