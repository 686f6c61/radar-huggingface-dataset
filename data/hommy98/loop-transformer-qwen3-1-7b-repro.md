# hommy98/loop-transformer-qwen3-1.7B-repro

## Resumen

LoopRes Qwen3-1.7B es un checkpoint de investigación publicado por el usuario hommy98 que reproduce, a escala 1.7B, el método LoopRes descrito en el paper arXiv:2611.31094. Se trata de un transformer con bucles (looped transformer) construido a partir de Qwen/Qwen3-1.7B-Base: las mismas capas del núcleo se ejecutan varias veces, de modo que el modelo gana capacidad de razonamiento sin añadir un solo parámetro nuevo. El repositorio incluye además la línea base SFT entrenada con los mismos datos y el mismo presupuesto de cómputo, lo que permite aislar el efecto del bucle.

El modelo resuelve el problema de mejorar el razonamiento matemático y la generación de código en modelos pequeños sin escalar el número de parámetros. Según la model card, el checkpoint bucleado alcanza una media de 55,4 en siete benchmarks frente a 43,3 de su línea base SFT, recuperando el 96 % de la ganancia reportada en el paper (55,8). La arquitectura mantiene los 1.721 millones de parámetros del modelo base, con 28 capas, dimensión oculta 2048 y 16 cabezas de atención (8 KV).

Es relevante ahora porque demuestra que el bucle de capas es una vía viable para exprimir modelos pequeños en tareas de razonamiento, con un coste que se paga en caché KV y no en pesos. El repositorio es una reproducción no oficial, publicada bajo licencia Apache 2.0 y con soporte directo en la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopResForCausalLM (transformer con bucles, split prelude/core/coda) |
| Parametros totales | 1.721.009.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base y aplica la receta LoopRes sin modificaciones: 28 capas divididas en prelude / core / coda = 7 / 14 / 7, donde las 14 capas del núcleo se ejecutan tres veces (`steps=3`, `loop_layers=[7, 21]`). El bucle no añade parámetros, pero sí caché KV: cada par (capa, paso) tiene su propia capa de caché, lo que da 28 + 2×14 = 56 capas de caché en total. Con `attn_res_blocks=2` las 14 capas del núcleo forman dos bloques de 7, y con `previous_step=1` cada lectura ve el prelude, los dos bloques del paso inmediatamente anterior y los bloques ya completados del paso actual. Cada subcapa lee dos veces: sobre la ventana antes de la atención y sobre la ventana más la suma acumulada del propio bloque antes del MLP. La lectura usa claves estáticas por fuente con la fórmula αₛ = softmaxₛ(q · RMSNorm(vₛ) + q_loop,step · k(s)), y x = Σₛ αₛ vₛ.

El entrenamiento usa el dataset oahzxl/LoopRes-Qwen3-SFT, en su split Qwen3-8B (el único backbone que el paper entrena con respuestas de Qwen3-8B en lugar de Qwen3-235B-A22B). Los datos se empaquetan en ventanas de 16.384 tokens: 572.442 documentos y 3,10 mil millones de tokens. La línea base SFT se entrena con los mismos datos y el mismo schedule, de modo que la única diferencia entre ambos checkpoints es el bucle. El coste de cómputo del modelo bucleado es (L+1)/2 = 2× el de un forward sin bucles.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés.
- Razonamiento matemático: resuelve problemas de competición (AIME, AMC, OlympiadBench, MATH-500).
- Generación de código: evaluado en HumanEval+ y MBPP+.
- Razonamiento multi-paso, favorecido por la re-ejecución de las capas del núcleo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Multilingüismo: limitado a inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado y evaluado en AIME, AMC y OlympiadBench, por lo que encaja en pipelines de verificación de soluciones o generación de problemas resueltos con justificación paso a paso.
- Generación de código en entornos educativos o de prototipado: sus resultados en HumanEval+ (71,2) y MBPP+ (67,2) lo hacen adecuado para autocompletar funciones y generar tests en inglés.
- Asistente de razonamiento en inglés para documentación técnica: puede explicar demostraciones y derivaciones matemáticas con contexto de hasta 16.384 tokens de entrenamiento.
- Investigación sobre arquitecturas bucleadas: el repositorio incluye la línea base SFT y las curvas de pérdida, lo que permite reproducir experimentos y comparar el efecto del bucle de forma controlada.
- Fine-tuning posterior sobre dominios matemáticos o de código: al estar bajo Apache 2.0 y con pesos en safetensors, se puede ajustar con transformers sin restricciones de licencia.
- Evaluación comparativa de eficiencia: sirve como referencia de que un modelo de 1,7B con bucle puede acercarse al rendimiento de modelos mayores en tareas de razonamiento, útil para decidir arquitecturas en despliegues con recursos limitados.

## Benchmarks y rendimiento

