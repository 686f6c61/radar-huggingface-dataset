# Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E2B-it-Pascal-sm61-GGUF es una release GGUF auditada del modelo google/gemma-4-E2B-it, producida por el proyecto Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory (usuario Beer-Gut-Boomer). El objetivo no es entrenar un modelo nuevo, sino convertir los pesos originales a cuantizaciones compatibles con GPUs NVIDIA Pascal (sm_61, familia GP108 a GP102) y CPUs antiguas con AVX1, evitando formatos que Pascal no acelera bien (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4).

El modelo base es un Gemma 4 E2B instruct con unos 4.647.450.147 parámetros según los metadatos del Hub. La release ofrece dos variantes cuantizadas: Q4_K (3,16 GiB) y Q8_0 (4,64 GiB), ambas con normas y routers en F32. El repo ocupa 8,4 GB en total y se distribuye bajo licencia Apache 2.0.

Su relevancia actual es de nicho pero muy concreta: permite ejecutar un modelo de la familia Gemma 4 en hardware Pascal de gama baja (GT 1030, GTX 1050 Ti, P400) o en estaciones de trabajo antiguas, un segmento que las cuantizaciones comunitarias orientadas a Ampere/Hopper suelen dejar mal cubierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B-it; esta release es una cuantizacion GGUF) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de arranque usa `-c 32768` |
| Tipos de cuantizacion | Q4_K, Q8_0 (solo K-quants lineales de ancho de bits par; normas y routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La release no implica entrenamiento con gradientes: el autor indica explícitamente `do_lora = False`, sin actualizaciones LoRA ni RL sobre google/gemma-4-E2B-it. El proceso consiste en conversión de checkpoints nativos (incluido MXFP4 cuando aparece) a K-quants lineales de ancho par (Q4_K, Q6_K, Q8_0), con normas y routers en F32.

La pieza técnica diferencial es la calibración con `llama-imatrix` sobre un corpus propio de aproximadamente 630K tokens (`imatrix_pascal_coding.txt`), compuesto por un 40% de Python/C++17/CUDA sm_61, un 25% de tool calling/JSON, un 20% de matemáticas y razonamiento y un 15% de prosa. El objetivo es que el redondeo de Q4_K/Q6_K preserve los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas.

La justificación de hardware es explícita: Pascal sm_61 carece de Tensor Cores y tiene una tasa FP16 nativa de 1:64, pero acelera INT8 mediante `__dp4a`. El bloque `block_q4_K` (144 B, `qs[128]`) se alinea con líneas de caché de 128 B y desempaqueta nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de IQ4_XS y el tráfico extra de máscaras de Q5_K.

La model card menciona además componentes del pipeline general (LoRA SFT, Fake-Q4_K STE QAT-LoRA, GRPO con recompensas de ejecución y destilación de borrador DFlash2) aplicados a otros modelos del proyecto, no a esta conversión concreta.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y matemáticas, reforzados en la calibración imatrix (20% del corpus).
- Generación de código en Python, C++17 y CUDA sm_61 (40% del corpus de calibración).
- Tool calling y salida JSON estructurada (25% del corpus de calibración, con etiquetas tool_call).
- Etiquetas think mencionadas en el pipeline del proyecto (modo de razonamiento del modelo base).
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPUs Pascal de gama baja: la variante Q4_K (3,16 GiB) está pensada para GT 1030 de 2 GB o P400, y Q8_0 (4,64 GiB) para GTX 1050 Ti de 4 GB; permite desplegar un asistente conversacional en equipos que no pueden ejecutar cuantizaciones orientadas a Tensor Cores.
- Estaciones de trabajo heredadas con CPU AVX1: el pipeline apunta a hosts Ivy Bridge (AVX1+F16C, sin AVX2/FMA/BMI2), de modo que el modelo puede servir como backend de texto en máquinas sin aceleración moderna.
- Asistente de programación en entornos CUDA sm_61: la calibración imatrix prioriza Python/C++17/CUDA sm_61, lo que resulta adecuado para autocompletado y explicación de código dirigido a GPUs Pascal.
- Generación de llamadas a herramientas y JSON: el 25% del corpus de calibración cubre tool calling, por lo que el modelo puede integrarse en agentes que emiten esquemas JSON en pipelines ligeros.
- Servidor local con llama.cpp: el ejemplo de arranque usa `llama-server` con `-ngl 999 -fa on -c 32768`, apto para exponer una API HTTP local en una máquina Pascal.
- Prototipado y evaluación de cuantizaciones: al incluir `SHA256SUMS` y auditoría binaria (`pascal_gguf_audit.py`), sirve como referencia reproducible para validar que un GGUF no contiene tensores prohibidos en sm_61.
- Automatización de documentación y resúmenes en entornos con recursos limitados: el tamaño reducido de Q4_K permite ejecutar tareas de texto en paralelo con otras cargas en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de prefill/decode en tok/s y las evaluaciones `coding_eval_v1` en hardware HP Z420 (GP102/GP106/GP107/GP108) se realizan tras completar el lote en la nube y se registran en el repositorio de la fábrica, pero no se incluyen cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada: Q4_K ocupa 3,16 GiB en disco; Q8_0 ocupa 4,64 GiB. Con overhead de contexto y KV cache, Q4_K encaja en GPUs de 4 GB y Q8_0 requiere al menos 6 GB para contexto largo.
- GPUs objetivo: GT 1030 (2 GB), GTX 1050 Ti (4 GB), Quadro P400/P2000/P2200, GTX 1070/1080, GTX 1080 Ti, Quadro P5000/P6000, Tesla P40.
- Consumer GPU: sí, en Pascal de gama baja y media; el ejemplo de arranque usa `-ngl 999` (descarga completa de capas a GPU).
- Despliegue: llama.cpp (`llama-server`), sFNX y PolyStrata; el ejemplo usa FlashAttention (`-fa on`) y reutilización de KV.
- Latencia y throughput: no disponibles en la información proporcionada.
- CPU: hosts AVX1+F16C (Ivy Bridge) sin AVX2/FMA/BMI2 son un objetivo declarado del pipeline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-Pascal-sm61-GGUF (esta release) | 4.647.450.147 | no disponible | Q4_K, Q8_0 (K-quants lineales) | apache-2.0 | Optimizado para Pascal sm_61 y AVX1 |
| google/gemma-4-E2B-it (base) | 4.647.450.147 | no disponible | checkpoints nativos (incl. MXFP4) | no disponible | Modelo instruct original |
| Cuantizaciones GGUF comunitarias de Gemma 4 E2B | mismo | no disponible | Q4_K_M, Q5_K, IQ4_XS, etc. | según autor | Orientadas a Ampere/Hopper y AVX2/AVX-512 |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La release no ha sido validada con benchmarks publicados; las cifras de tok/s y `coding_eval_v1` quedan pendientes en el repositorio de la fábrica.
- Al ser una cuantizacion Q4_K, existe pérdida de precisión frente al modelo base; la calibración imatrix mitiga el impacto en código y tool calling, pero no lo elimina.
- La cuantizacion Q8_0 (4,64 GiB) no cabe en GPUs de 2 GB y es ajustada en 4 GB con contexto largo.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta release.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Restricciones de licencia: Apache 2.0 en esta release; conviene verificar la licencia del modelo base google/gemma-4-E2B-it antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-14; es una release muy reciente y sin validación comunitaria.
- La auditoría cubre la inspección binaria de tensores y sumas SHA256, no la calidad de las salidas del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de la fábrica: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Checkpoints de calibración (staging privado): https://huggingface.co/Beer-Gut-Boomer/pascal-training-checkpoints
