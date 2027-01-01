# bot-lab-21/Mistral-5-Nano-95B-A7B-Preview-EXLR8-rowform

## Resumen

Mistral-5-Nano-95B-A7B-Preview-EXLR8-rowform es un pack de cuantización experimental publicado por el usuario bot-lab-21 sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de la cuantización EXLR8 de ese modelo con una variante concreta: los expertos enrutados (routed experts) de los 28 bloques LatentMoE se almacenan de nuevo en formato fila ("row form") para la proyección down, mientras que el resto de los pesos se mantiene igual que en la cuantización base.

La motivación técnica es el ahorro de cómputo en decodificación. Los expertos de Mistral 5 usan activación ReLU al cuadrado, por lo que para cada token la mayoría de filas de la proyección down se multiplican por cero. El formato fila permite a un motor de inferencia compatible (Tessera desde v0.8.26) leer únicamente las filas con entrada no nula, de forma exacta y sin mantener una segunda copia de los pesos en memoria GPU, algo que sí ocurre con la release MXFP4.

El repositorio ocupa 60,2 GB y tiene un uso muy reducido (9 descargas, 2 likes) en el momento de redactar esta ficha. El propio autor lo describe como un ejemplo para probar el formato, no como una release depurada ni optimizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques LatentMoE (28 bloques, 512 expertos por bloque) y expertos compartidos; pesos cuantizados en formato EXLR8 con expertos enrutados en row form |
| Parametros totales | 95B (segun el nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | 7B aproximados (segun el sufijo A7B del nombre); no disponible el dato exacto |
| Longitud de contexto | 32768 tokens en los comandos de ejemplo del autor; no se documenta el maximo nativo del modelo base |
| Tipos de cuantizacion | EXLR8: expertos down en tiles codificados de 4 bits en promedio (2 a 6 bits por fila), 16 filas exactas por experto; expertos up en K4 rotado con codebook mul1; cuerpo denso en BF16 o mxint8 segun manifiesto; LM head en BF16 o int4_g32 (manifiesto hb28h4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de Hugging Face; el modelo base se distribuye bajo Mistral 5 Ecosystem Open-Weight License segun la model card |
| Formato de pesos | Formato propietario de Tessera (pack EXLR8 con manifiestos hb28 y hb28h4, archivo ROWFORM_FORMAT.md); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura LatentMoE: 28 bloques, cada uno con 512 expertos enrutados, además de expertos compartidos, atención, router, embeddings, LM head y cabezas MTP (multi-token prediction). Los expertos usan una activación ReLU al cuadrado, que produce dispersión a nivel de fila en la proyección down. Esta cuantización no es un reentrenamiento: es un proceso de cuantización post-entrenamiento aplicado sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación del pack es puramente de formato y despliegue. En la release MXFP4, los pesos se almacenan planos y el motor puede saltar filas, pero mantiene una segunda copia ordenada por filas de los pesos down en memoria GPU. En un pack codificado (trellis) los pesos se almacenan rotados, por lo que no se puede leer una fila aislada. El row form resuelve ambas limitaciones: almacena la proyección down fila a fila en tiles codificados de 4 bits, de modo que la decodificación lee solo las filas cuya entrada es no nula, con un resultado exacto (los mismos valores que leer todas las filas) y sin duplicar los pesos. El resto del pack (expertos compartidos, pesos densos, atención, router, embeddings, LM head y MTP) se toma sin cambios de la cuantización EXLR8 base. El shard de visión no está incluido. No se documenta ningún proceso de entrenamiento adicional para este pack.

## Capacidades

- Generación de texto autoregresiva con ventana de 32768 tokens en la configuración de ejemplo.
- Razonamiento y generación de código; el autor reporta resultados en HumanEval (0,976 en modo base y 0,939 en modo plus, greedy) para las dos configuraciones más rápidas.
- Expertos enrutados con activación ReLU al cuadrado y decodificación con skipping exacto de filas en la proyección down.
- Soporte de MTP (multi-token prediction) para drafting especulativo: el comando de ejemplo usa `--mtp 3 --spec-len 3`.
- Servicio multi-slot: los ejemplos usan `--slots 4` y el autor reporta métricas para 4 streams simultáneos.
- Capacidades multimodales: no disponibles en este pack, ya que el shard de visión no está incluido.
- Tool calling, function calling y comportamiento de agente: no documentados en la información disponible.

## Casos de uso

- Evaluación del formato row form en motores compatibles: el propósito declarado del pack es probar el formato de pesos con expertos enrutados ordenados por filas en Tessera v0.8.26 o posterior, usando los manifiestos hb28 y hb28h4.
- Despliegue local de un MoE de 95B en una única GPU de 80 GB o similar: el autor reporta unos 54,3 GB de memoria GPU con 4 slots y cuantización de 4 bits, lo que permite servir el modelo en un solo acelerador.
- Servicio de chat interactivo con contexto largo: la ventana de 32768 tokens y las cuatro ranuras configuradas permiten atender varias conversaciones concurrentes con un primer token de alrededor de 5,4 segundos para prompts de 14,6K tokens.
- Generación de código asistida: el modelo obtiene 0,976 en HumanEval en modo greedy según el autor, lo que lo hace utilizable como asistente de programación en entornos con GPU de 54 GB o más.
- Benchmarking de cuantización con QuantMark: el pack se ha medido con el cliente QuantMark del autor, con KL de 0,00572 (hb28) y 0,00953 (hb28h4) frente al modelo BF16, lo que permite comparar fidelidad y rendimiento entre configuraciones.
- Investigación sobre decodificación especulativa y MTP: el pack incluye argumentos para activar MTP con spec-len 3 y sirve para estudiar el rendimiento de drafting con pesos cuantizados (60-63 tokens por segundo en un stream, 137-142 tokens por segundo en cuatro streams).
- Desarrollo de kernels CUDA de decodificación y prefill: el pack se distribuye con el soporte row-form de Tessera, incluyendo los kernels de decode y prefill, útil para quien quiera validar o extender esa implementación.

## Benchmarks y rendimiento

El autor publica mediciones en una GB10 y en una GPU sm_110, tomadas con compilaciones previas a la integración en Tessera. La primera tabla compara el pack con la release sin skip y con la release MXFP4:

| Métrica | Release, zero-skip off | Release, MXFP4 zero-skip on | Este pack (hb28), row skip on |
|---|---|---|---|
| Decode (tokens/s) | 21,3-22,1 | 23,7-24,5 | 22,8-24,3 |
| Primer token, prompt de 14,6K tokens | 5,81-5,87 s | 5,58-5,60 s | 5,41 s |
| Memoria GPU | 57,1 GB | 79,9 GB | 54,3 GB |

La segunda tabla mide calidad (KL frente al modelo BF16 con QuantMark, 70 prompts en 10 dominios, unos 71K posiciones puntuadas, modo top-20) y throughput en distintos modos:

| Configuración | KL | Fidelidad | Top-1 match | Decode, 1 stream | Decode, 4 streams (total) |
|---|---|---|---|---|---|
| hb28, denso tal cual, sin drafting | 0,00572 | 99,43 % | 96,5 % | 22,8-24,3 tok/s | 73 tok/s |
| hb28, cuerpo y head en 8 bits, MTP drafting | no puntuada | no disponible | no disponible | 60-62 tok/s | 128-131 tok/s |
| hb28h4, cuerpo en 8 bits, head en 4 bits, MTP drafting | 0,00953 | 99,05 % | 94,4 % | 62-63 tok/s | 137-142 tok/s |

El autor indica además que la release MXFP4 con zero-skip lee 75 tokens/s en cuatro streams en el mismo banco sin drafting, y que el HumanEval (greedy) da 0,976 (base) y 0,939 (plus) para las dos últimas configuraciones. No se han publicado resultados de MMLU, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- Memoria GPU: unos 54 GB at 4 slots según el autor; 57,1 GB para la release sin skip y 79,9 GB para la release MXFP4 con zero-skip en el mismo banco.
- GPU probadas por el autor: GB10 (sm_121a) y una GPU sm_110. No se documentan otras.
- Compatibilidad con GPU de consumidor: no disponible; con alrededor de 54 GB de memoria el modelo no cabe en una GPU de consumidor habitual de 24 GB y no consta en la información proporcionada que quepa en ninguna GPU de consumo.
- Motor de despliegue: Tessera desde la versión v0.8.26 (loader, tool `tessera-rowpack`, kernels CUDA de decode y prefill). No consta soporte en vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Latencia: primer token de 5,41 s para un prompt de 14,6K tokens (hb28, row skip on); primer token de 5,58-5,60 s para la release MXFP4 y de 5,81-5,87 s sin skip.
- Throughput: 22,8-24,3 tokens/s en un stream con hb28 sin drafting; 62-63 tokens/s con hb28h4 y MTP; 137-142 tokens/s totales en cuatro streams con hb28h4 y MTP.
- Requisito de software: la medida de KL se tomó con una compilación de Tessera con `--return-tokens-as-token-ids`, cambio que no estaba en una release publicada en el momento de la medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Preview-EXLR8-rowform (este pack) | ~95B totales / ~7B activos | 32768 tokens en la configuración de ejemplo | 22,8-24,3 tok/s (1 stream, hb28); 137-142 tok/s (4 streams, hb28h4); KL 0,00572-0,00953 | no disponible en la ficha; base: Mistral 5 Ecosystem Open-Weight License | Hugging Face, 60,2 GB, requiere Tessera >= v0.8.26 |
| Modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales / ~7B activos | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| Release EXLR8 con MXFP4 zero-skip (citada por el autor) | ~95B totales / ~7B activos | no disponible | 23,7-24,5 tok/s (1 stream); 75 tok/s en 4 streams; 79,9 GB de memoria | no disponible | referenciada en la model card, sin enlace directo |
| Modelos densos de ~7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada más allá de los referenciados en la propia model card.

## Limitaciones y advertencias

- El autor declara explícitamente que es un ejemplo para probar el formato, no una release depurada ni optimizada.
- Las mediciones proceden de ejecuciones propias en un único tipo de máquina (GB10 y una GPU sm_110) y con compilaciones previas a la integración en Tessera; no hay reproducibilidad independiente publicada.
- Las ranuras de checksum de las capas row form contienen ceros según el autor; la integridad de ficheros debe verificarse con `SHA256SUMS`.
- El codificador que generó las capas row form no forma parte del trabajo upstream; `tessera-rowpack` construye un pack a partir de ficheros de salida del codificador.
- El shard de visión no está incluido, por lo que no hay capacidades multimodales.
- Licencia: la ficha de Hugging Face no indica licencia; el modelo base se distribuye bajo Mistral 5 Ecosystem Open-Weight License y cualquier uso debe revisar los términos de esa licencia en el repositorio base.
- Riesgo de alucinación, sesgos e idiomas soportados: no disponibles en la información proporcionada.
- Dependencia de un motor concreto (Tessera v0.8.26 o posterior) con soporte de los manifiestos hb28/hb28h4 y del flag `--shape picked_trellis_relu2_decode:live_max_rows=16` para activar el skip; sin esas piezas el modelo no es utilizable en otros runtimes habituales.
- La medición de KL se realizó con una compilación de Tessera no publicada en release en el momento de la prueba, lo que dificulta la reproducción exacta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bot-lab-21/Mistral-5-Nano-95B-A7B-Preview-EXLR8-rowform
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Tessera (repositorio): https://github.com/kindlingai/tessera
- Tessera v0.8.26 (release con soporte row form): https://github.com/kindlingai/tessera/releases/tag/v0.8.26
- QuantMark: https://github.com/kindlingai/quantmark
- Kindling AI Campfire: https://campfire.kindlingai (URL parcial en la model card)
