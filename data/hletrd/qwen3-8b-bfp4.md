# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una cuantización del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario hletrd (asociado a Xylolabs) y orientada específicamente a las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una conversión de los pesos originales a formatos de coma flotante por bloques (block floating point, BFP) que las unidades Tensix pueden ejecutar de forma nativa, con el objetivo de reducir el peso en memoria y acelerar la inferencia en hardware de Tenstorrent (por ejemplo, la placa TT-QuietBox 2 con chips Blackhole).

El modelo base, Qwen3-8B, es un transformer denso de 8.200 millones de parámetros con una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 mediante YaRN), capacidad de alternar entre modo de razonamiento (thinking) y modo directo, soporte de tool calling y más de 100 idiomas. La cuantización BFP4 reduce el tamaño empaquetado a unos 7,16 GB, frente a los 9,88 GB de la variante BFP8, manteniendo una divergencia KL media de 0,0342 respecto a BF16 en 16.240 posiciones de texto en inglés y coreano.

La relevancia de esta ficha es doble: por un lado, demuestra que es viable ejecutar un modelo de 8B con calidad razonable en silicio no-GPU (NPU Tensix) con un consumo de 59,5 W en decodificación; por otro, ilustra el ecosistema emergente de cuantizaciones específicas por acelerador, que requieren herramientas propias (tensix-runner, tensix-bfp-gptq) y no son directamente utilizables en GPUs convencionales sin desempaquetar a BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a block floating point (BFP4/BFP8) para Tensix |
| Parámetros totales | 8.200 millones (modelo base Qwen3-8B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; extensible a 131.072 con YaRN (según modelo base) |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16) y BFP8 (atención y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Más de 100 idiomas y dialectos (modelo base); la evaluación KL de esta cuantización cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desempaquetables a BF16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso con atención por cabezas agrupadas (GQA), normalización RMSNorm y activaciones SwiGLU, entrenado por Alibaba Qwen sobre un corpus multilingüe masivo y alineado mediante preferencias humanas. El modelo base incorpora un modo de razonamiento con etiquetas think que puede desactivarse para diálogo general, y fue entrenado con datos que enfatizan matemáticas, código, razonamiento lógico y capacidades de agente.

La contribución de esta ficha no es el entrenamiento, sino la cuantización post-entrenamiento. Los pesos se convierten a formatos block floating point: en BFP4, las capas MLP usan bfloat4_b (bloques de 4 bits con exponente compartido) y la atención usa bfloat8_b, mientras que el resto de tensores permanece en bf16. En BFP8, tanto atención como MLP pasan a bfloat8_b. Los pesos se almacenan directamente como tiles Tensix, lo que elimina la necesidad de reformateo en tiempo de carga. La evaluación de calidad se realizó mediante divergencia KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano, y se verificó la coincidencia en dispositivo (32 tokens greedy idénticos a transformers y PCC ≥ 0,99998 en las capas 0, 18 y 35).

## Capacidades

- Generación de texto y diálogo multi-turno en más de 100 idiomas.
- Razonamiento complejo en modo thinking (matemáticas, lógica, código) y modo directo para respuestas rápidas.
- Generación y comprensión de código, con soporte para lenguajes de programación habituales.
- Tool calling y function calling, integrable en flujos de agente.
- Razonamiento multi-paso y planificación para tareas de agente.
- Capacidad de alternar entre modos de razonamiento dentro del mismo modelo.
- No incluye visión ni audio (el modelo base es solo texto).

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue en placas Blackhole o Grayskull con tensix-runner para entornos donde no se dispone de GPU NVIDIA, aprovechando el consumo contenido (59,5 W en decodificación).
- Asistente de código en el borde: generación y revisión de código en estaciones de trabajo con NPU Tensix, usando el modo thinking para tareas de depuración compleja.
- Atención al cliente multilingüe: conversaciones multi-turno con contexto de hasta 32.768 tokens, adecuado para historiales largos de soporte.
- Automatización de agentes con herramientas: integración de tool calling en pipelines internos para consultas a bases de datos o APIs, con razonamiento multi-paso.
- Procesamiento de documentos largos: resumen y extracción de información sobre textos que caben en la ventana de contexto nativa, con la opción de extenderla a 131.072 tokens mediante YaRN.
- Investigación en cuantización: banco de pruebas para estudiar el impacto de BFP4/BFP8 en calidad (KL) y rendimiento en silicio no-GPU, comparando con BF16.
- Despliegue de bajo consumo: escenarios con restricciones energéticas donde una NPU de 59,5 W ofrece un equilibrio razonable entre throughput y eficiencia.

## Benchmarks y rendimiento

Los datos publicados se centran en calidad de cuantización y rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, un chip p300c, batch 1, decodificación trazada, relojes de fábrica, media de 3 ejecuciones con tensix-runner).

