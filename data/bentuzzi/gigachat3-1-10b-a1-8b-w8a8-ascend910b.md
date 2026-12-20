# Bentuzzi/GigaChat3.1-10B-A1.8B-W8A8-Ascend910B

## Resumen

GigaChat3.1-10B-A1.8B-W8A8-Ascend910B es una cuantización W8A8 (pesos y activaciones en int8) del modelo GigaChat3.1-10B-A1.8B-bf16, un modelo MoE de Sber (ai-sage) publicado bajo licencia MIT. La ficha corresponde al checkpoint cuantizado publicado por el usuario Bentuzzi, orientado específicamente a la inferencia en aceleradores Huawei Ascend 910B mediante vLLM y el plugin vllm-ascend.

El modelo base es un transformer de tipo MoE con arquitectura `deepseek_v3` (atención multi-cabeza latente, MLA), 10.000 millones de parámetros totales y 1.800 millones activos por token. Está orientado a generación de texto conversacional en ruso e inglés, con etiquetas think para modo de razonamiento.

La relevancia de este checkpoint es de infraestructura: documenta y resuelve un fallo del operador `npu_ring_mla` de vllm-ascend con la configuración de cabezas del modelo (32 cabezas, qk=192, v_head=192), mediante un shim que redirige la atención a `npu_fused_infer_attention_score`. El autor publica además mediciones reproducibles de throughput y latencia en Ascend 910B con CANN 8.5 y con el stack más reciente vLLM 0.30.0 / CANN 9.2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo `deepseek_v3` con atención MLA (multi-head latent attention) |
| Parametros totales | 10B (10.000 millones) |
| Parametros activos | 1,8B (1.800 millones) |
| Longitud de contexto | No disponible en la información proporcionada (las pruebas de prefill llegan a 28k tokens, sin especificar la ventana máxima) |
| Tipos de cuantizacion | W8A8 (int8 en pesos y activaciones, escalas dinámicas); el checkpoint base es bf16 y existe también una versión FP8-block del modelo original |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repo de 11,2 GB); la requantización W8A8_DYNAMIC de diciembre usa formato compressed-tensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | ai-sage/GigaChat3.1-10B-A1.8B-bf16 |
| Hardware objetivo | Huawei Ascend 910B / 910B3 (64 GB), NPU |
| Stack verificado | vLLM 0.11.0 + vllm-ascend 0.11.0 (CANN 8.3/8.5); vLLM 0.30.0 + vllm-ascend 0.30.0 (CANN 9.2.1) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `deepseek_v3`, es decir, un transformer con mezcla de expertos (MoE) y atención multi-cabeza latente (MLA). La configuración de atención usa 32 cabezas con dimensión qk=192 y v_head=192, dato relevante porque es precisamente la que provoca el fallo del operador `npu_ring_mla` de vllm-ascend. El modelo activa 1,8B parámetros de los 10B totales por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor del checkpoint cuantizado documenta el proceso de cuantización: pesos y activaciones en int8 con escalas dinámicas, orientado a Ascend NPU, donde el GEMM en int8 es la ruta rápida nativa y FP8 no es aplicable. El shim desarrollado sustituye las dos llamadas a `npu_ring_mla` en `vllm_ascend/attention/mla_v1.py` por `npu_fused_infer_attention_score` con máscara causal BSND rebuildeada a T×S cuando la máscara ring de 512×512 es demasiado pequeña, e incluye fusión de LSE y prefill varlen por lotes; la decodificación usa la ruta absorb nativa con `torch.bmm`.

## Capacidades

- Generación de texto conversacional en ruso e inglés.
- Razonamiento con modo de pensamiento (etiquetas think en la plantilla de chat).
- Instrucciones y seguimiento de contexto: 20/20 pruebas semánticas superadas (10 de hechos y aritmética, 5 de seguimiento de instrucciones, 5 de invariantes de contexto) con seed=0 y resultados deterministas byte a byte.
- Traducción entre ruso e inglés (incluida en las pruebas semánticas).
- Aritmética básica y preguntas factuales de sanity check.
- Decodificación especulativa mediante MTP (multi-token prediction) K=1, con tasa de aceptación de 0,725 a temperatura 0.
- Prefijo de caché (prefix caching) compatible a partir del shim v4.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes en la información proporcionada.

