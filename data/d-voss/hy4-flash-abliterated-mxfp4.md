# D-Voss/Hy4-flash-abliterated-MXFP4

## Resumen

Hy4-flash-abliterated-MXFP4 es una cuantización mixta MXFP4/FP8 del checkpoint abliterado de Hy4-flash, un modelo de lenguaje multimodal de tipo MoE desarrollado originalmente por Tencent. La versión aquí descrita la publica D-Voss y reduce el checkpoint BF16 original de 411 GiB a 201,0 GiB (215,8 GB en 148 shards), manteniendo la torre de visión, el tokenizador y el draft especulativo DFly2 de 5 capas. El modelo acepta entradas de texto, imagen y vídeo y está orientado a despliegue en producción sobre vLLM con ROCm.

La relevancia técnica de este checkpoint reside en la combinación de dos factores: por un lado, la cuantización nativa MXFP4 de los expertos enrutados (grupo 32, escalas e8m0, weight-only) que permite ejecutar el MoE con el backend AITER nativo en GPUs AMD MI355X (gfx950) en lugar de la emulación Triton de dequantización al vuelo; por otro, la edición de abliteración de rango 1 aplicada sobre 65 tensores del modelo base, que reduce las tasas de rechazo de 92/100 a 4/100 en modo chat y de 89/100 a 6/100 en modo think, con una KL de 0,233 en el primer token de prompts inocuos.

El modelo está pensado para servir en TP2 con una ventana de contexto de 1.048.576 tokens, y según el autor la conmutación a FP4 nativo eleva el throughput agregado c4 (8k entrada / 1k salida) de 213 a 318 tok/s (+49%), manteniendo c1 en torno a 120 tok/s con TPOT de 8,1 a 7,6 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer de 42 capas con 512 expertos enrutados por capa, más torre de visión y draft DFly2 de 5 capas |
| Parametros totales | 145.961.689.510 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (receta de servicio TP2) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, grupo 32, weight-only) + FP8 block 128x128 ue8m0 (lineales densas, atención, MTP y draft DFly2) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors), 148 shards, 215.815.936.926 bytes (201,0 GiB) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash (`hy_v4_flash`) es un transformer MoE de 42 capas con 512 expertos enrutados por capa. Sobre esa arquitectura, mrfakename aplicó una abliteración de rango 1 (método Lucid) que midió direcciones de rechazo por separado para prompts de chat (`no_think`) y de modo think, seleccionó rango 1 mediante búsqueda multiobjetivo y editó 65 tensores: `self_attn.o_proj` en las 42 capas, `mlp.shared_experts.down_proj` en 7 capas y `mlp.routed_expert_up_proj` en 16 capas. Ningún experto enrutado fue modificado y todos los tensores permanecieron en BF16 con redondeo dirigido por filas para evitar que la edición volviera a la rejilla original.

La cuantización de D-Voss se realizó con AngelSlim `9f3a890`, en modo data-free `PTQWeightOnly` con RTN, y se guardó en formato compressed-tensors. Los 512 expertos enrutados por capa pasan a MXFP4 (grupo 32, empaquetado U8, escalas U8 e8m0, weight-only con `input_activations: null`), mientras que las lineales densas, de atención, MTP y del draft DFly2 pasan a FP8 block 128x128 con escalas ue8m0 y escalas de entrada dinámicas de grupo 128. El draft DFly2 de 5 capas (`model.dfly_layers.0..4.*`, correspondientes a las capas objetivo 25/29/33/37/41) queda incluido en el mismo checkpoint y se activa con `--speculative-config dfly 5`; al estar cuantizado en FP8 ya no es bit-idéntico al BF16, pero el target verifica cada token del draft, por lo que la salida aceptada no cambia. La torre de visión y el tokenizador/embeddings se copian sin modificar.

## Capacidades

