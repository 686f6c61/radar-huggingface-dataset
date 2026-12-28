# Bentuzzi/GigaChat3.1-10B-A1.8B-W8A8-Ascend910B

## Resumen

GigaChat3.1-10B-A1.8B-W8A8-Ascend910B es una cuantización W8A8 (pesos int8 con escalas dinámicas) del modelo GigaChat3.1-10B-A1.8B-bf16 de ai-sage (Sber), publicada por el usuario Bentuzzi. El modelo base es un transformer de arquitectura MoE con 10.000 millones de parámetros totales y 1.800 millones activos, licenciado bajo MIT, y orientado a generación de texto conversacional en ruso e inglés.

La relevancia de esta ficha radica en que constituye la primera inferencia W8A8 documentada públicamente de este modelo sobre Huawei Ascend 910B. El repositorio incluye, además del checkpoint cuantizado (11,2 GB), un parche shim de atención para vllm-ascend que evita el fallo del operador `npu_ring_mla` con la configuración del modelo (32 cabezas, qk=192, v_head=192), así como una canalización reproducible verificada de extremo a extremo en OpenI con CANN 8.5. El interés inmediato es que permite desplegar este MoE en NPUs Ascend donde la ruta rápida nativa es int8-GEMM y FP8 no es aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v3 en transformers) |
| Parametros totales | 10B |
| Parametros activos | 1.8B (MoE) |
| Longitud de contexto | no disponible (el repo menciona prefill verificado hasta 28k tokens) |
| Tipos de cuantizacion | W8A8 int8, pesos int8 con escalas dinámicas |
| Idiomas soportados | ru, en |
| Licencia | MIT |
| Formato de pesos | Safetensors (checkpoint completo, 11,2 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE del linaje deepseek_v3 (etiquetado `deepseek_v3` en la librería transformers), con 10.000 millones de parámetros totales y 1.800 millones activos por token. La configuración de atención tiene 32 cabezas con qk=192 y v_head=192, dimensiones que fueron precisamente el origen del fallo del operador `npu_ring_mla` en vllm-ascend, resuelto mediante un shim que redirige las llamadas a `npu_fused_infer_attention_score` con máscara causal reconstruida a tamaño T×S cuando la máscara de anillo 512×512 resulta insuficiente.

Esta ficha no dispone de detalles sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO u otras técnicas). El autor de la cuantización documenta la verificación del checkpoint con pruebas de determinismo (seed=0, byte-idéntico en repeticiones) y comparación del operador de atención contra referencia CPU-fp32 (max_diff 0.0077, causalidad perfecta con rowFirst diff = 0.0).

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Inferencia W8A8 int8 nativa en Ascend 910B con vllm-ascend, incluyendo captura y repetición de grafo ACL.
- Soporte de MTP (multi-token prediction) K=1 documentado en la pila vLLM 0.30.0/CANN 9.2.1.
- Verificado con 20 pruebas semánticas (10 de hechos/aritmética/traducción, 5 de seguimiento de instrucciones y 5 de invariantes de contexto), con determinismo byte-idéntico bajo seed=0.
- Tool calling y capacidades de agente: no disponibles en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento especial: no disponible.

## Casos de uso

- Despliegue de un MoE conversacional en infraestructura Ascend 910B: este checkpoint W8A8 es la única variante documentada que funciona sobre vllm-ascend, con un shim que evita el fallo del operador RingMLA; se usaría cuando la organización ya dispone de NPUs Ascend y no puede recurrir a GPU NVIDIA.
- Atención al cliente bilingüe ru/en: el modelo está entrenado para diálogo conversacional y puede gestionar conversaciones multi-turno; el prefill verificado hasta 28k tokens permite contextos extensos si se amplía la ventana del template.
- Generación de texto en producción con coste reducido: la cuantización int8 ofrece en la pila vLLM 0.30.0 un throughput de 104,2 tok/s a concurrencia 1 y 1854 tok/s a concurrencia 32, superior al bf16 (1316 tok/s a concurrencia 32).
- Evaluación de la ruta int8 en clústeres NPU: útil para equipos que comparan int8-GEMM nativo frente a FP8 (no aplicable en Ascend) y necesitan medir el impacto real de la cuantización (PPL int8/bf16 = 1,0475).
- Pruebas de reproducción y cumplimiento en pipelines de evaluación: el determinismo byte-idéntico con seed=0 lo hace apto para regresiones semánticas automatizadas (20/20 pruebas superadas).
- Inferencia de alto rendimiento con MTP: en la pila vLLM 0.30.0/CANN 9.2.1, MTP K=1 añade un 23 % de throughput a concurrencia 32 (1854 → 2284 tok/s), útil en servicios donde la aceptación de tokens predichos es alta (0,725 a temperatura 0).

## Benchmarks y rendimiento

Datos medidos en la pila vLLM 0.30.0 / CANN 9.2.1 sobre Ascend 910B3 (64 GB), con ACL graph activado:

| Metrica | Valor |
|---|---|
| Decode ×1 | 103,6 tok/s (256 tok, 5 ejecuciones: 99,4–105,4) |
| Agregado ×2 / ×4 | 190,1 / 329,5 tok/s (0 errores) |
| Prefill (1k → 4k → 12k → 28k) | 1572 → 5745 → 11352 → 9195 tok/s |
| int8 W8A8 ×1 / ×4 / ×8 / ×32 | 104,2 / 340,9 / 602,5 / 1854 tok/s, 0 errores |
| bf16 a concurrencia 32 | 1316 tok/s |
| MTP K=1 a ×1 | 109,1 tok/s (paridad; aceptación 0,725 a temp 0) |
| MTP K=1 a concurrencia 32 | 2284 tok/s (+23 % intra-sesión) |
| PPL int8 / PPL bf16 | 1,0475 (int8 ~4,75 % peor) |
| logP medio (teacher-forcing, 8268 posiciones) | bf16 −1,9419 / int8 −1,9884 |
| Calidad | 20/20 pruebas de control superadas; determinismo byte-idéntico mantenido; acuerdo de argmax retirado el 2026-12-27 |