Resultados del protocolo `configs/eval.yaml` del paper, comparando la línea base SFT y el modelo bucleado de este repositorio con las cifras reportadas en el paper:

| Benchmark | Muestras | SFT (paper) | LoopRes (paper) | SFT (este repo) | LoopRes (este repo) |
|---|---|---|---|---|---|
| AIME 2025 | 30 × 16 | 14,6 | 27,9 | 14,4 | 29,2 |
| AIME 2026 | 30 × 16 | 11,7 | 19,4 | 12,3 | 20,8 |
| AMC 2023 | 40 × 16 | 48,6 | 64,7 | 47,5 | 62,3 |
| OlympiadBench | 675 × 1 | 40,7 | 53,8 | 40,4 | 52,7 |
| MATH-500 | 500 × 1 | 73,4 | 84,0 | 76,6 | 84,0 |
| HumanEval+ | 164 × 4 | 57,3 | 71,8 | 57,3 | 71,2 |
| MBPP+ | 378 × 2 | 56,2 | 68,9 | 54,5 | 67,2 |
| Media siete benchmarks | | 43,2 | 55,8 | 43,3 | 55,4 |

La línea base SFT reproduce el paper con +0,1 (43,3 frente a 43,2) y el modelo bucleado queda a −0,4 (55,4 frente a 55,8), recuperando el 96 % de la ganancia declarada (+12,1 de +12,6). El subconjunto de cinco benchmarks matemáticos da 49,82 frente a 49,96 del paper (−0,14). Por benchmark, el modelo bucleado queda dentro de ±2,4 del paper: el mayor déficit es AMC 2023 (−2,4) y la mayor ganancia AIME 2026 (+1,4). La mejora es uniforme: los siete benchmarks suben entre +7,4 y +14,8 puntos sobre la línea base SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16 (aproximadamente 3,4 GB) se necesitan alrededor de 4-6 GB de VRAM, a lo que hay que sumar la caché KV, que se duplica respecto al modelo base por las 56 capas de caché del bucle.
- En cuantización de 8 bits los pesos bajan a unos 1,7 GB y en 4 bits a unos 0,9 GB, aunque no se publican versiones GGUF ni cuantizadas en el repositorio.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090; para mayor throughput, A100 o H100.
- Opciones de despliegue: transformers con `from_pretrained` es la vía soportada de forma nativa; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, y la arquitectura bucleada personalizada puede requerir soporte específico.
- Latencia y throughput: no disponibles. El coste de cómputo del modelo bucleado es 2× el de un forward sin bucles, lo que duplica aproximadamente el tiempo de inferencia respecto a la línea base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 7 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopRes Qwen3-1.7B (este repo) | 1,72B | no disponible | 55,4 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base (SFT baseline) | 1,72B | no disponible | 43,3 | Apache 2.0 | Hugging Face |
| LoopRes Qwen3-0.6B (repro del mismo autor) | 0,6B | no disponible | 28,82 | no disponible | Hugging Face |
| LoopRes Qwen3.5-2B (repro del mismo autor) | ~2B | no disponible | 63,9 | no disponible | Hugging Face |

La comparación directa más relevante es con la línea base SFT del propio repositorio, que comparte datos y presupuesto y difiere solo en el bucle: la ganancia es de +12,1 puntos de media. Frente a otros modelos de tamaño similar de la familia Qwen3 no se dispone de resultados en la información proporcionada.

## Limitaciones y advertencias

- Es una reproducción no oficial: no procede de Qwen ni de los autores del paper, y no debe tratarse como un checkpoint de referencia.
- El modelo solo está entrenado y evaluado en inglés; su rendimiento en castellano u otros idiomas no está caracterizado.
- La longitud de contexto no está especificada en la información disponible; el entrenamiento usó ventanas de 16.384 tokens, pero no se confirma el contexto máximo de inferencia.
- El bucle duplica el coste de cómputo por forward y duplica la caché KV, lo que encarece el despliegue frente al modelo base.
- No se publican pesos cuantizados ni GGUF, lo que limita su uso directo en llama.cpp u Ollama.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al ser un modelo de razonamiento matemático y código, puede generar pasos plausibles pero incorrectos.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-1.7B-Base conviene verificar las condiciones del modelo base.
- El checkpoint se publicó en diciembre de 2026 y no registra descargas ni likes, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hommy98/loop-transformer-qwen3-1.7B-repro
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Código oficial: https://github.com/NUS-HPC-AI-Lab/LoopRes
- Dataset de entrenamiento: https://huggingface.co/datasets/oahzxl/LoopRes-Qwen3-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Reproducción a escala 0.6B: https://huggingface.co/hommy98/loop-transformer-qwen3-0.6B-repro
- Reproducción a escala 2B (Qwen3.5): https://huggingface.co/hommy98/loop-transformer-qwen3.5-2B-repro
