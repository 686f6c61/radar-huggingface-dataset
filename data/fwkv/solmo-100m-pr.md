# FWKV/SoLMo-100M-PR

## Resumen

SoLMo-100M-PR es un modelo de lenguaje causal (decoder-only) de aproximadamente 100 millones de parametros, desarrollado por el proyecto FWKV (FlameF0X). Su particularidad principal es que no se basa en un Transformer: carece de self-attention, de cabezas de atencion y de embeddings posicionales. En su lugar emplea bloques compuestos por un SSM (State Space Model) diagonal recurrente causal combinado con una red feed-forward SwiGLU, normalizacion RMSNorm y conexiones residuales.

El modelo es bilingue ingles-rumano, con un suplemento del 10% de codigo, y esta entrenado como modelo base (pre-training puro, sin instrucciones ni RLHF). La revision publicada es una pre-release con un presupuesto de entrenamiento objetivo de 5.000 millones de tokens, de los cuales a fecha de la evaluacion se habian procesado aproximadamente 1.620 millones (un 32%). El contexto maximo es de 1.024 tokens.

Su relevancia radica en que sirve como banco de pruebas abierto (licencia Apache-2.0) para investigacion en arquitecturas de lenguaje sin atencion, donde la memoria de inferencia no crece con la longitud de contexto al no existir KV cache. No obstante, al estar infraentrenado, sus resultados en benchmarks son propios de un modelo en fase temprana de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM diagonal recurrente causal + SwiGLU FFN, sin self-attention ni embeddings posicionales |
| Parametros totales | 99.617.792 (~100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Ingles, rumano y codigo |
| Licencia | Apache-2.0 (pesos); datos upstream con sus propios terminos |
| Formato de pesos | safetensors (tambien `model.pt` segun la model card) |

Dimensiones adicionales: 29 capas, ancho de modelo 512, ancho feed-forward 1.536, embeddings de entrada y salida atados (tied). Tokenizer: `IvmeLabs/Ivme-Conversate-v3.1-Base` extendido con tokens especiales de SoLMo. Tamano del repositorio: 4,0 GB.

## Arquitectura y entrenamiento

SoLMo sustituye la atencion por un SSM diagonal recurrente causal en el que cada canal mantiene un estado actualizado segun `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`, con una escala temporal aprendida por canal. Durante el entrenamiento se usa una formulacion exacta de convolucion via FFT de esta recurrencia; en generacion se emplea una ruta recurrente explicita paso a paso con memoria constante por token. Al ser recurrente, el modelo no tiene KV cache y su memoria de inferencia no crece con la longitud de contexto como en los modelos de atencion.

El entrenamiento es de prediccion del siguiente token (next-token prediction) con secuencia de 1.024, optimizador AdamW (beta 0,9 y 0,95), weight decay 0,10, learning rate pico de 3e-4 con warmup lineal sobre 50M tokens y decaimiento coseno hasta el 10% del pico. El batch efectivo es de aproximadamente 16.000 tokens por paso de optimizador (1 secuencia x 16 pasos de acumulacion de gradiente). Precision mixta FP16 con gradient scaler y FFT en FP32, clipping de gradiente MAI-2. Hardware objetivo: una unica NVIDIA T4 (Volta o superior). Checkpoints reanudables cada 1.000 pasos, incluyendo el estado del flujo de datos.

Los datos de preentrenamiento se transmiten directamente desde Hugging Face Datasets, equilibrados por cuota de tokens: fineweb sample-10BT (1,30B, ingles), fineweb-edu sample-10BT (0,55B, ingles), finemath-4plus (0,40B, matematicas), fineweb-2 ron_Latn (2,25B, rumano) y stackv2_edu_filtered de common-pile (0,50B, codigo). Ingles y rumano suman 2,25B tokens cada uno; el codigo es un suplemento del 10%. El filtrado incluye heuristica de longitud y calidad a nivel de caracter, manejo de HTML y correo, puntuacion educativa minima de 3 en FineWeb-Edu, licencias permisivas en codigo (MIT, Apache-2.0, BSD, ISC, 0BSD, Zlib, CC0-1.0, Unlicense) y deduplicacion exacta sobre una ventana en memoria acotada. No hay RLHF, alineacion ni entrenamiento posterior al preentrenamiento.

## Capacidades

- Generacion de texto por continuacion y completado (modelo base, no chat ni instrucciones).
- Modelado de lenguaje bilingue ingles-rumano.
- Generacion de codigo como capacidad secundaria (10% del presupuesto de datos).
- Razonamiento y matematicas basicas derivadas de FineMath, limitadas por el estado de infraentrenamiento.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin vision, audio ni modo de razonamiento extendido (thinking).
- Inferencia con memoria constante por token gracias a la naturaleza recurrente (sin KV cache).

## Casos de uso

- Investigacion en arquitecturas sin atencion: el modelo permite reproducir y estudiar el comportamiento de SSM diagonales recurrentes frente a Transformers en tareas de modelado de lenguaje, con la ventaja de no requerir KV cache.
- Experimentos de eficiencia de inferencia: al tener memoria constante por token, es adecuado para medir latencia y consumo de memoria en generacion de secuencias largas dentro del limite de 1.024 tokens.
- Fine-tuning como base bilingue ingles-rumano: al ser un modelo base Apache-2.0 de ~100M, se puede adaptar a tareas especificas de dominio en rumano o ingles con recursos modestos.
- Generacion de codigo asistida en entornos de investigacion: el 10% de datos de codigo permite experimentar con completado de codigo en un modelo pequeno, aunque sin garantias de calidad de produccion.
- Docencia y formacion: su tamano (~100M) y su arquitectura no estandar lo hacen util para explicar SSM, recurrencia y entrenamiento de modelos de lenguaje en un unico T4.
- Prototipado de pipelines de preentrenamiento: la model card documenta el flujo completo (streaming de datasets, filtrado, deduplicacion, checkpoints reanudables), lo que sirve como referencia reproducible para otros proyectos.

## Benchmarks y rendimiento

Resultados publicados tras 1.622.343.680 de 5.000.000.000 tokens (99.020 de 305.175 pasos), 0-shot, filtro none:

| Tarea | Metrica | Valor | Stderr |
|---|---|---|---|
| arc_challenge | acc | 0,1988 | ±0,0117 |
| arc_challenge | acc_norm | 0,2244 | ±0,0122 |
| arc_easy | acc | 0,3354 | ±0,0097 |
| arc_easy | acc_norm | 0,3342 | ±0,0097 |
| hellaswag | acc | 0,2664 | ±0,0044 |
| hellaswag | acc_norm | 0,2635 | ±0,0044 |
| piqa | acc | 0,5734 | ±0,0115 |
| piqa | acc_norm | 0,5724 | ±0,0115 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Los valores reflejan un modelo infraentrenado (32% del presupuesto) y deben interpretarse como referencia de una fase temprana, no como rendimiento final.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP16 para los pesos (~100M parametros x 2 bytes), mas overhead del runtime; el repositorio ocupa 4,0 GB por incluir checkpoints y otros artefactos.
- GPU recomendadas: el entrenamiento se diseno para una unica NVIDIA T4 (Volta o superior). Para inferencia, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), ya que el modelo es muy pequeno y la memoria no crece con el contexto.
- Opciones de despliegue: la model card solo documenta `transformers` (requiere `transformers==4.49.0` y la definicion de modelo del codigo de entrenamiento por usar arquitectura custom con `custom_code`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama no estan disponibles de forma directa.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma categoria (SSM sin atencion de ~100M parametros). Como referencia cualitativa, la model card aclara que SoLMo no tiene conexion con Olmo (Ai2) ni con RWKV (BlinkDL), pese a la similitud de nombres o de enfoque no-Transformer.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SoLMo-100M-PR | ~100M | 1.024 | Apache-2.0 | Hugging Face (FWKV/SoLMo-100M-PR) |
| Alternativas SSM ~100M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo infraentrenado: solo se han procesado ~1.620M de los 5.000M tokens objetivo; la model card advierte explicitamente de que puede comportarse mal y de que los pesos finales se publicaran al terminar el entrenamiento.
- Sin alineacion: no hay RLHF, DPO ni ajuste de instrucciones, por lo que puede generar texto danino y no debe usarse como asistente de chat sin fine-tuning y evaluacion de seguridad.
- Riesgo de alucinacion alto: al ser un modelo base pequeno y parcialmente entrenado, no es fiable para respuesta factual sin verificacion.
- Contexto limitado a 1.024 tokens, lo que restringe tareas que requieran ventanas largas.
- Cobertura idiomatica limitada a ingles y rumano (mas codigo); no hay soporte documentado de castellano ni de otros idiomas.
- Arquitectura custom: la carga requiere la definicion de modelo del codigo de entrenamiento y una version concreta de transformers (4.49.0), lo que complica la integracion en stacks estandar.
- Licencia de datos: aunque los pesos son Apache-2.0, los datasets upstream (FineWeb, FineMath, Common Crawl, Stack v2) tienen terminos propios (ODC-By-1.0 a nivel de dataset, pero con derechos de registro upstream); la metadata de licencia del codigo puede ser inexacta. Revisar antes de redistribuir o usar comercialmente.
- No apto para decisiones criticas o de alto riesgo.
- Sin soporte documentado de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-PR
- Perfil del proyecto FWKV: https://huggingface.co/FWKV
- Perfil de FlameF0X: https://huggingface.co/FlameF0X
- Tokenizer: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Paper referenciado (arxiv:2111.00396): https://arxiv.org/abs/2111.00396
- Paper referenciado (arxiv:2203.14343): https://arxiv.org/abs/2203.14343
