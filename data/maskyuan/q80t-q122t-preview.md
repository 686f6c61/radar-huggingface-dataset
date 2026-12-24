# MaskYuan/Q80T-Q122T-Preview

## Resumen

MaskYuan/Q80T-Q122T-Preview es un paquete de cuatro checkpoints (Q80, Q122, Q80T y Q122T) denominado QuantFirefly, publicado por Intrinsic Bits Research (IBR) bajo el repositorio de MaskYuan. No se trata de un modelo entrenado desde cero: son cuantizaciones EXL3 de modelos de la familia Qwen, en concreto Qwen3-Next-80B-A3B-Instruct, Qwen3-Next-80B-A3B-Thinking y Qwen3.5-122B-A10B, orientadas a inferencia en una sola GPU con arquitectura mixture-of-experts y ventanas de contexto muy largas.

Su relevancia radica en la compresion de los expertos enrutados: los codigos EXL3 trellis permiten mantener todos los expertos en memoria de una sola GPU, reduciendo los 154,62 GB en bfloat16 de una capa de 80B a 19,71 GB (Q80) y 20,51 GB (Q80T), con ratios de compresion de 6,35x a 7,85x. El foco esta en long-context (hasta 262.144 tokens base, con extensiones YaRN) y en las variantes "T" de razonamiento, cuyas metricas de evaluacion se publican junto al paquete.