- Generación de texto multimodal: acepta entradas de texto, imagen y vídeo (`image-text-to-text`).
- Razonamiento con modo think configurable (`reasoning_effort` con valores `high` por defecto y `no_think` como modo de respuesta directa).
- Generación de código: evaluación con MBPP y HumanEval en variantes instruct.
- Matemáticas: evaluación con GSM8K y MATH-500.
- Seguimiento de instrucciones: evaluación con IFEval (prompt-level e instruction-level).
- Decodificación especulativa integrada mediante draft DFly2 de 5 capas.
- Multilingüismo limitado a inglés y chino.
- Comportamiento "uncensored": la abliteración reduce drásticamente los rechazos en chat y en modo think.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada en inglés o chino: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales largos, documentos adjuntos e imágenes de producto sin truncar. El modo `no_think` reduce la latencia en respuestas directas.
- Análisis de documentos con imágenes y vídeo: al aceptar entradas de imagen y vídeo junto con texto, puede emplearse para extracción de información de capturas, informes escaneados o clips cortos en pipelines de back office.
- Generación de código en producción: con HumanEval pass@1 de 0,9512 y MBPP pass@1 de 0,8140 en variantes instruct, es adecuado para asistentes de código y revisión automática de parches integrados en CI/CD.
- Servicio de chat de alto throughput sobre AMD MI355X: la receta TP2 con AITER MXFP4 nativo alcanza 318 tok/s agregados en c4 (8k/1k), lo que lo hace viable para gateways de producción con muchas peticiones concurrentes.
- Razonamiento matemático asistido: con GSM8K flexible de 0,78 y MATH-500 de 0,35, puede usarse en tutores o asistentes de resolución de problemas con verificación posterior, más que como calculadora autónoma.
- Evaluación de modelos y ablaciones de seguridad: al ser un checkpoint abliterado con métricas de rechazo documentadas (4/100 en chat, 6/100 en think), sirve como referencia para estudiar el efecto de la abliteración y de la cuantización MXFP4 sobre el comportamiento.
- Despliegue con decodificación especulativa: el draft DFly2 integrado permite reducir el TPOT (8,1 a 7,6 ms en c1) en servicios interactivos de baja concurrencia.

## Benchmarks y rendimiento

Evaluación de screening del 2026-12-10 sobre node4 TP2 con AITER MXFP4 nativo, `lm_eval` 0.4.13, greedy, temperatura 0, `num_concurrent=16`. Las tareas de opción múltiple usan loglikelihood de completación cruda; las de generación usan la plantilla de chat con `reasoning_effort=no_think`.

| Benchmark | n | Score |
|---|---:|---|
| MMLU (acc) | 527 / 14.042 | 0,8558 ± 0,0150 |
| ARC-Challenge (acc / acc_norm) | 200 / 1.172 | 0,5800 ± 0,0350 / 0,5900 ± 0,0349 |
| GPQA Diamond (acc) | 198 | 0,4141 ± 0,0351 |
| GSM8K (strict / flexible) | 200 / 1.319 | 0,5300 ± 0,0354 / 0,7800 ± 0,0294 |
| MATH-500 (`math_verify` / exact) | 500 | 0,3500 ± 0,0214 / 0,0900 ± 0,0128 |
| IFEval prompt (strict / loose) | 541 | 0,8281 ± 0,0162 / 0,8632 ± 0,0148 |
| MBPP pass@1 (instruct) | 500 | 0,8140 ± 0,0174 |
| HumanEval pass@1 (instruct) | 164 | 0,9512 ± 0,0169 |

Notas de protocolo: MMLU es un subconjunto agrupado de 527 ejemplos; ARC usa 200/1.172; GPQA es el conjunto completo de 198; GSM8K usa 200/1.319; MATH-500 e IFEval son splits completos; MBPP usa 500 y HumanEval 164. IFEval instruction-level strict/loose es 0,8813 / 0,9065. El modelo tiene `reasoning_effort=high` por defecto; estas cifras corresponden a `no_think`.

