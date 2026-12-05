# Bentuzzi/GigaChat3.1-10B-A1.8B-W8A8-Ascend910B

## Resumen

GigaChat3.1-10B-A1.8B-W8A8-Ascend910B es una cuantización W8A8 (pesos y activaciones en int8) del modelo GigaChat3.1-10B-A1.8B de Sber (ai-sage), un transformer de arquitectura Mixture-of-Experts (deepseek_v3) con 10.000 millones de parámetros totales y 1.800 millones activos por token. La publica el usuario independiente Bentuzzi (mrBenBern) con el objetivo explícito de habilitar la inferencia de este modelo en NPUs Huawei Ascend 910B, donde la ruta rápida nativa es la GEMM en int8 y FP8 no es aplicable.

El interés técnico del artefacto no reside en la cuantización en sí, sino en el parche de 71 líneas que acompaña al checkpoint: el operador MLA de prefill de vllm-ascend (`npu_ring_mla`) falla con la configuración de atención del modelo (32 cabezas, qk=192, v_head=192), y el autor redirige ambas llamadas a `npu_fused_infer_attention_score` mediante un shim. El repositorio documenta la verificación end-to-end en OpenI con Ascend 910B de 64 GB y CANN 8.5, incluyendo pruebas de determinismo, paridad numérica frente a referencia CPU-fp32 y compatibilidad con prefix caching.

