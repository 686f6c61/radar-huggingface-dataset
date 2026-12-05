# McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r512-c1024

## Resumen

EchoMoE-Qwen3-30B-A3B-s4-r512-c1024 es un checkpoint de investigación desarrollado por McGill-NLP que aplica la técnica EchoMoE sobre Qwen3-30B-A3B. El objetivo no es mejorar la calidad del modelo, sino reducir el tráfico de red en despliegues con paralelismo de expertos (expert parallelism). En lugar de transmitir cada estado oculto completo entre nodos, el modelo envía una diferencia comprimida respecto a un estado de referencia que se refresca cada pocos bloques.

La configuración concreta de este checkpoint usa una referencia cada 4 capas (12 de 48), un código de dispatch de 512 dimensiones y un código de combine de 1024 dimensiones. Según el autor, esto reduce un 52% los bytes transmitidos entre nodos y mejora el throughput un 16,9% en expert parallel 32 sobre 4 nodos, a cambio de una pérdida media de 3,1 puntos sobre 18 benchmarks respecto al profesor sin comprimir.

El modelo parte de Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, hidden size 2048) y se destila desde un profesor ajustado con Dolci. Es relevante para equipos que sirven modelos MoE grandes en clústeres multi-nodo con enlaces limitados, donde el cuello de botella es la comunicación all-to-all y no el cómputo. La ventana de contexto es de 32.768 tokens y los pesos están en bf16 bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con capas EchoMoE de compresión de estados ocultos |
| Parametros totales | 29.462.648.832 (~29,5B) |
| Parametros activos | 8 de 128 expertos por token (no se publica el recuento exacto de activos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 nativo; se reporta además un modo "EchoMoE + FP8" para dispatch y combine (no se listan GGUF ni AWQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con remote code para transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-30B-A3B: 48 capas, 128 expertos con 8 activos por token y un tamaño oculto de 2.048. Sobre esa base, EchoMoE introduce un mecanismo de compresión de la comunicación entre expertos: en lugar de enviar el estado oculto completo en el all-to-all, se envía una diferencia respecto a un estado de referencia que se refresca cada 4 capas. El dispatch se codifica en 512 dimensiones y el combine en 1024 dimensiones, lo que reduce el volumen de datos intercambiados entre GPUs.

El entrenamiento es una destilación desde el profesor McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher (a su vez un fine-tuning de Qwen3-30B-A3B-Base sobre Dolci-Instruct-SFT) usando 4,3B tokens, con todos los pesos entrenados. Los datos declarados incluyen allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. La innovación principal es de sistema más que de modelado: el checkpoint está pensado para ejecutarse con el runtime de paralelismo de expertos del repositorio sobre vLLM 0.29 con DeepEP, y también carga en transformers 5.8.1 mediante código remoto en PyTorch plano sin paralelismo de expertos.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Qwen3.
- Razonamiento y conocimiento general, con una caída media de 3,3 puntos en el dominio de conocimiento y razonamiento respecto al profesor.
- Matemáticas: capacidad preservada parcialmente (47,8 frente a 50,7 del profesor).
- Generación de código: 55,2 frente a 59,2 del profesor en el agregado de código.
- Seguimiento de instrucciones: 53,5 frente a 55,6 del profesor.
- Modo no-thinking recomendado para chat (temperature 0.7, top_p 0.8, top_k 20, presence penalty 1.5 en vLLM); las tareas few-shot usan decodificación greedy.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Servicio de inferencia MoE multi-nodo con enlaces limitados: el modelo está diseñado para reducir el tráfico all-to-all, por lo que encaja en clústeres donde el ancho de banda entre nodos es el cuello de botella y no la GPU.
- Despliegue con expert parallel 32 sobre 4 nodos de 8 H100: es el escenario medido por el autor, con hasta un 16,9% más de throughput en la carga 4.096 → 256 tokens.
- Entornos con red TCP en lugar de RDMA: la ganancia reportada llega al 83% en BF16 y al 114,3% en FP8, lo que lo hace atractivo para infraestructuras menos especializadas.
- Investigación sobre compresión de comunicación en MoE: sirve como referencia reproducible para comparar técnicas de reducción de bytes en all-to-all con el profesor sin comprimir.
- Prototipado en una sola GPU de 80 GB: los pesos bf16 caben en una A100/H100 de 80 GB vía transformers con código remoto, útil para evaluación y pruebas de calidad.
- Chat de propósito general en inglés donde una pérdida de 2-4 puntos frente a Qwen3-30B-A3B SFT sea aceptable a cambio de eficiencia de red.
- Evaluación comparativa de trade-offs precisión/comunicación: permite medir el coste en calidad de distintas configuraciones de referencia y dimensionalidad de códigos.

## Benchmarks y rendimiento

Precisión media (%) sobre 18 benchmarks por dominio, con la variación respecto al profesor entre paréntesis:

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 74,3 (−3,3) | 74,1 (−3,5) |
| Matemáticas | 50,7 | 47,8 (−2,9) | 47,9 (−2,8) |
| Código | 59,2 | 55,2 (−4,0) | 55,0 (−4,2) |
| Seguimiento de instrucciones | 55,6 | 53,5 (−2,1) | 53,9 (−1,7) |
| **Media** | **66,9** | **63,8 (−3,1)** | **63,6 (−3,3)** |

Throughput relativo al profesor, ambos con vLLM 0.29 y DeepEP, expert parallel 32 sobre 4 nodos de 8 H100:

| Carga (entrada → salida) | Red | Peticiones por GPU | Ganancia BF16 | Ganancia FP8 |
|---|---|---|---|---|
| 128 → 1.024 | RDMA | 512 | +5,4% | +6,3% |
| 1.024 → 128 | RDMA | 512 | +19,2% | +8,3% |
| 4.096 → 256 | RDMA | 128 | +16,9% | +7,1% |
| 16.384 → 512 | RDMA | 32 | +11,6% | +4,4% |
| 4.096 → 256 | RDMA, enlace 2× más lento | 128 | +17,1% | +8,6% |
| 4.096 → 256 | RDMA, enlace 2,5× más lento | 128 | +33,0% | +19,7% |
| 4.096 → 256 | TCP | 8 | +83,0% | +114,3% |

La ganancia se reduce con lotes pequeños, hasta +1,3% en 4.096 → 256 con 8 peticiones por GPU.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 59 GB de pesos, por lo que cabe en una GPU de 80 GB (A100 80GB, H100 80GB) con transformers y código remoto.
- No se documentan cuantizaciones GGUF, AWQ ni GPTQ; el despliegue previsto es bf16 o FP8 para dispatch/combine.
- GPU recomendadas: H100 para el escenario multi-nodo medido (4 nodos de 8 H100); A100 80GB para prototipado en una sola GPU.
- No se indica compatibilidad con GPU de consumo (RTX 4090 de 24 GB no puede alojar los pesos bf16 sin cuantización, que no está publicada).
- Despliegue: vLLM 0.21 con el plugin EchoMoE para precisión; vLLM 0.29 con DeepEP para throughput multi-nodo; transformers 5.8.1 con remote code.
- Arranque en vLLM: usar `--max-num-seqs 256` para evitar que la captura de CUDA graphs supere el tiempo de espera de 600 segundos del servidor de API.
- Throughput: ganancias de hasta +16,9% en RDMA y +83% en TCP frente al profesor; no se publican cifras absolutas de tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (media 18 bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-s4-r512-c1024 | ~29,5B totales, 8/128 activos | 32.768 | 63,8 | Apache 2.0 | Hugging Face, requiere plugin |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher (profesor) | ~29,5B totales, 8/128 activos | 32.768 | 66,9 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Base | ~29,5B totales, 8/128 activos | 32.768 | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con otros modelos MoE de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: 3,1 puntos de media sobre 18 benchmarks respecto al profesor, con el mayor deterioro en código (−4,0).
- Solo inglés declarado; no se garantiza comportamiento multilingüe.
- Ventana de contexto de 32.768 tokens, inferior a la de muchos modelos actuales de su categoría.
- Requiere código remoto (`trust_remote_code=True`) y, para el modo de alto rendimiento, el plugin y runtime propios del repositorio; no es un checkpoint plug-and-play en vLLM estándar.
- El arranque en vLLM puede ser lento por la captura de CUDA graphs; hay que limitar `--max-num-seqs`.
- Las ganancias de throughput dependen fuertemente del tamaño de lote, del tipo de red y del número de peticiones por GPU; en lotes pequeños la mejora es marginal (+1,3%).
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación; al ser un modelo destilado con pérdida de calidad, el riesgo de alucinación puede ser superior al del profesor.
- Licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías ni soporte; es un artefacto de investigación con 398 descargas y 0 likes en el momento de la consulta.
- No se publican cuantizaciones de bajo bit, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r512-c1024
- Profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Paper: https://arxiv.org/abs/2611.22215
- Código: https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Resultados de throughput: https://github.com/McGill-NLP/EchoMoE/blob/main/results/throughput/throughput.csv
