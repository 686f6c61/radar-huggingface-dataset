# j0no12/Nero-XS-1.1

## Resumen

Nero-XS-1.1 es un modelo de lenguaje causal de tipo "small language model" desarrollado por el usuario j0no12 (con identificador de autor nerology en la model card) y entrenado desde cero en PyTorch/XLA sobre TPU v5e-8. Con apenas 2.993.152 parámetros almacenados, emplea una arquitectura de transformer recurrente con atención de consultas agrupadas (GQA) y una modificación denominada XSA (value-subtraction tras la atención causal), lo que reduce el número de bloques físicos reutilizándolos en dos pasadas recurrentes.

El modelo se presenta como un checkpoint de recuperación ("recovery") de la versión Nero-XS-2, tras eliminar un módulo de memoria hasheada EngramLite y ampliar las capas FFN. Está entrenado exclusivamente en inglés sobre un corpus de aproximadamente 495 millones de tokens únicos muestreados repetidamente hasta superar los 27.500 millones de tokens de exposición total. Su relevancia radica en ser un experimento reproducible de arquitecturas recurrentes de muy bajo coste computacional, útil para investigar eficiencia en modelos de juguete y protocolos de recuperación de checkpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal recurrente (`NeroXSAForCausalLM`) con GQA y XSA |
| Parámetros totales | 2.993.152 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con secuencia de 256 tokens) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch / safetensors |

## Arquitectura y entrenamiento

El modelo usa una topología recurrente con 10 bloques físicos que se ejecutan como 14 bloques efectivos: un bloque de preludio, 4 bloques intermedios compartidos en 2 pasadas y 5 bloques de coda. La anchura residual es de 128, con atención de 4 cabezas de consulta y 2 cabezas clave/valor (GQA) de dimensión 32 por cabeza. La modificación XSA resta, tras la atención causal, la componente de la salida de cada cabeza alineada con el vector de valor del token actual. La normalización emplea RMSNorm por cabeza en Q/K con RoPE (base 20.000), y las pasadas recurrentes se condicionan mediante embeddings aprendidos y puertas ("gates") por canal. El MLP es denso con compuertas y anchura 582, y el vocabulario es un BPE a nivel de byte de 2.048 tokens con tabla de embeddings compartida entre entrada y salida.

El entrenamiento se realizó en dos fases. La pretensión original de Nero-XS-2 consumió 25.000.148.992 tokens con secuencia de 256 y batch global de 2.048 secuencias (524.288 tokens por paso de optimizador), preservando estado de AdamW, planificador, sampler y RNG entre sesiones de TPU. Posteriormente, en la fase de recuperación ("Engram-anneal recovery"), se conservaron 84 tensores compatibles, se expandieron 30 tensores FFN de anchura 531 a 582 (inicializando aleatoriamente solo 51 canales nuevos) y se congeló y aneó a cero el módulo EngramLite durante 1.500.037.632 tokens, continuando después 2.500.329.472 tokens más sin Engram. La exposición total registrada es de 27.500.478.464 tokens, con un rendimiento de recuperación de 493.879 tokens/s en TPU v5e-8. El corpus preparado contiene 495.134.047 tokens únicos, con mezcla de FinePhrase (45%), FineMath 4+ (30%) y CoRNStack positive Python (15%, datos parcialmente truncados en la información disponible).

## Capacidades

- Generación de texto autoregresiva en inglés con vocabulario BPE de 2.048 tokens.
- Evaluación de modelos de lenguaje por probabilidad de continuación (zero-shot multiple-choice).
- Razonamiento básico y tareas de sentido común a escala de juguete (HellaSwag, PIQA, ARC).
- Aritmética elemental evaluada mediante ArithMark-3.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Investigación académica sobre arquitecturas recurrentes: el modelo permite reproducir experimentos de compartición de bloques y pasadas recurrentes con un coste de entrenamiento mínimo, ya que el código completo está incluido en `modeling_nero_xs_2.py`.
- Estudio de protocolos de recuperación de checkpoints: la fase de anealing de EngramLite y expansión de FFN sirve como caso práctico para investigar cómo modificar grafos entrenados sin reiniciar desde cero.
- Evaluación de técnicas de atención eficiente: la modificación XSA (value-subtraction) puede compararse frente a atención estándar en entornos controlados de bajo presupuesto.
- Prototipado de pipelines de evaluación `lm-eval`: el modelo se ha evaluado con `lm-eval` 0.4.12 usando `acc_norm` y splits completos, por lo que sirve como banco de pruebas para validar configuraciones de evaluación zero-shot.
- Docencia y formación en entrenamiento desde cero: el código y los hiperparámetros completos (batch, secuencia, estado de optimizador) permiten ilustrar el ciclo completo de entrenamiento en TPU.
- Generación de texto de juguete para pruebas de integración: con 3 millones de parámetros cabe en CPU y permite validar tuberías de inferencia PyTorch sin recursos GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot normalized accuracy, splits completos, `lm-eval` 0.4.12 para HellaSwag, ARC y PIQA; protocolo oficial de continuación con tokenización independiente para ArithMark-3):

