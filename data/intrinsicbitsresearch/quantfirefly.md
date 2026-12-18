# IntrinsicBitsResearch/QuantFirefly

## Resumen

QuantFirefly es un paquete de cuatro checkpoints cuantizados (Q80, Q122, Q80T y Q122T) publicado por Intrinsic Bits Research (IBR) sobre modelos Qwen de arquitectura Mixture-of-Experts: Qwen3-Next-80B-A3B (variantes Instruct y Thinking) y Qwen3.5-122B-A10B. Su objetivo es reducir el coste de memoria de los expertos enrutados mediante codificacion EXL3 (trellis codes de exllamav3), de forma que todos los expertos enrutados quepan en una unica GPU sin sacrificar el acceso dinamico que exige un MoE.

La propuesta tecnica clave es que, en una capa de 80B, cada token activa 10 de 512 expertos enrutados y el siguiente token puede elegir otros diez distintos; almacenar el conjunto completo en BF16 a lo largo de 48 capas exige 154,62 GB. Q80 lo reduce a 19,71 GB y Q80T a 20,51 GB, con ratios de compresion de los expertos de entre 6,35x y 7,85x respecto a BF16. Los checkpoints Q80 y Q122 priorizan entradas largas (cache KV de 2 y 3 bits con escalado YaRN sobre una ventana base de 262.144 tokens), mientras que Q80T y Q122T son previews orientadas a razonamiento con cache KV de 4 bits y 262.144 tokens de contexto.

Es relevante ahora porque demuestra que un MoE de 80B-122B puede ejecutarse en una sola GPU de consumo o de gama profesional con ventanas de contexto de cientos de miles o millones de tokens, algo que en BF16 requiere sharding en multiples H100. El repo ocupa 121,3 GB e incluye los cuatro checkpoints con sus rutas originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen3-Next-80B-A3B y Qwen3.5-122B-A10B), expertos enrutados codificados con EXL3 trellis codes |
| Parametros totales | 80B (Q80, Q80T) y 122B (Q122, Q122T) |
| Parametros activos | No disponible de forma explicita en la informacion proporcionada (el nombre del modelo base indica A3B para el 80B y A10B para el 122B) |
| Longitud de contexto | 262.144 tokens base; Q80 con YaRN 3,25x y Q122 con YaRN 6x para entradas largas; Q80T y Q122T a 262.144 tokens |
| Tipos de cuantizacion | EXL3 (exllamav3) en pesos de expertos enrutados: 2 bits (Q80), 4/3/2 bits por capas (Q122), 2,5 y 2 bits (Q80T), 2,5 bits uniforme (Q122T); cache KV de 2 bits (Q80), 3 bits (Q122) y 4 bits (Q80T, Q122T) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con codificacion EXL3 (exllamav3); requiere runtime exllamav3 |
| Tamano del repo | 121,3 GB |
| Peso en disco | Q80: 19,32 GiB; Q80T: 20,47 GiB; Q122: 33,72 GiB; Q122T: 39,07 GiB |
| Almacenamiento de expertos enrutados | 80B BF16: 154,62 GB; Q80: 19,71 GB; Q80T: 20,51 GB; 122B BF16: 231,93 GB; Q122: 30,80 GB; Q122T: 36,54 GB |

## Arquitectura y entrenamiento

QuantFirefly no es un entrenamiento desde cero, sino una cuantizacion y adaptacion de inferencia sobre modelos Qwen ya existentes. La arquitectura subyacente es un transformer Mixture-of-Experts con expertos enrutados: en las capas de 80B, cada token utiliza 10 de 512 expertos enrutados y la ruta puede cambiar en cada token, lo que impide cargar solo un subconjunto fijo en memoria. La solucion de IBR consiste en codificar las proyecciones gate, up y down de cada experto como codigos trellis EXL3 antes de la inferencia, de modo que la GPU lee los expertos seleccionados desde su propia memoria cada vez que cambia la ruta.

La asignacion de bits es heterogenea por capas. Q80 usa 2 bits por peso enrutado en todas las capas. Q122 usa 4 bits en la primera capa, 3 bits en las tres siguientes y 2 bits en el resto. Q80T usa 2,5 bits en las cuatro primeras y las cuatro ultimas capas y 2 bits en las 40 centrales. Q122T usa 2,5 bits de forma uniforme. El ratio de compresion de los expertos, incluyendo tensores auxiliares, va de 6,35x a 7,85x frente a las mismas matrices en BF16.

