# McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r768-c768

## Resumen

EchoMoE-Qwen3-30B-A3B-plain-r768-c768 es un checkpoint de investigación desarrollado por el grupo McGill-NLP que aplica la técnica EchoMoE sobre el modelo Qwen3-30B-A3B. EchoMoE es un método de compresión de activaciones diseñado para reducir el tráfico de comunicación en entornos de paralelismo de expertos (expert parallelism). En lugar de transmitir cada estado oculto completo entre nodos, el modelo envía una representación comprimida de 768 dimensiones, lo que se traduce en una reducción del 63 % de los bytes transmitidos entre nodos.

Este checkpoint concreto es la variante de compresión simple (plain) sin estado de referencia: envía un código de despacho de 768 dimensiones y un código de combinación de 768 dimensiones. El modelo se destila a partir de un profesor (Qwen3-30B-A3B-SFT-EchoMoE-teacher) sobre 4.3B tokens y entrena todos sus pesos. El resultado es un modelo con 12.563.724.288 parámetros almacenados, arquitectura MoE con 48 capas, 128 expertos (8 activos) y un tamaño de hidden de 2.048, con una ventana de contexto de 32.768 tokens.

La relevancia de este checkpoint es fundamentalmente metodológica: demuestra el compromiso entre eficiencia de comunicación y calidad. Frente al profesor sin comprimir, pierde 8.9 puntos de media en 18 benchmarks, lo que lo convierte en una pieza de referencia para investigar técnicas de compresión de activaciones en despliegues distribuidos de modelos MoE, más que en un modelo listo para producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con compresión de activaciones EchoMoE |
| Parámetros totales | 12.563.724.288 |
| Parámetros activos | 8 de 128 expertos por token (no se especifica el recuento exacto de parámetros activos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | bf16 (pesos); FP8 para los códigos de despacho y combinación (variante reportada) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con remote code de transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Base, un transformer MoE de 48 capas con 128 expertos (8 activos por token) y hidden size de 2.048. Sobre esa base, McGill-NLP aplica la técnica EchoMoE, que modifica el mecanismo de comunicación entre expertos en paralelismo de expertos: en lugar de enviar el estado oculto completo, se envía un código comprimido de 768 dimensiones. Esta variante "plain" no utiliza estado de referencia (a diferencia de otras variantes del proyecto que envían diferencias respecto a un estado de referencia refrescado cada pocas capas) y añade además un código de combinación de 768 dimensiones.

El entrenamiento consiste en una destilación desde el profesor Qwen3-30B-A3B-SFT-EchoMoE-teacher (el modelo base afinado sobre datos de instrucción Dolci) sobre 4.3B tokens, entrenando todos los pesos. Los datasets empleados son allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. La innovación técnica principal es la reducción del 63 % de bytes inter-nodo en entornos de expert parallelism, a costa de una pérdida de calidad medible.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y conocimiento general (con degradación respecto al profesor).
- Razonamiento matemático y resolución de problemas.
- Generación de código.
- Seguimiento de instrucciones.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso ni modo thinking en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación en eficiencia de comunicación distribuida: el checkpoint sirve como referencia para medir el impacto de la compresión de activaciones en la calidad de un MoE, comparando directamente contra el profesor sin comprimir.
- Despliegue en clústeres con ancho de banda limitado: al reducir un 63 % los bytes inter-nodo, permite servir un MoE de 128 expertos en nodos con interconnect menos capaz, aceptando la pérdida de calidad asociada.
- Evaluación de técnicas de compresión de activaciones: útil para reproducir los resultados del paper y comparar variantes (plain frente a variantes con referencia, FP8 frente a bf16).
- Experimentos de destilación de MoE: el pipeline de destilación desde un profesor SFT sobre 4.3B tokens puede reutilizarse para estudiar cómo se transfiere el conocimiento en arquitecturas con expertos.
- Benchmarking de infraestructura: sirve para validar configuraciones de vLLM con expert parallelism, backend all2all allgather_reducescatter y FlashInfer en un nodo de 8 GPUs.
- Prototipado de asistentes conversacionales en inglés: con 32.768 tokens de contexto, puede gestionar conversaciones multi-turno, aunque su calidad degradada lo hace adecuado solo para entornos de investigación y no para producción con requisitos estrictos.

## Benchmarks y rendimiento

Promedio de acierto (%) sobre 18 benchmarks por dominio, con la variación respecto al profesor entre paréntesis:

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77.6 | 66.2 (−11.4) | 66.1 (−11.5) |
| Matemáticas | 50.7 | 44.3 (−6.4) | 44.5 (−6.2) |
| Código | 59.2 | 52.8 (−6.4) | 53.3 (−5.9) |
| Seguimiento de instrucciones | 55.6 | 51.8 (−3.8) | 50.8 (−4.8) |
| **Media** | **66.9** | **58.0 (−8.9)** | **57.9 (−9.0)** |

No se han publicado resultados desglosados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: los pesos bf16 caben en una única GPU de 80 GB (según la model card).
- GPU recomendadas: A100 80 GB o H100 80 GB para la carga en transformers; un nodo de 8 GPUs para el despliegue con expert parallelism en vLLM.
- No se documenta que quepa en GPU de consumo (RTX 4090 de 24 GB) en bf16; requeriría cuantización no documentada.
- Opciones de despliegue: vLLM 0.21 con el plugin EchoMoE (recomendado para expert parallelism) y transformers 5.8.1 mediante remote code (sin expert parallelism, PyTorch puro).
- Configuración de vLLM sugerida: `--data-parallel-size 8 --enable-expert-parallel --all2all-backend allgather_reducescatter --attention-backend FLASHINFER --max-num-seqs 256`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (media 18 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-plain-r768-c768 | 12.56B (MoE, 8/128 activos) | 32.768 | 58.0 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | 30B (MoE) | 32.768 | 66.9 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Base | 30B (MoE) | 32.768 | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor y al modelo base del mismo linaje; no se dispone de datos de benchmarks frente a otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad significativa: 8.9 puntos de media frente al profesor, con la mayor caída en conocimiento y razonamiento (−11.4).
- Solo soporta inglés según la model card; no se documentan otros idiomas.
- Modelo de investigación: no está pensado como modelo de producción generalista.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la degradación de conocimiento.
- No se documentan sesgos específicos; al derivar de Qwen3 y Dolci, hereda los sesgos de esos datos.
- Licencia Apache 2.0 permite uso comercial, pero la calidad degradada y el carácter experimental desaconsejan su uso en producción sin evaluación previa.
- Requiere el plugin EchoMoE y versiones específicas de vLLM (0.21) o transformers (5.8.1) con remote code; no funciona con herramientas estándar sin ese soporte.
- El arranque en vLLM requiere limitar `--max-num-seqs` a 256 para evitar tiempos de captura de CUDA graph que superen el timeout del servidor.
- No se documentan capacidades de tool calling, agentes ni modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-plain-r768-c768
- Paper: https://arxiv.org/abs/2611.22215
- Código: https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