Rendimiento de servicio según el autor: en TP2 con AITER MXFP4 nativo, el throughput agregado c4 (8k entrada / 1k salida) pasa de 213 a 318 tok/s (+49%) tras el cambio a FP4 nativo; c1 se mantiene en torno a 120 tok/s con TPOT de 8,1 a 7,6 ms.

## Requisitos de hardware

- Checkpoint en disco: 215,8 GB (148 shards safetensors). El BF16 original ocupaba 411 GiB.
- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 201,0 GiB, por lo que en TP2 cada GPU debe alojar en torno a 100 GiB de pesos más KV cache y activaciones. Con contexto de 1.048.576 tokens, el KV cache es el factor dominante.
- GPU recomendadas: AMD MI355X (gfx950) con ROCm y vLLM `0.35.0rc1.dev342+gc0e35334b`; la receta de servicio es TP2. No se documentan GPUs NVIDIA compatibles con el backend AITER MXFP4 nativo.
- Cabe en GPU de consumo: no disponible; el tamaño del checkpoint (201 GiB) impide su despliegue en GPUs consumer de 24-48 GB.
- Opciones de despliegue: vLLM sobre ROCm con AITER MXFP4 nativo; el formato compressed-tensors es específico de este stack. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: c4 agregado de 318 tok/s (8k/1k); c1 en torno a 120 tok/s con TPOT de 7,6 ms.
- Decodificación especulativa: `--speculative-config dfly 5` con el draft DFly2 incluido en el checkpoint.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoría en la información proporcionada. Como referencia interna del propio proyecto, se puede comparar con el checkpoint del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-flash-abliterated-MXFP4 (este) | 145.961.689.510 | 1.048.576 | MXFP4 + FP8 block, compressed-tensors | tencent-hy-license | 201,0 GiB, draft DFly2 integrado, AITER nativo |
| mrfakename/Hy4-flash-abliterated | no disponible | no disponible | BF16 | tencent-hy-license | 411 GiB, fuente de la cuantización |
| tencent/Hy4-flash | no disponible | no disponible | no disponible | tencent-hy-license | Modelo base original, sin abliterar |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; la abliteración elimina direcciones de rechazo pero no corrige sesgos de contenido.
- Riesgo de alucinación: no evaluado en la información proporcionada. Las puntuaciones de MATH-500 (0,35 con `math_verify`, 0,09 exact) y GSM8K (0,53 strict) sugieren que el razonamiento matemático no es su punto fuerte y requiere verificación.
- Idiomas: solo inglés y chino; no hay soporte documentado para castellano.
- Restricciones de licencia: `tencent-hy-license` heredada del modelo base; es necesario revisar los términos del enlace de licencia antes de uso comercial. La abliteración y la cuantización no cambian la licencia.
- Cuantización: los expertos enrutados son weight-only MXFP4 (`input_activations: null`), lo que puede degradar la precisión frente al BF16 en tareas sensibles; el draft DFly2 está en FP8 y ya no es bit-idéntico al BF16, aunque el target verifica cada token.
- Comportamiento tras cuantización: el checkpoint MXFP4 no ha sido re-evaluado de forma independiente en tasas de rechazo; las cifras de 4/100 y 6/100 son evidencia a nivel de la fuente BF16, no una nueva evaluación.
- Hardware: la receta está atada a ROCm, vLLM `0.35.0rc1.dev342` y GPUs AMD MI355X (gfx950); no hay garantía de funcionamiento en otros backends.
- Contexto: la ventana de 1.048.576 tokens es la de la receta de servicio TP2; el KV cache a esa longitud exige memoria adicional significativa.
- Metadatos del Hub: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/Hy4-flash-abliterated-MXFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Checkpoint abliterado BF16: https://huggingface.co/mrfakename/Hy4-flash-abliterated
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
