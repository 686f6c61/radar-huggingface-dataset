# kusuriya-labs/Qwen3.8-27B-EXL3-INT8-3.05bpw

## Resumen

Qwen3.8-27B-EXL3-INT8-3.05bpw es una cuantización de bajo rango del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario kusuriya-labs. No se trata de un modelo original, sino de una conversión de los pesos del modelo base de Alibaba a un formato propietario denominado EXL3-INT8, que codifica los pesos del decodificador del modelo de lenguaje a 3,05 bits por peso. El resultado ocupa unos 12,69 GiB en safetensors, lo que permite ejecutar un modelo de gran tamaño en GPUs de consumo con 16 GiB de VRAM, a costa de una pérdida de calidad medible frente a cuantizaciones de 4 bits.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización poco convencional (trellis EXL3 con codebook mul24) que no es compatible con ExLlamaV3 estándar ni con los pesos de Transformers o vLLM habituales. Por otro, el autor publica mediciones de calidad (KL divergence frente a BF16) y de velocidad en una GPU AMD Radeon AI PRO R9700, lo que permite evaluar el compromiso calidad/memoria con datos concretos en lugar de estimaciones.

El modelo base Qwen3.8-27B es multimodal (pipeline image-text-to-text), pero las mediciones publicadas en esta ficha se limitan a texto: la torre de visión y el módulo MTP no fueron evaluados. El repositorio está en proceso de migración a un repositorio unificado y tiene fecha de eliminación prevista para después del 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), cuantizado con trellis EXL3-INT8 codebook mul24 |
| Parametros totales | 6.849.910.144 (safetensors del repositorio cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 131.072 tokens medidos en asignación de memoria; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3-INT8 a 3,05 bpw (decodificador LM); 6 bits (LM head y torre de visión); 4 bits (MTP); embeddings, norms y controles recurrentes sin cuantizar |
| Idiomas soportados | no disponibles (evaluado con prompts en japones e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 trellis, no compatible con Transformers ni vLLM estándar) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen con pipeline image-text-to-text. Esta publicación no entrena ningún modelo: aplica una cuantización post-entrenamiento con calibración de 250 filas de 2.048 tokens. La técnica EXL3-INT8 emplea un trellis con codebook mul24 (marcador `0x00DCD12D` en cada `.mul1`), de modo que los pesos decodificados caen en una rejilla INT8 fija. El `config.json` conserva la etiqueta heredada `codebook: mul1`, mientras que `quantization_config.json` identifica el formato real como `exl3-int8`. Cambiar los metadatos de un checkpoint EXL3 estándar no convierte el formato: es necesaria una cuantización específica con ese codebook.

La asignación de bits es heterogénea: 3,05 bpw para el decodificador, 6 bits para el LM head y la torre de visión, y 4 bits para el módulo MTP (multi-token prediction). Los embeddings, las normas y los controles recurrentes quedan sin cuantizar. El autor advierte explícitamente que ExLlamaV3 upstream no decodifica correctamente el codebook alterado, por lo que el runtime necesario es su propio motor `shelf`, orientado a ROCm (gfx1201). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el autor reporta 64 tokens coherentes con prompts en japones e ingles en modo greedy.
- Procesamiento multimodal image-text-to-text heredado del modelo base, aunque la torre de visión no fue evaluada en esta cuantización.
- Razonamiento y generación de código: capacidades del modelo base Qwen3.8-27B, no verificadas en esta versión cuantizada.
- Tool calling y function calling: presumiblemente heredadas del modelo base, sin validación publicada en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no verificado en esta cuantización.
- Capacidades multilingües: el modelo base las soporta, pero aquí solo se probaron japones e inglés.
- MTP (multi-token prediction) presente en la arquitectura, cuantizado a 4 bits y no evaluado.

## Casos de uso

- Despliegue en GPU de consumo con 16 GiB: el modelo cabe en una RX 9070 XT o similar con contexto de 8.192 tokens en BF16 KV (pico de 14,82 GiB), lo que permite experimentar con un modelo de 27B en hardware asequible.
- Investigación sobre cuantización extrema: sirve como caso de estudio para medir la degradación de calidad a 3,05 bpw frente a 4 bpw (KL de 0,059 frente a 0,021) y para validar técnicas de trellis EXL3.
- Prototipado de asistentes conversacionales en japones e inglés: los prompts de prueba generan texto coherente, adecuado para demos y validación temprana.
- Evaluación de runtimes ROCm: el modelo está pensado para el motor `shelf` sobre gfx1201, útil para equipos que trabajan con GPUs AMD y necesitan alternativas a CUDA.
- Pruebas de contexto largo con KV cuantizado: la configuración `octave:c5v5` permite 131.072 tokens con un arena de 20 GiB, útil para estudiar el comportamiento en contextos extensos con memoria limitada.
- Benchmarking de calidad de cuantizaciones: las mediciones de KL y top-1 agreement publicadas permiten comparar esta conversión con otras variantes del mismo modelo base en pipelines de evaluación reproducibles.

## Benchmarks y rendimiento

Calidad frente a referencia BF16 (8 casos, 2.632 posiciones, vocabulario válido 248.077, KL en nats, temperatura 1, FP64):

| Modelo | KL media | Top-1 agreement |
|---|---:|---:|
| Este modelo 3,05 bpw (run 1) | 0,059129 | 91,3374% |
| Este modelo 3,05 bpw (run 2) | 0,059129 | 91,3374% |
| EXL3-INT8 4 bpw (medición previa shelf B) | 0,020745 | 94,8708% |

Mediciones posteriores en shelf (casos-v1, 8 casos, 2.632 posiciones): path A por defecto dio KL 0,059471 y top-1 91,1474%; path B dio 0,059129 y 91,3374%. El acuerdo top-1 por caso fue del 82,17% en los casos de prosa en inglés y en japones, por debajo de la media agregada.

Velocidad en una Radeon AI PRO R9700 (32 GiB, gfx1201), ROCm 10.2, KV BF16, page size 16, prefill-chunk 4096, sin decodificación especulativa:

| Carga | Mediana | Rango |
|---|---:|---:|
| Prefill, 2.048 tokens | 1.147,38 tok/s | 1.144,89–1.148,73 |
| Decode, contexto 2.048, 128 tokens | 29,09 tok/s | 29,07–29,11 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: pico de 14,82 GiB con contexto de 8.192 tokens y KV BF16; 18,32 GiB con 32.768 tokens; 24,32 GiB con 65.536 tokens; 31,60 GiB con 131.072 tokens (esta última falló por falta de memoria en una GPU de 32 GiB).
- Con KV cuantizado `octave:c5v5`: 14,82 GiB hasta 65.536 tokens y 20,32 GiB con 131.072 tokens.
- GPU recomendadas: Radeon AI PRO R9700 (32 GiB, gfx1201) es la plataforma medida; una GPU de 16 GiB es el objetivo de la configuración de 8.192 tokens. No hay datos publicados para A100, H100 o RTX 4090.
- Cabe en GPU de consumo de 16 GiB (por ejemplo RX 9070 XT) con contexto de 8.192 tokens, según el criterio de screening del autor; no se probó en esa tarjeta.
- Opciones de despliegue: motor `shelf` del autor sobre ROCm. No es compatible con ExLlamaV3 upstream, Transformers ni vLLM estándar.
- Latencia y throughput: 1.147 tok/s en prefill de 2.048 tokens y 29,09 tok/s en decode con contexto de 2.048 tokens en una R9700; son observaciones puntuales, no garantías.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este Qwen3.8-27B EXL3-INT8 3,05 bpw | 6.849.910.144 en safetensors | hasta 131.072 medidos | 0,059129 | apache-2.0 | Hugging Face, en migración |
| Qwen3.8-27B EXL3-INT8 4 bpw | no disponible | no disponible | 0,020745 | apache-2.0 | Hugging Face (mismo autor) |
| Qwen/Qwen3.8-27B (BF16) | no disponible | no disponible | referencia | apache-2.0 | Hugging Face |

La comparación directa con otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: KL de 0,059 frente a 0,021 del 4 bpw, y top-1 de 82,17% en prosa inglesa y japonesa, por debajo de la media agregada del 91,34%.
- El repositorio será eliminado después del 31 de diciembre de 2026; debe usarse el repositorio unificado `kusuriya-labs/Qwen3.8-27B-EXL3-INT8` con `--revision 3.05bpw`.
- Formato no estándar: ExLlamaV3 upstream no decodifica el codebook; requiere el motor `shelf` sobre ROCm.
- Las mediciones de calidad incluyen diferencias de runtime y precisión de KV (BF16 frente a FP16), no solo el efecto de la cuantización.
- Visión y MTP no fueron evaluados; su comportamiento en esta cuantización es desconocido.
- Las cifras de memoria son asignaciones de arena del runtime, no el mínimo necesario; los fallos a 15 GiB no determinan el contexto máximo real en una GPU de 16 GiB.
- No hay datos publicados sobre sesgos, alucinación o rendimiento multilingüe más allá de japones e inglés.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre la calidad de la cuantización recae en el usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8-3.05bpw
- Repositorio unificado: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8/tree/3.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de rendimiento del motor shelf: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/exl3-int8-prefill-qu
