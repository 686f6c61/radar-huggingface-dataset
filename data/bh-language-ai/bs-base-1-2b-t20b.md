# BH-Language-AI/bs-base-1.2b-t20b

## Resumen

bs-base-1.2b-t20b es un modelo de lenguaje de tipo base (sin ajuste por instrucciones) desarrollado por BH-Language-AI, entrenado desde cero sobre un corpus de 20.000 millones de tokens con predominio del serbocroata en variante ekavica. Se trata de un transformer decoder-only de 1.384.987.392 parámetros totales (1,234B según la model card, 1,083B excluyendo embeddings), con 17 capas, dimensión de modelo 2304, 18 cabezas de atención, feed-forward de 6144 y longitud de secuencia de 1024 tokens. Emplea embeddings atados y un tokenizador ByteLevel BPE propio de 65.536 entradas (bs-65k).

El modelo no es compatible con la librería Transformers: implementa una arquitectura personalizada en `modeling_bs.py` y debe cargarse mediante `load_model.py`, no con `AutoModel`. Esta circunstancia limita su integración con el ecosistema estándar (vLLM, TGI, llama.cpp) y lo orienta a experimentación e investigación más que a despliegue en producción.

Su relevancia es acotada pero concreta: es uno de los pocos intentos documentados de entrenar un modelo base desde cero para el espacio lingüístico bosnio/serbocroata, con métricas publicadas en un benchmark propio (BosnianBench v3, 2.704 ítems) y con una advertencia explícita del autor sobre el desequilibrio dialectal del corpus (93 % ekavica, ratio ijekavica/ekavica de 0,14 medido sobre 20.000 párrafos). El modelo no sigue instrucciones: obtiene 3,89 de puntuación global sin SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizada (`modeling_bs.py`), 17 capas, d_model 2304, 18 cabezas, FF 6144, embeddings atados |
| Parametros totales | 1.384.987.392 (1,234B según model card; 1,083B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bosnio (bs); el corpus es 93 % ekavica, por lo que el dominio real se inclina hacia el serbio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 17 capas con dimensión 2304, 18 cabezas de atención, feed-forward de 6144 y embeddings atados, con una ventana de secuencia de 1024 tokens. No emplea mezcla de expertos ni mecanismos híbridos SSM: es un transformer denso convencional, pero con una implementación propia que no sigue la interfaz de Transformers, lo que exige el cargador específico `load_model.py`. El tokenizador es un ByteLevel BPE entrenado para el modelo con 65.536 entradas (bs-65k).

El preentrenamiento se realizó sobre 20.000 millones de tokens durante 305.175 pasos, con un coste de 97,9 horas en 8 GPU NVIDIA L40S, alcanzando un `val_bpb` final de 0,9323. No se aplicó SFT ni RLHF/DPO: el modelo es estrictamente base. La model card documenta que el corpus es un 93 % ekavica, con un ratio ijekavica/ekavica de 0,14 medido sobre 20.000 párrafos, lo que explica el bajo rendimiento en la tarea `ijekavica` del benchmark y que el modelo se exprese mejor en serbio que en bosnio estándar.

## Capacidades

- Generación de texto autoregresiva en serbocroata, con sesgo hacia la variante ekavica.
- Modelado de lenguaje base: continuación de texto y predicción de siguiente token; no sigue instrucciones.
- Clasificación de texto limitada: 14,0 en la tarea `classification` de BosnianBench v3, por debajo de un clasificador trivial.
- Conocimiento de temas restringido: 0,0 en `topic_sib200`, lo que indica incapacidad de asociar texto con categorías temáticas del corpus SIB-200.
- Diacríticos: 0,3 en la tarea `diacritics`, prácticamente nulo.
- Comprensión lectora: 0,2 en `reading`, sin capacidad útil para preguntas sobre pasajes.
- Tool calling / function calling: no soportado de forma nativa; el 0,0 en `tool_call` del modelo base confirma que la capacidad solo aparece tras SFT específico.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no disponibles más allá del serbocroata.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en lingüística computacional del serbocroata: sirve como punto de partida reproducible para estudiar el efecto del desequilibrio dialectal (ekavica frente a ijekavica) en modelos entrenados desde cero, dado que el autor publica el ratio medido y las predicciones por ítem.
- Base para SFT supervisado: el modelo está pensado como inicialización para ajuste fino; los resultados del autor con `bs-sft-1.2b-v4` (50,52 global, 81,7 en tool_call) demuestran que el base admite un pipeline de SFT que lo lleva a un rendimiento útil.
- Generación de texto de dominio general en serbio/bosnio para experimentos de continuación: adecuado en tareas de baja exigencia donde no se requiera seguir instrucciones, como aumentar corpus sintético o generar variantes léxicas.
- Estudio de tokenizadores de bajo recurso: el tokenizador bs-65k permite analizar decisiones de vocabulario para una lengua con escasa representación, comparando con tokenizadores multilingües de referencia.
- Reproducción de entrenamiento a pequeña escala: con 97,9 horas en 8 L40S y 20B tokens, es un caso de referencia para calibrar presupuestos de cómputo en modelos de ~1,2B para lenguas de bajos recursos.
- Evaluación de benchmarks propios: el modelo y el BosnianBench v3 permiten validar la sensibilidad de un benchmark dialectal, aunque el propio autor advierte que no es un benchmark limpio para modelos de terceros por usar su tokenizador y su mezcla de SFT.

## Benchmarks y rendimiento

Resultados en BosnianBench v3 (2.704 ítems, decodificación greedy, `max_new=128`), según la model card:

| Modelo | Overall | tool_call | classification | ijekavica | reading | topic_sib200 | diacritics |
|---|---|---|---|---|---|---|---|
| bs-sft-375m-v4 | 48,32 | 53,7 | 89,6 | 74,8 | 0,4 | 77,0 | 34,1 |
| bs-sft-1.2b-v4 (1 época) | 50,52 | 81,7 | 79,4 | 56,5 | 0,8 | 77,0 | 48,0 |
| bs-sft-1.2b-v4-4ep (4 épocas) | 48,56 | 81,7 | 75,4 | 55,8 | 3,5 | 83,8 | 39,4 |
| bs-base-1.2b-t20b (sin SFT) | 3,89 | 0,0 | 14,0 | 8,0 | 0,2 | 0,0 | 0,3 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,8 GB de pesos más overhead de activaciones y caché KV para 1024 tokens; en la práctica, entre 4 y 6 GB.
- Cuantización a 8 bits: en torno a 1,4 GB de pesos; a 4 bits, en torno a 0,7 GB, aunque no se documentan formatos de cuantización soportados.
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090). Para entrenamiento o SFT se usaron 8 L40S en el preentrenamiento original.
- Despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma directa, al no ser un modelo Transformers estándar; requiere el cargador `load_model.py` y ejecución con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; con 17 capas y 1,2B de parámetros se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| bs-base-1.2b-t20b | 1,38B | 1024 | Apache 2.0 | Hugging Face, carga custom | Base, sin SFT, solo serbocroata |
| bs-sft-1.2b-v4 | ~1,2B | 1024 | no disponible | Hugging Face (BH-Language-AI) | Mismo autor, con SFT; 50,52 en BosnianBench v3 |
| bs-sft-375m-v4 | ~375M | no disponible | no disponible | Hugging Face (BH-Language-AI) | Versión menor del mismo autor; 48,32 global |

