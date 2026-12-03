# hermitdave/Inkling-2-Mini-RCO-6.5bpw-mtp

## Resumen

Inkling-2-Mini-RCO-6.5bpw-mtp es una cuantizacion mixta de precision del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario hermitdave y empaquetada especificamente para MLX, el framework de Apple para ejecutar modelos en silicio de Apple. El checkpoint conserva la estructura de bucle propia de la familia Inkling 2 y su torre de vision, y anade la cabeza DSpark/MTP (multi-token prediction) del checkpoint oficial en BF16 para habilitar decodificacion especulativa.

El modelo resuelve un problema muy concreto: permitir ejecutar un modelo de tipo mezcla de expertos de 26.388.641.280 parametros totales en hardware de Apple Silicon con un peso de aproximadamente 23,6 GB, manteniendo una fidelidad alta respecto al profesor BF16. Segun las mediciones del autor, la divergencia KL respecto al profesor es de 0,0040 y la perplexity completa es de 8,4675 frente a 8,4582 del profesor, lo que supone una degradacion minima.

Es relevante ahora porque demuestra que las tecnicas de cuantizacion mixta (6 bits para expertos y atencion, 8 bits para tensores protegidos) combinadas con decodificacion especulativa mediante MTP pueden ofrecer velocidades de decodificacion de hasta 80 tok/s en un M3 Max de 64 GB, con una aceptacion media de 2,56 a 2,67 tokens por ronda en prompts cortos. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con estructura de bucle Inkling 2 y torre de vision; cabeza DSpark/MTP |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RCO mixta: 6 bits afines en expertos y atencion, 8 bits en tensores protegidos, BF16 en la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base thinkingmachines/Inkling-2-Mini, que emplea una arquitectura de mezcla de expertos (MoE) con estructura de bucle y una torre de vision, lo que explica su pipeline image-text-to-text. El autor no documenta el numero de parametros activos por token ni la composicion del dataset de entrenamiento original; esa informacion corresponde al modelo base y no se incluye en esta ficha.

La innovacion tecnica principal de esta publicacion es el pipeline de cuantizacion rco-mlx, que asigna 6 bits a los expertos y a la atencion mientras mantiene 8 bits en tensores protegidos y la cabeza DSpark/MTP en BF16. Ademas, se adjunta la cabeza MTP del checkpoint oficial para habilitar decodificacion especulativa con profundidad configurable. El profesor de referencia es una reconstruccion BF16 desquantizada localmente a partir del release oficial NVFP4/MXFP8, no un modelo BF16 oficial. No se documenta si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision conservada.
- Razonamiento y generacion de codigo, heredados del modelo base.
- Decodificacion especulativa mediante la cabeza DSpark/MTP, con profundidad de borrador configurable (depth 1 y depth 3 medidas).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 23,6 GB, por lo que se puede ejecutar en un Mac con 64 GB de memoria unificada usando oMLX o MLX-Serve, sin necesidad de GPU dedicada.
- Asistentes conversacionales de escritorio: la generacion a 48-80 tok/s en un M3 Max permite interacciones fluidas en tiempo real para chat multi-turno.
- Procesamiento de documentos con imagen: al conservar la torre de vision, puede emplearse para tareas de image-text-to-text como descripcion de capturas o extraccion de informacion de imagenes.
- Prototipado de pipelines de decodificacion especulativa: sirve como banco de pruebas para medir aceptacion de MTP con distintas profundidades y longitudes de prompt, dado que el autor publica datos de throughput comparativos.
- Investigacion en cuantizacion: el checkpoint incluye mediciones de fidelidad (KL, top-1, PPL) frente al profesor, lo que lo hace util para estudiar el impacto de la cuantizacion mixta en modelos MoE.
- Despliegue en entornos con restricciones de memoria: con 23,097 GB de pico en MLX-LM para generacion corta, encaja en estaciones de trabajo de Apple con 32-64 GB.
- Evaluacion de modelos multimodales en local: permite experimentar con un modelo image-text-to-text sin depender de servicios en la nube.

## Benchmarks y rendimiento

Fidelidad respecto al profesor (protocolo del autor: logits emparejados, 8 filas de WikiText-2 x 512 tokens para KL/top-1, 256 filas x 512 tokens para PPL completa; profesor con PPL completa de 8,4582):

