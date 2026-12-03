# keptn/ripple-65b-preview-exl3

## Resumen

Ripple-65B-Preview EXL3 es una cuantización de precisión mixta en formato EXL3-V3 (codebook `mad`) del modelo denso de 65 mil millones de parámetros ricursiveAI/Ripple-65B-Preview, publicada por el usuario keptn. No se trata de un modelo nuevo entrenado desde cero, sino de un contenedor de pesos optimizado para el motor de inferencia radiance sobre GPUs AMD RDNA4, que empaqueta además el drafter especulativo oficial Ripple-65B-Preview-DFlash2 (block-diffusion, cuerpo MXFP4 y cabeza de borrador `u2`).

El interés de esta ficha reside en que ofrece el modelo base de 65B en cuatro variantes de tamaño (26,01 GiB a 40,86 GiB) con tasas de bits por peso (bpw) que van de 3,00 a 5,00, permitiendo desplegar un modelo denso de gran tamaño en una sola tarjeta de 32 GB o en dos, con decodificación especulativa integrada que alcanza hasta 3,05x de aceleración. La calidad se documenta mediante métricas de divergencia KL contra una referencia BF16 del conjunto MT-Bench.

La relevancia actual es doble: por un lado, demuestra la viabilidad de servir modelos de 65B en hardware AMD consumer/prosumer (RDNA4, p. ej. R9700 de 32 GB); por otro, valida un pipeline de cuantización mixta por capa y por rol (atención completa, SWAA, GU, DN) con cabeza de salida EXL3 K6 y embeddings en BF16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ripple-65B-Preview); cuantizacion EXL3-V3 codebook `mad`, tronco denso mixed-K por capa y rol, cabeza de salida EXL3 K6, embeddings BF16, PeriNorms/QK norms/`valres` lambdas en F32; drafter DFlash2 block-diffusion (cuerpo MXFP4, cabeza `u2`) |
| Parametros totales | 65B (modelo denso) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 90.912 tokens en 1x 32 GB (`m300` con DFlash2, KV i8); 131.072+ tokens en 2x 32 GB (`m350`, `m410`, `m500` con DFlash2, KV i8; capacidad KV de 262.160) |
| Tipos de cuantizacion | EXL3-V3 mixed-precision: 3,00 / 3,50 / 4,10 / 5,00 bpw segun variante; KV en i8 o bf16; drafter MXFP4 + `u2` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` propietarios del motor radiance (EXL3-V3); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 65B parámetros (Ripple-65B-Preview, de ricursiveAI), sin torres de visión, vídeo ni audio en el checkpoint base. Esta publicación no entrena el modelo: lo cuantiza con el esquema EXL3-V3 `mad`, aplicando precisión mixta diferenciada por capa y por rol funcional (atención completa, SWAA, GU y DN), con tasas que oscilan entre 3,00 y 5,00 bpw según la variante. Los embeddings se mantienen en BF16 (anclados en RAM del host por defecto), las PeriNorms, QK norms y lambdas `valres` en F32, y la cabeza de salida usa EXL3 K6.

La innovación técnica principal es el drafter especulativo DFlash2 empaquetado: un modelo de difusión por bloques con `block_size=16` que genera 15 tokens de borrador por pasada y reescala directamente contra la cabeza de salida EXL3 mediante `exl3i_rerank`. Esto permite decodificación especulativa sobre pesos cuantizados sin necesidad de una cabeza BF16 separada. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en formato denso de 65B parámetros.
- Razonamiento con extracción de etiquetas think (modo de razonamiento verificado en las pruebas del autor).
- Soporte de rol de sistema (`system role`) y prompts multi-turno.
- Soporte de tool calling / function calling: probado con prompt `<tool_call>` y turno de seguimiento.
- Decodificación especulativa integrada (DFlash2) con paridad ON/OFF verificada.
- Contexto largo: hasta 90.912 tokens en 1x 32 GB y 131.072+ en 2x 32 GB.
- Capacidades multilingües: no disponible.
- Sin visión, vídeo ni audio (el checkpoint base no incluye esas torres).

## Casos de uso

- Servicio de razonamiento en una sola GPU de 32 GB: la variante `m300` con DFlash2 permite servir un modelo de 65B con 90.912 tokens de contexto en una R9700, adecuada para asistentes con historial largo.
- Generación de código en producción: el autor reporta hasta 115,0 tok/s en código con `m350` en TP2, lo que lo hace apto para autocompletado y generación de funciones en pipelines de CI/CD.
- Despliegue en 2x 24 GB o 2x 32 GB: las variantes `m350`, `m410` y `m500` en TP2 ofrecen entre 69,8 y 83,6 tok/s con DFlash2, útiles para servir varios usuarios concurrentes con latencia baja.
- Agentes multi-paso con tool calling: el soporte verificado de `<tool_call>` y turno de seguimiento permite construir agentes que invocan APIs y continúan la conversación.
- Extracción estructurada y JSON: el autor reporta hasta 103,6 tok/s en JSON con `m410`, adecuado para pipelines de parseo y enriquecimiento de datos.
- Evaluación de calidad vs. tamaño: las cuatro variantes con métricas KL y Top-1 permiten elegir el compromiso precisión/memoria para investigación y comparación de esquemas de cuantización.
- Sustitución de referencia BF16 en entornos con VRAM limitada: `m500` alcanza PPL ratio 1.0000 y Top-1 98,84%, lo que lo hace válido para tareas sensibles a la fidelidad numérica.

## Benchmarks y rendimiento

Métricas de calidad medidas con `radiance --kld-ref` contra referencia BF16 MT-Bench (160 documentos, 40.638 posiciones, vocabulario completo de 100.352):

| Variante | KV | TP | bpw | Total (GiB) | KL mean | Top-1 | PPL ratio | tok/s (DFlash2) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| m300 | i8 | 1 | 3,00 | 26,01 | 0,01140 | 96,45% | 1,0041 | 54,0 |
| m300 | i8 | 2 | 3,00 | 26,01 | 0,01161 | 96,38% | 1,0041 | no disponible |
| m350 | i8 | 2 | 3,50 | 29,72 | 0,00589 | 97,30% | 1,0034 | 83,6 (hasta 115,0 en código) |
| m410 | i8 | 2 | 4,10 | 34,18 | 0,00255 | 98,21% | 1,0005 | 79,3 (hasta 103,6 en JSON) |
| m410 | bf16 | 2 | 4,10 | 34,18 | 0,00255 | 98,27% | 1,0009 | no disponible |
| m500 | i8 | 2 | 5,00 | 40,86 | 0,00102 | 98,81% | 1,0001 | 69,8 |
| m500 | bf16 | 2 | 5,00 | 40,86 | 0,00100 | 98,84% | 1,0000 | no disponible |

Aceleración especulativa: 2,98x en 1x R9700 (`m300`, 54,0 tok/s) y 3,01x a 3,05x en 2x R9700 (`m500` 69,8 tok/s, `m410` 79,3 tok/s, `m350` 83,6 tok/s, hasta 115,0 tok/s en código). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 25,05 GiB de pesos estáticos con DFlash2 ON en `m300` (1x 32 GB); 14,59 GiB por tarjeta en TP2 con `m350`; 16,82 GiB por tarjeta en TP2 con `m410`; 20,16 GiB por tarjeta en TP2 con `m500`.
- GPU recomendadas: AMD RDNA4 (probado en R9700 de 32 GB a 230 W); el motor radiance es específico para ROCm/AMD, no para CUDA.
- Cabe en consumer GPU: sí, en una R9700 de 32 GB (`m300` con DFlash2; `m350` sin DFlash2 a 16,9 tok/s con `num-speculative-tokens: 0`).
- Opciones de despliegue: `radiance` 2.4.1 con plugins `exl3-2.4.1-r3.2` de keptn42/radiance-exl3-oot; soporta TP1 y TP2. No compatible con vLLM, llama.cpp, Ollama ni TGI (formato `.rad` propietario).
- Latencia y throughput: 54,0 tok/s TP1 (`m300`), 69,8 tok/s (`m500`), 79,3 tok/s (`m410`), 83,6 tok/s (`m350`), hasta 115,0 tok/s en código y 103,6 tok/s en JSON, todos en TP2 con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Ripple-65B-Preview EXL3 (esta ficha) | 65B denso | 90.912 (1x32 GB) / 131.072+ (2x32 GB) | Apache 2.0 | `.rad` EXL3-V3, AMD RDNA4 | DFlash2 integrado, 54-115 tok/s |
| Ripple-65B-Preview (BF16 original) | 65B denso | no disponible | Apache 2.0 | safetensors, hardware genérico | Referencia de calidad; requiere mucha más VRAM |
| Ripple-65B-Preview-DFlash2 | 65B denso + drafter | no disponible | Apache 2.0 | MXFP4 + `u2` | Solo drafter especulativo, no modelo completo |
| Baseline uniforme K4.0 (referencia del autor) | 65B denso | no disponible | Apache 2.0 | `.rad` EXL3-V3 | 33,43 GiB, KL 0,00262, Top-1 98,24%, 77,20 de score |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con el motor radiance y plugins específicos (`exl3-2.4.1-r3.2`); no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Hardware restringido a AMD RDNA4 con ROCm; no hay soporte CUDA documentado.
- El modelo base es de texto únicamente: sin visión, vídeo ni audio.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- Las variantes de menor bpw (`m300`, `m350`) presentan mayor divergencia KL (0,01140 y 0,00589) y PPL ratio superior a 1,003, lo que puede afectar a tareas sensibles a la fidelidad numérica.
- El autor reporta pruebas en una única configuración (R9700 a 230 W, radiance 2.4.1); el rendimiento en otras GPUs RDNA4 puede variar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (2026-12-03) sin validación comunitaria.
- La licencia Apache 2.0 del contenedor no exime de verificar la licencia del modelo base ricursiveAI/Ripple-65B-Preview para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/ripple-65b-preview-exl3
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Drafter DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins EXL3: https://codeberg.org/keptn42/radiance-exl3-oot/releases/tag/exl3-2.4.1-r3.2