No se dispone de comparación con modelos multilingües de tamaño similar (por ejemplo, de la familia Qwen o Llama) en la información proporcionada; el autor advierte además que BosnianBench no es un benchmark limpio para modelos de terceros.

## Limitaciones y advertencias

- El corpus es 93 % ekavica (ratio ijekavica/ekavica de 0,14 sobre 20.000 párrafos), por lo que el modelo se desvía hacia el serbio y rinde mal en bosnio ijekavico (8,0 en la tarea `ijekavica`).
- No sigue instrucciones: 3,89 de puntuación global y 14,0 en clasificación, por debajo de un clasificador trivial; requiere SFT antes de cualquier uso interactivo.
- El rendimiento en `tool_call` tras SFT (81,7) se atribuye a la presencia masiva de ese formato en la mezcla de SFT, no a una generalización real de la capacidad.
- Comprensión lectora prácticamente nula (0,2), probablemente por limitación de tamaño del modelo; el autor lo señala como tarea demasiado exigente para 1,2B.
- Riesgo alto de alucinación y de texto incoherente en usos fuera de continuación simple, al ser un modelo base de 20B tokens de entrenamiento.
- No es compatible con la interfaz estándar de Transformers, lo que complica el despliegue en infraestructuras existentes basadas en AutoModel, vLLM o TGI.
- El benchmark empleado usa el tokenizador y la mezcla de SFT del propio autor, por lo que sus cifras no son directamente comparables con las de modelos de terceros.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen desaconsejable su uso en producción sin un SFT previo y una evaluación propia.
- Solo cubre bosnio/serbocroata; no hay soporte multilingüe documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- Dataset del benchmark: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval
- Predicciones por ítem del modelo base: https://huggingface.co/datasets/BH-Language-AI/bosnianbench-retrieval/blob/main/predictions/1p2b-base.jsonl