En la pila más antigua (vLLM 0.11.0 + shim, OpenI, 910B 64 GB, CANN 8.5), TTFT de streaming: 0,2 s con ~1134 tokens de prefill completo y 0,5 s con ~2534 tokens; decode de 10–14 tok/s en modo eager a un flujo.

Nota relevante: los autorretratos absolutos a concurrencia 32 dependen del contrato de alquiler de la infraestructura (variación de ±40 % entre sesiones) y la cifra de coste anunciada en ₽/M se retiró el 2026-12-27.

## Requisitos de hardware

- VRAM/NPU: checkpoint W8A8 de 11,2 GB en disco; inferencia verificada en Ascend 910B de 64 GB.
- Hardware recomendado: Huawei Ascend 910B / 910B3 con CANN 8.5 o 9.2.1; para la ruta int8 W8A8 es donde el operador GEMM int8 es nativo.
- GPU de consumo: no disponible en la información proporcionada (el cuantizado está orientado a NPU Ascend).
- Despliegue: vLLM + vllm-ascend. Verificado en vllm-ascend 0.11.0 con el shim de atención y en 0.30.0 con ACL graph y FISA (el fallo de RingMLA no se produce en esta pila).
- Latencia/throughput: ver tabla de benchmarks. TTFT 0,2 s @ ~1134 tokens de prefill; decode 103,6 tok/s a concurrencia 1 en la pila 0.30.0.
- Advertencia: el checkpoint alojado en este repositorio es la cuantización W8A8 de noviembre, verificada con el shim en vllm-ascend 0.11.0. Las cifras int8 de la act-10 corresponden a una recuantización W8A8_DYNAMIC fresca del checkpoint oficial FP8-block (11,9 GB, formato compressed-tensors) y pueden diferir del checkpoint alojado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaChat3.1-10B-A1.8B-W8A8-Ascend910B (este) | MoE int8 W8A8, NPU Ascend | 10B totales / 1.8B activos | no disponible (prefill verificado 28k) | 103,6 tok/s ×1; 1854 tok/s ×32; PPL int8/bf16 1,0475 | MIT | Hugging Face (134 descargas) |
| ai-sage/GigaChat3.1-10B-A1.8B-bf16 | MoE bf16 | 10B / 1.8B | no disponible | 1316 tok/s a conc. 32 (int8 +41 %) | MIT | ModelScope |
| ai-sage/GigaChat3.1-10B-A1.8B (FP8-block) | MoE FP8 | 10B / 1.8B | no disponible | Sin datos directos en la ficha | MIT | Hugging Face / ModelScope |

No se dispone de datos comparativos con modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El fallo del operador `npu_ring_mla` de vllm-ascend con la configuración del modelo (32 cabezas) exige el shim incluido o la pila vLLM 0.30.0/CANN 9.2.1; el shim desactiva también la ruta rápida `_C_ascend`, ausente en las ruedas de PyPI.
- La cuantización int8 empeora la perplejidad un 4,75 % frente a bf16 (PPL 1,0475) y reduce el logP medio en teacher-forcing (de −1,9419 a −1,9884), siendo el coste real del incremento de velocidad.
- La configuración de cuantización del checkpoint fresco int8 requiere `quantization_config.format = "int-quantized"` (con guion, no `int_quantized`).
- El acuerdo de argmax anunciado el 2026-12-27 fue retirado por ser una tautología de vLLM (el token muestreado siempre aparece en top_logprobs); no debe usarse como métrica de calidad.
- Los valores absolutos de throughput a concurrencia 32 varían hasta ±40 % entre sesiones según el contrato de alquiler; la cifra de coste en ₽/M se retiró.
- La combinación Breakable ACLGraph + MTP falla con ERR00007 (error del adaptador torch_npu, issue Ascend/pytorch #182).
- La relación de una conversación incluye ~1034 tokens de `role_description` en cada petición (overhead del template), lo que infla los conteos de tokens.
- Capacidades de tool calling, agentes y multimodalidad no documentadas; limitado a ruso e inglés.
- `npu-smi info`/`dmon` no se archivaron (archivos vacíos en todas las sesiones) por un fallo del recolector; los datos de monitorización de hardware no están disponibles.

## Enlaces

- [Hugging Face: Bentuzzi/GigaChat3.1-10B-A1.8B-W8A8-Ascend910B](https://huggingface.co/Bentuzzi/GigaChat3.1-10B-A1.8B-W8A8-Ascend910B)
- [Modelo base en ModelScope: ai-sage/GigaChat3.1-10B-A1.8B-bf16](https://modelscope.cn/models/ai-sage/GigaChat3.1-10B-A1.8B-bf16)
- [Repositorio GitHub del autor (documentación ACT10, evidencia de crash y shim)](https://github.com/mrBenBern/GigaChat3.1-W8A8-Ascend910B)
- [Docs ACT10-HIDEVLAB](https://github.com/mrBenBern/GigaChat3.1-W8A8-Ascend910B/blob/main/docs/ACT10-HIDEVLAB.md)
- [Issue upstream vllm-project/vllm#70181 (nota de precisión sobre npu_ring_mla)](https://github.com/vllm-project/vllm/issues/70181)
