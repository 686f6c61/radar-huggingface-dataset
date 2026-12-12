# ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw

## Resumen

Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw es una cuantizacion del modelo multimodal google/gemma-3-27b-it publicada por ahrazzle (Moissanite Labs / Foundation-0) bajo la receta propietaria SiliQuant. El artefacto distribuido es un GGUF en formato F16 de evaluacion (52,71 GB en disco) que contiene los pesos ya reconstruidos desde una cuantizacion de celosia A16 a 4,5018 bits por peso modelados, de modo que puede ejecutarse en llama.cpp upstream sin necesidad de un runtime personalizado. El modelo base conserva los 27.009.346.304 parametros del Gemma 3 27B instruct original, con 62 capas de texto, hidden size 5376 y vocabulario de 262.208 tokens.

La relevancia de esta publicacion es metodologica mas que de producto: el autor documenta un barrido preregistrado de 26 configuraciones de cuantizacion sobre las 434 matrices lineales del backbone de texto, y argumenta que la celosia A16 (Extended Hamming, 2Z^16 + C_[16,11,4]) evita el colapso de error que la celosia E8 sufre en las puertas MLP de cola pesada de Gemma al escalar a 25.600 millones de pesos. El resultado reportado es una divergencia KL frente a la referencia Q8_0 de 0,017873 en WikiText, un 42,40 % inferior al control Q4_K_M desquantizado con el mismo offload.

Es, por tanto, una ficha de interes para quien quiera evaluar tecnicas de cuantizacion basadas en celosias sobre modelos grandes, no una alternativa ligera al Gemma 3 27B original: el GGUF publicado ocupa practicamente lo mismo que un checkpoint FP16 y no ofrece ahorro de memoria en su forma actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), backbone de texto de 62 capas, hidden size 5376, intermediate size 21504 |
| Parametros totales | 27.009.346.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Receta SiliQuant hA16BG128:b560s16 (4,5018 bpw modelados); artefacto publicado en F16 de evaluacion; embeddings en Q8_0; normas en F32 |
| Idiomas soportados | Ingles y multilingue (segun tags del autor; listado completo no disponible) |
| Licencia | Gemma Terms of Use (heredada de google/gemma-3-27b-it) |
| Formato de pesos | GGUF v3 (808 tensores: 434 matrices lineales F16, 1 embedding Q8_0, 373 RMSNorm F32) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-3-27b-it, un transformer decoder-only denso de 27.000 millones de parametros con 62 capas de texto. Esta publicacion no entrena ni afina el modelo: solo recuantiza las 434 matrices lineales (attn_q, attn_k, attn_v, attn_output, ffn_gate, ffn_up, ffn_down) que suman 25.598.361.600 pesos activos. El encoder de vision del Gemma 3 original no esta incluido; el GGUF es exclusivamente de texto.

La receta SiliQuant aplica tres pasos sobre cada matriz. Primero, un precondicionamiento diagonal por importancia con exponente 0,25 (s_j = max((imp_j / imp_medio)^1/4, 0,01)) calculado a partir de una importance matrix de WikiText de 100 fragmentos (SHA-256 c8c8bdfa...), sin rotacion de Hadamard. Segundo, una particion en bolas de 128 pesos, cada una compuesta por ocho subbloques de 16 dimensiones que se redondean sobre el codebook esferico A16 = 2Z^16 + C_[16,11,4], con un presupuesto de 560 bits de codigo por bola (4,375 bpw de codigo). Tercero, escalas de grupo de 16 bits (0,125 bpw) mas 0,0018 bpw de sobrecarga de escalas de columna y tensor, lo que da los 4,5018 bpw modelados. Los pesos se invierten por s_j^-1 y se convierten de float64 a float16 una sola vez para el GGUF de evaluacion. El autor sostiene que la celosia A16, al contener la palabra de codigo cero, evita la amplificacion del error de redondeo en el subespacio casi nulo que afecta a E8 en las puertas MLP de Gemma; el barrido completo, con preregistro y enmiendas, esta en el PR 143 del repositorio Moissanite-Labs/siliquant.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general, heredados del Gemma 3 27B instruct.
- Generacion de codigo y resolucion de problemas matematicos, con rendimiento medido por el autor en Python held-out (KL 0,012369 frente a Q8_0).
- Soporte multilingue segun los tags del autor; la lista exacta de idiomas no esta disponible.
- Capacidades de tool calling y function calling del modelo base: no verificadas de forma independiente en esta cuantizacion.
- Comportamiento de agente y razonamiento multi-paso: no documentado especificamente para este artefacto.
- Sin capacidades de vision, audio ni modo thinking documentadas en esta publicacion.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: sirve como artefacto de referencia para reproducir el barrido de 26 brazos y comparar la divergencia KL de A16 frente a E8, Z y Q4_K_M sobre un modelo de 27B, con resultados JSONL publicos.
- Investigacion sobre error de redondeo en capas MLP: permite medir in situ el error de peso en ffn_gate y ffn_up (-23,09 / -23,36 dB reportados) y contrastarlo con variantes sin regularizar.
- Despliegue en llama.cpp upstream para pruebas de calidad: al ser un GGUF estandar v3 con tipos GGML convencionales, se carga sin parches en llama.cpp y permite comparar respuestas cualitativas frente al modelo original.
- Generacion de codigo en pipelines internos: el modelo base esta orientado a instrucciones y el autor reporta buena fidelidad en Python held-out, lo que lo hace util para tareas de autocompletado y refactorizacion en entornos con GPU de gran memoria.
- Analisis de documentos largos en ingles: el backbone de Gemma 3 27B ofrece una ventana de contexto amplia (longitud exacta no disponible en esta ficha) adecuada para resumen y extraccion sobre corpus extensos.
- Base para experimentos de destilacion o evaluacion de perplexity: su condicion de checkpoint F16 reconstruido facilita usarlo como referencia intermedia entre el original y cuantizaciones de 4 bits empaquetadas.
- Estudio de reproducibilidad en cuantizacion: los hashes SHA-256 del GGUF, de la i-matrix y del commit del runner permiten replicar exactamente el artefacto.