Es relevante ahora porque el ecosistema Ascend carecía de una variante W8A8 pública de este modelo y porque el parche elimina un bloqueo real de despliegue en vllm-ascend 0.11.0. La licencia del modelo base es MIT, lo que facilita su uso comercial, aunque el autor advierte que el shim no está probado en vllm-ascend 0.13.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v3, Multi-head Latent Attention con qk=192 y v_head=192) |
| Parametros totales | 10.000 millones (10B) |
| Parametros activos | 1.800 millones (1.8B) por token |
| Longitud de contexto | Verificada a 4096 tokens en el despliegue documentado; el modelo base soporta contexto mayor (longitud exacta no disponible) |
| Tipos de cuantizacion | W8A8: pesos int8 con escalas dinámicas, activaciones int8 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoint para transformers/vLLM (no se especifica safetensors ni GGUF; repo de 11,2 GB) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura deepseek_v3: transformer con atención Multi-head Latent Attention (MLA) y capas Mixture-of-Experts con enrutamiento disperso, de modo que solo 1.800 millones de los 10.000 millones de parámetros se activan por token. La configuración de atención concreta (32 cabezas, dimensión qk de 192 y dimensión de cabeza de valor de 192) es la que provoca el fallo del operador `npu_ring_mla` de vllm-ascend, pese a ser una combinación legal según la documentación de CANN.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). Lo que sí documenta esta ficha es el proceso de re-cuantización: checkpoint W8A8 con escalas dinámicas, restauración de LFS con verificación sha256 por fragmento (42 fragmentos, tar sha256 `f5551738e672010b861077540f39ba8b9cae144601679a3c2530322ae827a28b`) y un parche de 71 líneas en `vllm_ascend/attention/mla_v1.py` que enruta el prefill por `npu_fused_infer_attention_score` con máscara causal BSND reconstruida y desactiva la ruta rápida `_C_ascend` ausente en los wheels de PyPI. El decode usa la ruta nativa de absorción con `torch.bmm`.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento y aritmética básica: la suite de verificación incluye 10 pruebas de hechos, aritmética y traducción, superadas 20/20.
- Seguimiento de instrucciones: 5 pruebas específicas de instruction-following superadas.
- Invariantes de contexto: 5 pruebas de consistencia con contexto largo superadas.
- Traducción entre ruso e inglés (verificada en la suite semántica).
- Compatibilidad con prefix caching desde el shim v4 (tasa de acierto de caché del 89 % en las pruebas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Despliegue de un asistente conversacional ruso-inglés sobre infraestructura Huawei Ascend: el checkpoint W8A8 aprovecha la ruta rápida int8-GEMM nativa de la NPU y evita la dependencia de GPUs NVIDIA en entornos con hardware Ascend ya instalado.
- Servicio de inferencia con prefix caching en producción: con el shim v4 el motor alcanza un 89 % de acierto de caché y reduce el tiempo de pared de una petición idéntica de 1,76 s a 0,60 s, lo que abarata system prompts largos y plantillas de chat repetidas (el chat template añade unos 1034 tokens de role_description a cada petición).
- Atención al cliente automatizada en ruso: el modelo mantiene conversaciones multi-turno con contexto verificado de 4096 tokens y TTFT de 0,2 s con unos 1100 tokens de prefill, adecuado para respuestas interactivas.
- Traducción automática ru-en en pipelines internos: la suite de verificación incluye pruebas de traducción superadas de forma determinista con seed=0, lo que permite integrarlo en flujos por lotes reproducibles.
- Evaluación e investigación de cuantización en NPUs: el repositorio incluye pipeline reproducible completo (restauración LFS con sha256, cascada de pip, parche, serve y tests), útil para equipos que quieran replicar o extender el trabajo a otros modelos MoE con MLA.
- Prototipado de bajo coste en un solo Ascend 910B de 64 GB: el checkpoint de 11 GB y el decode de 10-14 tps en modo eager permiten levantar un endpoint compatible con la API de vLLM sin clúster multi-GPU.
- Verificación de paridad numérica de operadores de atención: el shim y sus evidencias (max_diff 0,0077 frente a CPU-fp32, LSE diff 0,0000) sirven como banco de pruebas para validar implementaciones de MLA en CANN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento documentados son de serving y verificación funcional:

| Metrica | Resultado |
|---|---|
| Pruebas semánticas (hechos, aritmética, traducción, instrucciones, contexto) | 20/20 PASS, seed=0, determinista byte a byte |
| TTFT (streaming, prefill completo por el shim) | 0,2 s con ~1,1k tokens de prefill (≈5k tok/s); 0,5 s con ~2,5k tokens |
| Decode | 10-14 tps en modo eager, un solo stream |
| Round-trip QA completo | 0,3-1,5 s en la suite de 20 pruebas; hasta ~5,6 s para generaciones de más de 100 tokens |
| Paridad de atención frente a CPU-fp32 | max_diff 0,0077 (ruido bf16), causalidad perfecta (diff fila inicial 0,0) |
| Prefix caching (shim v4) | 89 % de acierto; petición idéntica 1,76 s → 0,60 s; TTFT p1500 0,5 s → 0,23 s |
| Prefill por lotes (shim v6, sin caché) | 38/40 con ráfaga de 8 prompts distintos |
| Compatibilidad de versiones | Verificado en vllm-ascend 0.11.0 (torch_npu 2.7.1/CANN 8.3 y 2.8.0.post5/CANN 8.5) |

## Requisitos de hardware

- VRAM/NPU: el checkpoint ocupa 11,2 GB en disco; en memoria se necesita espacio para pesos int8 más caché KV para 4096 tokens. Verificado en un Ascend 910B de 64 GB.
- GPU/NPU recomendadas: Huawei Ascend 910B (CANN 8.5, torch_npu 2.7.1 o 2.8.0.post5) con vllm-ascend 0.11.0. No está pensado para GPUs NVIDIA: la cuantización W8A8 apunta a la ruta int8-GEMM nativa de Ascend.
- GPU de consumo: no aplica; el artefacto está orientado a NPU Ascend y no se documenta despliegue en RTX 4090 ni similares.
- Opciones de despliegue: vLLM con backend vllm-ascend y el parche del shim; comando exacto documentado: `vllm serve /tmp/models/giga31_w8a8 --port 8000 --max-model-len 4096 --max-num-batched-tokens 4096 --enforce-eager --quantization ascend`. Con shim v4 ya no es necesario `--no-enable-prefix-caching`.
- Latencia y throughput: TTFT de 0,2 s a ~1,1k tokens de prefill y 0,5 s a ~2,5k; decode de 10-14 tps en eager de un solo stream; modo grafo pendiente de implementación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| GigaChat3.1-10B-A1.8B-W8A8-Ascend910B (este) | 10B totales / 1,8B activos | 4096 verificado | MIT | Ascend 910B + vllm-ascend 0.11.0 con shim | W8A8 int8, prefix caching operativo, decode 10-14 tps |
| ai-sage/GigaChat3.1-10B-A1.8B-bf16 (base) | 10B totales / 1,8B activos | Mayor que 4096 (longitud exacta no disponible) | MIT | vLLM en GPU (stack usado por Sber para su baseline) | Pesos bf16; referencia de paridad para esta cuantización |
| Alternativas W8A8 para Ascend de modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | El autor afirma que el ecosistema Ascend carecía de variante W8A8 de este modelo |

## Limitaciones y advertencias

- El parche del shim está verificado solo en vllm-ascend 0.11.0; en 0.13.0 se reproduce el fallo nativo dentro de `profile_run` y el shim no se ha probado, por lo que no debe aplicarse a ciegas.
- Con prefix caching activado y prefill por lotes, la fusión de contexto cacheado corrompe resultados: 13/40 aciertos frente a 38/40 sin caché. Para ráfagas de peticiones distintas, desactivar la caché.
- Las respuestas con caché caliente y fría son semánticamente iguales pero numéricamente distintas (~0,007 de diferencia, dos rutas bf16); la puerta de aceptación solo garantiza identidad byte a byte dentro del mismo estado de caché.
- Los acrónimos homónimos aislados (por ejemplo "MLA") pueden expandirse mal a temperaturas altas; conviene usar términos completos o re-cuantizar con anti-outlier cuando las herramientas soporten dimensiones MLA no estándar.
- Riesgo de alucinación: no evaluado en la información disponible; la suite de verificación cubre 20 pruebas cortas, no una evaluación amplia de factualidad.
- Sesgos conocidos: no disponible.
- Idiomas: solo ruso e inglés documentados; el rendimiento en castellano no está verificado.
- Uso comercial: la licencia MIT del modelo base y de la cuantización lo permite, pero el shim y el pipeline se distribuyen como evidencia reproducible en el repositorio del autor, sin garantías.
- Contexto: los 4096 tokens son el valor verificado en el despliegue, no el máximo del modelo base; ampliarlo requiere revalidar el shim y la máscara causal reconstruida.
- El chat template añade unos 1034 tokens de role_description a cada petición, lo que infla el prefill real respecto al tamaño aparente de la pregunta.

## Enlaces

- Hugging Face: https://huggingface.co/Bentuzzi/GigaChat3.1-10B-A1.8B-W8A8-Ascend910B
- Modelo base en ModelScope: https://modelscope.cn/models/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Repositorio del pipeline y evidencias: https://github.com/mrBenBern/GigaChat3.1-W8A8-Ascend910B
- Documentación del acto de inferencia: docs/ACT-INFERENCE.md en el repositorio anterior
- Registro del fallo del operador: evidence/crash/README.md en el repositorio anterior
- Tareas OpenI de verificación: 942047 (2026-11-22) y 942558 (2026-11-23, shim v4)
