# Franjarjar/Qwen4-35B-A3B-EQ4DHB

## Resumen

Qwen4-35B-A3B-EQ4DHB es una cuantización del modelo Qwen4-35B-A3B (un transformer de mezcla de expertos de Qwen) realizada por el usuario Franjarjar mediante el formato propietario EQ (LaneQuant), nativo del motor de inferencia Espetero para Apple silicon. El objetivo no es otro que permitir ejecutar un modelo MoE de gran tamano en hardware de consumo con GPU unificada de Apple, manteniendo una fidelidad respecto al modelo BF16 de referencia notablemente alta para el espacio en disco ocupado.

El modelo base es un MoE de Qwen con 28.814.862.499 parametros reales almacenados (etiquetado comercialmente como 35B-A3B, es decir, 35B totales y 3B activos por token, aunque el recuento de safetensors arroja 28,8B). La cuantización EQ4DHB almacena los expertos enrutados a 4 bits (con codebook de 16 entradas por experto) y las proyecciones de atencion y experto compartido a 8 bits, con escalas firmadas de 8 bits cada 16 entradas y fp16 cada 256.

Su relevancia actual radica en que demuestra que es posible servir un MoE de esta escala en un Mac Studio con 128 GB de memoria unificada a velocidades de decodificacion de 92 tok/s (120 tok/s con decodificacion especulativa MTP), con una divergencia KL media de solo 0,0253 frente al BF16. Es, ademas, un caso practico de cuantizacion por experto con GPTQ independiente por experto, una tecnica poco comun en el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con atencion lineal y experto compartido; cabecera MTP incluida |
| Parametros totales | 28.814.862.499 (segun safetensors); etiquetado comercial 35B |
| Parametros activos | 3B (etiqueta A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; se documenta prefill de 2048 tokens y manejo de prompts de 32K tokens |
| Tipos de cuantizacion | EQ (LaneQuant) de 3 a 8 bits; este archivo: 4 bits en expertos enrutados (5 bits en capas 0-7 y 36-39), 5 bits en down projections (4 bits con codebook en capas 16-23 y 32-39), 8 bits en atencion, atencion lineal y experto compartido (6 bits en capas 16-31), 8 bits en el resto; embeddings y LM head en MLX affine 8 bits; routers y norms en BF16; tabla n-gram en MLX affine 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato EQ nativo de Espetero; no compatible con llama.cpp ni MLX directamente) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion lineal (linear attention) combinada con atencion estandar, un experto compartido y una cabecera MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion EQ4DHB preserva esta estructura: cada experto enrutado se codifica con su propia pasada de GPTQ, lo que permite codebooks ajustados por experto (16 entradas) y escalas de 8 bits firmadas cada 16 entradas mas una escala fp16 cada 256, elegidas de modo que cada lane de los kernels matriciales de la GPU de Apple necesite una escala por paso.

Una innovacion destacable es la tabla de embeddings n-gram por capa (per-layer n-gram embedding table), almacenada en 8 bits affine y que ocupa 23,0 GB en disco; Espetero la lee mediante mmap sin cargarla en memoria de GPU, lo que explica que el archivo ocupe 46,5 GB pero solo 23,5 GB residan en memoria grafica. La torre de vision no esta incluida, por lo que este archivo es exclusivamente de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en modo texto unicamente (sin vision, sin audio).
- Razonamiento multi-paso y cadenas de pensamiento, con cabecera MTP para decodificacion especulativa.
- Generacion de codigo y matematicas (heredadas del modelo base Qwen4-35B-A3B).
- Tool calling y function calling segun las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-turno con contexto largo (se documenta manejo de prompts de 32K tokens).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede integrarse en un IDE o CLI en un Mac Studio M4 Max, generando codigo con 92 tok/s de decodificacion y 120 tok/s con MTP, sin depender de la nube.
- Atencion al cliente automatizada: con capacidad de manejar prompts de hasta 32K tokens (21,7 s de prefill) y conversaciones multi-turno, adecuado para bases de conocimiento extensas en un solo contexto.
- Procesamiento por lotes de documentos largos: el prefill de 2048 tokens a 1.873 tok/s permite clasificar, resumir o extraer informacion de lotes de documentos en hardware local.
- Agentes autonomos con tool calling: la cabecera MTP y el soporte de function calling del modelo base permiten bucles de razonamiento y llamadas a herramientas en produccion local.
- Generacion asistida en investigación: investigadores que necesitan un MoE de ~29B con licencia Apache 2.0 para experimentos reproducibles sin coste de API.
- Despliegue en estaciones de trabajo Apple silicon: servir el modelo con `espetero batch` para 16 prompts en cola, con 120 tok/s agregados y aceptacion de draft de 0,45.
- Prototipado de pipelines RAG: la ventana de contexto larga y la velocidad de prefill permiten indexar y consultar corpus medianos en un solo equipo.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad respecto al BF16 y de velocidad, no de benchmarks academicos (MMLU, HumanEval, GSM8K no publicados en la informacion disponible).

