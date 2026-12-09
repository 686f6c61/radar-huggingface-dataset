# Lazyshu/PyraLM-10M-v2

## Resumen

PyraLM-10M-v2 es un modelo de lenguaje causal decoder-only en ingles de 9.974.350 parametros (por debajo de 10M), entrenado desde cero por el autor independiente Lazyshu bajo la arquitectura propietaria PyraLMNext. Se enmarca en la familia PyraLM, que abarca variantes de 3M, 10M, 50M y 100M parametros, y esta orientado a experimentacion con modelos de lenguaje extremadamente pequenos (SLM, small language models) y a su evaluacion en el Open SLM Leaderboard.

La relevancia del modelo no reside en su capacidad absoluta, sino en su caracter de banco de pruebas: emplea tecnicas poco habituales en modelos de este tamano, como Token Smear con mascara de documento, RoPE parcial, Block Attention Residuals, Value Residual en la capa 0 y un tokenizador BPE byte-level propio de 5.120 entradas. Todo ello con una ventana de contexto de 1.024 tokens y licencia MIT, lo que lo hace util para estudiar el impacto de decisiones arquitectonicas concretas a escala minima.

La version v2 mejora a la v1 en la mayoria de las metricas reportadas (HellaSwag 29,37 frente a 28,44; ARC-Easy 44,82 frente a 40,36; PIQA 60,55 frente a 58,32; ArithMark-3.0 63,10 frente a 57,90) y duplica la longitud de contexto de 512 a 1.024 tokens. No esta pensado para uso en produccion real, sino como referencia academica y de ingenieria dentro del ecosistema de modelos diminutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso de 12 capas (PyraLMNextForCausalLM), paso unico |
| Parametros totales | 9.974.350 (embeddings de entrada/salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |
| Tamano oculto (d_model) | 288 |
| Atencion | GQA: 9 cabezas de consulta, 3 de clave/valor, head_dim = 32; RoPE parcial (fraccion 0.5, theta 10000); QK-Norm por cabeza; puerta de salida por cabeza; ventana local de 16 en la capa 0 |
| FFN SwiGLU | [560x9, 544x3] |
| Tokenizador | BPE byte-level propio, vocabulario de 5.120 (bos_token = null, pad = 0, eos = 1) |
| Tipo de checkpoint | Checkpoint de entrenamiento unico sin promediar; inferencia densa de paso unico |
| SHA-256 de pesos | cbb54dc9b2db2e3f8ab1468a0642f4eda1421390e1b625cc08c2f6be189dd505 |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only denso de 12 capas con SwiGLU en la FFN y dimension oculta de 288. Incorpora varias innovaciones propias de la arquitectura PyraLMNext: atencion con grouped-query attention (9 cabezas Q, 3 KV, head_dim 32), RoPE parcial aplicado solo a la mitad de las dimensiones (fraction = 0.5), QK-Norm por cabeza, una puerta de salida por cabeza y una ventana de atencion local de 16 tokens restringida a la capa 0. Ademas, mezcla de residuales mediante Block Attention Residuals (block_attnres_size = 3) y Value Residual en la capa 0.

En el mezclado local emplea Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C con kernel de tamano 4. El tokenizador es un BPE byte-level propio de 5.120 entradas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que fue entrenado desde cero y que el checkpoint es un unico estado de entrenamiento sin promediar. El repositorio no ocupa espacio significativo (0.0 GB reportados), lo que sugiere pesos de muy baja huella.

## Capacidades

- Generacion de texto causal en ingles, con paso unico de inferencia densa.
- Razonamiento basico de sentido comun y comprension lectora a escala muy reducida (HellaSwag, PIQA, ARC).
- Aritmetica simple, evaluada mediante el benchmark ArithMark-3.0.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre arquitecturas de SLM: sirve como referencia reproducible para medir el efecto de Token Smear, RoPE parcial o Block Attention Residuals en modelos de menos de 10M de parametros, comparando directamente con la v1 y con los pares del Open SLM Leaderboard.
- Docencia y divulgacion: permite ilustrar el funcionamiento interno de un Transformer causal completo (atencion, FFN, tokenizador) con un coste computacional minimo y pesos inspeccionables.
- Pruebas de tokenizadores BPE byte-level: el vocabulario propio de 5.120 entradas y la configuracion de tokens especiales (pad = 0, eos = 1, bos = null) permiten estudiar el impacto del tokenizador en tareas de generacion a escala diminuta.
- Evaluacion de pipelines de benchmarks: al estar integrado en el Open SLM Leaderboard, es util para validar arneses de evaluacion local en FP32 sobre HellaSwag, ARC, PIQA y ArithMark sin consumir recursos de GPU.
- Generacion de texto de relleno o sintetico para pruebas de infraestructura: su bajo coste permite ejecutar pipelines de inferencia de extremo a extremo (tokenizacion, generacion, decodificacion) en CPU como smoke test.
- Experimentos de destilacion o inicializacion: puede actuar como modelo semilla o profesor de juguete en estudios de compresion y destilacion hacia modelos aun mas pequenos (3M) dentro de la propia familia PyraLM.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluacion local en FP32; no verificados de forma independiente):

