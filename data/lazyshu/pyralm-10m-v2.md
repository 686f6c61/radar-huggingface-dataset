# Lazyshu/PyraLM-10M-v2

## Resumen

PyraLM-10M-v2 es un modelo de lenguaje decoder-only en ingles de 9.974.350 parametros (por debajo de los 10M) entrenado desde cero por el autor Lazyshu con la arquitectura propietaria PyraLMNext. Se trata de un transformer denso de 12 capas con SwiGLU, atencion GQA con RoPE parcial y una ventana local en la primera capa, disenado como modelo de investigacion y como entrada de bajo coste en la categoria de modelos de lenguaje pequenos (SLM).

El modelo se publica bajo licencia MIT en Hugging Face y esta pensado para experimentacion, docencia y validacion de tecnicas de arquitectura mas que para uso en produccion. Con solo 10M de parametros y un contexto de 1.024 tokens, sus capacidades de generacion son limitadas, pero resulta util como banco de pruebas reproducible de innovaciones como Token Smear, Block Attention Residuals o Partial RoPE.

La version v2 mejora a la v1 en varias tareas de razonamiento comun (HellaSwag, ARC-Easy, PIQA, ArithMark-3.0) manteniendo el mismo orden de magnitud de parametros, y forma parte de una familia escalonada que va desde 3M hasta 100M de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso de 12 capas (PyraLMNextForCausalLM) |
| Parametros totales | 9.974.350 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PyraLMNext es un transformer decoder-only denso de 12 capas con dimension oculta (d_model) de 288. La atencion usa GQA con 9 cabezas de consulta y 3 cabezas KV (head_dim = 32), Partial RoPE con fraccion 0.5 y theta 10000, QK-Norm por cabeza, compuerta de salida por cabeza y una ventana local de 16 tokens en la capa 0. La FFN es SwiGLU con dimensiones [560x9, 544x3]. Incorpora tecnicas de mezcla de residuales como Block Attention Residuals (block_attnres_size = 3) y Layer-0 Value Residual, ademas de mezcla local mediante Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C con kernel 4.

El tokenizador es un BPE byte-level propio con vocabulario de 5.120 tokens (bos_token nulo, pad = 0, eos = 1). El checkpoint publicado es un unico checkpoint de entrenamiento sin promediar, con inferencia densa de una sola pasada. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de hasta 1.024 tokens.
- Razonamiento comun basico y respuesta a preguntas de sentido comun (HellaSwag, PIQA, ARC).
- Aritmetica sencilla evaluada en ArithMark-3.0.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.
- Arquitectura personalizada con codigo propio (custom_code), lo que requiere confiar en el repositorio del autor para cargarla.

## Casos de uso

- Docencia e investigacion en arquitecturas transformer: el modelo sirve para estudiar el efecto de Token Smear, Block Attention Residuals o Partial RoPE en un entorno de 10M de parametros y coste de computo minimo.
- Banco de pruebas de tecnicas de tokenizacion: su vocabulario BPE byte-level de 5.120 tokens permite experimentar con tokenizadores pequenos y medir impacto en tareas de razonamiento.
- Prototipado rapido de pipelines de generacion de texto: al caber en cualquier GPU consumer y en CPU, se puede integrar en scripts de evaluacion y CI sin infraestructura dedicada.
- Comparativa de modelos pequenos: sirve como referencia en la categoria por debajo de 10M de parametros frente a min-spark, TinyBrainBot, Ethoric o ForgePlex.
- Generacion de texto de relleno y pruebas de interfaz: util para validar aplicaciones de chat o completado con un modelo ligero antes de pasar a uno mayor.
- Reproduccion de experimentos de scaling: al existir variantes de 3M, 10M, 50M y 100M, permite trazar curvas de rendimiento frente a tamano con la misma familia arquitectonica.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluacion local en FP32, no verificados de forma independiente):

| Benchmark | Metrica | PyraLM-10M-v2 |
|---|---|---|
| HellaSwag (validation) | acc_norm | 29,37 |
| ARC-Easy (test) | acc_norm | 44,82 |
| ARC-Challenge (test) | acc_norm | 23,46 |
| PIQA (validation) | acc_norm | 60,55 |
| ArithMark-3.0 (test) | acc_norm | 63,10 |

Comparativa con pares de la misma categoria segun la model card (puntuaciones de leaderboard o autoinformadas):

| Modelo | Parametros | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3.0 |
|---|---:|---:|---:|---:|---:|---:|
| PyraLM-10M-v2 | 9,97M | 29,37 | 44,82 | 23,46 | 60,55 | 63,10 |
| PyraLM-10M-v1 | 9,99M | 28,44 | 40,36 | 24,15 | 58,32 | 57,90 |
| min-spark-1.7 (4-pass) | 9,98M | 29,65 | 39,90 | 24,15 | 60,39 | 36,60 |
| TinyBrainBot-10M-v2 | 9,90M | 28,46 | 42,34 | 26,71 | 59,09 | 42,50 |
| Ethoric-10M | 9,97M | 28,75 | 37,58 | 24,66 | 59,85 | 41,60 |
| ForgePlex-M2.2-10M | 9,99M | 29,19 | 39,77 | 22,70 | 59,79 | 37,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (unos 40 MB de pesos) y menos de 25 MB en FP16, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien funciona en CPU sin problemas.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y portatiles con grafica integrada.
- Opciones de despliegue: transformers con confianza en el codigo del repositorio (custom_code). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura personalizada probablemente requiera adaptaciones para esos motores.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la generacion en GPU deberia ser de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | 29,37 | MIT | Hugging Face, ModelScope |
| min-spark-1.7 (4-pass) | 9,98M | no disponible | 29,65 | no disponible | Hugging Face |
| TinyBrainBot-10M-v2 | 9,90M | no disponible | 28,46 | no disponible | Hugging Face |
| PyraLM-10M-v1 | 9,99M | 512 | 28,44 | MIT | Hugging Face, ModelScope |

## Limitaciones y advertencias

- Modelo de 10M de parametros: la coherencia y el conocimiento factual son muy limitados; no es apto para tareas de produccion que requieran precision.
- Riesgo alto de alucinacion y de generar texto incoherente, especialmente fuera de contextos cortos.
- Contexto maximo de 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ingles; no se ha entrenado ni evaluado en castellano.
- Arquitectura personalizada con codigo propio: la carga requiere `trust_remote_code=True` y auditar el codigo del autor antes de ejecutarlo.
- Resultados de benchmarks autoinformados y no verificados de forma independiente (`verified: false`).
- No se documentan sesgos especificos, pero al entrenarse en ingles y con un corpus no detallado, es probable que herede sesgos del dataset, que no se describe.
- Licencia MIT permite uso comercial, pero el modelo no esta pensado ni validado para ello.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-10M-v2
- Repositorio del autor en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- Coleccion de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- PyraLM-100M: https://huggingface.co/EmotionMachine/PyraLM-100M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M (v1): https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- Peer min-spark-1.7: https://huggingface.co/MinimaLabs/min-spark-1.7
- Peer TinyBrainBot-10M-v2: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- Peer Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
- Peer ForgePlex-M2.2-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.2-10M