## Benchmarks y rendimiento

| Metrica | hA16BG128:b560s16 | Q4_K_M-imat@16 (control) | Q4_K_M-imat | hEBG128:b560s16 | hZBG128:b560s16 |
|---|---|---|---|---|---|
| bpw modelados | 4,5018 | 4,8060 | no disponible | 4,5018 | 4,5018 |
| WikiText KL vs Q8_0 | 0,017873 ± 0,000603 | 0,031029 ± 0,001252 | 0,034581 ± 0,001272 | no disponible | no disponible |
| Diferencia vs control | -42,40 % (-9,47 SE combinada) | referencia | -48,32 % (-11,87 SE) | -10,63 % (-2,21 SE) | -18,41 % (-3,61 SE) |
| Python held-out KL | 0,012369 ± 0,001602 | dentro del ruido (-1,12 SE) | no disponible | no disponible | no disponible |
| Error de peso ffn_gate / ffn_up | -23,09 / -23,36 dB | no disponible | no disponible | -17,51 / -17,74 dB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas de fidelidad de cuantizacion, no de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF publicado ocupa 49,09 GiB en disco y, al estar en F16, requiere aproximadamente esa misma cantidad de memoria mas el overhead de contexto y cache KV; no cabe en GPUs de consumo de 24 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB (con offload parcial) o configuraciones multi-GPU. En RTX 4090 (24 GB) solo es viable con offload agresivo a RAM y penalizacion severa de latencia.
- Cabe en GPU de consumo: no en su forma publicada. El autor indica que un archivo empaquetado en bits de los mismos pesos ocuparia unos 14,82 GiB (13,42 GiB de payload activo mas 1,39 GiB de embeddings Q8_0 y 5,17 MiB de normas F32), lo que si cabria en una RTX 4090 o 3090, pero ese runtime no se distribuye en este repositorio.
- Opciones de despliegue: llama.cpp upstream (soporte directo por ser GGUF v3 estandar); Ollama y otros frontends basados en llama.cpp deberian poder cargarlo, aunque no se confirma en la model card. vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles. El autor menciona el uso de --ngl 4 y --ngl 20 en las pruebas de control, lo que sugiere ejecucion con offload parcial, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-3-27B-it-Siliquant hA16BG128:b560s16 | 27,0 B | no disponible | GGUF F16, 4,5018 bpw modelados | Gemma Terms | Mejor KL del barrido del autor; sin ahorro de VRAM en el artefacto publicado |
| google/gemma-3-27b-it (original) | 27,0 B | no disponible | safetensors (BF16/FP16) | Gemma Terms | Referencia de calidad; incluye vision; mayor peso en disco |
| Gemma 3 27B Q4_K_M (llama.cpp) | 27,0 B | no disponible | GGUF 4 bits empaquetado | Gemma Terms | Menor huella en disco y VRAM; KL 0,034581 segun el autor |
| Gemma 3 27B Q8_0 | 27,0 B | no disponible | GGUF 8 bits | Gemma Terms | Referencia de calidad usada en el barrido; mayor peso |

## Limitaciones y advertencias

- El artefacto publicado es un GGUF F16 de evaluacion, no un binario empaquetado a 4,5 bpw: no ofrece reduccion de memoria ni de disco frente a un FP16 convencional.
- No incluye el encoder de vision del Gemma 3 original; las capacidades multimodales del modelo base no estan disponibles en este GGUF.
- Los benchmarks publicados son metricas de divergencia KL y error de peso, no evaluaciones de capacidad (MMLU, HumanEval, GSM8K); no hay evidencia independiente de que la calidad conversacional se mantenga.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del ingles; se heredan los riesgos del modelo base, no evaluados aqui.
- La licencia es Gemma Terms of Use, con las restricciones de uso comercial y de redistribucion que impone Google; hay que revisarlas antes de cualquier despliegue en produccion.
- El modelo base es instruct y puede rechazar o desviar peticiones segun sus politicas de seguridad; la cuantizacion no altera ese comportamiento de forma controlada.
- El autor reconoce que la receta E8 presenta un modo de fallo al escalar a 27B; conviene validar la receta A16 en el dominio concreto antes de adoptarla.
- El repositorio tiene 692 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Barrido preregistrado (PR 143): https://github.com/Moissanite-Labs/siliquant/pull/143
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
