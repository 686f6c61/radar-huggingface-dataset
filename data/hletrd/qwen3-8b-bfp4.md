# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una exportacion cuantizada de Qwen/Qwen3-8B realizada por el usuario hletrd, empaquetada en formato block-floating-point orientado a las NPU Tensix de Tenstorrent (tags: tenstorrent, tensix, tt-metal, ttnn, tt-forge). El modelo base es un transformer causal denso de Qwen con 8,2B de parametros (6,95B no-embedding), 36 capas, atencion GQA con 32 cabezas de consulta y 8 de clave/valor, y 32.768 tokens de contexto nativos ampliables a 131.072 con YaRN. La cuantizacion emplea los formatos bfloat4_b y bfloat8_b de bloques con empaquetado en tiles Tensix, y se distribuye en dos variantes: bfp4-packed (7,164 GB) y bfp8-packed (9,881 GB).

El problema que resuelve es permitir la ejecucion de un LLM de 8B en hardware Tenstorrent Blackhole y Wormhole con baja ocupacion de memoria (7-10 GB por que una cuantizacion de 4/8 bits en bloque) y buen rendimiento energetico: sobre un Blackhole p300c a 80,8 W con un solo chip se miden 68,86 tok/s en tg128 d0 y 3.864 tok/s en pp512. Es relevante ahora porque el soporte de LLMs open source en aceleradores NPU no-GPU es todavía escaso, y este export proporciona una ruta ejecutable (tensix-runner v0.2.0+) ademas de una ruta de desempaquetado a bf16 para Transformers.

La licencia es Apache 2.0, heredada del modelo base Qwen3-8B. El repositorio tiene 14,5 GB, 2 descargas y 0 likes en el momento de la consulta; es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3-8B), 36 capas, GQA (32 cabezas Q, 8 KV) |
| Parametros totales | 8,2B (6,95B no-embedding) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 nativos; 131.072 con YaRN |
| Tipos de cuantizacion | Block-floating-point: bfloat4_b (MLP) + bfloat8_b (atencion) en bfp4-packed; bfloat8_b en atencion y MLP en bfp8-packed; resto bf16; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3-8B declara soporte de 100+ idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (bfp4-packed/, bfp8-packed/); desempaquetables a bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer causal denso con 36 capas, atencion grouped-query attention (32 cabezas de consulta y 8 de clave/valor) y 32.768 tokens de contexto nativos ampliables a 131.072 mediante YaRN. Qwen3 fue entrenado por Qwen (Alibaba) mediante pretraining y post-training; la model card upstream no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. Qwen3 incorpora cambio seamless entre modo thinking (razonamiento complejo, matematicas y codigo) y modo no-thinking (dialogo general eficiente) dentro de un mismo modelo, y declara soporte de 100+ idiomas, tool calling y capacidades de agente.

Sobre esa base, hletrd aplica una cuantizacion block-floating-point (BFP) con kernels/GPTQ asociados al proyecto XylolabsInc/tensix-bfp-gptq, y empaqueta los pesos en tiles Tensix para ser ejecutados por tensix-runner v0.2.0 o superior sobre NPU Tenstorrent. La variante bfp4-packed usa bfloat4_b en las capas MLP, bfloat8_b en atencion y bf16 en el resto; la variante bfp8-packed usa bfloat8_b en atencion y MLP. La perdida de calidad medida por KL medio sobre 16.240 posiciones (WikiText-2 en ingles y Wikipedia en coreano) es de 0,0342 en bfp4-pack y 0,0010 en bfp8-packed, de modo que la variante de 8 bits es practicamente indistinguible del original mientras la de 4 bits introduce una deriva moderada. Es posible desempaquetar a bf16 con `python -m tensix_bfp.packed unpack` para usarlo en Transformers.

## Capacidades

- Generacion de texto y razonamiento con cambio entre thinking mode y non-thinking mode (etiquetas think disponibles en el modelo base).
- Matematicas y razonamiento logico; Qwen3 declara mejoras sobre QwQ y Qwen2.5 en estas tareas.
- Generacion de codigo.
- Tool calling / function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: el base Qwen3-8B soporta 100+ idiomas y dialectos, con instruction following y traduccion multilingues.
- Alineamiento con preferencias humanas: escritura creativa, role-playing y dialogos multi-turno.
- Ejecucion especifica en NPU Tenstorrent Tensix via tensix-runner; la cuantizacion BFP tambien permite desempaquetar a bf16 para Transformers.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno con hasta 32.768 tokens de contexto nativo (131.072 con YaRN), suficiente para historiales largos o conocimiento de producto extenso, y el cambio a non-thinking mode reduce la latencia en respuestas sencillas frente a una consulta compleja en thinking mode.
- Asistente de codigo en local: generacion y revision de codigo con tool calling para invocar linters o ejecutar tests; la variante bfp8-packed pierde apenas 0,0010 de KL respecto al original, lo que la hace apta para uso donde la fidelidad importa.
- Despliegue en hardware NPU de bajo consumo: ejecutar Qwen3-8B en un Blakchole p300c con un solo chip a 80,8 W (bfp4) o 81,9 W (bfp8) con 68,86 y 53,64 tok/s respectivamente en tg128 d0, adecuado para edge computing o equipos sin GPU dedicada.
- Escalado horizontal con tensor paralelismo: usar TP2 en dos chips (109,79 tok/s con bfp4) o TP4 en cuatro chips (93,51 tok/s d4096 en bfp4; 85,83 tok/s en bfp8) para atender mayor throughput de usuarios concurrentes.
- Traduccion y procesamiento multilingue: apoyarse en el soporte de 100+ idiomas de Qwen3 y la baja perdida de la variante bfp8 para tareas de traduccion o resumen de documentos en ingles, coreano y otros idiomas.
- Razonamiento matemático en pipelines de analisis: utilizar thinking mode para problemas que requieran pasos intermedios y non-thinking mode para extraccion de datos o normalizacion, todo sobre un unico modelo y un mismo checkpoint.
- Investigacion en cuantizacion BFP: el par bfp4-packed/bfp8-packed con metricas KL publicadas permite comparar el impacto de 4 y 8 bits en bloque sobre un mismo modelo base, util para estudiar formatos de precision reducida en aceleradores.

