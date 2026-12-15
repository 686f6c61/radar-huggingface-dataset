# Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido sustituidas por el operador `cluster_attention` (ClusterAttention, familia sparse) de la librería NeuralOps, manteniendo las 6 capas restantes con la atención GQA original de Qwen2 como anclas de recuperación global. Tras la sustitución, el modelo fue destilado en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El objetivo del experimento es evaluar si un operador de atención subcuadrática/sparse puede reemplazar atención softmax estándar en un modelo causal compacto de 0,5B parámetros sin colapsar el rendimiento, y cuantificar el coste de recuperación mediante destilación de representaciones ocultas. El resultado es un modelo de investigación con una perplejidad post-destilación de 1045,39 en WikiText-2 frente a los 15,38 del profesor original: una brecha de casi dos órdenes de magnitud que evidencia que la sustitución degrada severamente la calidad del modelo.

Es relevante ahora porque documenta de forma transparente y reproducible (RTX 3090, 24 GB, sin VRAM del profesor durante la destilación) el protocolo de "attention surgery" y sus límites prácticos, y porque publica todos los artefactos (pesos FP16 + adaptador) bajo licencia MIT, lo que permite reproducir y extender el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen2 con topología híbrida 3:1 (18/24 capas con `cluster_attention`, 6/24 con GQA softmax nativa) |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M según la model card para el modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explícitamente; el modelo base Qwen2.5-0.5B soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (se publican pesos FP16 y adaptador; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16, 1021,18 MB) + adaptador |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (494M parámetros, 24 capas, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta=1.000.000, GQA). Sobre esa base se aplica una cirugía determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `ClusterAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única `o_proj` sin duplicar. El operador `ClusterAttention` soporta enmascarado causal, GQA, RoPE y despacho de kernel en tres niveles (CUDA / Triton / PyTorch). El entrenamiento de destilación se realizó con la arquitectura de caché offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 (24 GB), con 0 MB de VRAM del profesor.

La destilación consta de dos etapas: la etapa 1 (30% del presupuesto, 114 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros FP32 con AMP FP16, minimizando MSE por capa más 0,25·(1 − coseno entre estados ocultos del estudiante y del profesor); la etapa 2 (70% del presupuesto, 262 pasos) realiza destilación end-to-end de representaciones. La perplejidad del estudiante pasa de 440.626,27 en zero-shot tras la cirugía a 1045,39 tras la destilación, una reducción relativa del 99,76%, pero todavía muy lejos de los 15,38 del profesor.

## Capacidades

- Generación de texto causal en inglés, tarea principal del pipeline `text-generation`.
- Conversación multi-turno básica (el modelo base está etiquetado como `conversational`).
- Enmascarado causal autorregresivo con soporte de RoPE y GQA en las capas nativas.
- Despacho de kernel en tres niveles (CUDA, Triton, PyTorch) para `cluster_attention`.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidad multilingüe limitada al inglés según los metadatos (`language: en`).
- La calidad efectiva de generación es muy baja en la práctica (perplejidad 1045,39), por lo que estas capacidades son nominales más que operativas.

## Casos de uso

- Investigación sobre atención sparse y subcuadrática: el checkpoint sirve como banco de pruebas reproducible para medir el impacto de sustituir atención softmax por `ClusterAttention` en un modelo causal pequeño, comparando perplejidad pre y post destilación.
- Reproducción de experimentos de "attention surgery": los artefactos (pesos FP16 + adaptador, protocolo de destilación con hiperparámetros y presupuesto de pasos) permiten replicar la cirugía `hybrid_3_1` y variar el ratio o los índices de capas transplantadas.
- Desarrollo de kernels y operadores: útil para validar el despacho CUDA/Triton/PyTorch de `ClusterAttention` con enmascarado causal, GQA y RoPE en un modelo real de 24 capas.
- Estudio de destilación de representaciones ocultas: el par profesor (Qwen2.5-0.5B, PPL 15,38) y estudiante (PPL 1045,39) sirve para analizar curvas de recuperación y técnicas de alineación de subespacios.
- Benchmarking de eficiencia en hardware consumer: al ejecutarse en una RTX 3090 de 24 GB, permite medir latencia y memoria de operadores sparse frente a softmax en GPUs de gama alta consumer.
- Docencia y divulgación técnica: ejemplo claro de cómo una modificación arquitectónica agresiva degrada un LM y de cómo la destilación recupera solo parcialmente el rendimiento.
- No se recomienda su uso en producción para generación de texto, atención al cliente, código o cualquier tarea que requiera calidad lingüística, dado el nivel de perplejidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en WikiText-2 (`wikitext-2-raw-v1`, split validation, longitud de secuencia 512, batch_size=8, grad_accum=4) sobre NVIDIA GeForce RTX 3090 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad estudiante zero-shot (pre-KD) | 440.626,27 | Inmediatamente tras transplantar 18/24 capas |
| Perplejidad estudiante post-KD | 1.045,39 | Tras destilación en 2 etapas |
| Delta absoluto de perplejidad | −439.580,89 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 99,76% | Recuperación desde el pico post-cirugía |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1021,18 MB) más overhead de activaciones y KV cache; el entrenamiento de destilación se realizó en una RTX 3090 de 24 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; RTX 3090 (24 GB) fue la hardware de referencia para la destilación.
- Cabe en GPU consumer: sí, en GPUs consumer de gama media y alta (por ejemplo RTX 3060 en adelante) en FP16, y en GPUs de 4-8 GB si se cuantiza (aunque no se publican cuantizaciones oficiales).
- Opciones de despliegue: la librería declarada es `neuralops`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el operador `cluster_attention` requiere el paquete NeuralOps para ejecutarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2 | 535M (494M base) | No disponible (base: 32.768) | 1.045,39 (post-KD, autor) | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 | 15,38 (referencia del autor) | Apache 2.0 (modelo base) | Hugging Face |
| Alternativas de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han publicado en la información disponible comparativas con otros modelos de 0,5B (SmolLM2-360M, Gemma-2-2B, etc.); los únicos datos contrastables son los del propio profesor Qwen2.5-0.5B.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad post-destilación (1045,39) es unas 68 veces la del profesor (15,38); el modelo no es apto para generación de texto fiable.
- Riesgo alto de alucinación y texto incoherente derivado de la cirugía de atención y de la recuperación incompleta tras la destilación.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen2.5-0.5B, no evaluados en esta ficha.
- Limitación de idioma: solo inglés según los metadatos; sin capacidades multilingües declaradas.
- Limitación de contexto: no se especifica la longitud de contexto efectiva tras la cirugía; la destilación se realizó a secuencia 512, por lo que el comportamiento más allá de esa longitud no está validado.
- Restricciones de licencia: MIT para este checkpoint; el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0) que debe respetarse al redistribuir o derivar.
- Dependencia de la librería NeuralOps para ejecutar `cluster_attention`; no hay pesos GGUF ni cuantizaciones oficiales, lo que dificulta el despliegue en entornos estándar.
- Benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluación en MMLU, HumanEval, GSM8K ni otras tareas estándar.
- Uso en producción desaconsejado: el modelo es un artefacto de investigación sobre atención sparse, no un modelo listo para servicio.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementación de ClusterAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
