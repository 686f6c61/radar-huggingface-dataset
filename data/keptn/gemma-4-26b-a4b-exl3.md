# keptn/gemma-4-26b-a4b-exl3

## Resumen

Gemma 4 26B-A4B KTQ-v1 es una cuantización de precisión mixta del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario keptn. Se distribuye en formato `.rad`, propietario del runtime Radiance, y está específicamente optimizada para GPUs AMD RDNA 4 (RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB) sobre ROCm. El modelo base es un transformer MoE con 30 capas, 128 expertos enrutados con top-8 activo, atención híbrida 5:1 deslizante/global con `K=V` y una ventana de contexto nativa de 262.144 tokens.

La cuantización emplea KTQ-v1 (Knapsack Trellis Quant), una asignación asimétrica por experto con pasos de 1/8 y 17 niveles, que preserva el tronco denso y de atención en `K6.0` mientras comprime los expertos enrutados entre `K2.5` y `K5.5` con prioridad en la proyección descendente. Incluye además el torreón de visión y vídeo en BF16 completo y un borrador especulativo DFlash empaquetado (`z-lab/gemma-4-26B-A4B-it-DFlash`, `i8`, profundidad 15) que acelera la decodificación entre 2,3x y 2,6x.

Es relevante porque demuestra que un modelo MoE multimodal de 26B puede servirse con contexto completo de 262k en una GPU de consumo de 16 GiB, con una degradación de calidad medida y acotada (delta KL de +0,01566 frente a BF16 en el tier `m325`). El repositorio ocupa 165,3 GB e incluye cinco variantes de cuantización con presupuestos de VRAM documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma4ForConditionalGeneration), 30 capas, 128 expertos enrutados top-8, atención híbrida 5:1 deslizante/global con `K=V` |
| Parametros totales | 26B (modelo base) |
| Parametros activos | A4B (aproximadamente 4B activos por token) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) en cinco tiers: `m312` (3,125 bpw), `m325` (3,250 bpw), `m425` (4,250 bpw), `m475` (4,750 bpw), `m500` (5,000 bpw); caché KV en `i8` o `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Gemma (términos de licencia de Google) |
| Formato de pesos | `.rad` (runtime Radiance), con torreón de visión/vídeo en BF16 y borrador DFlash en `i8` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30 capas, 128 expertos enrutados y activación top-8, lo que resulta en aproximadamente 4B parámetros activos sobre 26B totales. Emplea una atención híbrida con proporción 5:1 entre ventanas deslizantes y atención global, y en la atención global la matriz de claves y valores es la misma (`K=V`), lo que reduce el coste de memoria de la caché KV. La ventana de contexto nativa es de 262.144 tokens. El modelo es multimodal: procesa imagen y vídeo mediante identificadores `image_token_id` y `video_token_id`.

La model card del autor no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esa información corresponde al modelo base de Google y no está disponible en la información proporcionada. La innovación de esta publicación es la cuantización KTQ-v1: una asignación de precisión asimétrica por experto con 17 niveles y pasos de 1/8, que mantiene el tronco denso y de atención en `K6.0` y comprime los expertos enrutados entre `K2.5` y `K5.5` priorizando la proyección descendente. Se añade decodificación especulativa mediante un borrador DFlash empaquetado con profundidad 15, que aporta una aceleración de decodificación de 2,3x a 2,6x.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Comprensión de imagen y vídeo mediante el torreón multimodal completo en BF16.
- Procesamiento de entradas `image-text-to-text` (pipeline declarado en Hugging Face).
- Decodificación especulativa integrada mediante el borrador DFlash, con ganancia de velocidad de 2,3x a 2,6x.
- Soporte de caché KV en `i8` o `bf16`, con configuración por sesión y por hardware.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens junto con sus figuras escaneadas, gracias a la ventana nativa de 262.144 tokens y al torreón de visión en BF16.
- Descripción y resumen de vídeo: el soporte nativo de `video_token_id` permite generar transcripciones descriptivas, resúmenes de escenas o índices de contenido audiovisual en un único pase.
- Asistencia técnica sobre GPUs AMD RDNA 4: el paquete incluye configuraciones de servicio mantenidas y recetas por tier, lo que lo hace adecuado para desplegar un asistente especializado en ROCm y Radiance en una RX 9070 de 16 GiB.
- Servicio de chat con contexto largo en una sola GPU de consumo: con el tier `m325` y caché `i8`, cabe en 16 GiB con los 262k tokens completos, lo que permite sesiones de conversación muy prolongadas sin truncar el historial.
- Despliegue en estación de trabajo con Radeon AI PRO R9700: el tier `m475` con caché `bf16` ocupa 17,78 GiB estáticos y sostiene 281.200 tokens de caché KV, adecuado para entornos de desarrollo e investigación con privacidad de datos local.
- Procesamiento por lotes con dos GPUs: el tier `m500` en `TP2` reduce el uso estático a 8,89 GiB por tarjeta y alcanza 362,0 t/s de decodificación, útil para pipelines de generación masiva de descripciones multimodales.
- Evaluación comparativa de cuantizaciones: la escalera completa de KL permite a un investigador medir el compromiso entre tamaño y fidelidad antes de fijar un tier para producción.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización (KL frente a la referencia FP32) y velocidades de decodificación medidas en RDNA 4 (R9700) con Radiance 2.7.0 y ktq-2.7.0-r0.6.3. La referencia sin cuantizar Radiance BF16 registra KL 0,00126 y 99,17 % de Top-1 con caché `bf16`.

| Tier | Tamano `.rad` | KV recomendada | Delta KL vs BF16 | Top-1 | Decodificacion (300 W) |
|---|---:|---|---:|---:|---:|
| `m325` | 15,04 GiB | `i8` | +0,01566 | 96,62 % | 236,5 t/s (TP1) |
| `m425` | 17,94 GiB | `bf16` | +0,00418 | 98,08 % | ~230 t/s (TP1) |
| `m475` | 19,39 GiB | `bf16` | +0,00256 | 98,45 % | 230,1 t/s (TP1) / 374,3 t/s (TP2) |
| `m500` | 20,12 GiB | `bf16` | +0,00209 | 98,60 % | 362,0 t/s (TP2) |

Con `m475` y DFlash activo, una tarjeta de 32 GiB alberga 281.200 tokens de caché KV en `bf16`; el prefill a 64k alcanza 5.113 t/s frente a 5.004 t/s con caché `i8`. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estática: 12,23 GiB (`m312`, con visión y embeddings en RAM), 12,57 GiB (`m325`), 16,33 GiB (`m425`), 17,78 GiB (`m475` en TP1) y 18,50 GiB (`m500` en TP1); en TP2, 8,53 GiB (`m475`) y 8,89 GiB (`m500`) por tarjeta.
- GPUs objetivo: AMD RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB, ambas RDNA 4 sobre ROCm.
- Cabe en GPU de consumo: sí, en una RX 9070 de 16 GiB con el tier `m325` o `m312` y caché `i8`.
- Despliegue: exclusivamente mediante el runtime Radiance con el plugin radiance-ktq; no hay formato GGUF, safetensors ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 230,1 t/s de decodificación en TP1 con `m475` y 374,3 t/s en TP2; 236,5 t/s con `m325`; prefill de 64k a 5.113 t/s con `m475` y caché `bf16`.
- El torreón de visión puede ubicarse en RAM (`vision-tower-placement: ram`) para ahorrar 1,08 GiB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/gemma-4-26b-a4b-exl3 (esta ficha) | 26B totales, ~4B activos | 262.144 | `.rad` (Radiance) | Gemma | Hugging Face, 10 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales, ~4B activos | 262.144 | safetensors (BF16) | Gemma | Hugging Face |
| Otras cuantizaciones del mismo base | 26B totales, ~4B activos | 262.144 | según runtime | Gemma | no disponible en la información proporcionada |

La comparación con alternativas de otros fabricantes o tamaños no está disponible en la información proporcionada. Frente al modelo base, esta versión reduce el peso de 52,15 GiB (BF16 en TP2) a entre 14,68 y 20,12 GiB según tier, con una pérdida de fidelidad medida y acotada.

## Limitaciones y advertencias

- Dependencia total del runtime Radiance y del plugin radiance-ktq: no es utilizable con las pilas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- El formato `.rad` es propietario y no estándar; la portabilidad a otros entornos exige reconvertir desde el modelo base.
- La cuantización introduce degradación medible: incluso el tier más preciso (`m500`) pierde un 0,57 % de Top-1 frente a BF16, y el tier `m325` baja al 96,62 %.
- El soporte de hardware está restringido a GPUs AMD RDNA 4; no se declara compatibilidad con NVIDIA ni con generaciones anteriores de AMD.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse en los términos oficiales de Google antes de desplegar en producción.
- No se dispone de información sobre sesgos, riesgo de alucinación específico de esta cuantización ni cobertura de idiomas; deben evaluarse sobre el modelo base.
- El repositorio tiene un volumen de 165,3 GB y solo 10 descargas, por lo que la validación comunitaria es prácticamente inexistente.
- Las cifras de rendimiento proceden del autor y están medidas en un único entorno (R9700, Radiance 2.7.0); no hay verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/gemma-4-26b-a4b-exl3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de pesos referenciado en la model card: https://huggingface.co/keptn/gemma-4-26b-a4b-ktq
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Ejemplos y configuraciones de servicio: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Borrador especulativo DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