| Checkpoint | KL | Top-1 | PPL completa |
|---|---:|---:|---:|
| NVFP4/MXFP8 original | 0,0000 | 100,00% | 8,4582 |
| oQ4e-MTP | 0,0041 | 97,21% | 8,4724 |
| RCO 6.5 (este) | 0,0040 | 97,43% | 8,4675 |
| RCO 5.5 | 0,0078 | 95,88% | 8,4883 |
| RCO 4.5 | 0,0182 | 94,14% | 8,5424 |

Throughput de decodificacion (Apple M3 Max 64 GB, 256 tokens de salida, greedy, PLD desactivado en MLX-Serve):

| Runtime | Prompt | MTP off | Depth 1 | Depth 3 |
|---|---|---:|---:|---:|
| oMLX | corto, ~23 tok | 48,86 | 49,65 (1,02x) | 45,46 (0,93x) |
| oMLX | largo, 5254 tok, caliente | 46,44 | 49,20 (1,06x) | 39,89 (0,86x) |
| MLX-Serve | corto, 32 tok | 53,66 | 80,44 (1,50x) | no disponible |
| MLX-Serve | largo, 5110 tok | 49,38 | 49,46 (1,00x) | no disponible |

Generacion directa con MLX-LM sin cabeza MTP: prompt 13,61 tok/s, generacion 15,64 tok/s, pico de 23,097 GB. La aceptacion media en MLX-Serve con prompt corto y depth 1 fue de 2,56-2,67 tokens aceptados por ronda; en WikiText novel larga cayo a 0,64-0,78, por debajo del punto de equilibrio.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pico medido de 23,097 GB en MLX-LM para generacion corta; el checkpoint completo ocupa 23,60 GB (21,98 GiB).
- GPU recomendadas: Apple Silicon con memoria unificada de al menos 32 GB; las mediciones se realizaron en un M3 Max de 64 GB.
- Cabe en GPU de consumo: si, en Macs con chip de la serie M y 32 GB o mas de memoria unificada. No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Opciones de despliegue: oMLX (con mtp_enabled=true y mtp_fixed_depth=1) y MLX-Serve (modo servidor con --mtp --mtp-min-depth 1 --mtp-max-depth 1 --no-pld). La generacion directa con MLX-LM funciona pero sin cabeza MTP en ese arnes.
- Latencia y throughput: 48,86-53,66 tok/s sin MTP; hasta 80,44 tok/s con MTP depth 1 en prompts cortos; 46-49 tok/s en prompts largos. La generacion directa MLX-LM rinde 15,64 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-RCO-6.5bpw-mtp | 26,39 B | no disponible | 0,0040 | Apache 2.0 | MLX, Apple Silicon |
| Inkling-2-Mini-RCO-5.5bpw | no disponible | no disponible | 0,0078 | Apache 2.0 | MLX, Apple Silicon |
| Inkling-2-Mini-RCO-4.5bpw | no disponible | no disponible | 0,0182 | Apache 2.0 | MLX, Apple Silicon |
| Inkling-2-Mini oQ4e-MTP | no disponible | no disponible | 0,0041 | Apache 2.0 | MLX, Apple Silicon |

Las alternativas comparables son otras cuantizaciones del mismo modelo base publicadas por el mismo autor bajo el mismo protocolo de medicion. No se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La recuperacion zero-shot no se midio para este checkpoint; el autor advierte explicitamente de que no debe inferirse a partir de los datos de RCO 4.5.
- La cabeza DSpark es BF16 y se adjunto desde el checkpoint oficial; no fue post-entrenada sobre el tronco RCO, por lo que la aceptacion de MTP puede no ser optima.
- El profesor de fidelidad es una reconstruccion BF16 desquantizada localmente, no un release BF16 oficial, lo que introduce incertidumbre en las metricas de KL y PPL.
- La decodificacion greedy puede entrar en bucle en Inkling 2 Mini; el autor recomienda usar muestreo para pruebas de generacion.
- La aceptacion de MTP cae por debajo del punto de equilibrio en textos novel largos (0,64-0,78 tokens por ronda), lo que puede hacer que la decodificacion especulativa sea contraproducente en ese escenario.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial.
- El checkpoint esta empaquetado exclusivamente para MLX; no es directamente utilizable en ecosistemas CUDA o vLLM sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Inkling-2-Mini-RCO-6.5bpw-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