Los checkpoints Q80 y Q122 combinan cache KV de 2 y 3 bits respectivamente con escalado YaRN sobre la ventana base de 262.144 tokens (factor 3,25x en Q80 y 6x en Q122). Los checkpoints con sufijo T incorporan un adaptador de salida de rango 16: en Q80T se distribuye por separado en el directorio `head/` y debe aplicarse en tiempo de ejecucion, mientras que en Q122T el adaptador esta fusionado en los seis shards. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo instruct y en modo razonamiento (checkpoints T con etiquetas think).
- Razonamiento multi-paso con ventanas de salida de hasta 32.768 tokens y superiores (48K y 64K evaluados).
- Recuperacion en contexto largo: Q80 recupero un objetivo unico en 851.944 tokens de entrada y Q122 en 1.572.352 tokens.
- Evaluaciones de tareas cortas y medias: HumanEval, MBPP, GSM8K y BFCL para Q80; MMLU-Pro, GPQA y AIME para Q122.
- Evaluacion RULER de 13 tareas a 128K, 256K y 512K en Q122.
- Ejecucion de todos los expertos enrutados en una sola GPU, sin sharding obligatorio.
- Compatibilidad con el runtime exllamav3 (formato EXL3).
- Capacidades multilingues: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado de forma explicita; BFCL aparece en las evaluaciones de Q80, lo que sugiere evaluacion de function calling, pero no se detalla el soporte en produccion.

## Casos de uso

- Analisis de repositorios y documentos extensos en una sola GPU: Q122 puede manejar entradas de mas de 1,5 millones de tokens con YaRN 6x, lo que permite cargar bases de codigo completas o expedientes largos sin trocear en chunks y perder coherencia entre secciones.
- Recuperacion de aguja en pajar sobre corpus regulatorios o legales: los probes de Q80 (851.944 tokens en RTX 4090) y Q122 (1.572.352 tokens en L40S) demuestran recall de un objetivo concreto a longitudes extremas, util para localizar clausulas o referencias en documentacion masiva.
- Razonamiento y resolucion de problemas matematicos en modo thinking: Q80T y Q122T mantienen el rendimiento de sus padres BF16 con una caida de solo 2,71 y 0,56 puntos porcentuales respectivamente a 32K de salida, adecuado para pipelines de resolucion de problemas con presupuesto de computo controlado.
- Generacion y revision de codigo en pipelines de CI/CD: Q80 se evalua en HumanEval y MBPP y Q122T resuelve dos problemas de programacion adicionales a 64K, lo que permite integrarlo en revisiones automatizadas de parches con contexto de repositorio amplio.
- Despliegue en estaciones de trabajo con una RTX 4090: Q80 cabe en 19,32 GiB de pesos mas cache KV de 2 bits, lo que habilita inferencia local de un MoE de 80B en hardware de consumo de gama alta.
- Servicio de inferencia en un solo L40S: Q122 con 33,72 GiB de pesos y cache KV de 3 bits permite atender ventanas de contexto muy largas en una GPU profesional de 48 GB, reduciendo el coste frente a sharding en H100.
- Evaluacion comparativa de cuantizacion en investigacion: los cuatro checkpoints con asignaciones de bits distintas y sus padres BF16 permiten medir el impacto de la cuantizacion de expertos y de la cache KV en tareas de razonamiento y contexto largo bajo protocolos emparejados.

## Benchmarks y rendimiento

Los datos disponibles comparan cada checkpoint con su padre BF16 bajo protocolos emparejados. Las cifras de thinking usan un limite de salida de 32K; las ejecuciones de contexto largo usan ajustes por tarea. Las puntuaciones obtenidas con protocolos distintos no son directamente comparables.

| Evaluacion | Checkpoint | Resultado | Padre BF16 | Diferencia |
|---|---|---|---|---|
| Thinking, 1.441 preguntas, limite 32K | Q80T | 1.094 resueltas (75,92%) | 1.133 | -2,71 pp |
| Thinking, 1.441 preguntas, limite 32K | Q122T | 1.212 resueltas (84,11%) | 1.220 | -0,56 pp |
| Thinking, limite 48K | Q80T y Q122T | +10 preguntas cada uno | no disponible | no disponible |
| Thinking, limite 64K | Q122T | +2 problemas de codigo | no disponible | no disponible |
| Thinking, limite 64K | Q80T | total sin cambios | no disponible | no disponible |
| RULER 13 tareas a 512K | Q122 | 79,74% | 81,15% (H100 sharded) | -1,41 pp |
| Recuperacion de objetivo unico | Q80 | 851.944 tokens de entrada (RTX 4090) | no disponible | no disponible |
| Recuperacion de objetivo unico | Q122 | 1.572.352 tokens de entrada (L40S) | no disponible | no disponible |

En RULER a 512K, nueve tareas empataron entre Q122 y BF16; una ganancia en multi-key retrieval compenso buena parte de la perdida en word aggregation y variable tracking. El informe tecnico (QuantFirefly-Technical-Report.pdf) contiene los protocolos detallados y las puntuaciones de referencia publicadas. No se han publicado en la informacion disponible cifras numericas concretas de MMLU-Pro, GPQA, AIME, HumanEval, MBPP, GSM8K o BFCL para cada checkpoint.

## Requisitos de hardware

