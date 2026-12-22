# aktor-lab/NemoChonk-Nano-95B-A7B-Basalt

## Resumen
NemoChonk-Nano-95B-A7B-Basalt es un empaquetado optimizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por aktor-lab (Lasse y Niklas Lenz). Se trata de un transformer Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales con 7.000 millones activos por token, distribuido en un único fichero `.basalt` de 61,92 GB sin pérdida de cuantización respecto al original, más overlays opcionales EXL3 calibrados por Hessian para GPUs NVIDIA Blackwell (`sm_120` y `sm_121`).

Su relevancia radica en la ingeniería de despliegue: los overlays reducen el tráfico de pesos activos por token de 5,44 GB a 3,16-3,59 GB (-34% a -41,9%) manteniendo una fidelidad muy alta (KL media de 0,0088-0,0124 sobre 262.144 vías, con 98,05% de coincidencia top-1 en las variantes recomendadas). En hardware Blackwell de consumo profesional (DGX Spark GB10 y RTX PRO 6000) alcanza entre 53 y 305 tok/s en decodificación simple según la configuración, con soporte de decodificación especulativa MTP-3 y recuperación exacta de aguja en 128K de contexto.

Es un artefacto orientado a usuarios con GPUs Blackwell que necesitan ejecutar un MoE de 95B en memoria unificada o VRAM limitada, no una versión reentrenada del modelo base: la calidad lingüística depende íntegramente del modelo Mistral subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con MTP (multi-token prediction) de 3 pasos |
| Parametros totales | 95B (según nomenclatura del modelo base) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 128K verificado (needle retrieval exacto a 128K; pruebas a 89K y 8K) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, sin pérdida en overlays), MXFP8 (lm_head base), EXL3 4.0 bpw y 6.0 bpw (trunk y head) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (recetas y model card MIT) |
| Formato de pesos | `.basalt` (pack único), `.ncto` (overlays EXL3) |
| Tamano del repo | 68,0 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Motor de inferencia | aktor-lab/basalt (rama `nemochonk-nano-95b`, commit `35e0a5594`) |
| Descargas / likes | 2.838 / 2 |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento
El modelo es un MoE de 95B parámetros totales y 7B activos derivado del Mistral NemoChonk-Nano-95B-A7B-Preview. La arquitectura combina capas de atención y proyecciones densas en el trunk con expertos enrutados en formato MXFP4; el pack `.basalt` es un repack bit-exacto del modelo base, sin reentrenamiento ni re-cuantización con pérdida (KL de 1,525e-07 sobre 262.144 vías en el commit `30cfd50d8` y 1,567e-07 en `35e0a5594`).

Los overlays `.ncto` aplican cuantización EXL3 de 4,0 bpw sobre 200 proyecciones densas activas del trunk y 7 proyecciones MTP, calibradas con Hessianos reales en FP32 (H = X^T X) sobre 524.288 tokens disjuntos con codebook `mul1`. Los tensores sensibles (`gdp_db`, `idx_wq_b`, `idx_wk`, routers MoE en BF16) y todos los expertos enrutados MXFP4 se mantienen sin pérdida. El `lm_head` admite tres variantes (MXFP8 sin pérdida, EXL3 6,0 bpw o EXL3 4,0 bpw). No hay información sobre el dataset de entrenamiento original, número de tokens, composición ni proceso de alineación (RLHF/DPO) del modelo base Mistral.

