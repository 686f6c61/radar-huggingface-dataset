# 0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4

## Resumen

TandemLLM NemoChonk-Nano-95B-A7B EXL3 H2 + MXFP4 Overlay es una cuantización en formato overlay creada por el usuario 0xBakeer sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de 95B parámetros totales y unos 7B activos con capacidades de visión (pipeline image-text-to-text). No se trata de un modelo completo independiente, sino de un paquete de 3,27 GB que se monta sobre los shards MXFP4 nativos del checkpoint oficial, cuantizando en EXL3 las proyecciones del trunk (4 y 6 bits) y la cabeza de salida (5 bits), además de incluir dos draft heads en NVFP4 para especulación secuencial MTP.

Su propósito es ejecutar el modelo con la máxima fidelidad posible en hardware con memoria unificada, concretamente en una NVIDIA DGX Spark GB10 de 128 GB, manteniendo intactas las 28 capas MoE en MXFP4 (4,25 bits por peso). El resultado es una desviación KL media de solo 0,0182 frente al checkpoint nativo, con prefill de más de 3.300 tok/s y decodificación de 70,8 tok/s en solitario. Es relevante porque demuestra un enfoque de cuantización híbrida de alta calidad que preserva la precisión de los expertos enrutados, ideal para desarrolladores que ya disponen del checkpoint base y quieren desplegarlo con TandemEngine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (28 capas MoE enrutadas) con MTP (multi-token prediction) y visión |
| Parametros totales | 95B (heredado del modelo base) |
| Parametros activos | ~7B (A7B, heredado del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens según comando de ejemplo; probado hasta 64k-131.072 en benchmarks |
| Tipos de cuantizacion | EXL3 4-bit y 6-bit (trunk), EXL3 5-bit (lm_head), NVFP4 (draft heads), MXFP4 nativo (expertos enrutados, 4,25 bits/peso) |
| Idiomas soportados | no disponible (el modelo base incluye dominio multilingüe según el reporte KL) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (overlay sobre shards MXFP4 nativos del checkpoint base) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado desde cero, sino una cuantización overlay. La estrategia divide el modelo en tres partes: los 28 expertos enrutados MoE se mantienen en el formato MXFP4 original del checkpoint de Mistral AI (4,25 bits por peso, sin modificar); las 313 proyecciones lineales del trunk se cuantizan con EXL3 en mezcla de 4 y 6 bits (archivo exl3_h2_full.safetensors, 2,62 GB); y la cabeza de salida de vocabulario de 262k se cuantiza a 5 bits EXL3 (481 MB). Además incluye dos draft heads en NVFP4 (48k y 32k de vocabulario) para decodificación especulativa secuencial mediante MTP (multi-token prediction), con tamaños de 85 MB y 57 MB respectivamente.

No hay datos de entrenamiento propios, ya que el modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview. La innovación técnica destacable es el esquema de calidad: al no tocar los expertos MXFP4 nativos, la desviación KL media en 4 dominios (prosa, código, thinking, multilingüe) baja a 0,0182, muy por debajo de las alternativas standalone de la misma colección (0,0437 y 0,0489). El repo incluye quant_report.json con estadísticas de error por proyección y hashes SHA-256 de verificación.

## Capacidades

- Generación de texto general en modo base, con dominio "thinking" soportado en las mediciones de calidad (etiquetas de razonamiento del modelo base).
- Comprensión de imágenes: pipeline image-text-to-text, con flag --vision on en TandemEngine.
- Generación y comprensión de código (dominio code medido con KL de 0,0222).
- Capacidades multilingües (dominio multilingual medido, mejor KL del conjunto: 0,0122).
- Decodificación especulativa mediante draft heads NVFP4 y MTP secuencial, con aceleración de hasta 2,6x en 8 flujos concurrentes.
- Contexto largo validado: recupera 4 de 4 agujas (needles) a 64k tokens.
- Concurrencia multi-stream: hasta 8 flujos paralelos con throughput sostenido de 226,1 tok/s.
- Salida por 35 de 35 casos bit-exactos en self_check, indicando consistencia numérica alta frente al checkpoint nativo.

## Casos de uso

- Servidor LLM local en DGX Spark: el overlay está diseñado para cargar en ~54 GB de memoria unificada, cabiendo cómodamente en los 121,6 GiB útiles del GB10, ideal como servidor HTTP personal de alto rendimiento.
- Chat asistente con razonamiento: el modo thinking del modelo base permite conversaciones de razonamiento extendido con fidelidad casi nativa (KL de 0,0218 en ese dominio).
- Procesamiento de documentos largos: con prefill de 3.376 tok/s a 64k y recuperación de agujas 4/4, es adecuado para resumir y hacer preguntas sobre documentos extensos.
- Aplicaciones con visión: el pipeline image-text-to-text permite describir imágenes o responder preguntas sobre contenido visual en un despliegue local.
- Atención al cliente multi-stream: con 8 flujos concurrentes y 180,6 tok/s de throughput agregado, puede servir un pequeño equipo de usuarios simultáneos desde un solo dispositivo.
- Generación de código asistida: 78,9 tok/s en modo código en solitario, útil para autocompletado y refactorización en editores locales.
- Agentes con tool calling: no disponible información específica, aunque el servidor HTTP de TandemEngine expone una API compatible con integraciones de agentes; el contexto de hasta 131k en benchmarks favorece flujos multi-paso.
- Verificación de cuantización: el quant_report.json y los 35 casos bit-exactos lo hacen idóneo para validar pipelines de cuantización EXL3/MXFP4.

## Benchmarks y rendimiento

Medidos en una DGX Spark GB10 (128 GB unificada, 121,6 GiB útiles) con TandemEngine v0.23.0, HTTP en puerto 8000, --max-len 131072, --parallel 8, --drafter mtp, --vision on, thinking activado, T=1,0, top_p=1,0, min_p=0,005, prosa de 256 tokens salvo indicación:

| Métrica | Valor (tier Quality, este repo) |
|---|---|
| Carga GPU / pico 64k | ~54,0 GB |
| Decodificación M=1 | 48,9 tok/s |
| Latencia verify M=32 | 65,6 ms |
| x1 prosa / greedy / código | 70,8 / 70,5 / 78,9 tok/s |
| x2 / x3 concurrentes | 103,3 / 125,2 tok/s |
| x4 prosa / greedy | 142,2 / 147,7 tok/s |
| x8 wall / steady | 180,6 / 226,1 tok/s |
| Prefill 8k / 32k / 64k | 3.431 / 3.447 / 3.376 tok/s |
| KL media (prosa / código / thinking / multilingüe) | 0,0182 (0,0165 / 0,0222 / 0,0218 / 0,0122) |
| Needles a 64k | 4/4 |
| self_check bit-exacto | 35/35 |

Comparativa con los otros dos tiers de la misma colección:

| Tier | Carga / pico 64k | M=1 | x8 wall / steady | Prefill 64k | KL media | Needles 64k |
|---|---|---|---|---|---|---|
| Quality (este repo) | ~54,0 GB | 48,9 tok/s | 180,6 / 226,1 tok/s | 3.376 tok/s | 0,0182 | 4/4 |
| Balanced (hybrid-3.14) | 42,7 / 47,9 GB | 50,9 tok/s | 208,4 / 247,9 tok/s | 2.926 tok/s | 0,0437 | 4/4 |
| Max speed (3.0) | 41,1 / 46,3 GB | 51,4 tok/s | 214,1 tok/s | 2.971 tok/s | 0,0489 | 4/4 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: ~54 GB de carga GPU (pico ~54 GB a 64k de contexto); requiere además el checkpoint base MXFP4 de Mistral (~54 GB totales combinados según la ficha de colección).
- Diseñado y validado sobre NVIDIA DGX Spark GB10 con 128 GB de memoria unificada (121,6 GiB útiles); cabe con margen para contexto de 131k y 8 flujos paralelos.
- En GPUs discretas convencionales: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB); se necesitarían GPUs de 80 GB (A100/H100) para cargas equivalentes, aunque no hay mediciones publicadas en ese hardware.
- Software: TandemEngine v0.23.0 o superior (librería tandemengine); no es compatible con llama.cpp, Ollama, vLLM o TGI según la información disponible.
- Despliegue: un comando con ops/use-profile.sh nemochonk-exl3-h2-mxfp4 descarga base y overlay y arranca el servidor HTTP en el puerto 8000; también es posible arrancarlo manualmente apuntando a una copia local del checkpoint base.
- Rendimiento medido: 48,9 tok/s en solitario, 70,8 tok/s prosa con especulación, 226,1 tok/s sostenidos con 8 flujos, prefill de ~3.400 tok/s hasta 64k.

