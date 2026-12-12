# Franjarjar/Qwen4-35B-A3B-EQ5DH

## Resumen

Qwen4-35B-A3B-EQ5DH es una cuantización del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Franjarjar para el motor de inferencia Espetero, un runtime nativo de Metal para Apple silicon. No es un modelo nuevo: es un artefacto de pesos comprimidos con el formato propietario EQ (LaneQuant), diseñado específicamente para ejecutarse en GPUs de la familia M de Apple. El modelo base es un transformer de mezcla de expertos (MoE) con 29.798.033.571 parámetros totales según los safetensors del repositorio, aunque el nombre comercial indica 35B y 3B activos.

La relevancia de esta ficha es doble. Por un lado, documenta un caso poco habitual de cuantización de precisión mixta por tipo de matriz (expertos enrutados a 5 y 6 bits, atención y capas compartidas a 8 bits) con métricas de divergencia KL frente al modelo BF16 de referencia. Por otro, muestra el ecosistema de formatos alternativos a GGUF y MLX que está surgiendo alrededor del hardware de Apple, con comparativas directas contra cuantizaciones de unsloth y mlx-community sobre las mismas ventanas de evaluación.

El repositorio ocupa 50,5 GB en disco, de los cuales 27,4 GB se retienen en memoria de GPU y 23,0 GB corresponden a una tabla de embeddings n-gram que se lee desde disco mediante mmap. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atención lineal, expertos compartidos, hyper-connections, cabeza MTP y torre de visión (no incluida en esta cuantización) |
| Parametros totales | 29.798.033.571 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según el nombre del modelo base, A3B) |
| Longitud de contexto | no disponible en la información proporcionada (se documenta un prefill de 32K tokens, sin confirmar el máximo) |
| Tipos de cuantizacion | EQ (LaneQuant) mixta: expertos enrutados gate/up a 5 bits, down projections a 6 bits; atención, atención lineal, experto compartido y hyper-connections a 8 bits; embeddings y LM head MLX affine 8 bits; routers y norms en BF16; tabla n-gram MLX affine 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EQ nativo de Espetero, no compatible con llama.cpp ni MLX estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención lineal en parte de sus capas, expertos compartidos, hyper-connections y una cabeza MTP (multi-token prediction) para decodificación especulativa. Esta cuantización conserva la cabeza MTP (con sus expertos gate/up a 5 bits EQ y down a 6 bits EQ, el resto a 8 bits EQ) pero excluye la torre de visión, por lo que el artefacto es exclusivamente de texto.