## Capacidades
- Generación de texto en modo base (pipeline `text-generation`); no se documentan capacidades específicas de razonamiento, código o matemáticas en la información disponible.
- Decodificación especulativa mediante MTP-3 (multi-token prediction de 3 pasos), con ganancias de hasta +30,8% en tok/s frente a decodificación simple.
- Recuperación de contexto largo: needle retrieval exacto a 128K (aguja `8492-ALPHA-9173` recuperada en el token 1) y pruebas a 89K con decodificación sostenida.
- Ejecución con KV cache y prompt cache controlables (`--no-prefix-cache --prompt-cache 0`), útil para benchmarking reproducible.
- Soporte de cuantización por capas (trunk 4,0 bpw + head 6,0 o 4,0 bpw) con fidelidad verificada (100% top-5 en 8 prompts multi-dominio, 256 pasos de continuación full-vocab).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso
- Despliegue en DGX Spark GB10 (128 GB UMA): el pack `.basalt` de 61,92 GB más el overlay recomendado de 2,30 GB cabe íntegramente en memoria unificada, con 56,4 tok/s en decodificación simple y 81,6 tok/s con MTP-3 a 8K de contexto; adecuado para prototipado y servicios de un solo usuario.
- Servicio de alta concurrencia en RTX PRO 6000 Blackwell (96 GB GDDR7): con `c=4` alcanza 547,6 tok/s en decodificación pura (overlay 4,0/6,0 bpw), lo que permite atender varias peticiones simultáneas con baja latencia por token.
- Procesamiento de documentos largos: el modelo recupera exactamente una aguja en 128K de contexto, por lo que sirve para resumen y QA sobre contratos, informes o expedientes que superen los 80K tokens sin truncar.
- Generación asistida con decodificación especulativa MTP-3: en escenarios interactivos (chat, autocompletado) se obtiene hasta un 30% más de throughput que con decodificación simple, manteniendo la fidelidad del pack sin pérdida.
- Evaluación de cuantización en pipelines de investigación: los ficheros `quant_summary.json` y los checksums SHA-256 permiten reproducir la calibración EXL3 y comparar el error proxy por tensor frente a otras recetas.
- Integración en entornos con VRAM ajustada: la variante 4,0 bpw trunk + 4,0 bpw head reduce el tráfico activo a 3,16 GB/token (-41,9%), útil cuando el ancho de banda de memoria es el cuello de botella (por ejemplo, LPDDR5X a 273 GB/s en GB10).
- Benchmarking reproducible de motores de inferencia: el motor `basalt` y las configuraciones documentadas (temperatura 0, 400 tokens generados, caches desactivadas) permiten comparar despliegues entre GPUs Blackwell.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de velocidad y fidelidad de cuantización del motor `basalt` en hardware Blackwell:

| Configuracion | Hardware | MTP-3 c=1 (8K) | Plain c=1 (8K) | Decode c=4 | 89K (128K needle) |
|---|---|---:|---:|---:|---:|
| MXFP8 sin overlay | DGX Spark GB10 | 62,6 tok/s | 38,9 tok/s | 133,8 / 109,0 tok/s | PASS (69,6 tok/s) |
| 4,0 bpw trunk + MXFP8 head | DGX Spark GB10 | 79,8 tok/s | 53,6 tok/s | 148,1 / 142,5 tok/s | PASS (61,0 tok/s) |
| 4,0 bpw trunk + 6,0 bpw head | DGX Spark GB10 | 81,6 tok/s | 56,4 tok/s | 149,6 / 149,9 tok/s | PASS (60,5 tok/s) |
| 4,0 bpw trunk + 4,0 bpw head | DGX Spark GB10 | 81,9 tok/s | 59,3 tok/s | 155,9 / 143,2 tok/s | PASS (94,8 tok/s) |
| MXFP8 sin overlay | RTX PRO 6000 | 268,8 tok/s | 201,4 tok/s | 572,4 / 480,3 tok/s | PASS |
| 4,0 bpw trunk + MXFP8 head | RTX PRO 6000 | 287,3 tok/s | 219,5 tok/s | 597,7 / 535,0 tok/s | PASS (220,5 tok/s) |
| 4,0 bpw trunk + 6,0 bpw head | RTX PRO 6000 | 291,1 tok/s | 225,7 tok/s | 583,7 / 547,6 tok/s | PASS (289,2 tok/s) |
| 4,0 bpw trunk + 4,0 bpw head | RTX PRO 6000 | 304,9 tok/s | 231,5 tok/s | no disponible | PASS (237,0 tok/s) |

Fidelidad de los overlays frente al pack sin pérdida (262.144 vías, 8 prompts multi-dominio):