| Métrica | BFP4 | BFP8 |
|---|---|---|
| Tamaño empaquetado (GB) | 7,164 | 9,881 |
| KL media a BF16 | 0,0342 | 0,00100 |
| Prefill pp512 (tok/s) | 4.727 | no disponible |
| Primer token, prompt de 512 tokens (ms) | 108,3 | no disponible |
| Decode tg128 (tok/s) | 30,9 | no disponible |
| Decode a profundidad 4096 (tok/s) | 28,7 | no disponible |
| Potencia en decodificación (W) | 59,5 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización. Los datos de calidad se limitan a la divergencia KL frente a BF16.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Blackhole, TT-QuietBox 2; también Grayskull según el ecosistema tt-metal).
- No está pensado para GPU convencional en su formato empaquetado; requiere tensix-runner e4361257 o posterior.
- Para usar en Transformers o GPUs, es necesario desempaquetar a BF16 con `tensix_bfp.packed` de tensix-bfp-gptq, lo que recupera el tamaño de un checkpoint de 8B en BF16 (aproximadamente 16 GB en FP16/BF16).
- Tamaño del repositorio: 14,5 GB (incluye ambas variantes empaquetadas).
- Opciones de despliegue: tensix-runner (nativo); tras desempaquetar, vLLM, llama.cpp, Ollama o TGI con el checkpoint BF16 resultante.
- Throughput medido en Blackhole: 30,9 tok/s en decodificación y 4.727 tok/s en prefill (pp512), con 59,5 W.
- No se dispone de estimaciones de VRAM para GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-8B-BFP4 (esta ficha) | 8,2B | 32.768 (131.072 con YaRN) | BFP4/BFP8 Tensix | Apache 2.0 | NPU Tensix |
| Qwen3-8B (base) | 8,2B | 32.768 (131.072 con YaRN) | BF16 | Apache 2.0 | GPU/CPU |
| Qwen3-8B cuantizado GPTQ/AWQ (genérico) | 8,2B | 32.768 | 4-bit/8-bit GPU | Apache 2.0 | GPU NVIDIA |
| Llama 3.1 8B | 8B | 131.072 | múltiples | Llama 3.1 | GPU/CPU |

La comparación directa con cuantizaciones GPTQ/AWQ genéricas no está disponible en la información proporcionada; los datos de calidad de esta ficha solo permiten comparar BFP4 frente a BFP8 y BF16 dentro del mismo repositorio.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0342 frente a BF16, superior a la de BFP8 (0,00100); puede degradar tareas sensibles a precisión.
- El formato empaquetado solo es utilizable con tensix-runner y hardware Tensix; no es portable a GPUs sin desempaquetar.
- La evaluación de calidad cubre únicamente inglés y coreano; el comportamiento en otros idiomas del modelo base no está verificado para esta cuantización.
- Riesgo de alucinación inherente al modelo base Qwen3-8B, no mitigado por la cuantización.
- Sesgos del modelo base (datos de entrenamiento web multilingüe) se mantienen.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE por los cambios introducidos.
- El repositorio tiene pocas descargas (101) y ningún like; no hay evidencia de validación independiente más allá de la publicada por el autor.
- Los benchmarks de rendimiento se limitan a un chip Blackhole con condiciones específicas; no se garantizan en otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-BFP4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3-8B-BFP4/blob/main/BENCHMARKS.md
- Paper de block floating point (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Model card upstream de Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
