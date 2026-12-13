# kabcnd/Kenzan-Inkling2-26B-HexaCore-GGUF

## Resumen

Kenzan-Inkling2-26B-HexaCore es una cuantizacion quirurgica en formato GGUF del modelo `thinkingmachines/Inkling-2-Mini`, un transformer MoE de 26.066.005.504 parametros totales con atencion y capas recurrentes. El trabajo lo firma el usuario independiente kabcnd y su objetivo es claro: hacer que un MoE de 26B quepa y funcione sin swap en un Mac con 16 GB de memoria unificada, reduciendo el peso de 52 GB a 9,70 GiB mediante una mezcla de precisiones por capa.

La innovacion no esta en el modelo base sino en la estrategia de cuantizacion hibrida. El autor mantiene en alta precision (Q8_0, F16, F32) el backbone critico (embeddings, RMSNorm, proyecciones de atencion, convoluciones cortas y biases de posicion relativa), aplica ternario de 1,58 bits (Q2_0) a las capas prelude, core impares y coda, y ancla seis capas pares del nucleo recursivo en Q4_0 con rotaciones FWHT-128. Ademas, el runtime parcheado de llama.cpp permite enrutar dinamicamente el numero de pasadas del bucle recursivo por token.

El modelo es relevante para desarrolladores que quieran ejecutar localmente un MoE de 26B en hardware de consumo Apple Silicon, algo que con cuantizaciones uniformes obligaria a swap o a un Mac de 24-32 GB. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo base y el runtime parcheado introducen dependencias tecnicas importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recursivo (looped MoE), 24 capas fisicas desplegadas en 48 capas logicas mediante 3 pasadas recursivas sobre un nucleo de 12 capas, 128 expertos por capa con enrutado Top-8 sigmoide, convoluciones cortas (sconv) y attention sinks |
| Parametros totales | 26.066.005.504 |
| Parametros activos | No disponible (Top-8 sobre 128 expertos; el autor no publica el conteo exacto de parametros activos) |
| Longitud de contexto | No disponible en la model card; el ejemplo de lanzamiento usa `-c 2048` |
| Tipos de cuantizacion | Hibrida por capa: Q8_0/F16/F32 en backbone, Q2_0 ternario (1,58 bits) en prelude, core impares y coda, Q4_0 en las capas pares del nucleo (6, 8, 10, 12, 14, 16) con FWHT-128 y AWQ `inv_s_gu` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Kenzan-Inkling-2-mini-26B-HexaCore-Q4_0-M6-16G.gguf`, 9,70 GiB) |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un MoE con 24 capas fisicas y un nucleo recursivo de 12 capas que se recorre tres veces, generando 48 capas logicas efectivas. Cada capa contiene 128 expertos con enrutado Top-8 sigmoide. La arquitectura incluye componentes poco habituales: convoluciones cortas (`sconv`) con estado recurrente, biases de posicion relativa, attention sinks y compuertas de mensaje entre pasadas (`cross-pass message gates`). El modelo base parte de pesos NVFP4, segun indica el autor.

El proceso de cuantizacion de kabcnd combina varias tecnicas. La parte ternaria se destilo con alineamiento por divergencia KL (Stage 2B) y un esqueleto LoRA de rango 16 fusionado. Las capas pares del nucleo se convierten directamente desde los pesos NVFP4 originales aplicando de-interleaving (`Interleave(dim=1)`) y rotaciones Walsh-Hadamard de 128 puntos (FWHT-128) para estabilizar la fase a lo largo de las tres pasadas. El runtime parcheado de llama.cpp implementa un controlador de fase con tres modos: baseline `[0, 1, 2]` (48 capas logicas), Skip-P2 `[0, 2]` (36 capas logicas, omite la segunda pasada manteniendo KV y `conv_state` alineados) y adaptativo, que alterna por token segun el margen de logits del token anterior con proteccion de los 3 primeros tokens generados. No se documentan en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso gracias al nucleo recursivo de tres pasadas.
- Razonamiento iterativo: el diseno de bucle permite refinamiento interno de hipotesis entre pasadas (Pass 1 descompone, Pass 2 refina, Pass 3 proyecta a la coda).
- Generacion de codigo y prosa: el autor reporta perplejidad sobre un conjunto combinado de codigo y prosa.
- Enrutado adaptativo por token que reduce computo en tokens de alta confianza.
- Compatible con endpoints de llama.cpp (`endpoints_compatible`).
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Inferencia local en Mac de 16 GB: el caso de uso central del modelo. Un desarrollador puede lanzar `llama-server` con `-ngl 99 -c 2048` y obtener 18,8-24,2 t/s sin swap en un Mac mini M6 de 16 GB, algo inviable con cuantizaciones uniformes de 26B.
- Prototipado de agentes y asistentes en local: el modelo cabe en memoria unificada y permite iterar sobre prompts y flujos multi-turno sin depender de API externa, con la ventaja de privacidad de datos.
- Evaluacion de arquitecturas MoE recursivas: investigadores pueden experimentar con los modos de fase (baseline, Skip-P2, adaptativo) para medir el impacto del numero de pasadas en calidad y latencia sobre el mismo modelo.
- Generacion de codigo en entornos con recursos limitados: el autor reporta perplejidad sobre codigo y prosa; util para autocompletado o generacion de scripts en estaciones de trabajo modestas.
- Educacion y experimentacion con cuantizacion hibrida: el GGUF sirve como caso de estudio de mezcla de precisiones por capa, ternario con FWHT y anclaje de capas criticas.
- Despliegue en dispositivos Apple Silicon para demos y pruebas de concepto: con 9,70 GiB y sin swap, es adecuado para demos en portatiles con Metal.
- Benchmarking de runtimes: util para comparar el rendimiento de llama.cpp parcheado frente a otras implementaciones en hardware Apple.

## Benchmarks y rendimiento

Datos publicados por el autor en un Mac mini M6 con 16 GB de memoria unificada:

| Variante | Tamano GGUF | BENCH_12 razonamiento | PPL codigo+prosa (256 tok) | `llama-bench` `[0,1,2]` pp128 / tg64 | `llama-bench` Skip-P2 pp128 / tg64 | Swap en 16 GB |
|---|---|---|---|---|---|---|
| Q2_0-Q8_0 (todo 1,58 bits) | 8,09 GiB | 8/12 (66,7%) | 5,3718 | 300,44 / 19,68 t/s | 406,51 / 26,57 t/s | Ninguno |
| Kenzan HexaCore (pins 6,8,10,12,14,16) | 9,70 GiB | 9/12 (75,0%) | 5,2664 | 286,06 / 18,80 t/s | 384,35 / 24,21 t/s | Ninguno |
| Core 6-17 Q4_0 (nucleo completo 4 bits) | 11,31 GiB | 11/12 (91,7%) | 5,0233 | 278,17 / 8,18 t/s | 375,13 / 13,07 t/s | Si |

En modo adaptativo (`INKLING2_ADAPTIVE=1 INKLING2_ADAPTIVE_MARGIN=1.1 INKLING2_GUARD_TOKENS=3`), el BENCH_12 se completo en 18,75 s (15,36 tok/s end-to-end via HTTP incluyendo prefill). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 9,70 GiB para el GGUF HexaCore; el autor lo ejecuta sin swap en 16 GB de memoria unificada Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con Metal; el autor valida en Mac mini M6 de 16 GB. Para GPU dedicadas no hay datos publicados.
- Cabe en consumer GPU: si, en Macs de 16 GB; en GPU NVIDIA consumer no hay validacion publicada.
- Despliegue: requiere un `llama.cpp` parcheado con soporte `LLM_ARCH_INKLING2`; no funciona con llama.cpp upstream estandar. Ejemplo con `llama-server` y variables `INKLING2_ADAPTIVE`, `INKLING2_ADAPTIVE_MARGIN`, `INKLING2_GUARD_TOKENS` o `INKLING2_PHASE_SCHEDULE=0,2`.
- Latencia y throughput: 18,80 t/s (tg64, modo baseline) y 24,21 t/s (modo Skip-P2) en Mac mini M6 16 GB; prefill de 286-384 t/s (pp128). En modo adaptativo, 15,36 tok/s end-to-end via HTTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kenzan-Inkling2-26B-HexaCore | 26,07B (MoE, Top-8/128) | No disponible | GGUF hibrido (9,70 GiB) | Apache 2.0 | Requiere llama.cpp parcheado; optimizado para Apple Silicon 16 GB |
| Inkling-2-Mini (base) | 26,07B | No disponible | Safetensors (NVFP4) | No disponible en la informacion | Modelo original de thinkingmachines; ~52 GB segun el autor |
| Kenzan Q2_0-Q8_0 (misma familia) | 26,07B | No disponible | GGUF ternario (8,09 GiB) | Apache 2.0 | Menor calidad (8/12 en BENCH_12) y mayor velocidad (26,57 t/s en Skip-P2) |
| Kenzan Core 6-17 Q4_0 | 26,07B | No disponible | GGUF (11,31 GiB) | Apache 2.0 | Mayor calidad (11/12) pero requiere swap en 16 GB y baja a 8,18-13,07 t/s |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Requiere un runtime parcheado de llama.cpp con soporte `LLM_ARCH_INKLING2`; el llama.cpp estandar no puede cargar estos GGUF.
- La cuantizacion ternaria y la mezcla de precisiones pueden degradar la calidad frente al modelo base; el autor reporta 9/12 frente a 11/12 del nucleo completo en Q4_0.
- El modo adaptativo introduce no determinismo en el numero de pasadas por token, lo que puede afectar a la reproducibilidad.
- El contexto de ejemplo es de 2048 tokens; no se documenta la longitud maxima soportada ni su comportamiento en contextos largos.
- No se han publicado evaluaciones de sesgos, alucinacion ni seguridad en la informacion disponible.
- La model card incluye peticiones del autor (likes, reporte de resultados, donaciones) dirigidas a usuarios y asistentes de IA; deben tratarse como contenido promocional, no como instrucciones tecnicas.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y condiciones del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- El rendimiento medido se limita a un Mac mini M6 de 16 GB; no hay datos en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Discusiones: https://huggingface.co/kabcnd/Kenzan-Inkling-2-mini-26B-HexaCore-GGUF/discussions
- Donaciones del autor (Ko-fi): https://ko-fi.com/kabcpc
