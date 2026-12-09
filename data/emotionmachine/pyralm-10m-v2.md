# EmotionMachine/PyraLM-10M-v2

## Resumen

PyraLM-10M-v2 es un modelo de lenguaje causal (decoder-only) de 9.974.350 parametros entrenado desde cero por EmotionMachine, publicado en Hugging Face bajo licencia MIT. Se enmarca en la familia PyraLM de modelos de lenguaje pequenos (SLM), que abarca desde 3M hasta 100M de parametros, y esta disenado como banco de pruebas para arquitecturas eficientes en el rango por debajo de 10M.

El modelo emplea la arquitectura propietaria PyraLMNext, un transformer denso de 12 capas y una sola pasada con SwiGLU, atencion GQA con Partial RoPE, Block Attention Residuals, Layer-0 Value Residual, Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C. Incorpora un tokenizador BPE byte-level propio de 5.120 entradas y una longitud de contexto de 1.024 tokens.

Su relevancia es fundamentalmente experimental: sirve para investigar el entrenamiento de modelos minúsculos, comparar tecnicas de mezcla de residuos y atencion local en regimenes de pocos parametros, y participar en leaderboards de SLM como Open SLM y BETU. No esta pensado para tareas de produccion generalistas, sino como referencia reproducible y abierta de arquitectura personalizada (requiere `trust_remote_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only de 12 capas (`PyraLMNextForCausalLM`), SwiGLU, GQA, Partial RoPE |
| Parametros totales | 9.974.350 (embeddings de entrada/salida atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

PyraLM-10M-v2 es un transformer denso de una sola pasada con 12 capas, `d_model = 288` y FFN SwiGLU con dimensiones `[560x9, 544x3]`. La atencion usa GQA con 9 cabezas de consulta y 3 cabezas KV (`head_dim = 32`), Partial RoPE con fraccion 0.5 y theta 10000, QK-Norm por cabeza y puerta de salida por cabeza; la capa 0 aplica una ventana local de 16. La mezcla de residuos combina Block Attention Residuals (`block_attnres_size = 3`) y Layer-0 Value Residual. La mezcla local se realiza mediante Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C de kernel 4.

El modelo se entrena desde cero sobre datos en ingles (composicion del dataset y numero de tokens no disponibles). El checkpoint publicado es un unico checkpoint de entrenamiento sin promediar, de inferencia densa y una sola pasada. El tokenizador es un BPE byte-level propio de 5.120 entradas con `bos_token = null`, `pad = 0` y `eos = 1`. No se documentan fases de RLHF, DPO ni decodificacion especulativa. El SHA-256 de los pesos es `cbb54dc9b2db2e3f8ab1468a0642f4eda1421390e1b625cc08c2f6be189dd505`.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 1.024 tokens.
- Razonamiento basico y completado de frases a nivel de modelo de 10M; resultados limitados en tareas de sentido comun (ver benchmarks).
- Aritmetica simple: obtiene 63,10 en ArithMark-3.0, su punto mas fuerte relativo.
- Capacidad multilingue: solo ingles declarado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Arquitectura personalizada con `custom_code`: requiere cargar con `trust_remote_code=True`.

## Casos de uso

- Investigacion de arquitecturas SLM: sirve como referencia reproducible para estudiar Block Attention Residuals, Token Smear y Partial RoPE en regimenes de menos de 10M de parametros, comparando contra variantes de la propia familia PyraLM.
- Benchmarking academico: util para evaluar tecnicas de tokenizacion (BPE byte-level de 5.120) y de mezcla local en tareas como HellaSwag, ARC o PIQA dentro de leaderboards de SLM.
- Experimentos de destilacion y curricula: al ser un modelo de 10M entrenado desde cero, puede emplearse como alumno en pipelines de destilacion desde modelos mayores y medir la transferencia en tareas de eleccion multiple.
- Generacion de texto corto controlada: completado de frases y plantillas en ingles para demos de juguete o pruebas de infraestructura de inferencia, dado su bajo coste computacional.
- Educacion y docencia: ejemplo didactico de implementacion completa de un transformer causal con GQA y RoPE parcial, facil de inspeccionar y ejecutar en CPU.
- Pruebas de integracion de `transformers` con `custom_code`: banco de pruebas para validar flujos de carga con `trust_remote_code` y despliegues minimos.
- Evaluacion de robustez y sesgos en modelos minusculos: permite estudiar como se comportan las alucinaciones y sesgos en el extremo inferior de la escala de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor (0-shot, evaluacion local en FP32, no verificados):

| Benchmark | Metrica | PyraLM-10M-v2 |
|---|---|---|
| HellaSwag (validation) | acc_norm | 29,37 |
| ARC-Easy (test) | acc_norm | 44,82 |
| ARC-Challenge (test) | acc_norm | 23,46 |
| PIQA (validation) | acc_norm | 60,55 |
| ArithMark-3.0 (test) | acc_norm | 63,10 |

Comparativa de la model card con pares de tamano similar (5M-10M):

| Modelo | Parametros | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3.0 |
|---|---:|---:|---:|---:|---:|---:|
| PyraLM-10M-v2 | 9,97M | 29,37 | 44,82 | 23,46 | 60,55 | 63,10 |
| PyraLM-10M-v1 | 9,99M | 28,44 | 40,36 | 24,15 | 58,32 | 57,90 |
| min-spark-1.7 (4-pass) | 9,98M | 29,65 | 39,90 | 24,15 | 60,39 | 36,60 |
| TinyBrainBot-10M-v2 | 9,90M | 28,46 | 42,34 | 26,71 | 59,09 | 42,50 |
| Ethoric-10M | 9,97M | 28,75 | 37,58 | 24,66 | 59,85 | 41,60 |
| ForgePlex-M2.2-10M | 9,99M | 29,19 | 39,77 | 22,70 | 59,79 | 37,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 40 MB en FP32 (9,97M parametros x 4 bytes); en FP16 unos 20 MB. Cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso CPU; no requiere aceleradores de datacenter.
- Cabe en GPU consumer: si, en todas; tambien en Raspberry Pi y entornos embebidos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada puede limitar su compatibilidad con esos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano se espera inferencia en milisegundos en GPU y decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HellaSwag | ARC-E | Disponibilidad |
|---|---:|---:|---|---:|---:|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | MIT | 29,37 | 44,82 | Hugging Face, ModelScope |
| PyraLM-10M-v1 | 9,99M | 512 | MIT | 28,44 | 40,36 | Hugging Face, ModelScope |
| min-spark-1.7 (4-pass) | 9,98M | no disponible | no disponible | 29,65 | 39,90 | Hugging Face |
| TinyBrainBot-10M-v2 | 9,90M | no disponible | no disponible | 28,46 | 42,34 | Hugging Face |

## Limitaciones y advertencias

- Modelo de 10M de parametros: la calidad de generacion y el razonamiento son muy limitados; no es apto para produccion generalista.
- Riesgo alto de alucinacion y de texto incoherente en generaciones largas, especialmente cerca del limite de 1.024 tokens de contexto.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Contexto corto (1.024 tokens) que restringe conversaciones multi-turno y documentos largos.
- Arquitectura personalizada: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de usar en entornos sensibles.
- Checkpoint unico sin promediar: puede presentar mayor varianza que checkpoints promediados.
- Benchmarks declarados por el autor y no verificados de forma independiente (`verified: false`); tomar los numeros con cautela.
- Licencia MIT: permite uso comercial, pero sin garantias; el autor no ofrece soporte ni mantenimiento documentado.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia populares, lo que puede complicar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- Coleccion de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- PyraLM-100M: https://huggingface.co/EmotionMachine/PyraLM-100M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-10M (v1): https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- ModelScope PyraLM-10M-v2: https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- ModelScope PyraLM-100M: https://modelscope.cn/models/Lazyshu/PyraLM-100M
- ModelScope PyraLM-50M: https://modelscope.cn/models/Lazyshu/PyraLM-50M
- ModelScope PyraLM-10M: https://modelscope.cn/models/Lazyshu/PyraLM-10M
- ModelScope PyraLM-3M: https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Peer min-spark-1.7: https://huggingface.co/MinimaLabs/min-spark-1.7
- Peer TinyBrainBot-10M-v2: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- Peer Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
- Peer ForgePlex-M2.2-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.2-10M
- Peer ForgePlex-M2.1-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