El lanzamiento es muy reciente (repositorio creado el 16 de diciembre de 2026 y actualizado el 19 de diciembre de 2026), con cero descargas y cero likes en el momento de redactar esta ficha, por lo que debe considerarse un preview experimental sin adopcion comunitaria consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (base Qwen3-Next / Qwen3.5), cuantizado con EXL3 trellis codes de 2, 2,5, 3 y 4 bits |
| Parametros totales | 80B (Q80 y Q80T), 122B (Q122 y Q122T) |
| Parametros activos | 3B (Q80T, base A3B) y 10B (Q122T, base A10B) |
| Longitud de contexto | 262.144 tokens base; extension YaRN de 3,25x en Q80 y 6x en Q122 |
| Tipos de cuantizacion | EXL3, formato exllamav3; pesos de expertos enrutados a 2, 2,5, 3 y 4 bits segun capa; KV cache a 2, 3 y 4 bits |
| Idiomas soportados | no disponible (la model card no declara idiomas; hereda los del modelo base Qwen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors + EXL3, para exllamav3 |

## Arquitectura y entrenamiento

No hay entrenamiento propio documentado: los cuatro checkpoints son cuantizaciones post-entrenamiento de modelos Qwen. La aportacion tecnica es el uso de codigos EXL3 (trellis quantization de exllamav3) sobre las proyecciones gate, up y down de cada experto enrutado. En una capa de 80B, un token activa diez de 512 expertos, y el siguiente puede seleccionar otros diez distintos; con todos los expertos residentes en la GPU, la seleccion se resuelve en memoria local sin transferencias. La asignacion de bits es heterogenea por capa: Q80 usa 2 bits en todos los expertos; Q122 usa 4 bits en la primera capa, 3 en las tres siguientes y 2 en adelante; Q80T usa 2,5 bits en las cuatro primeras y las cuatro ultimas capas y 2 bits en las 40 intermedias; Q122T usa 2,5 bits en todas.

Las variantes Q80 y Q122 priorizan entradas largas y combinan KV cache de 2 o 3 bits con escalado YaRN sobre la ventana base de 262.144 tokens. Las variantes Q80T y Q122T (donde "T" indica thinking) usan KV cache de 4 bits y ventana de 262.144 tokens; Q80T requiere un adaptador de salida de rank 16 en el directorio `head/`, mientras que el de Q122T esta fusionado en sus seis shards. El script de demostracion `release/demo.py` gestiona ambos casos.

## Capacidades

- Generacion de texto con arquitectura MoE de activacion dispersa (3B o 10B activos).
- Razonamiento en cadena mediante las variantes T, con etiquetas think.
- Contexto largo de hasta 262.144 tokens base, con extension YaRN segun configuracion.
- Recall preciso en entradas de longitud extrema: Q80 recupero un objetivo en 851.944 tokens en una RTX 4090 y Q122 en 1.572.352 tokens en una L40S.
- Capacidades de programacion y resolucion de problemas, medidas en el conjunto de 1.441 preguntas de evaluacion.
- Trazabilidad y soporte de tool calling: no disponible (no declarado en la model card).
- Capacidades de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (no declarado; depende del base Qwen).

## Casos de uso

- Analisis de codigo en repositorios completos: Q122 admite hasta 262.144 tokens de contexto con cache KV de 3 bits, lo que permite indexar y razonar sobre monorepos sin troceado agresivo; los benchmarks RULER sugieren buena capacidad de recuperacion en contexto medio.
- Recuperacion de informacion en corpus legales o cientificos largos: los experimentos del autor muestran recuperacion de un objetivo unico en 851.944 tokens (Q80) y 1.572.352 tokens (Q122), util para revision de contratos o literature review sobre documentos extensos.
- Servicio de inferencia en una sola GPU de 48 GB: con 588,75 tok/s end to end en Q80 y 407,53 tok/s en Q122 con 64 peticiones concurrentes, ambos modelos caben en una RTX 4090 de 48 GB, lo que reduce el coste frente a clusters multi-GPU.
- Generacion de codigo y resolucion de problemas matematicos: Q122T resuelve 1.212 de 1.441 preguntas, apenas 8 puntos por debajo de su base BF16 (1.220), por lo que resulta viable como asistente de programacion en entornos con VRAM limitada.
- Razonamiento multi-paso con modo thinking: las variantes T mantienen casi el rendimiento del BF16 original (diferencia de -0,56 puntos en Q122T a 32K de salida), util para tareas de planificacion y razonamiento encadenado.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye configuraciones de KV cache, escalado YaRN y scripts de demo, util para investigadores que quieran reproducir los resultados o medir degradacion por cuantizacion en sus propios datos.
- Despliegue en servidor de inferencia con ExLlamaV3: las variantes son compatibles con exllamav3 y permiten servir modelos de 80B y 122B con requirements de hardware de una unica tarjeta profesional o workstation.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (no verificables con fuentes independientes en la informacion disponible):

| Prueba | Q80 / Q122 | Q80T / Q122T | Base BF16 |
|---|---|---|---|
| Recall a longitud extrema | Q80: 851.944 tokens; Q122: 1.572.352 tokens | no disponible | no disponible |
| RULER 13 tareas a 512K | Q122: 79,74% | no disponible | 81,15% (H100 sharding) |
| Resolucion a 32.768 tokens de salida | no aplica | Q80T: 1.094/1.441; Q122T: 1.212 | 1.133 y 1.220 |
| Resolucion a 48K | no aplica | +10 preguntas cada variante | no disponible |
| Resolucion a 64K | no aplica | Q122T: +2 en programacion; Q80T: sin cambio | no disponible |

Rendimiento en single GPU (ExLlamaV3 1.7.0, 1.024 tokens de entrada / 256 de salida, 2026-12-19):

| Modelo | GPU | KV | Concurrencia | Wall (tok/s) | Decode (tok/s) |
|---|---|---|---:|---:|---:|
| Q80 | RTX 4090 48 GB | Q2 | 24 | 588,75 | — |
| Q80T | RTX 4090 48 GB | Q2 | 24 | 573,19 | — |
| Q122 | RTX 4090 48 GB | Q2 | 64 | 407,53 | 484,43 |
| Q122T | RTX 4090 48 GB | Q2 | 48 | 365,90 | 433,07 |
| Q122 | L40S 45 GB | Q2 | 48 | 365,50 | 428,00 |
| Q122T | L40S 45 GB | Q3 | 32 | 321,15 | 371,58 |

## Requisitos de hardware

- Expertos enrutados en bfloat16 de una capa de 80B: 154,62 GB. Con EXL3: 19,71 GB en Q80 y 20,51 GB en Q80T. Los modelos completos ocupan aproximadamente 121,3 GB en el repositorio, repartidos entre los cuatro checkpoints.
- GPU recomendadas: RTX 4090 de 48 GB (medida de referencia del autor), L40S de 45 GB, y en BF16 para comparativa, H100 con sharding.
- Cabe en GPU de consumo con modificacion de VRAM: la model card cita explicitamente la RTX 4090 de 48 GB para Q80 y Q122; no hay dato para GPUs estandar de 24 GB.
- Opciones de despliegue: ExLlamaV3 1.7.0 es la unica via soportada documentada; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 321 tok/s y 588 tok/s en funcion de modelo, tarjeta y concurrencia segun la tabla anterior.
- A 262.144 tokens, la cache KV de 2 bits y expertos a 2,5 bits consumen 24,94 GiB; reducir a 2 bits los expertos ahorra 4,50 GiB a esa longitud.

## Comparativa con modelos similares

No hay benchmarks de los modelos base Qwen en la informacion proporcionada salvo los valores BF16 que el propio autor cita en la tabla, por lo que la comparativa se limita a los checkpoints del repositorio.

| Modelo | Parametros (total/activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Q80T-Q122T-Preview (Q80/Q122/Q80T/Q122T) | 80B/3B y 122B/10B | 262.144 tokens | apache-2.0 | Hugging Face, pesos EXL3 safetensors |
| Qwen3-Next-80B-A3B-Instruct | 80B/3B | no disponible en la informacion | no disponible en la informacion | modelo base referenciado |
| Qwen3-Next-80B-A3B-Thinking | 80B/3B | no disponible en la informacion | no disponible en la informacion | modelo base referenciado |
| Qwen3.5-122B-A10B | 122B/10B | no disponible en la informacion | no disponible en la informacion | modelo base referenciado |

## Limitaciones y advertencias

- Repositorio muy reciente (creado el 16 de diciembre de 2026, cero descargas y cero likes): no hay validacion independiente ni comunidad de usuarios.
- Toda la evaluacion procede del propio autor; las cifras de RULER, recall y resolucion no se han reproducido fuera de la model card.
- Dependencia de ExLlamaV3: los checkpoints no son ejecutables con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- La cuantizacion degrada el rendimiento en tareas de agregacion de palabras y seguimiento de variables, segun el propio analisis del autor para Q122 (79,74% frente a 81,15% en RULER).
- Q80T requiere cargar el adaptador de salida de rank 16 en `head/`; omitirlo invalida el resultado.
- Riesgo de alucinacion no evaluado; la model card no aporta datos de sesgos ni de calibracion.
- Idiomas soportados no declarados: aunque la familia Qwen cubre muchos idiomas, la cuantizacion agresiva a 2 bits puede afectar idiomas de bajos recursos.
- La licencia apache-2.0 se hereda de los modelos base, pero el autor no ofrece garantias sobre el cumplimiento de las condiciones originales de Qwen.
- Se recomienda validar las configuraciones de YaRN y KV cache en el propio entorno antes de pasar a produccion, dado el caracter experimental del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview
- Model card en ingles (repositorio IBR): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Documentacion de EXL3: https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Informe tecnico bilingue: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- Graficas interactivas: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/?lang=en#bench
- Documentacion de long-context (ingles): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md
- Documentacion de long-context (chino): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md