## Casos de uso

- Atención al cliente en ruso: el modelo puede gestionar conversaciones multi-turno en ruso con la plantilla de chat propia (que añade unos 1034 tokens de `role_description` por petición), con TTFT de 0,2 s para unos 1134 tokens de prefill en Ascend 910B.
- Despliegue soberano en infraestructura Huawei: organizaciones que operan sobre Ascend 910B y no pueden usar GPU NVIDIA pueden servir este modelo con vLLM y vllm-ascend aplicando el shim documentado, evitando el fallo de `npu_ring_mla`.
- Generación de texto en producción con requisitos de licencia permisiva: la licencia MIT permite uso comercial sin restricciones de atribución más allá de la propia MIT, lo que facilita su integración en productos propietarios.
- Evaluación de cuantización int8 en NPU: el checkpoint y su pipeline reproducible sirven como referencia para validar cuantizaciones W8A8 en Ascend, con acuerdo de argmax 1,000/1,000 y ratio ΔPPL de 0,9545 frente al modelo de referencia.
- Servicio de alto throughput con MTP: en el stack vLLM 0.30.0 con ACL graph, la decodificación especulativa MTP K=1 eleva el rendimiento a concurrencia 32 de 1854 a 2284 tok/s (+23 %), adecuado para cargas de inferencia por lotes.
- Traducción y asistencia bilingüe ruso-inglés: las pruebas semánticas incluyen traducción, y el modelo declara soporte de ambos idiomas, por lo que puede usarse en tareas de traducción y asistencia documental bilingüe.
- Investigación sobre atención MLA en NPU: el shim y la evidencia de fallos documentada (issue vllm-project/vllm#70181) son material de referencia para desarrolladores que depuren configuraciones de cabezas no estándar en vllm-ascend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones de rendimiento de inferencia en Ascend 910B:

| Metrica (stack vLLM 0.30.0, ACL graph, Ascend 910B3 64 GB) | Valor |
|---|---|
| Decode ×1 | 103,6 tok/s (256 tokens, 5 ejecuciones entre 99,4 y 105,4) |
| Agregado ×2 / ×4 | 190,1 / 329,5 tok/s (0 errores) |
| Prefill | 1572 (1k) → 5745 (4k) → 11 352 (12k) → 9195 (28k) tok/s |
| int8 W8A8 ×1 / ×4 / ×8 / ×32 | 104,2 / 340,9 / 602,5 / 1854 tok/s, 0 errores |
| bf16 a conc32 | 1316 tok/s (int8 +41 %) |
| MTP K=1 | 109,1 tok/s a ×1; a conc32 int8 1854 → 2284 tok/s (+23 %) |
| Calidad (teacher-forcing, 8268 posiciones) | Acuerdo de argmax 1,000/1,000; ratio ΔPPL 0,9545 (dentro del ruido) |
| ACLGraph rompible | Funciona (×1 ~111,8; conc32 1321,6); con MTP falla con ERR00007 (bug del adaptador `torch_npu`, Ascend/pytorch #182) |

Mediciones en el stack vLLM 0.11.0 (checkpoint de noviembre alojado en este repo):

| Metrica | Valor |
|---|---|
| Pruebas semánticas | 20/20 superadas, seed=0, deterministas |
| TTFT (streaming, prefill completo por el shim) | 0,2 s a ~1134 tokens de prefill; 0,5 s a ~2534 tokens |
| Decode eager, un stream | 10–14 tok/s |
| Round-trip QA completo | 0,3–1,5 s en la suite de 20 pruebas; hasta ~5,6 s para generaciones de 100+ tokens |
| Operador de atención frente a referencia CPU-fp32 | max_diff 0,0077 (ruido bf16); causalidad perfecta (rowFirst diff = 0,0) |

## Requisitos de hardware

- VRAM/NPU: el checkpoint ocupa 11,2 GB (int8 W8A8); la requantización W8A8_DYNAMIC de diciembre ocupa 11,9 GB en compressed-tensors. Con 64 GB de HBM en Ascend 910B hay margen amplio para el KV cache y la concurrencia.
- Hardware objetivo: Huawei Ascend 910B y 910B3 de 64 GB, con CANN 8.3, 8.5 o 9.2.1 según el stack.
- No está verificado en GPU NVIDIA en la información proporcionada; el formato W8A8 y el shim están orientados a NPU Ascend.
- Despliegue: vLLM 0.11.0 con vllm-ascend 0.11.0 y el shim de atención; o vLLM 0.30.0 con vllm-ascend 0.30.0, CANN 9.2.1 y torch 2.10.0 / torch_npu 2.10.0.post7, donde MLA se sirve mediante FISA y el fallo de RingMLA no aparece.
- Ajuste de configuración: la requantización W8A8_DYNAMIC requiere `quantization_config.format = "int-quantized"` (con guion, no `int_quantized`).
- Latencia y throughput: ver la tabla de benchmarks; en resumen, 103,6 tok/s en decode ×1 con ACL graph y hasta 2284 tok/s a concurrencia 32 con MTP K=1 en int8.
- Reproducibilidad: el autor documenta que las capturas de `npu-smi info`/`dmon` salieron vacías por un bug del colector; la ejecución en NPU se evidencia mediante los logs de servicio (plugin vllm-ascend activo y registros de llamadas al shim desde el proceso del motor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat3.1-10B-A1.8B-W8A8-Ascend910B (este) | 10B totales / 1,8B activos (MoE) | No disponible | MIT | Ascend 910B/910B3 | Hugging Face, 186 descargas |
| ai-sage/GigaChat3.1-10B-A1.8B-bf16 (modelo base) | 10B totales / 1,8B activos (MoE) | No disponible | MIT | GPU/NPU genérica | ModelScope |
| ai-sage/GigaChat3.1-10B-A1.8B (FP8-block) | 10B totales / 1,8B activos (MoE) | No disponible | MIT | GPU con FP8 | Disponible; verificado en vLLM 0.30.0 con CANN 9.2.1 |
| W8A8_DYNAMIC int8 (requantización de diciembre) | 10B totales / 1,8B activos (MoE) | No disponible | MIT | Ascend 910B3 | Construida y verificada por el autor; 11,9 GB |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint alojado en este repo es la cuantización W8A8 de noviembre, verificada con vllm-ascend 0.11.0 y el shim; los números de rendimiento de la actualización "Act 10" corresponden a una requantización W8A8_DYNAMIC distinta hecha desde el checkpoint FP8-block oficial, no a este checkpoint.
- El shim es necesario en vllm-ascend 0.11.0 y 0.13.0 para evitar el fallo de `npu_ring_mla`; en vLLM 0.30.0 / CANN 9.2.1 el fallo no se reproduce porque MLA se sirve mediante FISA.
- Con MTP K=1 y ACLGraph rompible se produce el error ERR00007, atribuido a un bug del adaptador `torch_npu` (Ascend/pytorch #182).
- La plantilla de chat añade unos 1034 tokens de `role_description` a cada petición, lo que infla el coste de prefill en prompts cortos.
- Sesgos conocidos: no se documentan en la información proporcionada; el modelo está entrenado principalmente para ruso e inglés, con cobertura no disponible para otros idiomas.
- Riesgo de alucinación: no se publican evaluaciones de factualidad más allá de las pruebas de sanity check; debe asumirse el riesgo habitual de un modelo generativo de este tamaño.
- Restricciones de licencia: MIT permite uso comercial; el modelo base es © Sber bajo MIT.
- El autor documenta que las capturas de `npu-smi info`/`dmon` salieron vacías por un bug del colector, por lo que la evidencia de ejecución en NPU se basa en los logs de servicio.
- No se documenta soporte de tool calling, agentes, visión ni audio; no debe asumirse su disponibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Bentuzzi/GigaChat3.1-10B-A1.8B-W8A8-Ascend910B
- Modelo base en ModelScope: https://modelscope.cn/models/ai-sage/GigaChat3.1-10B-A1.8B-bf16
- Repositorio con pipeline y evidencia: https://github.com/mrBenBern/GigaChat3.1-W8A8-Ascend910B
- Documentación Act 10: https://github.com/mrBenBern/GigaChat3.1-W8A8-Ascend910B/blob/main/docs/ACT10-HIDEVLAB.md
- Issue upstream del fallo de `npu_ring_mla`: vllm-project/vllm#70181 (comentario issuecomment-7217131233)
- Issue del adaptador `torch_npu` con MTP y ACLGraph: Ascend/pytorch#182
