# McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r512-c512

## Resumen

EchoMoE-Qwen3-30B-A3B-s4-r512-c512 es un checkpoint de investigación desarrollado por McGill-NLP que aplica la técnica EchoMoE sobre el modelo Qwen3-30B-A3B. EchoMoE es un método de retroadaptación (retrofit) que modifica un modelo de mezcla de expertos (MoE) preentrenado para que comunique menos información bajo paralelismo de expertos: en lugar de transmitir cada estado oculto completo entre nodos, envía una diferencia comprimida respecto a un estado de referencia que se refresca cada pocas capas. Esta variante concreta usa una referencia cada 4 capas (12 de 48), un código de dispatch de 512 dimensiones y un código de combine de 512 dimensiones.

El modelo parte de Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, tamaño oculto 2.048) y se destila desde un profesor ajustado con datos de instrucciones Dolci. El resultado es un modelo de 26.996.398.080 parámetros reales en safetensors que mantiene la arquitectura MoE de Qwen3 pero con un mecanismo de comunicación comprimida entre expertos.

Su relevancia es fundamentalmente sistémica: según la model card, reduce un 64% los bytes transmitidos entre nodos y mejora el throughput un 28,7% en paralelismo de expertos 32 sobre 4 nodos, a costa de una pérdida media de 6,4 puntos en 18 benchmarks respecto al profesor sin comprimir. Es, por tanto, una pieza orientada a investigación en sistemas distribuidos de inferencia más que a despliegue de producto final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con retrofit EchoMoE |
| Parámetros totales | 26.996.398.080 |
| Parámetros activos | 8 de 128 expertos por token (no se especifica el conteo exacto de parámetros activos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | bf16 (entrenamiento y pesos publicados); FP8 para dispatch/combine en la variante de evaluación; no se listan GGUF ni otras |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con remote code para transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Qwen3-30B-A3B: 48 capas, 128 expertos con 8 activos por token y tamaño oculto de 2.048. Sobre ella se aplica EchoMoE, que introduce un estado de referencia que se refresca cada 4 capas (12 referencias en total). En lugar de enviar el estado oculto completo en las operaciones de dispatch y combine del paralelismo de expertos, se envía una diferencia comprimida codificada en 512 dimensiones para dispatch y 512 para combine. Esto reduce el tráfico entre nodos manteniendo la estructura de cómputo del MoE.

El entrenamiento es una destilación desde el profesor McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher (el base ajustado con datos de instrucciones Dolci) sobre 4.300 millones de tokens, con todos los pesos entrenados. Los datasets citados son allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. La evaluación de precisión usa vLLM 0.21 con el plugin EchoMoE; los resultados de throughput usan el runtime de paralelismo de expertos del repositorio sobre vLLM 0.29 con DeepEP. La carga en transformers 5.8.1 requiere el código remoto del repositorio.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat de Qwen3.
- Razonamiento y conocimiento general, aunque con degradación medible respecto al profesor.
- Matemáticas y generación de código, también con pérdida de precisión respecto al profesor.
- Seguimiento de instrucciones (instruction following).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes ni de razonamiento multi-paso más allá de la generación estándar.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta modo thinking explícito; las recomendaciones de generación usan los valores no-thinking de Qwen3.
- No se documenta visión ni audio.

## Casos de uso

- Investigación en sistemas distribuidos de inferencia: el modelo sirve para medir el compromiso entre reducción de tráfico entre nodos y pérdida de precisión en despliegues con paralelismo de expertos, usando el runtime del repositorio sobre vLLM.
- Despliegue con enlaces de red lentos: en configuraciones RDMA con enlace 2,5 veces más lento, el throughput mejora un 52,2% en BF16; en TCP con 8 peticiones por GPU la mejora llega al 110,4%, lo que lo hace útil en clústeres con interconexión limitada.
- Evaluación comparativa de técnicas de compresión de comunicación: al estar publicado junto a su profesor y a una colección de variantes, permite reproducir experimentos de ablación sobre el intervalo de referencia y la dimensionalidad de los códigos.
- Generación de texto en inglés para tareas de conocimiento general: adecuado cuando se prioriza el throughput distribuido sobre la precisión máxima, aceptando la pérdida media de 6,4 puntos.
- Prototipado de asistentes conversacionales en inglés con contexto de hasta 32.768 tokens, siempre que la degradación en instrucciones (3,1 puntos) sea tolerable.
- Docencia y reproducción académica: el checkpoint carga en un solo GPU de 80 GB en bf16 mediante transformers con código remoto, lo que facilita experimentos sin clúster multi-nodo.

## Benchmarks y rendimiento

Precisión media (%) sobre 18 benchmarks por dominio, con la variación respecto al profesor entre paréntesis:

| Dominio | Profesor | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 70,0 (−7,6) | 70,2 (−7,4) |
| Matemáticas | 50,7 | 45,6 (−5,1) | 45,9 (−4,8) |
| Código | 59,2 | 53,4 (−5,8) | 53,0 (−6,2) |
| Seguimiento de instrucciones | 55,6 | 52,5 (−3,1) | 53,4 (−2,2) |
| **Media** | **66,9** | **60,5 (−6,4)** | **60,8 (−6,1)** |

Throughput respecto al profesor, ambos con vLLM 0.29 y DeepEP en paralelismo de expertos 32 sobre 4 nodos de 8 H100:

| Carga (entrada → salida) | Red | Peticiones por GPU | Ganancia BF16 | Ganancia FP8 |
|---|---|---|---|---|
| 128 → 1.024 | RDMA | 512 | +15,1% | +16,7% |
| 1.024 → 128 | RDMA | 512 | +33,3% | +23,1% |
| 4.096 → 256 | RDMA | 128 | +28,7% | +18,7% |
| 16.384 → 512 | RDMA | 32 | +19,4% | +11,5% |
| 4.096 → 256 | RDMA, enlace 2× más lento | 128 | +27,6% | +22,9% |
| 4.096 → 256 | RDMA, enlace 2,5× más lento | 128 | +52,2% | +32,8% |
| 4.096 → 256 | TCP | 8 | +110,4% | +128,0% |

La ganancia se reduce con lotes pequeños, hasta −4,9% para 128 → 1.024 tokens con 8 peticiones por GPU. No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K) en la información disponible; solo los agregados por dominio.

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 caben en un solo GPU de 80 GB según la model card.
- GPU recomendadas: H100 de 80 GB para el despliegue multi-nodo con paralelismo de expertos; un solo GPU de 80 GB (A100 80 GB o H100) para carga en transformers.
- No se documenta que quepa en GPU de consumo (RTX 4090 de 24 GB) en bf16; no hay cuantizaciones GGUF publicadas.
- Despliegue: vLLM 0.21 con el plugin EchoMoE (precisión) y vLLM 0.29 con DeepEP (throughput multi-nodo); transformers 5.8.1 con código remoto para un solo nodo. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ganancia de hasta +28,7% en RDMA y +110,4% en TCP respecto al profesor en las cargas medidas; no se publican valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (18 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-s4-r512-c512 | 26.996.398.080 | 32.768 | 60,5 | apache-2.0 | Hugging Face |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | no disponible | no disponible | 66,9 | no disponible | Hugging Face (McGill-NLP) |
| Qwen3-30B-A3B-Base | 30B (aproximado, según nombre) | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (Qwen) |

La comparación directa más significativa es con su propio profesor, que rinde 6,4 puntos más de media pero no incorpora la compresión de comunicación. No se dispone de datos de benchmarks de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión consistente: 6,4 puntos de media sobre 18 benchmarks respecto al profesor, con el mayor deterioro en conocimiento y razonamiento (−7,6).
- La ganancia de throughput puede volverse negativa en lotes pequeños (−4,9% con 8 peticiones por GPU en la carga 128 → 1.024).
- Solo soporta inglés según la model card.
- Requiere código remoto (trust_remote_code) y versiones específicas de vLLM y transformers; no es un checkpoint plug-and-play en stacks estándar.
- El arranque en vLLM requiere limitar max-num-seqs a 256 para evitar que la captura de grafos CUDA supere el tiempo de espera del servidor (600 s).
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- Licencia apache-2.0 permite uso comercial, pero la naturaleza de investigación y la degradación de precisión desaconsejan producción sin evaluación propia.
- La evaluación de precisión usa una versión distinta de vLLM (0.21) que la de throughput (0.29), lo que complica la reproducibilidad conjunta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r512-c512
- Paper: https://arxiv.org/abs/2611.22215
- Código: https://github.com/McGill-NLP/EchoMoE
- Página del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Colección EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo profesor: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
