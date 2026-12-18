# eniga/ernie-5.5-flash-iq3r-s

## Resumen

ERNIE-5.5-Flash IQ3R-S es una cuantización de precisión mixta del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`, publicada por el usuario `eniga` en formato propietario Radiance (`.rad`). Se trata de un transformer MoE de 43 capas con 512 expertos enrutados (10 activos por token), tamaño oculto de 4096, seis capas de atención DSA y un drafter especulativo DSpark de 7 tokens. El contenedor ocupa 129,0 GB (120,1 GiB) y emplea códigos trellis IQR a 3 y 4 bits para los expertos enrutados, con una media de 3,17 bits por peso incluyendo escalas, más un tronco cuantizado a int8 (IQ8R).

El modelo está pensado exclusivamente para servir inferencia en GPUs AMD mediante el servidor Radiance (versión 2.6.0 o superior), con soporte de ROCm. No carga en transformers, vLLM ni llama.cpp, lo que lo convierte en una pieza muy especializada dentro del ecosistema de cuantizaciones para hardware AMD. Su relevancia actual radica en que demuestra que es posible comprimir un MoE de gran tamaño a ~3 bits por peso manteniendo una perplejidad dentro del 0,1 % del contenedor de referencia IQ8R con expertos MXFP4, y conservando capacidades de contexto largo de hasta 1.048.576 tokens.

La ficha describe tanto las características técnicas del contenedor como los resultados de calidad publicados por el autor (HumanEval+, LiveCodeBench, GSM8K y pruebas de contexto largo), así como los requisitos de despliegue y las limitaciones derivadas del formato propietario y de la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 43 capas, 512 expertos enrutados (10 activos por token), tamaño oculto 4096, 6 capas de atención DSA y drafter especulativo DSpark (7 tokens) |
| Parametros totales | no disponible (el contenedor ocupa 129,0 GB / 120,1 GiB) |
| Parametros activos | no disponible (10 expertos activos por token sobre 512 enrutados) |
| Longitud de contexto | 1.048.576 tokens (YaRN ×16 sobre 65.536 posiciones entrenadas); el autor recomienda servir a 200.000 mientras el modelo sea preview |
| Tipos de cuantizacion | Expertos enrutados: IQR trellis 3-bit (`u3`) y 4-bit (`u4`), media 3,17 bits por peso con escalas; tronco: IQ8R (int8, `fwht128`, grupo 256); pesos anchos en bf16/f32: MLA `kv_b`, proyecciones rope, mezcladores hyper-connection y cabeza Markov de DSpark |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (`ernie55-iq3rs-dspark.rad`, 129,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 43 capas, 512 expertos enrutados de los que 10 se activan por token, tamaño oculto de 4096 y seis capas de atención DSA. Incluye además un drafter especulativo DSpark de 7 tokens embebido en el contenedor, lo que permite decodificación especulativa sin un modelo auxiliar externo. La longitud de contexto se extiende a 1.048.576 tokens mediante YaRN ×16 sobre las 65.536 posiciones de entrenamiento originales del release BF16.

La cuantización se realizó con la receta `ernie55-iq3r-s` de Radiance, usando códigos trellis IQR tras una rotación Walsh-Hadamard de 128 puntos y ajuste GPTQ con Hessians por capa o por experto. Los expertos enrutados usan 3 bits (`u3`) en la mayoría de capas y 4 bits (`u4`) en la proyección down de la capa 1, en la down de las capas 33–37 y en todas las capas 38–42. El tronco se cuantizó a IQ8R (int8, `fwht128`, grupo 256) con Hessians registrados. La calibración se hizo con 150 prompts (~1,6 millones de caracteres) de chat de `no_robots` y código fuente de la biblioteca estándar; los Hessians de expertos se registraron en dos pasadas (capas 1–22 y 23–45) y se asignaron Hessians propios a los expertos que vieron al menos 8.192 filas (56–86 expertos por rango y capa). La conversión se ejecutó en dos R9700 y tardó 7,5 horas. No se calibraron `lm_head`, el compresor HCA, el router ni 31 pesos del tronco del drafter DSpark (capas 43–45), que quedan en RTN IQ8R.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y resolución de problemas matemáticos (GSM8K).
- Generación de código y tareas de programación competitiva (HumanEval+, LiveCodeBench).
- Modo de razonamiento explícito con etiquetas think, activable o desactivable (los benchmarks se midieron con thinking off y thinking on según la tarea).
- Decodificación especulativa integrada mediante el drafter DSpark de 7 tokens.
- Manejo de contexto muy largo: hasta 1.048.576 tokens, con pruebas de recuperación de passphrases a 200.000 y 262.144 tokens y una generación completa con un prompt de 737.935 tokens.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona explícitamente).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente de programación en producción: el modelo obtiene 150/164 (91,5 %) en HumanEval+ y 33/40 (82,5 %) en LiveCodeBench, por lo que es adecuado para autocompletado, generación de funciones y resolución de problemas de código en pipelines de desarrollo con revisión humana.
- Análisis de repositorios y documentación extensa: con 1.048.576 tokens de contexto y pruebas de recuperación de información a 262.144 tokens, puede ingerir bases de código completas o documentación técnica larga y responder preguntas sobre ella sin trocear el contenido.
- Razonamiento matemático y tutoría: con 99/100 en GSM8K a temperatura 0, sirve para resolver problemas aritméticos y explicar el razonamiento paso a paso en inglés o chino.
- Servicio de chat multilingüe (en/zh): el modelo está entrenado para inglés y chino, por lo que encaja en productos de atención al cliente o asistentes conversacionales dirigidos a esos dos mercados.
- Evaluación de modelos y cuantizaciones: el contenedor incluye métricas de KL, perplejidad y acuerdo top-1 frente a la referencia IQ8R con expertos MXFP4, lo que lo convierte en una pieza útil para estudios comparativos de cuantización en GPUs AMD.
- Despliegue en hardware AMD con ROCm: al estar empaquetado para Radiance y soportar `tp: 2` con colocación `expert_tiered`, permite servir el modelo en dos GPUs de 32 GB con expertos fijados en memoria host (86.016 MiB configurados, ~39 GiB por rango en uso).
- Procesamiento de prompts muy largos en lote: la configuración de servicio admite `max-num-seqs: 4`, `max-num-batched-tokens: 2048` y caché de prefijos de 2048 MiB, adecuada para cargas con prompts de 400 a 20.000 tokens concurrentes.

## Benchmarks y rendimiento

Los datos publicados por el autor se midieron en Radiance 2.7.0 con temperatura 0 y la configuración de servicio indicada en la model card.

| Benchmark | Resultado | Condiciones |
|---|---|---|
| HumanEval+ (164 tareas, pass@1) | 150/164 (91,5 %) | thinking off; en otras builds (2.7.0 y 2.8.0) se observó un rango de 149 a 153 |
| LiveCodeBench (40 tareas medium y hard, pass@1) | 33/40 (82,5 %) | thinking on; medium 19/20, hard 14/20; 5 respuestas alcanzaron el límite de tokens razonando |
| GSM8K (100 preguntas) | 99 | temperatura 0 |
| Perplejidad frente a referencia IQ8R+MXFP4 (3,931) | 3,935 (×1,001) | corpus de 248 documentos y 102.296 posiciones de código, GSM8K y prosa técnica |
| KL mean / median | 0,071 / 0,0076 | frente a la referencia IQ8R con expertos MXFP4 |
| KL p99 / p99.9 | 1,24 / 4,54 | frente a la referencia IQ8R con expertos MXFP4 |
| Acuerdo top-1 | 93,0 % | frente a la referencia IQ8R con expertos MXFP4 |
| Contexto largo a 262.144 tokens | 5/5 passphrases encontradas | profundidades del 5 % al 95 % en un prompt de 188k tokens |
| Contexto largo a 200.000 tokens | 5/5 en 14 ejecuciones completadas | builds 2.6.0, 2.7.0 y 2.8.0, con generaciones largas y prompts concurrentes de 400 a 20.000 tokens |
| Contexto a 1.048.576 tokens | 1 prompt de 737.935 tokens completado | 1.981 s para responder en el equipo de prueba |

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 129,0 GB (120,1 GiB); con `tp: 2` y colocación `expert_tiered` se sirve en dos GPUs de 32 GB fijando expertos en memoria host (86.016 MiB configurados, ~39 GiB por rango en uso).
- GPU recomendadas: el autor indica dos tarjetas de 32 GB (la conversión se hizo en dos R9700). No se especifican modelos concretos adicionales en la información disponible.
- Compatibilidad con GPU de consumo: no disponible (no se indica si cabe en tarjetas consumer; el tamaño del contenedor y la necesidad de ROCm/Radiance lo hacen inviable en GPUs de consumo convencionales).
- Opciones de despliegue: exclusivamente Radiance 2.6.0 o superior (probado en 2.6.0, 2.7.0 y 2.8.0) sobre GPUs AMD con ROCm. No carga en transformers, vLLM ni llama.cpp.
- Configuración de servicio recomendada: `tp: 2`, `tp-wire: exact`, `placement: expert_tiered`, `host-pool-mib: 86016`, `kv-cache-dtype: i8`, `max-num-seqs: 4`, `max-model-len: 200000`, `max-num-batched-tokens: 2048`, `prefix-cache-mib: 2048`, `num-speculative-tokens: 7`, `draft-window: adaptive` y `busy-prefill-chunk: 128` (obligatorio en 2.7.0 y posteriores).
- Latencia y throughput estimados: no se publican cifras de throughput; el único dato de latencia es 1.981 s para responder a un prompt de 737.935 tokens en el equipo de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eniga/ernie-5.5-flash-iq3r-s (este) | MoE, 43 capas, 512 expertos (10 activos), 129,0 GB en disco | 1.048.576 tokens (servido a 200.000) | HumanEval+ 91,5 %, LiveCodeBench 82,5 %, GSM8K 99/100; perplejidad 3,935 | apache-2.0 | Hugging Face, formato `.rad` para Radiance |
| gostar77/ernie-5.5-flash-iq8r-dspark-radiance | Mismo modelo base, expertos MXFP4, tronco IQ8R | no disponible | Referencia de calidad: perplejidad 3,931 | no disponible en la información | Hugging Face, formato Radiance |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | Mismo modelo base en BF16 | 65.536 posiciones entrenadas, extendido a 1.048.576 con YaRN ×16 | No disponible en la información | no disponible en la información | Hugging Face |

Nota: los tres modelos comparten el mismo modelo base; la comparativa se centra en el nivel de cuantización y el formato de despliegue, no en capacidades distintas.

## Limitaciones y advertencias

- Formato propietario: el contenedor `.rad` solo funciona con Radiance 2.6.0 o superior en GPUs AMD con ROCm; no es compatible con transformers, vLLM ni llama.cpp.
- En Radiance 2.7.0 y posteriores es obligatorio configurar `busy-prefill-chunk: 128` para evitar problemas conocidos.
- El modelo es un preview y el autor recomienda servirlo a 200.000 tokens de contexto en lugar de los 1.048.576 máximos.
- 31 pesos del tronco del drafter DSpark (capas 43–45) no tienen Hessian y quedan en RTN IQ8R, lo que puede degradar ligeramente la decodificación especulativa.
- La calibración se hizo con un corpus pequeño (150 prompts, ~1,6 millones de caracteres de chat y código), por lo que el comportamiento fuera de esos dominios puede variar.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos conocidos: no disponible (no se documentan sesgos en la información proporcionada).
- Idiomas: solo inglés y chino; no se garantiza calidad en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`, cuya licencia no se detalla en la información disponible.
- En HumanEval+ se observó variabilidad entre ejecuciones (149 a 153) por el orden de las sumas en punto flotante a temperatura 0 con varias secuencias en vuelo.
- En LiveCodeBench, 5 de 40 respuestas alcanzaron el límite de tokens razonando, por lo que el 82,5 % infravalora ligeramente el rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eniga/ernie-5.5-flash-iq3r-s
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Contenedor de referencia IQ8R con expertos MXFP4: https://huggingface.co/gostar77/ernie-5.5-flash-iq8r-dspark-radiance
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request #968 de Radiance (corrección de `rad-convert`): https://codeberg.org/StillDeadcode/radiance/pulls/968
