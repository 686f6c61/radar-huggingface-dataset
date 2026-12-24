# EmotionMachine/PyraLM-10M-v2

## Resumen
PyraLM-10M-v2 es un modelo de lenguaje causal en ingles de 9.974.350 parametros (por debajo de los 10M) desarrollado por EmotionMachine y entrenado desde cero con la arquitectura propietaria PyraLMNext. Se trata de un transformer decoder-only denso de 12 capas con SwiGLU, atencion con GQA y una ventana de contexto de 1.024 tokens, orientado a generacion de texto y pensado como modelo de lenguaje pequeno (SLM) para entornos con recursos muy limitados.

Su relevancia radica en que compite en la categoria de modelos por debajo de 10M parametros, donde el autor declara el primer puesto en el Open SLM Leaderboard (indice II de 12,03) y en BETU (puntuacion global de 27,21), con mejoras notables frente a su version anterior, PyraLM-10M, en pruebas aritmeticas y de sentido comun. Todo el repositorio esta publicado bajo licencia MIT y con pesos en safetensors, lo que facilita su inspeccion y su integracion en pipelines de transformers con codigo personalizado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso de 12 capas (PyraLMNextForCausalLM), un solo paso, embeddings de entrada y salida atados |
| Parametros totales | 9.974.350 (9,97 M) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (el autor solo documenta evaluacion en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

Detalles adicionales de la arquitectura, segun la model card:

| Componente | Valor |
|---|---|
| Hidden size (d_model) | 288 |
| Atencion | GQA con 9 cabezas de consulta, 3 cabezas KV, head_dim = 32 |
| RoPE | Parcial (fraction = 0.5, theta = 10000) |
| Normalizacion | QK-Norm por cabeza y puerta de salida por cabeza (headwise output gate) |
| Ventana local | 16 en la capa 0 |
| FFN SwiGLU | [560x9, 544x3] |
| Residual mixing | Block Attention Residuals (block_attnres_size = 3) y Layer-0 Value Residual |
| Local mixing | Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C (kernel = 4) |
| Tokenizer | BPE a nivel de byte propio, vocabulario de 5.120 (bos_token = null, pad = 0, eos = 1) |
| Checkpoint | Punto de entrenamiento unico sin promediar, inferencia densa en un solo paso |
| SHA-256 de pesos | cbb54dc9b2db2e3f8ab1468a0642f4eda1421390e1b625cc08c2f6be189dd505 |

## Arquitectura y entrenamiento
PyraLM-10M-v2 es un transformer causual denso de 12 capas entrenado desde cero con la arquitectura PyraLMNext, ejecutada en un unico paso de inferencia. La atencion combina Grouped Query Attention (9 cabezas de consulta y 3 de clave/valor, head_dim de 32) con RoPE parcial sobre la mitad de las dimensiones, QK-Norm por cabeza y una puerta de salida por cabeza; la capa 0 aplica ademas una ventana de atencion local de 16 tokens. La mezcla residual utiliza Block Attention Residuals con tamano de bloque 3 y un Layer-0 Value Residual, mientras que la mezcla local se resuelve con Token Smear causal con mascara de documento y convoluciones depthwise Canon A/C de kernel 4. El tokenizador es un BPE a nivel de byte propio con un vocabulario pequeno de 5.120 entradas.

La informacion disponible no detalla el volumen ni la composicion del corpus de entrenamiento, ni si se emplearon tecnicas de alineacion como RLHF o DPO. El checkpoint publicado es un punto intermedio de entrenamiento sin promediar (single unaveraged checkpoint), y el autor no documenta el proceso de cuantizacion ni de destilacion. Tampoco se indica si existe una fase de instruccion o de ajuste conversacional: el modelo se presenta como modelo base de generacion de texto.

## Capacidades
- Generacion de texto en ingles con una ventana de contexto de 1.024 tokens.
- Modelo base (causal-LM): no se documenta ajuste por instrucciones ni modo conversacional.
- Razonamiento aritmetico basico y sentido comun de nivel muy bajo, medido en benchmarks como ArithMark-3.0 (63,10% acc_norm), PIQA (60,55%), ARC-Easy (44,82%) y HellaSwag (29,37%).
- Capacidad multilingue nula segun la model card: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Tokenizer BPE a nivel de byte con vocabulario compacto de 5.120 entradas, util para entornos con memoria muy restringida.

## Casos de uso
- Prototipado de investigacion en arquitecturas SLM: el modelo es un banco de pruebas reproducible (MIT, safetensors, custom_code) para validar ideas como Block Attention Residuals o Token Smear sin necesidad de GPUs grandes.
- Educacion y demostraciones de entrenamiento: su tamano de 9,97 M de parametros y su contexto de 1.024 tokens permiten explicar el funcionamiento interno de un transformer decoder-only en entornos academicos con hardware modesto.
- Inferencia en dispositivos embebidos o CPUs: el peso del modelo en FP32 ronda los 40 MB, lo que permite ejecutarlo en Raspberry Pi o portatiles sin GPU para tareas de generacion de texto muy acotadas.
- Autocompletado de frases y plantillas: dado su rendimiento en tareas de continuacion de texto de baja complejidad, puede emplearse en completado de formularios o textos estandarizados en ingles.
- Generacion de texto de baja latencia en pipelines batch: al ser un modelo denso de 12 capas, el coste por token es minimo, lo que lo hace adecuado para procesar grandes lotes de textos cortos en tareas de etiquetado o continuacion.
- Benchmark base para comparaciones: util como linea base en experimentos de investigacion sobre modelos por debajo de 10M parametros, dado que el autor publica cifras reproducibles en HellaSwag, ARC-Easy, ARC-Challenge, PIQA y ArithMark-3.0.

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index de la model card (evaluacion local en FP32, 0-shot, no verificados por terceros):

| Benchmark | Metrica | Valor |
|---|---:|---:|
| HellaSwag (validation) | acc_norm | 29,37 |
| ARC-Easy (test) | acc_norm | 44,82 |
| ARC-Challenge (test) | acc_norm | 23,46 |
| PIQA (validation) | acc_norm | 60,55 |
| ArithMark-3.0 (test) | acc_norm | 63,10 |

Comparativa entre pares publicada por el autor en la model card (puntuaciones de leaderboard, cohorte 5M <= parametros < 10M):

| Modelo | Parametros | II (AM4) | HS | ARC-E | ARC-C | PIQA | AM4 | AM3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PyraLM-10M-v2 | 9,97M | 12,03 | 29,37 | 44,82 | 23,46 | 60,55 | 31,00 | 63,10 |
| PyraLM-10M | 9,99M | 9,59 | 28,44 | 40,36 | 24,15 | 58,32 | 30,06 | 57,90 |
| TinyBrainBot-10M-v2-Base | 9,90M | 10,06 | 28,61 | 44,49 | 26,54 | 58,71 | 26,48 | 39,00 |
| min-spark-1.7 | 9,98M | 9,92 | 29,65 | 39,90 | 24,15 | 60,39 | 25,86 | 36,60 |
| Nexus-v1-10M | 9,97M | 9,76 | 27,79 | 41,41 | 23,98 | 60,55 | 26,51 | 35,90 |
| Ethoric-10M | 9,97M | 9,51 | 28,75 | 37,58 | 24,66 | 59,85 | 27,81 | 41,60 |
| ForgePlex-M2.2-10M | 9,99M | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor tambien declara el primer puesto en BETU con una puntuacion global de 27,21 y el primer puesto en Open SLM (#1 de 111) con II de 12,03; el texto de la model card menciona una brecha de +1,97 puntos frente al segundo clasificado en Open SLM. Estas cifras no han sido verificadas por terceros.

## Requisitos de hardware
- VRAM estimada en inferencia (pesos en FP32): aproximadamente 40 MB (9.974.350 parametros x 4 bytes) mas el overhead del runtime de transformers y de las activaciones para 1.024 tokens de contexto.
- VRAM estimada en carga reducida (por ejemplo FP16/BF16 o int8): no documentada por el autor; no hay pesos GGUF publicados.
- GPU recomendadas: no es necesario GPU. Cualquier GPU de consumo (RTX 3060, RTX 4090, incluso iGPU) puede ejecutarlo con holgura; en servidor, una A100 o H100 no aporta ventaja practica por el tamano minimo.
- Cabe en CPUs modernas y en dispositivos embebidos con ~100 MB de RAM libre.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado de PyraLMNext), TGI y vLLM si se anade soporte a la arquitectura; llama.cpp, Ollama y MLX no tienen pesos GGUF publicados por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste computacional es minimo (12 capas densas, d_model = 288, contexto de 1.024 tokens).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | II (Open SLM) | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PyraLM-10M-v2 | 9,97M | 1.024 | 12,03 | 27,21 | MIT | Hugging Face y ModelScope |
| PyraLM-10M | 9,99M | 512 | 9,59 | 22,55 | no disponible en la informacion | Hugging Face y ModelScope |
| PyraLM-3M | 2,97M | 1.024 | 7,54 | 14,59 | no disponible en la informacion | Hugging Face y ModelScope |
| PyraLM-50M | 49,81M | 1.024 | 22,86 | 35,64 | no disponible en la informacion | Hugging Face y ModelScope |
| TinyBrainBot-10M-v2-Base | 9,90M | no disponible | 10,06 | no disponible | no disponible | Hugging Face |
| min-spark-1.7 | 9,98M | no disponible | 9,92 | no disponible | no disponible | Hugging Face |
| Nexus-v1-10M | 9,97M | no disponible | 9,76 | no disponible | no disponible | Hugging Face |
| Ethoric-10M | 9,97M | no disponible | 9,51 | no disponible | no disponible | Hugging Face |

Dentro de la misma familia, v2 mejora a PyraLM-10M en 2,44 puntos de indice II, 4,66 puntos en BETU Overall y varios benchmarks (ARC-Easy +4,46, PIQA +2,23, ArithMark-3.0 +5,20), a costa de un modelo de practicamente el mismo tamano. Frente a TinyBrainBot-10M-v2-Base, PyraLM-10M-v2 se muestra superior en ARC-Easy y ArithMark, aunque este tiene una ligera ventaja en ARC-Challenge (26,54 frente a 23,46) y HellaSwag (28,61 frente a 29,37). Las cifras de contexto y licencia de los pares no aparecen en la informacion proporcionada.

## Limitaciones y advertencias
- Rendimiento de razonamiento muy limitado: HellaSwag de 29,37 y ARC-Challenge de 23,46 indican capacidades de sentido comun y resolucion de problemas muy basicas; el modelo no es fiable para tareas que requieran razonamiento complejo.
- Riesgo elevado de alucinacion y de generacion de texto incoherente por su tamano reducido (menos de 10M de parametros).
- Solo soporta ingles; no se documenta ningun otro idioma.
- Contexto de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Checkpoint de entrenamiento unico sin promediar; el autor no reporta ajuste por instrucciones ni alineacion, por lo que el modelo no debe usarse como asistente conversacional sin post-entrenamiento adicional.
- Requiere `trust_remote_code=True` por tratarse de una arquitectura personalizada (`PyraLMNextForCausalLM`); conviene auditar el codigo del repositorio antes de cargarlo en produccion.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita su despliegue en herramientas como llama.cpp u Ollama.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); las cifras de ranking en Open SLM y BETU usan snapshots fijados por el autor y pueden variar con la cohorte.
- Licencia MIT en la model card; aun asi, es responsabilidad del usuario revisar las condiciones de cualquier codigo auxiliar incluido en el repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-10M-v2
- Modelo en ModelScope: https://modelscope.cn/models/Lazyshu/PyraLM-10M-v2
- Coleccion PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm
- PyraLM-10M (version anterior): https://huggingface.co/EmotionMachine/PyraLM-10M
- PyraLM-50M: https://huggingface.co/EmotionMachine/PyraLM-50M
- PyraLM-3M: https://huggingface.co/EmotionMachine/PyraLM-3M
- TinyBrainBot-10M-v2-Base: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- min-spark-1.7: https://huggingface.co/MinimaLabs/min-spark-1.7
- Nexus-v1-10M: https://huggingface.co/Nexus-Labs/Nexus-v1-10M
- Ethoric-10M: https://huggingface.co/techdotus/Ethoric-10M
- ForgePlex-M2.2-10M: https://huggingface.co/ForgeWorks/ForgePlex-M2.2-10M
- Paper, blog y demo: no disponibles en la informacion proporcionada.
