# AmaLS367/Phi-3.5-mini-instruct-AmaFloat

## Resumen

Phi-3.5-mini-instruct-AmaFloat es una redistribucion del modelo Phi-3.5-mini-instruct de Microsoft en un formato de pesos propio denominado AmaFloat (extension `.amaf`), publicado por el usuario AmaLS367. No es un fine-tuning ni una cuantizacion: los pesos BF16 se mantienen bit a bit identicos y se almacenan mediante una codificacion Huffman del byte alto, lo que reduce el espacio en disco y la VRAM ocupada sin alterar los logits de salida. El modelo subyacente es un transformer de 3.8 mil millones de parametros con 32 capas, 32 cabezas de atencion de dimension 96 y sin grouped-query attention, lo que implica una cache KV relativamente grande (1.5 GB a contexto 4096).

La relevancia de esta publicacion es practica: el modelo original en BF16 ocupa 7.642 GB en disco y 9042 MiB de VRAM para el conjunto completo, mientras que la version AmaFloat ocupa 5.142 GB en disco y 6930 MiB de VRAM, con una perplexidad de WikiText-2 identica (4.4566) y los mismos logits. El coste es un descenso de velocidad de decodificacion en GPUs con poca relacion computo/ancho de banda (34.5 a 29.8 tok/s en una Tesla T4), y la dependencia de un runtime propio en Rust que no es compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3.5-mini-instruct), 32 capas, 32 cabezas de atencion de dimension 96, sin grouped-query attention |
| Parametros totales | 3.8 mil millones (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto de referencia usado en las mediciones); el modelo base soporta hasta 128K segun Microsoft, no verificado en esta ficha |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida de BF16 mediante Huffman del byte alto; opcion de cache KV comprimida (`--kvz`) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base, no listados en la model card) |
| Licencia | MIT |
| Formato de pesos | `.amaf` (formato propietario de AmaFloat, shards multiples); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base, Phi-3.5-mini-instruct de Microsoft, es un transformer decoder-only de 3.8 mil millones de parametros con 32 capas y 32 cabezas de atencion de dimension 96. Destaca por no usar grouped-query attention, lo que hace que la cache KV sea grande: 1536 MiB a contexto 4096 en BF16. El modelo usa longrope (factores de frecuencia por pares, con cos y sin escalados por el factor de atencion) y proyecciones fusionadas `qkv_proj` y `gate_up_proj`. Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion no reside en el entrenamiento sino en la representacion de pesos. Un valor BF16 se divide en un byte alto (signo, exponente y bit superior de la mantisa) y un byte bajo (cola de la mantisa). El byte alto tiene una distribucion muy sesgada en redes entrenadas (aproximadamente 2.6 bits de entropia), por lo que se codifica con un codigo Huffman canonico de longitud limitada y se decodifica mediante LUT; el byte bajo se almacena en bruto. La decodificacion se realiza en registros dentro del kernel GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 estandar. La herramienta `amafloat verify` decodifica los shards y comprueba que coinciden byte a byte con el original. El modo `--hz` mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificacion en un unico kernel CUDA persistente, con soporte especifico para las particularidades de Phi-3 (proyecciones fusionadas, head_dim 96 y longrope).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base (lista no disponible en la informacion proporcionada).
- Razonamiento de varios pasos y matematicas, heredados de Phi-3.5-mini-instruct.
- Generacion de codigo, heredada del modelo base.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta publicacion).
- Capacidades de agente y razonamiento multi-paso segun el modelo base (no verificado en esta publicacion).
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.
- Inferencia bit-exacta respecto a BF16: mismos logits y misma perplexidad que el modelo original.

## Casos de uso

- Despliegue en GPU de 8 GB: con `--hz` el modelo completo ocupa 6930 MiB de VRAM a contexto 4096, por lo que cabe en tarjetas de 8 GB (por ejemplo RTX 3070, RTX 4060 Ti) donde la version BF16 (9042 MiB) no entra. Es el caso de uso principal de esta publicacion.
- Servidores de inferencia con presupuesto de VRAM ajustado: la reduccion de 32 % en VRAM de pesos permite aumentar el tamano de batch o la longitud de contexto en la misma GPU, manteniendo la fidelidad numerica del modelo original.
- Aplicaciones que exigen reproducibilidad numerica: al ser bit-exacto frente a BF16, es adecuado para evaluaciones comparativas, auditorias de modelos y pipelines donde pequenas diferencias de logits invalidarian resultados.
- Chatbot conversacional en local: Phi-3.5-mini-instruct es un modelo de 3.8B orientado a instrucciones; con AmaFloat se puede ejecutar en portatiles con GPU de 8 GB usando el runtime Rust y el notebook de Colab incluido.
- Investigacion sobre compresion sin perdida de pesos: el repositorio sirve como referencia para estudiar codificacion Huffman de bytes altos BF16 y kernels GEMV con decodificacion en registros.
- Prototipado rapido en Colab gratuito (Tesla T4, 16 GB): el notebook oficial permite cargar el modelo y medir latencia y perplexidad sin infraestructura propia.
- Reduccion de almacenamiento en registro de modelos: 5.142 GB frente a 7.642 GB en disco (67.3 %) facilita almacenar y distribuir el modelo en entornos con cuotas de disco.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, realizadas en Tesla T4 (16 GB, sm_75, Colab gratuito, CUDA 13.0, contexto 4096):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 7.642 GB | 5.142 GB (67.3 %) |
| Pesos GEMV en VRAM | 7288 MiB | 4977 MiB (-32 %) |
| VRAM, modelo completo | 9042 MiB | 6930 MiB |
| Decodificacion (batch 1, 400 tokens, media de 3 rondas) | 34.5 tok/s | 29.8 tok/s |
| Perplexidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | 4.4566 | 4.4566 (logits identicos) |
| Carga (2 nucleos de CPU) | 27-35 s | 48-53 s |