## Benchmarks y rendimiento

Benchmarks medidos sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, plain decode, traced kernels, ttnn 0.83.0; paridad greedy 32/32 en 1 chip, TP2 y bfp8-packed TP4):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| bfp4-packed | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| bfp4-packed | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| bfp8-packed | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| bfp8-packed | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| bfp8-packed | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Metricas de fidelidad de cuantizacion:

| Variante | Precision | Tamano (GB) | Mean KL |
|---|---|---:|---:|
| bfp4-packed | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 7,164 | 0,0342 |
| bfp8-packed | Atencion y MLP bfloat8_b, resto bf16 | 9,881 | 0,0010 |

El KL cubre 16.240 posiciones en ingles y coreano (WikiText-2, Wikipedia en coreano). No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/NPU: no aplica VRAM por ser hardware Tensix; el repositorio ocupa 14,5 GB y cada variante pesa 7,164 GB (bfp4-packed) o 9,881 GB (bfp8-packed). No se infiere tamano de pesos ni VRAM a partir del recuento de parametros no verificado.
- Hardware recomendado: Tenstorrent Blackhole (p300c, TT-QuietBox 2) con 1, 2 o 4 chips; los tags indican soporte para la linea Tensix (Blackhole, Wormhole mencionados como marcas).
- GPU consumer: no disponible; el export esta empaquetado para NPU Tensix, no para CUDA/ROCm directamente. La ruta alternativa es desempaquetar a bf16 y ejecutar en Transformers con GPU.
- Despliegue: tensix-runner v0.2.0 o superior (ejecucion nativa); tensix_bfp.packed unpack para Transformers bf16. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput medidos (p300c): 68,86 tok/s en un chip con bfp4 (d0) y 60,61 tok/s con 4.096 tokens de contexto; 109,79 tok/s con TP2; penalizacion de ~20% al pasar de bfp4 a bfp8 en un chip.
- Eficiencia energetica: 1,109 J/tok en un chip bfp4 hasta 2,343 J/tok en TP4 bfp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Qwen3-8B-BFP4 (este) | 8,2B (6,95B no-embedding) | 32.768 / 131.072 YaRN | Apache 2.0 | Hugging Face, tensix-runner | bfp4/bfp8 empaquetado Tensix |
| Qwen/Qwen3-8B (base sin cuantizar) | 8,2B | 32.768 / 131.072 YaRN | Apache 2.0 | Hugging Face, Transformers | bf16 safetensors |
| Qwen2.5-7B | 7,6B aprox. (no confirmado) | Hasta 128K en variantes actualizadas (no verificado) | Apache 2.0 | Hugging Face | bf16 safetensors |
| Llama 3.1 8B | 8,0B | 128K | Llama 3.1 Community License | Hugging Face | bf16 safetensors |

No hay datos de benchmarks estandar comparativos en la informacion proporcionada; los datos de rendimiento disponibles son de throughput y energia en Blackhole p300c. La ventaja diferencial de esta variante es la ejecucion en NPU Tenstorrent con 7-10 GB de huella; en rendimiento de tarea (MMLU, codigo, matematicas) no se aportan cifras.

## Limitaciones y advertencias

- La cuantizacion bfp4-packed introduce un Mean KL de 0,0342 frente al base, mayor que el 0,0010 de bfp8-packed; para tareas sensibles a fidelidad conviene bfp8-packed o desempaquetar a bf16.
- Los benchmarks se midieron en condiciones especificas (batch 1, plain decode, kernels trazados, ttnn 0.83.0) y no son extrapolables a otros backends o lotes.
- Dependencia de tensix-runner v0.2.0 o superior; versiones anteriores pueden no cargar el checkpoint.
- No es un modelo soportado por vLLM, llama.cpp, Ollama o TGI segun los tags y la model card; solo NPU Tensix o Transformers tras desempaquetar.
- Sesgos del modelo base Qwen3-8B no documentados en la informacion proporcionada; riesgo de alucinacion inherente a LLMs de 8B.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; los avisos y cambios de esta exportacion se detallan en el archivo NOTICE del repo.
- Proyecto comunitario independiente; no afiliado ni respaldado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Con 2 descargas y 0 likes, el modelo tiene validacion comunitaria minima; conviene probarlo antes de llevarlo a produccion.
- Los idiomas soportados no se declaran en la model card de esta exportacion; se asume el soporte multilingue del base Qwen3-8B pero no hay verificacion para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- README upstream: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