| Metrica | EQ4DHB (este archivo) | EQ6H | EQ5DH | EQ3DHB |
|---|---:|---:|---:|---:|
| Tamano en disco | 46,5 GB | 53,2 GB | 50,5 GB | 42,8 GB |
| En memoria de GPU | 23,5 GB | 30,2 GB | 27,4 GB | 19,8 GB |
| KLD media | 0,0253 | 0,0135 | 0,0161 | 0,0509 |
| KLD mediana | 0,0039 | 0,0020 | 0,0024 | 0,0078 |
| KLD p99 | 0,332 | 0,170 | 0,208 | 0,693 |
| Top-1 | 94,9 % | 96,2 % | 95,9 % | 93,0 % |
| Decodificacion (tok/s) | 92 | 90 | 90 | 93 |
| Servido con MTP (tok/s) | 120 | 117 | 119 | 117 |

Comparativa con cuantizaciones GGUF y MLX del mismo modelo base (KLD media frente a BF16):

| Archivo | En disco | KLD media | Top-1 |
|---|---:|---:|---:|
| unsloth UD-Q3_K_XL (GGUF) | 30,9 GB | 0,0410 | 93,2 % |
| mlx-community 4bit (MLX) | 31,3 GB | 0,3174 | 81,8 % |
| mlx-community oQ4e-mtp (MLX) | 34,3 GB | 0,0406 | 93,4 % |
| unsloth UD-Q4_K_XL (GGUF) | 36,2 GB | 0,0262 | 94,6 % |
| **EQ4DHB (este archivo)** | 46,5 GB | **0,0253** | **94,9 %** |
| unsloth UD-Q5_K_XL (GGUF) | 43,2 GB | 0,0179 | 95,7 % |
| mlx-community 6bit (MLX) | 45,1 GB | 0,0289 | 94,3 % |
| unsloth UD-Q6_K (GGUF) | 50,9 GB | 0,0158 | 95,9 % |
| mlx-community oQ6e-mtp (MLX) | 47,8 GB | 0,0147 | 96,1 % |
| EQ6H | 53,2 GB | 0,0135 | 96,2 % |

Velocidad medida en Mac Studio M4 Max (128 GB), Espetero `f8409b4`: prefill de 2048 tokens a 1.873 tok/s; prompt de 32K tokens en 21,7 s; decodificacion a 84 tok/s en contexto de 32K.

## Requisitos de hardware

- VRAM estimada: 23,5 GB en memoria de GPU (incluida la cabecera MTP); los 23,0 GB de la tabla n-gram permanecen en disco via mmap.
- GPU recomendadas: Apple silicon con memoria unificada de al menos 32 GB (Mac Studio M4 Max 128 GB es el equipo de referencia); no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada; no aplica a RTX 4090 ni similares porque el motor Espetero es exclusivo de Metal.
- Opciones de despliegue: exclusivamente Espetero (motor nativo de Metal); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92 tok/s en decodificacion de una secuencia, 120 tok/s servido con MTP (aceptacion de draft 0,45), 1.873 tok/s de prefill a 2048 tokens, 84 tok/s de decodificacion en contexto de 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EQ4DHB | 28,8B totales / 3B activos | No disponible (maneja 32K) | 0,0253 | Apache 2.0 | Hugging Face, solo Espetero |
| unsloth UD-Q4_K_XL (GGUF) | 28,8B / 3B activos | No disponible | 0,0262 | Apache 2.0 | Hugging Face, llama.cpp |
| mlx-community oQ4e-mtp (MLX) | 28,8B / 3B activos | No disponible | 0,0406 | Apache 2.0 | Hugging Face, MLX |
| mlx-community 4bit (MLX) | 28,8B / 3B activos | No disponible | 0,3174 | Apache 2.0 | Hugging Face, MLX |

La ventaja de EQ4DHB es su fidelidad (KLD 0,0253, Top-1 94,9 %) frente a GGUF Q4 (0,0262) y MLX oQ4e (0,0406), a costa de un mayor tamano en disco (46,5 GB) y de estar atado al motor Espetero. Frente a EQ5DH y EQ6H, este archivo es mas pequeno y rapido pero con mayor divergencia.

## Limitaciones y advertencias

- Solo texto: la torre de vision no esta incluida, por lo que no admite imagenes.
- Compatibilidad restringida: el formato EQ solo lo lee Espetero; no funciona en llama.cpp, MLX, vLLM ni Ollama.
- Requiere Apple silicon: el motor es nativo de Metal; no hay soporte para CUDA ni ROCm.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion a 4 bits incrementa la divergencia (KLD p99 de 0,332) en colas de distribucion.
- Perdida de calidad frente a BF16: Top-1 del 94,9 %, con un 5,1 % de tokens donde el argmax difiere del modelo de referencia.
- Licencia Apache 2.0 permite uso comercial, pero el formato y el motor Espetero son desarrollos independientes cuyo soporte a largo plazo no esta garantizado.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue sin validacion propia.
- Repositorio con muy pocas descargas (54) y sin likes: comunidad practicamente inexistente, lo que implica escaso soporte y validacion externa.
- Fecha de creacion futura (2026-12-08) en los metadatos, lo que sugiere datos inconsistentes o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ4DHB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Espetero: https://github.com/JarJarFran/espetero
- Documentacion del formato EQ: https://github.com/JarJarFran/espetero/blob/main/docs/eq.md
- Cuantizacion EQ6H: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ6H
- Cuantizacion EQ5DH: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ5DH
- Cuantizacion EQ3DHB: https://huggingface.co/Franjarjar/Qwen4-35B-A3B-EQ3DHB
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- MLX 4bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- MLX 6bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit
- MLX oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- MLX oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