| Benchmark | Ejemplos | Nero XS 1.1 | Nero XS (referencia del autor) |
|---|---:|---:|---:|
| HellaSwag | 10.042 | 28,17% | 27,38% |
| ARC-Easy | 2.376 | 30,64% | 30,98% |
| ARC-Challenge | 1.172 | 22,10% | 20,73% |
| PIQA | 1.838 | 52,99% | 53,86% |
| ArithMark-3 | 1.000 | 32,40% | 32,10% |
| Media no ponderada | — | 33,26% | 33,01% |

El autor advierte que estos resultados no sitúan al modelo como top-3 ni estado del arte, y que la NLL en el conjunto de desarrollo congelado empeoró durante la recuperación (de 2,4375 a 2,65625) aunque las puntuaciones públicas de opción múltiple mejorasen, por lo que las ganancias deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (2,99 millones de parámetros en float32 ≈ 12 MB de pesos, más buffers de activación y tokenizador); no se han publicado mediciones de consumo.
- GPU recomendadas: no se documentan; el modelo se ha entrenado en TPU v5e-8 y la guía de inicio rápido usa `device="cpu"`.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la model card solo documenta inferencia directa con PyTorch (`load_model` y `generate` desde `modeling_nero_xs_2.py`); no es un checkpoint compatible con `AutoModelForCausalLM` de Transformers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registró un rendimiento de recuperación de 493.879 tokens/s en TPU v5e-8.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la información disponible. La única referencia del autor es el checkpoint original Nero XS, incluido en la tabla de benchmarks anterior. Otros modelos de la misma categoría (SLM de menos de 10 millones de parámetros) no se mencionan en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nero-XS-1.1 | 2.993.152 | No disponible (entrenado a 256) | CC-BY-4.0 | Hugging Face (j0no12/Nero-XS-1.1) |
| Nero XS (versión previa) | No disponible | No disponible | No disponible | Referenciado por el autor |
| Otros SLM comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento en inglés sobre FinePhrase, FineMath y CoRNStack puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: alto en términos relativos por el tamaño extremadamente reducido (3 millones de parámetros) y el vocabulario de solo 2.048 tokens; los benchmarks muestran precisiones cercanas al azar en varias tareas.
- Limitaciones de contexto e idioma: solo inglés y secuencia de entrenamiento de 256 tokens; no se especifica ventana de contexto efectiva en inferencia.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar obligaciones de atribución en productos derivados.
- Caveat de producción: la NLL en desarrollo empeoró tras la recuperación (2,4375 → 2,65625) pese a mejorar cuatro de cinco tareas públicas, lo que sugiere que las ganancias pueden ser artefactos del protocolo de evaluación; el autor recomienda interpretarlas con cautela.
- Compatibilidad: no es un checkpoint estándar de Transformers (`AutoModelForCausalLM`); requiere cargar el código personalizado incluido en el repositorio.
- Estado del proyecto: 55 descargas y 0 "likes" en el momento de la consulta; el repositorio tiene un tamaño declarado de 0.0 GB y la model card menciona un identificador distinto (`nerology/Nero-XS-2`) en el ejemplo de inicio rápido, lo que puede indicar desalineación entre la documentación y el artefacto publicado.

## Enlaces

- Hugging Face: https://huggingface.co/j0no12/Nero-XS-1.1
- Dataset FinePhrase: https://huggingface.co/datasets/HuggingFaceFW/finephrase
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset ArithMark-3: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Repositorio referenciado en la model card (identificador distinto): https://huggingface.co/nerology/Nero-XS-2
