# DFveloper/Raon-1-mini-16GB-gguf

## Resumen

Raon-1-mini-16GB-gguf es una cuantizacion GGUF de 16 GB del modelo Raon-1-mini desarrollado por KRAFTON, publicada por el usuario DFveloper. Se trata de una copia comprimida con perdida (lossy) del checkpoint NVFP4 original, requantizada especificamente para que el modelo completo, incluyendo embeddings y una ventana de contexto de 262.144 tokens, quepa en una GPU de 16 GB como la V100. El modelo base es un transformer de tipo mixture-of-experts (MoE) con aproximadamente 28.783 millones de parametros logicos.

La relevancia de esta publicacion reside en su enfoque de compresion guiada por divergencia KL: el autor comparo 30 configuraciones de cuantizacion distintas y selecciono la que minimizaba la divergencia respecto al modelo original, logrando un KLD medio de 0,0915 nats sobre un corpus sintetico de 768 posiciones en coreano, ingles, codigo y matematicas. El resultado es un archivo de 13,67 GiB con 4,08 bits efectivos por peso que preserva los expertos enrutados en NVFP4 original y aplica IQ3_S al resto de matrices.

La ficha describe las caracteristicas de esta cuantizacion concreta, no las del modelo base sin comprimir. Las capacidades del modelo subyacente se infieren de la documentacion copiada del repositorio original, pero los benchmarks y ejemplos del modelo base no son mediciones de este archivo comprimido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), base KRAFTON/Raon-1-mini |
| Parametros totales | 28.783.231.402 logicos |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ3_S (expertos gate/up), NVFP4 original (expertos down), mezcla IQ3_S con floors de mayor precision en atencion y expertos compartidos, Q8_0 (embeddings), F8_E4M3 (cabeza de salida) |
| Idiomas soportados | no disponible (el corpus de calibracion cubre coreano, ingles, codigo y matematicas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quantization version 2, layouts estandar de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Raon-1-mini es un transformer con arquitectura MoE segun la documentacion de KRAFTON. La cuantizacion aqui descrita no modifica la arquitectura sino la representacion numerica de los pesos: los expertos enrutados gate/up se almacenan en IQ3_S (3,4375 bits por peso), mientras que los expertos down conservan el NVFP4 original byte a byte (4,5 bits por peso) porque su anchura de 1088 es incompatible con los bloques de 256 valores de IQ3_S. Las matrices de atencion y expertos compartidos usan floors de mayor precision, los embeddings se cuantizan a Q8_0 y la cabeza de salida a F8_E4M3 con un factor de escala global de 0,0009765625, cuyo RMSE relativo frente a la cabeza original es de 4,28e-7.

La seleccion de la configuracion se realizo mediante divergencia KL sobre 768 posiciones con teacher forcing, comparando la salida del modelo comprimido con la del NVFP4 original verificado con cache KV Q8_0. La configuracion elegida (FP8 escalado globalmente para salida, Q8_0 para embeddings y Q8_0 para KV) obtuvo un KLD de 0,0915329053 nats, frente a 0,0944833474 de la linea base Q6_K. No se uso matriz de importancia de activaciones para esta copia; la requantizacion se hizo desde el checkpoint NVFP4, no desde los expertos en BF16. La revision del checkpoint fuente es f6962d7a7d498fbb32347514e5f254b1b577b7b8.

## Capacidades

- Generacion de texto: tarea principal declarada en el pipeline tag del repositorio.
- Razonamiento y matematicas: el corpus de calibracion incluye dominios de codigo y matematicas, lo que sugiere capacidad en estas areas, aunque no se aportan benchmarks especificos de esta cuantizacion.
- Codigo: presente en el corpus de calibracion y en los tags del modelo base.
- Multilingue: el corpus de calibracion cubre coreano e ingles; no se detalla la lista completa de idiomas soportados.
- Contexto largo: soporta hasta 262.144 tokens en una sola secuencia con cache KV Q8_0 o F8_E4M3.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede procesar contractos, informes o bases de codigo completas en una sola pasada, algo viable en una GPU de 16 GB gracias a la compresion.
- Asistencia de codigo en local: el modelo cabe en una V100 de 16 GB con todos los pesos en GPU, lo que permite desplegar asistencia de programacion en infraestructura propia sin depender de APIs externas.
- Procesamiento de texto en coreano e ingles: el corpus de calibracion cubre ambos idiomas, por lo que es adecuado para tareas bilingues de traduccion, resumen o clasificacion en estos idiomas.
- Razonamiento matematico y resolucion de problemas: el dominio de matematicas esta representado en la calibracion, lo que respalda su uso en tutoria o generacion de soluciones paso a paso.
- Investigacion sobre cuantizacion: el repositorio incluye registros de evaluacion y verificacion que lo convierten en un caso de estudio para metodologias de compresion guiadas por KLD.
- Despliegue en entornos con VRAM limitada: al ocupar 15,02 GiB con contexto completo y cache Q8_0, es una opcion para servidores con una sola GPU de 16 GB que necesiten contexto largo.
- Generacion de texto por lotes: la configuracion de batch 64 y microbatch 8 permite procesar multiples peticiones simultaneas en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible. El autor advierte explicitamente que las comparaciones KLD son sobre un corpus sintetico pequeno y no constituyen un ranking de calidad general, una prueba de perplejidad ni un test de calidad en contexto largo.

| Metrica | Valor |
|---|---|
| Tamano del archivo | 14.674.128.000 bytes / 13,66635 GiB |
| Bits efectivos por peso (BPW) | 4,07852 |
| KLD medio (768 posiciones) | 0,0915329053 nats (configuracion elegida) |
| KLD con cache KV F8_E4M3 | 0,0916434225 nats |
| KLD linea base Q6_K | 0,0944833474 nats |
| RMSE relativo de la cabeza de salida | 4,28163755608e-7 |
| Proyeccion modelo + contexto + computo (KV Q8_0) | 16.123.441.664 bytes / 15,01613 GiB |
| Proyeccion modelo + contexto + computo (KV F8_E4M3) | 16.057.377.792 bytes / 14,95460 GiB |

## Requisitos de hardware

- VRAM estimada: 15,02 GiB con contexto completo de 262.144 tokens y cache KV Q8_0; 14,95 GiB con cache F8_E4M3. Estas cifras son proyecciones de runtime `no_alloc`, no picos de VRAM observados.
- GPU de referencia: V100 con 16.928.342.016 bytes de memoria total. El filtrado de candidatos reservo 512 MiB adicionales para overhead de runtime.
- Cabe en GPU de consumo: no confirmado; una GPU de 16 GB de consumo podria ser insuficiente por el overhead adicional. No hay datos de pruebas en RTX 4090 u otras consumer.
- Opciones de despliegue: llama.cpp con build habilitado para Raon, con soporte de escalas `.scale` por tensor/experto y salida F8_E4M3. Las builds genericas de llama.cpp y la rama KRAFTON sin modificar no fueron verificadas para este artefacto.
- Parametros de lanzamiento: `-ngl 99 --split-mode none --override-tensor 'token_embd.weight=CUDA0' --fit off -c 262144 -b 64 -ub 8 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0`. Desactivar CUDA graphs con `GGML_CUDA_DISABLE_GRAPHS=1`.
- Latencia y throughput: no disponibles. Las pruebas realizadas fueron de asignacion de contexto completo con inferencia corta en CPU y tests CUDA pequenos en V100; no se evaluo un prompt lleno de 262.144 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-16GB-gguf (esta ficha) | 28,78 mil M logicos | 262.144 | GGUF 4,08 BPW | Apache 2.0 | Hugging Face, 1083 descargas |
| DFveloper/Raon-1-mini-nvfp4-gguf | 28,78 mil M logicos | 262.144 | NVFP4 sin perdida | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini-nvfp4 | 28,78 mil M logicos | 262.144 | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es lossy: la calidad puede degradarse respecto al modelo original, especialmente en tareas no representadas en el corpus de calibracion.
- Las comparaciones KLD se basan en un corpus sintetico de 768 posiciones y no constituyen una evaluacion de calidad general ni de contexto largo.
- No se evaluo un prompt lleno de 262.144 tokens; el comportamiento en el limite de contexto es desconocido.
- Requiere una build especifica de llama.cpp con soporte Raon, escalas por tensor/experto y salida F8_E4M3; las builds genericas no estan verificadas.
- La cache KV F8_E4M3 requiere soporte de MLA FP8 sin escalar; las caches MLA FP8 escaladas no estan soportadas.
- Las cifras de VRAM son proyecciones de runtime, no picos observados; el overhead real puede superar los 512 MiB reservados.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no se detalla la lista completa; la calibracion solo cubre coreano, ingles, codigo y matematicas.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la procedencia del modelo base y sus propios terminos.
- SHA256 del archivo: acd6f64cf1824a595f9417203a2158548d167e09c5226e98ca938e6f5d64f16c.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DFveloper/Raon-1-mini-16GB-gguf
- Repositorio NVFP4 de referencia: https://huggingface.co/DFveloper/Raon-1-mini-nvfp4-gguf
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Checkpoint NVFP4 original: https://huggingface.co/KRAFTON/Raon-1-mini-nvfp4
- Repositorio GGUF del modelo base: https://huggingface.co/KRAFTON/Raon-1-mini-gguf
- Pagina de KRAFTON AI: https://krafton.ai/en/
- Perfil de KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