Con `--kvz` (cache KV comprimida) a contexto 4096: cache KV de 1536 a 1222 MiB, modelo completo 6642 MiB con `--hz --kvz`, decodificacion 29.0 tok/s, mismos tokens greedy y logits bit-identicos.

Frente a `transformers` 5.24.1 en la misma T4 (BF16, atencion eager): mismo siguiente token (`Paris`) para el prompt por defecto, logits con diferencia maxima de 0.25 (media 0.058), perplexidad 4.4608 frente a 4.4566 sobre los mismos 1023 tokens (NLL -0.06 %).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9042 MiB para el modelo completo en BF16 a contexto 4096; 6930 MiB con AmaFloat `--hz`; 6642 MiB con `--hz --kvz`. La cache KV a contexto 4096 es de 1536 MiB en BF16 y 1222 MiB con `--kvz`.
- GPU recomendadas: Tesla T4 (16 GB) es la GPU de referencia medida; cualquier GPU con CUDA sm_75 o superior. El modelo no cabe en 4 GB ni siquiera con `--hz`.
- GPU de consumo: cabe en tarjetas de 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4070). La model card senala que en GPUs limitadas por ancho de banda como las RTX 30/40 de portatil, los mismos kernels decodifican entre un 7 % y un 20 % mas rapido que BF16 en otros modelos (no medido para este modelo concreto).
- Despliegue: runtime AmaFloat en Rust (`cargo build --release`), con soporte de kernel CUDA persistente (`--hz`) y cache KV comprimida (`--kvz`). No es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.amaf` solo lo lee el runtime AmaFloat. Existe un notebook de Colab oficial.
- Latencia y throughput: 29.8 tok/s en Tesla T4 con `--hz` (34.5 tok/s en BF16); 29.0 tok/s con `--hz --kvz`. La carga tarda 48-53 s con `--hz` frente a 27-35 s en BF16 (2 nucleos de CPU). En la T4, la decodificacion con `--hz` es un 14 % mas lenta porque el cuello de botella es la decodificacion del flujo Huffman, no el ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3.5-mini-instruct-AmaFloat (esta publicacion) | 3.8B | 4096 en mediciones (base: hasta 128K) | `.amaf` (runtime AmaFloat) | MIT | Hugging Face, 117 descargas |
| microsoft/Phi-3.5-mini-instruct (modelo base) | 3.8B | hasta 128K | safetensors | MIT | Hugging Face, ampliamente usado |
| Phi-3.5-mini-instruct en GGUF (cuantizado) | 3.8B | hasta 128K | GGUF (Q4, Q5, Q8, etc.) | MIT | llama.cpp, Ollama, LM Studio |
| Phi-3.5-mini-instruct en AWQ/GPTQ | 3.8B | hasta 128K | safetensors cuantizado | MIT | vLLM, TGI |

La diferencia clave frente a las alternativas cuantizadas es que AmaFloat no introduce error de cuantizacion: los logits son identicos a BF16, mientras que GGUF Q4/Q5 o AWQ/GPTQ degradan la precision. La contrapartida es la falta de soporte en el ecosistema estandar de inferencia y una decodificacion mas lenta en GPUs con poca relacion computo/ancho de banda.

## Limitaciones y advertencias

- Requiere el runtime AmaFloat en Rust; no se puede cargar con `transformers`, vLLM, llama.cpp, Ollama ni TGI. Esto limita su integracion en produccion frente al modelo base.
- Decodificacion un 14 % mas lenta en Tesla T4 con `--hz` (29.8 frente a 34.5 tok/s); el rendimiento en otras GPUs no ha sido medido para este modelo.
- La carga del modelo es mas lenta con `--hz` (48-53 s frente a 27-35 s).
- No cabe en GPUs de 4 GB ni siquiera con `--hz`.
- La cache KV es grande por la ausencia de grouped-query attention: 1536 MiB a contexto 4096 en BF16 (1222 MiB con `--kvz`).
- Solo se han publicado mediciones en una Tesla T4; no hay datos de latencia o throughput en A100, H100 ni RTX 4090.
- La model card no documenta sesgos, riesgos de alucinacion ni idiomas soportados; estos aspectos se heredan del modelo base Phi-3.5-mini-instruct y no estan verificados en esta publicacion.
- El modelo no es un fine-tuning: cualquier limitacion del modelo base (alucinaciones, sesgos, comportamiento conversacional) aplica sin cambios.
- La licencia MIT del repositorio se aplica al formato y al runtime; los pesos derivan de microsoft/Phi-3.5-mini-instruct, tambien bajo MIT.
- La fecha de creacion del repositorio (2026-12-16) y el reducido numero de descargas (117) indican un proyecto joven con poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Phi-3.5-mini-instruct-AmaFloat
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks comparativos de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#phi-4-mini-and-phi-35-mini
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct/blob/main/LICENSE