El proceso de cuantización no es un redondeo uniforme: cada experto enrutado se codifica con su propia pasada de GPTQ, y el formato EQ almacena códigos de 3 a 8 bits (los de 3 y 4 bits opcionalmente con un codebook ajustado por experto), con una escala firmada de 8 bits por cada 16 entradas y una escala fp16 por cada 256. La elección de 16 entradas por escala responde a que cada lane de los kernels matriciales de la GPU de Apple necesita una escala por paso. Los embeddings y la tabla n-gram usan cuantización affine de MLX a 8 bits (grupo 32), y los routers y normas se mantienen en BF16. No se documenta en la información disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen4-35B-A3B.
- Decodificación especulativa mediante la cabeza MTP incluida, con una tasa de aceptación de borradores de 0,45 medida en este archivo.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: no disponibles, la torre de visión no está incluida en esta cuantización.
- Capacidades de audio: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple silicon de alta gama: el archivo está pensado para ejecutarse con Espetero en un Mac Studio o MacBook Pro con chip M-series y al menos 32 GB de memoria unificada, aprovechando que 27,4 GB caben en memoria de GPU y la tabla n-gram se lee por mmap desde disco.
- Servicio de chat multi-turno en local: con `espetero batch` y los valores por defecto de MTP, el archivo sostiene 119 tokens/s de decodificación sobre 16 prompts de chat enviados uno a uno, adecuado para prototipos de asistentes conversacionales sin salida a la nube.
- Procesamiento de documentos largos: el prefill de 2.048 tokens se completa a 1.889 tokens/s y un prompt de 32K tokens tarda 21,6 s, con decodificación a 80 tokens/s en ese contexto; sirve para resumir o extraer información de contratos, informes o expedientes de decenas de miles de tokens.
- Evaluación de calidad de cuantizaciones: investigadores que comparan formatos pueden usar este archivo como referencia intermedia entre EQ4DHB y EQ6H, con KLD media de 0,0161 y Top-1 del 95,9 % frente al BF16.
- Desarrollo y depuración de kernels Metal: al ser un artefacto del propio motor Espetero, es útil para validar el rendimiento de kernels matriciales con escalas por lane y para reproducir los benchmarks publicados (decode, prefill, MTP).
- Generación de código y texto técnico en estación de trabajo: el modelo base es de propósito general y esta cuantización mantiene el 95,9 % de Top-1, suficiente para autocompletado y generación de fragmentos en entornos de desarrollo local sin GPU dedicada.
- Sustitución de cuantizaciones GGUF en flujos MLX: para usuarios que ya trabajan en el ecosistema Apple y quieren un archivo con mejor KLD que UD-Q5_K_XL (0,0161 frente a 0,0179) a costa de 7,3 GB más de disco.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. La calidad se mide como divergencia KL frente al modelo BF16 con activaciones fp32 sobre 64 ventanas, y la velocidad en un Mac Studio M4 Max de 128 GB con Espetero en el commit f8409b4.

| Metrica | EQ5DH (este archivo) | EQ6H | EQ4DHB | EQ3DHB |
|---|---:|---:|---:|---:|
| Tamano en disco | 50,5 GB | 53,2 GB | 46,5 GB | 42,8 GB |
| En memoria de GPU | 27,4 GB | 30,2 GB | 23,5 GB | 19,8 GB |
| KLD media | 0,0161 | 0,0135 | 0,0253 | 0,0509 |
| KLD mediana | 0,0024 | 0,0020 | 0,0039 | 0,0078 |
| KLD p99 | 0,208 | 0,170 | 0,332 | 0,693 |
| Top-1 | 95,9 % | 96,2 % | 94,9 % | 93,0 % |
| Decodificacion (tok/s) | 90 | 90 | 92 | 93 |
| Servido con MTP (tok/s) | 119 | 117 | 120 | 117 |

Comparativa con cuantizaciones GGUF de unsloth y MLX de mlx-community sobre las mismas 64 ventanas:

| Archivo | En disco | Sin tabla n-gram | KLD media | Top-1 |
|---|---:|---:|---:|---:|
| unsloth UD-Q3_K_XL (GGUF) | 30,9 GB | 19,4 GB | 0,0410 | 93,2 % |
| mlx-community 4bit (MLX) | 31,3 GB | 19,7 GB | 0,3174 | 81,8 % |
| EQ3DHB | 42,8 GB | 19,8 GB | 0,0509 | 93,0 % |
| mlx-community oQ4e-mtp (MLX) | 34,3 GB | 21,5 GB | 0,0406 | 93,4 % |
| EQ4DHB | 46,5 GB | 23,5 GB | 0,0253 | 94,9 % |
| unsloth UD-Q4_K_XL (GGUF) | 36,2 GB | 24,7 GB | 0,0262 | 94,6 % |
| EQ5DH (este archivo) | 50,5 GB | 27,4 GB | 0,0161 | 95,9 % |
| unsloth UD-Q5_K_XL (GGUF) | 43,2 GB | 27,8 GB | 0,0179 | 95,7 % |
| mlx-community 6bit (MLX) | 45,1 GB | 28,5 GB | 0,0289 | 94,3 % |
| unsloth UD-Q6_K (GGUF) | 50,9 GB | 29,2 GB | 0,0158 | 95,9 % |
| mlx-community oQ6e-mtp (MLX) | 47,8 GB | 29,9 GB | 0,0147 | 96,1 % |
| EQ6H | 53,2 GB | 30,2 GB | 0,0135 | 96,2 % |
| MLX affine 8-bit g64 (no publicado) | 61,2 GB | 38,1 GB | 0,0158 | 95,9 % |

