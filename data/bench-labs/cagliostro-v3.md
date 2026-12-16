# bench-labs/cagliostro-v3

## Resumen

cagliostro-v3 es un modelo de lenguaje causal (decoder-only) de 146,35 millones de parámetros desarrollado por bench-labs y entrenado desde cero sobre 75.000 millones de tokens de datos abiertos de web, libros de texto sintéticos y matemáticas. Es el tercer modelo de la línea cagliostro y, en el momento de su publicación, el primero en superar un índice de 26 en la métrica de Open SLM Leaderboard para modelos por debajo de 150 millones de parámetros.

El modelo destaca por su eficiencia de entrenamiento: alcanza un Intelligence Index de 23,90 en el ranking actual del leaderboard con apenas 75.000 millones de tokens, frente a los 2 billones de tokens de SmolLM2-135M, que obtiene 23,95. La mayor parte de la ganancia proviene de la fase de cooldown del schedule de learning rate (warmup-stable-decay), en la que se triplicó la proporción de datos matemáticos.

Arquitectura transformer con 30 capas, hidden size de 640, atención GQA con 10 cabezas de consulta y 5 de clave/valor, contexto de 2.048 tokens y vocabulario BPE de 32.768. Se distribuye bajo licencia Apache 2.0 en safetensors float32, con código de arquitectura propio que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) con GQA y atenuación de subespacio entre cabezas |
| Parametros totales | 146.352.000 (85,7 % no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en float32; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32); el repo incluye también exportación ONNX según los tags del Hub |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 30 capas con hidden size 640, intermediate size 1.536, 10 cabezas de atención y 5 cabezas key/value (grouped query attention), más un mecanismo propietario de atenuación de subespacio entre cabezas. Usa activación SwiGLU, normalización RMSNorm con epsilon 1e-6, codificación posicional RoPE con theta 100.000, embeddings de entrada y salida atados, vocabulario BPE de 32.768 tokens y un logit cap de 15,0. La arquitectura se define en el propio repositorio mediante `CagliostroForCausalLM`, fuera de transformers, por lo que es necesario `trust_remote_code=True`.

El entrenamiento completó 75.000 millones de tokens en 762.939 pasos (98.304 tokens por paso) con AdamW (weight decay 0,01) y un schedule warmup-stable-decay: 2.000 pasos de warmup, fase estable hasta el paso 648.498 con learning rate pico constante y 114.441 pasos de cooldown coseno hasta cero. Se usaron dos mezclas de datos: la fase estable con FineWeb-Edu deduplicado (43,7 %), DCLM-Baseline (28,3 %), Cosmopedia v2 (16,0 %), FineMath 3+ (5,0 %), OpenMathInstruct-2 (3,0 %), InfiWebMath 3+ (2,0 %) y SmolTalk (2,0 %); durante el cooldown las matemáticas suben del 10 % al 28 % (FineMath al 15 %, OpenMathInstruct-2 al 13 %), Cosmopedia v2 al 25 % y SmolTalk al 5 %, mientras DCLM-Baseline cae al 5 %. Ninguna fuente supera 0,4 épocas en toda la ejecución. No se documenta RLHF ni DPO: es un modelo base.

## Capacidades

- Generación de texto en inglés con ventana de 2.048 tokens.
- Razonamiento aritmético y matemático reforzado mediante el aumento de datos matemáticos en el cooldown (ArithMark-3 de 43,70 y ArithMark-4 de 33,93 en zero-shot).
- Comprensión lectora y sentido común evaluados en HellaSwag (42,51), ARC-Easy (54,88), ARC-Challenge (28,75) y PIQA (67,46).
- Modelo base preentrenado: no incluye instrucciones ni formato de chat; requiere fine-tuning (SFT) para seguir instrucciones.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Fine-tuning de instrucciones para asistentes ligeros en inglés: al ser un base model de 146M con licencia Apache 2.0, sirve como punto de partida para SFT y DPO en tareas acotadas con presupuesto de cómputo reducido.
- Clasificación y puntuación de texto en producción: con 146M parámetros y contexto de 2.048 tokens puede ejecutarse en CPU o GPU de gama baja para etiquetado, moderación o enrutamiento de consultas.
- Investigación en eficiencia de entrenamiento: el modelo documenta el efecto del warmup-stable-decay y del cambio de mezcla en el cooldown, útil como referencia reproducible para estudios de scaling en el rango sub-150M.
- Generación de texto en dispositivos edge: el tamaño y la exportación ONNX permiten despliegue en dispositivos con memoria limitada para autocompletado o resúmenes cortos.
- Evaluación comparativa de modelos pequeños: sirve como baseline en benchmarks de modelos sub-150M (HellaSwag, ARC, PIQA, ArithMark) gracias a sus resultados públicos y reproducibles.
- Prototipado de razonamiento aritmético: el refuerzo de datos matemáticos lo hace adecuado para experimentos de prompting y fine-tuning en tareas de aritmética básica en inglés.
- Educación e investigación académica: licencia permisiva y pesos abiertos facilitan su uso en cursos y trabajos sobre preentrenamiento desde cero.

