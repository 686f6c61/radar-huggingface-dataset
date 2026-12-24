# Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-cluster-attention-wikitext2` es un checkpoint experimental de Qwen/Qwen2.5-0.5B (535,4 M parametros) publicado por Hooshaai dentro de su "Attention Surgery Zoo": una comparativa controlada de arquitecturas de atencion. En concreto, el autor sustituye la atencion GQA original por el operador `ClusterAttention` (familia sparse, subcuadratico) en 18 de las 24 capas del decoder, en una topologia hibrida 3:1, y mantiene intactas las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23).

Tras el transplante, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 (Salesforce/wikitext, `wikitext-2-raw-v1`) a longitud de secuencia 512. La perplexity medida en validacion es de 1.045,39 frente a los 15,38 del modelo profesor original, lo que da una idea clara de que se trata de un artefacto de investigacion sobre cirugia de atencion, no de un modelo listo para produccion.

Su interes actual es metodologico: documenta de forma reproducible el coste de reemplazar atencion softmax por atencion dispersa en un modelo causal pequeno, con telemetria de destilacion y resultados abiertos en el dataset `Hooshaai/neuralops-results`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atencion hibrida 3:1: 18/24 capas con `ClusterAttention` (sparse) envueltas en `QwenAttentionAdapter` y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); 494 M segun la model card para el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion se hizo con secuencia de 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1.021,18 MB, mas adaptador) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos FP16 + adaptador); libreria `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B: 24 capas, dimension oculta 896, 14 cabezas de query, 2 cabezas KV (GQA), dimension de cabeza 64 y RoPE con theta de 1.000.000. La cirugia sustituye la atencion en los indices de capa [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `ClusterAttention`, un operador de clustering de tokens de ClusterFormer con soporte causal autoregresivo, manejo de GQA (expansion de KV de 2 a 14 cabezas) y despacho de kernels en tres niveles (CUDA / Triton / PyTorch). Las capas [3, 7, 11, 15, 19, 23] conservan la GQA softmax original como anclas de recuperacion contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor sin duplicar proyecciones de salida.

El ajuste posterior es una destilacion de representaciones ocultas en dos etapas ejecutada con la arquitectura de cache offline de NeuralOps sobre una NVIDIA RTX 3090 de 24 GB. La etapa 1 (30% del presupuesto, 114 pasos) mantiene congelados embeddings, MLP y `lm_head` y solo entrena modulos de atencion y layer norms, con pesos maestros en FP32 y AMP FP16 con `GradScaler`. El detalle completo de la etapa 2 no esta disponible en la informacion proporcionada. La perplexity pasa de 440.626,27 en zero-shot tras el transplante a 1.045,39 tras la destilacion, una reduccion relativa del 99,76%.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Atencion dispersa subcuadratica en 18 de las 24 capas, orientada a reducir coste frente a softmax completa.
- Compatibilidad con RoPE y GQA en el operador sustituido.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo think): no disponible.

## Casos de uso

- Investigacion en atencion eficiente: el checkpoint sirve como punto de comparacion reproducible frente a la GQA softmax original en el leaderboard del Attention Surgery Zoo, midiendo perplexity en WikiText-2 con la misma receta.
- Estudio del coste de la cirugia de atencion: permite aislar el efecto de sustituir 18 de 24 capas y analizar el desplome de perplexity (440.626,27 zero-shot) y su recuperacion parcial por destilacion.
- Desarrollo y depuracion de kernels: al soportar despacho CUDA, Triton y PyTorch, es util para validar implementaciones de `ClusterAttention` en un modelo causal real de 0,5 B.
- Prototipado de tecnicas de destilacion: la telemetria publicada (2 etapas, presupuesto de pasos, congelacion selectiva de modulos) sirve de base para experimentos de alineacion de subespacios en modelos pequenos.
- Evaluacion de metodologias de benchmark: el autor publica metricas en `Hooshaai/neuralops-results`, lo que facilita auditar protocolos de medicion de perplexity a longitud 512.
- Docencia y experimentacion en GPUs de gama alta de consumo: el modelo cabe en una RTX 3090 de 24 GB en FP16 y permite reproducir el pipeline completo de transplante y destilacion en hardware de una sola tarjeta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en WikiText-2 (`wikitext-2-raw-v1`), split de validacion, secuencia 512, `batch_size=8`, `grad_accum=4`, sobre NVIDIA GeForce RTX 3090 24 GB.

| Metrica | Valor |
|---|---:|
| Perplexity del profesor (Qwen/Qwen2.5-0.5B) | 15,38 |
| Perplexity zero-shot del estudiante tras el transplante | 440.626,27 |
| Perplexity tras destilacion (post-KD) | 1.045,39 |
| Delta absoluto de perplexity | -439.580,89 |
| Reduccion relativa de perplexity | 99,76% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1.021,18 MB declarados) mas cache KV; con 0,5 B de parametros cabe holgadamente en cualquier GPU de 8 GB o mas.
- GPU recomendadas: RTX 3090 (la usada por el autor para destilacion), RTX 4090, A100, H100; tambien GPUs de consumo de gama media y baja.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM en FP16; en cuantizacion a 4 bits seria viable en entornos con menos de 1 GB, aunque no se publican artefactos cuantizados.
- Opciones de despliegue: la model card declara la libreria `neuralops` como dependencia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y la atencion personalizada exigiria kernels propios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2 | 535,4 M | no disponible | PPL WikiText-2: 1.045,39 (post-KD) | MIT | Hugging Face (166 descargas) |
| Qwen/Qwen2.5-0.5B (profesor) | 494 M | no disponible en esta ficha (32.768 tokens segun la documentacion de Qwen) | PPL WikiText-2: 15,38 | Apache 2.0 segun el modelo base | Hugging Face |
| Otras variantes del Attention Surgery Zoo | no disponible | no disponible | publicadas en el leaderboard | MIT | Hugging Face Spaces del autor |

La diferencia de rendimiento entre el checkpoint intervenido y su base es de dos ordenes de magnitud en perplexity, lo que lo descarta como sustituto directo del modelo original para tareas generales de generacion.

## Limitaciones y advertencias

- Calidad degradada: la perplexity post-KD (1.045,39) es unas 68 veces mayor que la del profesor (15,38), con un salto zero-shot inicial de 440.626,27; el modelo no es apto para uso en produccion.
- Riesgo elevado de alucinacion y de texto incoherente derivado de la perdida de capacidad tras el transplante y la destilacion limitada.
- Solo ingles declarado; el comportamiento en otros idiomas no esta documentado.
- Longitud de contexto efectiva no disponible: la evaluacion se limita a secuencias de 512 tokens.
- La etapa 2 del protocolo de destilacion no se detalla, por lo que la reproducibilidad completa del checkpoint no esta garantizada.
- Dependencia de la libreria `neuralops` y de sus kernels personalizados (CUDA/Triton); no hay rutas de despliegue estandar documentadas.
- Licencia MIT, que permite uso comercial, pero la herencia del modelo base Qwen2.5-0.5B hace recomendable revisar tambien los terminos del modelo original.
- Riesgo de sesgo heredado del corpus de entrenamiento del modelo base y de WikiText-2, no evaluado por el autor.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de ClusterAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
