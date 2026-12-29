# LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Neutrino

## Resumen

Temple-Tiny-Qwen35-4B-Neo-Neutrino (v2) es un ajuste fino y cuantizado del modelo base Qwen3.5-4B-Neo de Jackrong, publicado por el usuario LeonidasTGBU dentro de la familia "Temple Models" / runa-os. Su objetivo es doble: corregir problemas de coherencia y fugas de tokens especiales presentes en el checkpoint base, y ofrecer una variante extremadamente compacta mediante cuantización SuperTern-v3.5 (vq4d_256), que reduce el peso de 8,412 GB en BF16 a 2,229 GB (3,77 veces menor) manteniendo una similitud coseno media de 0,94707 sobre 200 capas lineales.

El modelo resuelve un fallo concreto del modelo original: la plantilla de chat inyectaba siempre las etiquetas think en un mensaje de asistente, ignorando la opción `enable_thinking=False`, lo que provocaba fugas de tokens especiales en cada turno y consumía presupuesto de generación antes de alcanzar la respuesta final. La corrección actualiza la plantilla, estandariza los identificadores EOS/PAD y activa `use_cache`, pasando de 1/8 pruebas superadas a 8/8 con cero fugas.

Es relevante porque demuestra un flujo completo de mantenimiento de modelos: diagnóstico de la causa raíz, ajuste fino con KL-anchored SFT, fusión conservadora de pesos y cuantización agresiva con verificación empírica. La ficha técnica declara 1.559.940.096 parámetros en los metadatos del Hub (etiqueta "8-bit"), aunque el nombre comercial hace referencia a 4B; el tamaño del repositorio es de 2,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3_5_text` (heredada de Qwen3.5-4B-Neo) |
| Parametros totales | 1.559.940.096 (según metadatos del Hub; etiqueta "8-bit") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SuperTern-v3.5 `vq4d_256` (variante Neutrino, 200 lineales, 2,229 GB) y NVFP4A16/Super NVFP4 (128 lineales, 4,734 GB); se menciona además formato 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia qwen3_5_text derivado de `Jackrong/Qwen3.5-4B-Neo`. El entrenamiento parte del checkpoint padre `LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete` (p3_wsp_dual_3r, 71,72 % IFEval y 82,26 % GSM8K flex) sin entrenamiento desde cero: se aplica un ajuste fino LoRA BF16 anclado por KL sobre el conjunto `Riemann-8K-SFT` (rango LoRA 16, `kl_beta=0.12`, selección del mejor paso 20 con verificación KL) y después una fusión FP32 con `alpha=0.50`. La pérdida de validación (NLL) en el test held-out baja de 1,87543 (padre v1) a 1,77025 en v2 (delta -0,10518; KL real 0,09216).

La innovación técnica principal es la cuantización SuperTern-v3.5 con codificación vq4d_256, que cuantiza 200 capas lineales y reduce el peso a 2,229 GB frente a los 8,412 GB en BF16, con una similitud coseno media de 0,94707. Se añaden artefactos accesorios verificados: un drafter dFlash-2 sobre estados ocultos fusionados (`dflash_drafter.pt`, MSE 8,88961 -> 0,02974), un sidecar de bucle WS-Loop con k=3 (NLL 0,46362 -> 0,41099), un sidecar KV-QAT (KL 0,269 -> 0,178, longitud de aceptación esperada 2,073) y una compuerta causal en vivo Engram-v2 (0,12473 activado / 0,46163 desactivado / 0,28248 aleatorizado, con 446 aciertos y orden `on < shuf < off`).

## Capacidades

- Generación de texto conversacional en un solo turno y multiturno.
- Modo de razonamiento (etiquetas think) configurable vía `enable_thinking`, ahora correctamente respetado en la plantilla de chat.
- Resolución de problemas de razonamiento y sentido común (ARC-Challenge, PIQA, WinoGrande evaluados).
- Aritmética y problemas matemáticos (herencia de 82,26 % en GSM8K flex del checkpoint padre).
- Seguimiento de instrucciones (herencia de 71,72 % en IFEval del checkpoint padre).
- Decodificación especulativa con drafter dFlash-2 sobre estados ocultos.
- Aceleración de bucle autoregresivo mediante sidecar WS-Loop (k=3).
- Compatibilidad con endpoints (`endpoints_compatible`) y pipeline transformers.

## Casos de uso

- Despliegue en entornos con VRAM muy limitada: con 2,229 GB en SuperTern-v3.5, cabe en GPU consumer de 4-8 GB o incluso en inferencia CPU/RAM moderada, lo que permite asistente conversacional local en portátiles.
- Generación de respuestas en centros de datos con restricción de memoria: la variante NVFP4 (4,734 GB) ofrece mayor fidelidad (similitud coseno 0,99732) a cambio de 1,78 veces menos memoria que BF16.
- Razonamiento de sentido común en la cadena de inferencia: los resultados en ARC-Challenge (55,55 % acc_norm) y PIQA (78,45 % acc_norm) lo hacen adecuado para tareas de comprensión y selección de respuestas cortas.
- Bots de atención al cliente en modo "sin razonamiento": al corregir la fuga de etiquetas think con `enable_thinking=False`, el modelo responde en el primer turno sin quemar presupuesto en el bloque de pensamiento, reduciendo latencia percibida.
- Servicio de generación especulativa: el drafter dFlash-2 incluido (`dflash_drafter.pt`, MSE 0,02974) permite integrar decodificación especulativa y acelerar la generación sobre el modelo principal.
- Integración en pipelines de evaluación con vLLM o TGI: al estar registrado como `qwen3_5_text` con plantilla de chat corregida, se puede servir mediante API compatible con OpenAI y validar con pruebas automáticas (coherencia 8/8 PASS).
- Investigación sobre cuantización extrema: los receipts de Similitud coseno (0,94707 en vq4d_256) permiten reproducir el estudio de degradación por compresión y comparar con NVFP4.

## Benchmarks y rendimiento

| Benchmark / métrica | Antes (base) | Padre (v1) | Después (v2) | Delta (v2 vs base) |
|---|---:|---:|---:|---:|
| Compuerta de coherencia P2 (`check_p2_coherency.py`) | 2/8 FAIL (5 fugas) | 1/8 FAIL (R1, 7 fugas) | 8/8 PASS (0 fugas) | +6/8 sondas, 0 fugas, min_4gram = 1,0000 |
| ARC-Challenge (acc_norm) | 54,95 % | 55,55 % | 55,55 % | +0,60 pp |
| ARC-Challenge (acc) | 51,88 % | 52,90 % | 52,82 % | +0,94 pp |
| PIQA (acc_norm) | 78,94 % | 78,56 % | 78,45 % | -0,49 pp (dentro de 0,5σ) |
| WinoGrande (acc) | 70,40 % | 70,17 % | 69,85 % | -0,55 pp (dentro de 0,4σ) |
| Macro de 3 benchmarks | 68,10 % | 68,09 % | 67,95 % | -0,15 pp |
| NLL test held-out (`Riemann-8K-SFT`) | — | 1,87543 | 1,77025 | -0,10518 NLL (KL real 0,09216) |
| Compuerta causal Engram-v2 L2 (on/off/shuf) | — | — | 0,12473 / 0,46163 / 0,28248 | Causal estricta (446 aciertos) |
| Drafter dFlash-2 (MSE) | — | — | 8,88961 -> 0,02974 | Convergido |
| WS-Loop k=3 sidecar (NLL) | — | — | 0,46362 -> 0,41099 | Calibrado con init cero (`passed=true`) |
| KV-QAT sidecar (KL) | — | — | 0,269 -> 0,178 | Aceptación esperada 2,073 (`r18`) |
| Super NVFP4 (tamaño) | 8,412 GB BF16 | — | 4,734 GB | 1,78x menor (128 lineales, cos 0,99732) |
| SuperTern-v3.5 (tamaño) | 8,412 GB BF16 | — | 2,229 GB | 3,77x menor (200 lineales, cos 0,94707) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,3 GB en SuperTern-v3.5 (`vq4d_256`), ~4,7 GB en Super NVFP4 y ~8,4 GB en BF16 (peso puro; añadir KV cache y overhead de runtime).
- GPU recomendadas: cualquier GPU con al menos 8 GB para BF16 (RTX 3060/4060/4070, A10G, L4); 4-6 GB suficiente para las variantes cuantizadas.
- Cabe en GPU consumer: sí, en las variantes cuantizadas incluso en equipos de 4 GB; BF16 requiere tarjeta de 8 GB o superior.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles con la API de OpenAI, y en principio vLLM/TGI/llama.cpp si el soporte de `qwen3_5_text` está disponible (no verificado en la información proporcionada).
- Latencia y throughput: no disponibles; los sidecars WS-Loop y KV-QAT apuntan a mejoras en aceptación de tokens (longitud esperada 2,073), pero no se ofrecen cifras de tokens/segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Qwen35-4B-Neo-Neutrino (v2) | 1.559.940.096 (metadatos) | no disponible | 2,229 GB (SuperTern) / 4,734 GB (NVFP4) / 8,412 GB (BF16) | apache-2.0 | Hugging Face (LeonidasTGBU) |
| Jackrong/Qwen3.5-4B-Neo (base) | no disponible | no disponible | no disponible | apache-2.0 (inferida del hijo) | Hugging Face |
| Temple-Tiny-Qwen35-4B-Neo-Complete (padre, p3_wsp_dual_3r) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (LeonidasTGBU) |
| Temple-Tiny-Qwen35-4B-Neo-Neutrino v1 | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (LeonidasTGBU) |

No se dispone de modelos externos comparables de la misma categoría en la información proporcionada; la comparativa se limita a los modelos de la propia cadena de desarrollo del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación proporcionada; al derivar de un modelo base de terceros (Qwen3.5-4B-Neo), hereda los sesgos del dataset subyacente no detallado.
- Riesgo de alucinación: no cuantificado. Los benchmarks muestran ligeras caídas en PIQA (-0,49 pp) y WinoGrande (-0,55 pp) frente al base; el NLL del test baja, pero no se reportan evaluaciones de fidelidad factual.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; la etiqueta de idiomas del Hub está vacía.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero es obligatorio conservar los avisos de copyright y la nota de licencia y declarar los cambios realizados.
- Advertencia para producción: la variante SuperTern-v3.5 (`vq4d_256`) tiene una similitud coseno de 0,94707, inferior a la de NVFP4 (0,99732); para casos sensibles conviene usar NVFP4 o BF16.
- Verificación de compatibilidad: el modelo se declara `endpoints_compatible`, pero no consta soporte confirmado en vLLM, TGI, llama.cpp ni Ollama.
- Fecha de publicación muy reciente (2026-12-28) con 0 descargas y 0 likes; no existe validación de terceros ni comunidad que haya reproducido los resultados.
- Los sidecars (WS-Loop, KV-QAT, dFlash-2) son artefactos adicionales que deben cargarse como paso explícito; sin ellos se pierde el aceleramiento y la calibración.
- El nombre comercial "4B" no coincide con los 1.559.940.096 parámetros declarados en los metadatos del Hub; hay que verificar el checkpoint real antes de dimensionar.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Neutrino
- Modelo base: https://huggingface.co/Jackrong/Qwen3.5-4B-Neo
- Checkpoint padre: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete
- Recetas incluidas en el repositorio: `qwen35_4b_neo_v2_complete_receipt.json`, `coherency_v2_merged.json`, `coherency_v2_merged.md`, `h2h_eval_summary.json`
- Artefactos auxiliares mencionados: `dflash_drafter.pt`, `ws_loop_sidecar.safetensors`, `kv_qat_fhead_sidecar.safetensors`
- Script de verificación citado: `bench/check_p2_coherency.py`