| Overlay | Trafico activo | KL media | Top-1 |
|---|---:|---:|---:|
| 4,0 bpw trunk + MXFP8 head | 3,59 GB/tok (-34,0%) | 0,0088 | 98,05% |
| 4,0 bpw trunk + 6,0 bpw head | 3,36 GB/tok (-38,2%) | 0,0099 | 98,05% |
| 4,0 bpw trunk + 4,0 bpw head | 3,16 GB/tok (-41,9%) | 0,0124 | 95,70% |

## Requisitos de hardware
- VRAM/memoria: el pack `.basalt` ocupa 61,92 GB; con el overlay recomendado (2,30 GB) el total ronda 64,2 GB. Cabe en DGX Spark GB10 (128 GB UMA) y en RTX PRO 6000 Blackwell (96 GB GDDR7).
- GPUs recomendadas: NVIDIA DGX Spark GB10 (`sm_121a`) y RTX PRO 6000 Blackwell (`sm_120a`); los overlays EXL3 están calibrados específicamente para `sm_120` y `sm_121`.
- No cabe en GPUs de consumo con menos de 64 GB de VRAM (RTX 4090, 5090, etc.) sin descarga a RAM, que degradaría el rendimiento por debajo de los valores medidos.
- Motor de despliegue: únicamente `aktor-lab/basalt` (rama `nemochonk-nano-95b`, commit `35e0a5594`); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput medido: 38,9-81,9 tok/s en GB10 y 201,4-304,9 tok/s en RTX PRO 6000 según overlay y modo (plain vs MTP-3); hasta 155,9 tok/s (GB10) y 597,7 tok/s (RTX PRO 6000) con concurrencia `c=4`.
- Ancho de banda: en GB10 (273 GB/s LPDDR5X) el rendimiento está limitado por memoria; los overlays reducen el tráfico activo por token de 5,44 GB a 3,16-3,59 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Basalt | 95B totales / 7B activos | 128K | 53,6-304,9 tok/s según GPU y overlay | Mistral 5 Ecosystem Open-Weight | Hugging Face, pack `.basalt` + overlays `.ncto` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (modelo base) |
| Otros MoE de ~95B-A7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Licencia `mistral-5-ecosystem-open-weight-license`: los pesos y overlays derivados están sujetos a esta licencia, distinta de MIT (que solo cubre recetas y model card); es necesario revisar sus restricciones antes de uso comercial.
- Solo funciona con el motor `aktor-lab/basalt` y en GPUs Blackwell (`sm_120`/`sm_121`); no hay soporte documentado para otras arquitecturas ni motores estándar.
- Los overlays EXL3 introducen una pérdida de fidelidad medible: KL media de 0,0088-0,0124 y top-1 de 95,70% en la variante 4,0/4,0 bpw; para tareas sensibles a la distribución de salida conviene usar el pack sin pérdida o el overlay 4,0/6,0 bpw.
- El pack sin overlay ocupa 61,92 GB y el total con overlay 64,2 GB, lo que excluye GPUs de consumo con menos de 64 GB de VRAM.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni datos de entrenamiento del modelo base; estas propiedades heredan del Mistral NemoChonk-Nano-95B-A7B-Preview y no están documentadas en esta ficha.
- Los números de rendimiento se midieron con temperatura 0, 400 tokens generados y caches desactivadas; en producción con prompts variables y concurrencia real el throughput puede diferir.
- El modelo es un repack y cuantización, no una mejora del modelo base: no aporta capacidades nuevas más allá de las del NemoChonk-Nano-95B-A7B-Preview.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aktor-lab/NemoChonk-Nano-95B-A7B-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Recetas y guía de compilación: https://github.com/aktor-lab/NemoChonk-95B-Basalt
- Motor de inferencia: https://github.com/aktor-lab/basalt/tree/nemochonk-nano-95b
- Todos los modelos de aktor-lab: https://huggingface.co/aktor-lab
- Autor Lasse: https://x.com/lasse_ai
- Autor Niklas Lenz: https://x.com/niklaslenz_ai
- Crédito comunitario (desglose de ancho de banda 4-bit): https://x.com/0xBakeer