Rendimiento de prefill y contexto largo en este archivo: 1.889 tokens/s con un prompt de 2.048 tokens, 21,6 s para un prompt de 32K tokens y 80 tokens/s de decodificación a esa longitud de contexto. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: 27,4 GB en memoria de GPU, más 23,0 GB de tabla n-gram leída por mmap desde disco (50,5 GB totales en disco).
- GPU recomendadas: Apple silicon de la familia M con memoria unificada suficiente, como el Mac Studio M4 Max de 128 GB usado en los benchmarks; no es compatible con GPUs NVIDIA o AMD porque el formato EQ es nativo de Espetero y de Metal.
- Cabe en GPU de consumo: sí, en equipos Apple con al menos 32 GB de memoria unificada, aunque el rendimiento y la comodidad dependen de que la tabla n-gram quepa en caché de disco.
- Opciones de despliegue: exclusivamente Espetero (motor Metal nativo). No es compatible con vLLM, llama.cpp, Ollama, TGI ni con el runtime estándar de MLX.
- Latencia y throughput: 90 tokens/s de decodificación en una secuencia con contexto de 128 tokens; 119 tokens/s servido con MTP en lote de 16 prompts; 80 tokens/s con contexto de 32K; prefill de 1.889 tokens/s a 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EQ5DH (este) | 29,8B totales / 3B activos | no disponible | 0,0161 | Apache 2.0 | Hugging Face, solo Espetero |
| unsloth UD-Q5_K_XL (GGUF) | mismo modelo base | no disponible | 0,0179 | Apache 2.0 | Hugging Face, llama.cpp y derivados |
| mlx-community oQ6e-mtp (MLX) | mismo modelo base | no disponible | 0,0147 | Apache 2.0 | Hugging Face, runtime MLX |
| mlx-community 6bit (MLX) | mismo modelo base | no disponible | 0,0289 | Apache 2.0 | Hugging Face, runtime MLX |

La comparación relevante es de formato y ecosistema, no de modelo: todos comparten el mismo Qwen4-35B-A3B. EQ5DH ofrece mejor KLD que UD-Q5_K_XL con 7,3 GB más de disco y queda ligeramente por detrás de oQ6e-mtp en calidad, pero a cambio de un formato atado a Espetero.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato EQ solo lo lee Espetero, un motor para Apple silicon; el archivo no sirve en llama.cpp, vLLM, Ollama, TGI ni MLX estándar.
- Solo texto: la torre de visión no está incluida, por lo que no admite entradas de imagen.
- Divergencia respecto al BF16: KLD media de 0,0161 y p99 de 0,208 implican que en la cola de tokens difíciles la distribución se aleja del modelo completo; el Top-1 del 95,9 % deja un 4,1 % de discrepancias en la predicción principal.
- Dependencia de disco: 23,0 GB de tabla n-gram se leen por mmap, de modo que un almacenamiento lento degrada la latencia; el rendimiento medido asume un Mac Studio M4 Max con 128 GB.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de tasa de alucinación en la información disponible; se heredan los del modelo base.
- Idiomas: no se especifica la cobertura lingüística de esta cuantización ni del modelo base en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y el estado del proyecto Espetero antes de desplegarlo en producción.
- Madurez: el repositorio tiene 71 descargas y 0 likes, y el motor Espetero se referencia por un commit concreto (f8409b4); los resultados pueden variar con versiones posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Espetero: https://github.com/JarJarFran/espetero
- Documentación del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Cuantización EQ6H: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Cuantización EQ4DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
- Cuantización EQ3DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX 4bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- MLX 6bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- MLX oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- MLX oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