| Benchmark | Metrica | PyraLM-10M-v2 | PyraLM-10M-v1 |
|---|---|---:|---:|
| HellaSwag (validation) | acc_norm | 29,37 | 28,44 |
| ARC-Easy (test) | acc_norm | 44,82 | 40,36 |
| ARC-Challenge (test) | acc_norm | 23,46 | 24,15 |
| PIQA (validation) | acc_norm | 60,55 | 58,32 |
| ArithMark-3.0 (test) | acc_norm | 63,10 | 57,90 |

El autor reporta ademas una puntuacion BETU Overall de 27,21 para la v2 (frente a 22,55 de la v1). No hay resultado completo en el Open SLM Leaderboard para la v2 en el momento de la publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (los pesos suman unos 40 MB), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o una GTX 1650 son igualmente validas.
- Cabe en GPU consumer: si, en todas las gamas, y tambien en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: transformers con custom_code (PyraLMNextForCausalLM); no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura es personalizada y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la latencia sera del orden de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

Comparativa con pares del rango 5M-10M de parametros segun los datos de la model card (puntuaciones del Open SLM Leaderboard o reportadas por el autor):

| Modelo | Parametros | Contexto | HellaSwag | ARC-E | PIQA | Licencia |
|---|---:|---:|---:|---:|---:|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | 29,37 | 44,82 | 60,55 | MIT |
| PyraLM-10M-v1 | 9,99M | 512 | 28,44 | 40,36 | 58,32 | MIT |
| min-spark-1.7 (4-pass) | 9,98M | no disponible | 29,65 | 39,90 | 60,39 | no disponible |
| TinyBrainBot-10M-v2 | 9,90M | no disponible | 28,46 | 42,34 | 59,09 | no disponible |
| Ethoric-10M | 9,97M | no disponible | 28,75 | 37,58 | 59,85 | no disponible |

PyraLM-10M-v2 destaca en ARC-Easy (44,82) y PIQA (60,55) frente a sus pares, mientras que min-spark-1.7 le supera ligeramente en HellaSwag (29,65 frente a 29,37). La licencia MIT y la posibilidad de inspeccionar el codigo de la arquitectura son ventajas frente a pares cuya licencia no se detalla.

## Limitaciones y advertencias

- Escala minima: con menos de 10M de parametros, la coherencia, el conocimiento factual y la calidad de generacion son muy limitados; no es apto para tareas de produccion reales.
- Riesgo elevado de alucinacion y de texto incoherente, especialmente fuera de dominios vistos en entrenamiento.
- Contexto corto: 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Arquitectura personalizada: requiere cargar codigo remoto (custom_code) con transformers, lo que implica confiar en el repositorio del autor; no hay soporte nativo en runtimes de inferencia habituales.
- Benchmarks no verificados: los resultados son autodeclarados (verified: false) y la evaluacion se hizo en FP32 local, sin replicacion independiente.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantias y de utilidad practica mas alla de la investigacion y la docencia.
- Tokenizador con bos_token = null: puede requerir ajustes en pipelines que esperen un token de inicio explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- Coleccion de la familia PyraLM: https://huggingface.co/collections/Lazyshu/pyralm-6b1511eb1966063404be1688
- PyraLM-10M-v1: https://huggingface.co/Lazyshu/PyraLM-10M
- PyraLM-50M: https://huggingface.co/Lazyshu/PyraLM-50M
- PyraLM-100M: https://huggingface.co/Lazyshu/PyraLM-100M
- PyraLM-3M: https://huggingface.co/Lazyshu/PyraLM-3M
- Espejo en ModelScope (10M-v2): https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- Par comparable min-spark-1.7: https://huggingface.co/MinimaLabs/min-spark-1.7
- Par comparable TinyBrainBot-10M-v2: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- Par comparable Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