## Comparativa con modelos similares

Comparativa con los otros dos tiers EXL3 de la misma colección para el mismo modelo base:

| Repo | Enfoque | Tamaño descarga | Carga | KL media | M=1 | x8 steady | Licencia |
|---|---|---|---|---|---|---|---|
| 0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4 (este) | Overlay sobre MXFP4 nativo | 3,27 GB | ~54 GB | 0,0182 | 48,9 tok/s | 226,1 tok/s | Apache-2.0 |
| 0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14 | Standalone balanceado | 42,7 GB | 42,7 GB | 0,0437 | 50,9 tok/s | 247,9 tok/s | Apache-2.0 |
| 0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0 | Standalone máxima velocidad | 41,1 GB | 41,1 GB | 0,0489 | 51,4 tok/s | no disponible | Apache-2.0 |

El tier Quality sacrifica algo de velocidad (48,9 frente a 50,9-51,4 tok/s en M=1) a cambio de la mitad o menos de error de cuantización, y ofrece el prefill más rápido (3.376-3.447 tok/s frente a ~2.900-3.000). Frente a otros modelos MoE de tamaño similar no hay datos comparables publicados en la información disponible.

## Limitaciones y advertencias

- Requiere TandemEngine v0.23.0 o superior: no funciona con llama.cpp, Ollama, vLLM ni TGI, lo que limita el ecosistema de despliegue.
- No es autónomo: necesita el checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview sin modificar; solo ahorra descarga a quien ya lo tenga (3,27 GB frente a ~54 GB).
- Hardware muy específico: los benchmarks están validados únicamente en DGX Spark GB10; no hay mediciones en otras plataformas.
- Es una cuantización de terceros (0xBakeer), no oficial de Mistral AI; puede haber divergencias respecto al comportamiento del checkpoint original, aunque el KL de 0,0182 y los 35/35 casos bit-exactos la acotan.
- Al ser un modelo base (Preview, sin post-entrenamiento aparente de instrucción), puede requerir plantillas de prompt adecuadas para chat; no hay información sobre RLHF/DPO en la ficha.
- Sesgos conocidos: no disponible. Riesgo de alucinación: no disponible datos específicos; asumir el riesgo inherente del modelo base.
- Idiomas soportados: no hay lista oficial en la ficha, aunque el dominio multilingüe del reporte KL sugiere cobertura multilingüe.
- Licencia Apache-2.0: permite uso comercial sin restricciones relevantes, heredada del modelo base.
- El modo thinking y la visión deben activarse explícitamente con flags del servidor (--vision on, thinking on).

## Enlaces

- Repositorio del modelo: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Colección completa EXL3: https://huggingface.co/collections/0xBakeer/nemochonk-nano-95b-a7b-exl3-for-tandemllm-6b255072b7c63ab4a5b0a106
- Tier Balanced: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14
- Tier Max speed: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0
- TandemEngine (GitHub): https://github.com/TandemLLM/TandemEngine