- VRAM para pesos: Q80 19,32 GiB; Q80T 20,47 GiB; Q122 33,72 GiB; Q122T 39,07 GiB. Hay que sumar cache KV, estado recurrente y buffers temporales.
- Cache KV y contexto: en la ventana completa de Q80, unos codigos de experto uniformes de 2,5 bits mas la cache KV de 2 bits necesitarian 24,94 GiB por si solos; los expertos de 2 bits ahorran 4,50 GiB a esa longitud.
- GPU de consumo: Q80 cabe en una RTX 4090 con memoria limitada, segun la evaluacion de recuperacion a 851.944 tokens. Q80T (20,47 GiB) tambien es candidato para GPU de 24 GB, aunque el margen para cache y buffers es estrecho.
- GPU profesional: Q122 y Q122T encajan en una L40S (48 GB) con cache KV de 3 y 4 bits respectivamente; Q122 recupero un objetivo a 1.572.352 tokens en L40S.
- GPU de datacenter: las comparaciones BF16 de referencia se ejecutaron en H100 con sharding; Q122 a 512K en RULER se comparo contra BF16 en H100 sharded.
- Opciones de despliegue: runtime exllamav3 (obligatorio por el formato EXL3); el repo incluye una demo en `release/demo.py` que gestiona tanto Q80T con su adaptador en `head/` como Q122T con el adaptador fusionado. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly Q80 | 80B MoE (10 de 512 expertos por token) | 262.144 tokens base, YaRN 3,25x | Recuperacion a 851.944 tokens en RTX 4090; 19,32 GiB en disco | apache-2.0 | Hugging Face, runtime exllamav3 |
| QuantFirefly Q122 | 122B MoE | 262.144 tokens base, YaRN 6x | RULER 512K: 79,74%; recuperacion a 1.572.352 tokens en L40S | apache-2.0 | Hugging Face, runtime exllamav3 |
| Qwen3-Next-80B-A3B-Instruct (BF16) | 80B MoE | 262.144 tokens base | Padre de Q80; 154,62 GB en expertos enrutados | no disponible en la informacion proporcionada | Hugging Face |
| Qwen3.5-122B-A10B (BF16) | 122B MoE | 262.144 tokens base | Padre de Q122; 231,93 GB en expertos enrutados; RULER 512K 81,15% en H100 sharded | no disponible en la informacion proporcionada | Hugging Face |

La comparativa directa mas solida es contra los propios padres BF16, ya que el resto de alternativas de la misma categoria no aparecen en la informacion proporcionada. Frente a BF16, QuantFirefly reduce el almacenamiento de expertos enrutados de 154,62 GB a 19,71 GB (Q80) y de 231,93 GB a 30,80 GB (Q122), con perdidas de 2,71 y 0,56 puntos porcentuales en las evaluaciones de thinking a 32K y de 1,41 puntos en RULER a 512K.

## Limitaciones y advertencias

- La cuantizacion introduce perdidas medibles: -2,71 pp en Q80T y -0,56 pp en Q122T en thinking a 32K, y -1,41 pp en RULER a 512K para Q122. En tareas de agregacion de palabras y seguimiento de variables la perdida es mayor que en recuperacion multi-clave.
- Los probes de recuperacion a 851.944 y 1.572.352 tokens miden recall de un objetivo concreto a una longitud determinada; no equivalen a un rendimiento uniforme en todas las tareas a esa longitud.
- Q80T requiere aplicar el adaptador de salida de rango 16 del directorio `head/`; omitirlo degrada el resultado y no es un checkpoint autocontenido como Q122T.
- Dependencia fuerte del runtime exllamav3: el formato EXL3 no es portable a vLLM, llama.cpp u otros motores sin conversion, y la informacion disponible no documenta dicha conversion.
- Los pesos ocupan entre 19,32 y 39,07 GiB, pero el contexto completo exige ademas cache KV, estado recurrente y buffers; en GPU de 24 GB el margen es limitado y la ventana practica puede quedar por debajo de la nominal.
- Las cifras de thinking usan un limite de salida de 32K; resultados a 48K y 64K solo se reportan como variaciones en numero de preguntas resueltas, sin porcentajes completos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, por lo que no se pueden evaluar riesgos de sesgo ni cobertura linguistica.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modo thinking con ventanas de salida largas puede incrementar el coste y el tiempo de respuesta.
- Licencia apache-2.0 declarada en el repo; conviene verificar las condiciones de los modelos base Qwen, cuya licencia no se detalla en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente fuera del informe tecnico del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- Documentacion de contexto largo (ingles): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md
- Documentacion de contexto largo (chino): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md
- Informe tecnico: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/QuantFirefly-Technical-Report.pdf
- Demo de inferencia: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/release/demo.py
- Documentacion de EXL3 en exllamav3: https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Modelo base Qwen3-Next-80B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Modelo base Qwen3-Next-80B-A3B-Thinking: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