## Benchmarks y rendimiento

Resultados zero-shot medidos con lm-evaluation-harness y el script ArithMark-3 del leaderboard sobre los pesos float32 del repositorio:

| Benchmark | Metrica | Resultado |
|---|---|---:|
| HellaSwag | acc_norm | 42,51 |
| ARC-Easy | acc_norm | 54,88 |
| ARC-Challenge | acc_norm | 28,75 |
| PIQA | acc_norm | 67,46 |
| ArithMark-3 | acc_norm | 43,70 |
| Open SLM Index en publicación | — | 26,55 |
| ArithMark-4 (equipo del leaderboard) | acc_norm | 33,93 |
| Intelligence Index (tabla actual) | — | 23,90 |

Comparación publicada por el autor con otros modelos del mismo rango:

| Modelo | Parametros | Tokens | Index en publicacion | Intelligence Index actual |
|---|---:|---:|---:|---:|
| SmolLM2-135M | 135M | 2T | 27,13 | 23,95 |
| cagliostro-v3 | 146M | 75B | 26,55 | 23,90 |
| SmolLM-135M | 135M | 600B | 25,74 | 23,18 |
| GPT-X2.5-135M | 135M | 75B | 25,17 | 22,37 |
| Haidass1.5-143M | 143M | 400B | 25,07 | 22,05 |
| BananaMind-2-Pro | 139M | 100B | 24,96 | 22,70 |

El autor señala que cagliostro-v3 supera en más de 4 puntos a los modelos comparados en ArithMark-3, pero queda por detrás en PIQA (67,46 frente a 69,42 de GPT-X2.5-135M), tarea con el mayor peso del índice (0,548 por punto).

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,6 GB de pesos (146,35M × 4 bytes), más overhead de activaciones y KV cache; en fp16/bf16 bajaría a unos 0,3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo y también en CPU: por tamaño es apto para portátiles y dispositivos edge, especialmente con la exportación ONNX incluida en el repo.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por la arquitectura personalizada) y ONNX Runtime; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Intelligence Index actual | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| cagliostro-v3 | 146M | 2.048 | 75B | 23,90 | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| SmolLM2-135M | 135M | No disponible en la fuente | 2T | 23,95 | Apache 2.0 (según el ecosistema SmolLM) | Hugging Face |
| SmolLM-135M | 135M | No disponible en la fuente | 600B | 23,18 | Apache 2.0 (según el ecosistema SmolLM) | Hugging Face |
| GPT-X2.5-135M | 135M | No disponible en la fuente | 75B | 22,37 | No disponible | No disponible |
| Haidass1.5-143M | 143M | No disponible en la fuente | 400B | 22,05 | No disponible | No disponible |

La comparativa se basa en las cifras publicadas por el autor en la model card; los datos de contexto y licencia de los modelos de terceros no aparecen en la información disponible y se marcan como no disponibles.

## Limitaciones y advertencias

- Es un modelo base: no está alineado para seguir instrucciones ni para conversación; sin fine-tuning produce continuaciones de texto, no respuestas.
- Idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será pobre.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación: al ser un modelo de 146M entrenado con 75B tokens, su conocimiento factual es limitado y propenso a errores; los benchmarks de razonamiento (ARC-Challenge 28,75) reflejan esta debilidad.
- Sesgos: los datos de web (FineWeb-Edu, DCLM-Baseline) pueden introducir sesgos de género, culturales y de dominio; no se documenta ninguna mitigación.
- Licencia Apache 2.0: permite uso comercial, pero al requerir `trust_remote_code=True` hay que auditar el código remoto antes de ejecutarlo en producción.
- El repo ocupa 651,4 GB según el Hub, muy por encima de lo que sugieren los 146M de parámetros; conviene revisar los archivos antes de descargar en entornos con cuota de disco.
- Las métricas del leaderboard dependen de ArithMark-4, un conjunto privado que solo ejecuta el equipo del leaderboard, por lo que no es verificable de forma independiente.
- No hay datos publicados de cuantizaciones, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bench-labs/cagliostro-v3
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Vídeo del modelo: https://huggingface.co/bench-labs/cagliostro-v3/resolve/main/cagliostro-v3.mp4
- Datasets citados: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/HuggingFaceTB/smoltalk
