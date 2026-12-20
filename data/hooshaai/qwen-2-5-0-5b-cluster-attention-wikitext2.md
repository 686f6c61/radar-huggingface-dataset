# Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-cluster-attention-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Parte del modelo base `Qwen/Qwen2.5-0.5B` y sustituye 18 de sus 24 bloques de atencion por el operador `cluster_attention` (ClusterAttention, familia sparse), manteniendo 6 capas con la atencion GQA original de Qwen2 como anclas de recuperacion global. El resultado es un modelo de 535.364.224 parametros (0,5B) con topologia hibrida 3:1, pensado para explorar atencion subcuadratica en modelos causales pequenos.

Tras la cirugia se aplico una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), con el objetivo de recuperar la perplejidad perdida por el reemplazo de capas. El modelo esta orientado a investigacion sobre eficiencia de atencion y no a despliegue en produccion: su perplejidad post-destilacion (1.045,39) sigue muy lejos de la del profesor original (15,38).

Es relevante ahora porque documenta de forma reproducible un flujo de "attention surgery" con pesos completos en FP16 y telemetria de destilacion, util para quienes investigan atencion dispersa, clustering de tokens y destilacion de representaciones ocultas en modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal Qwen2 con atencion hibrida: 18/24 capas con `cluster_attention` (sparse) y 6/24 con GQA softmax nativa |
| Parametros totales | 535.364.224 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B; evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B: 24 capas, dimension oculta D=896, 14 cabezas de consulta (H_q=14), 2 cabezas KV (H_kv=2), dimension por cabeza d_h=64, GQA y RoPE con theta=1.000.000. Sobre esa base, NeuralOps aplica una cirugia determinista con ratio `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `cluster_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica `o_proj` sin duplicar. El operador `cluster_attention` soporta mascara causal, GQA y RoPE, y dispone de despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cache offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 114 pasos) congela embeddings, MLP y `lm_head` y entrena solo atencion y layer norms con AdamW (lr=2,0e-4, weight_decay=0,01, clipping 1,0), pesos maestros FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa mas 0,25 * (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 262 pasos) realiza destilacion end-to-end de representaciones con alineamiento por capa mas estricto.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y conversacion basicos, heredados del modelo base Qwen2.5-0.5B, aunque degradados por la cirugia y la destilacion.
- Soporte de atencion causal con RoPE y GQA en las capas ancla.
- Atencion dispersa mediante clustering de tokens en 18 de las 24 capas.
- No se declara soporte de tool calling ni function calling en la informacion disponible.
- No se declara modo de razonamiento extendido ni etiquetas think.
- No se declara soporte de vision ni audio.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Investigacion en atencion subcuadratica: sirve como punto de partida reproducible para comparar `cluster_attention` frente a GQA softmax en un modelo de 0,5B, midiendo perplejidad en WikiText-2 con el mismo protocolo (secuencia 512, batch 8, grad_accum 4).
- Experimentos de "attention surgery": permite estudiar el impacto de reemplazar capas de atencion por operadores sparse y analizar que capas actuan como anclas de recuperacion global (las 6 capas GQA preservadas).
- Destilacion de representaciones ocultas: el checkpoint documenta una receta en dos etapas con cache offline de profesor, reutilizable para destilar otros modelos pequenos en GPUs de consumo de 24 GB.
- Benchmarking de perplejidad: util como caso de estudio de recuperacion tras cirugia (de 440.626,27 a 1.045,39 de PPL, reduccion relativa del 99,76%) en pipelines de evaluacion de eficiencia.
- Prototipado de kernels CUDA/Triton/PyTorch: el despacho en tres niveles del operador permite validar implementaciones de atencion dispersa en hardware consumer.
- Docencia y formacion: ejemplo practico de topologia hibrida 3:1 y de herencia de pesos de proyecciones en modelos compactos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en WikiText-2 (`wikitext-2-raw-v1`, split validation), longitud de secuencia 512:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante zero-shot tras cirugia | 440.626,27 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad post-destilacion | 1.045,39 | Tras destilacion en dos etapas |
| Delta absoluto de perplejidad | -439.580,89 | Cambio logrado por destilacion |
| Reduccion relativa de perplejidad | 99,76% | Recuperacion desde el pico post-cirugia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 para los pesos (1021,18 MB) mas el adaptador y el overhead de activaciones; en cuantizacion de 8 bits o 4 bits no se proporcionan artefactos, pero el modelo cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: la libreria declarada es `neuralops`, necesaria para cargar el operador `cluster_attention`; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2` | 535.364.224 | No disponible | 1.045,39 (post-KD, autor) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (profesor) | ~494M | No disponible en la informacion | 15,38 (referencia del autor) | No disponible en la informacion | Hugging Face |
| Otros modelos de 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- La perplejidad post-destilacion (1.045,39) es aproximadamente 68 veces mayor que la del profesor (15,38), lo que indica una degradacion severa de la calidad del lenguaje; no es adecuado para produccion.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta evaluado.
- La evaluacion se limita a WikiText-2 a longitud de secuencia 512; no hay datos sobre contextos largos ni sobre tareas generativas abiertas.
- Riesgo elevado de alucinacion y de texto incoherente por la perdida de capacidad tras la cirugia y la destilacion parcial.
- Requiere la libreria `neuralops` para cargar el operador `cluster_attention`; no es compatible directamente con stacks estandar como transformers sin el adaptador.
- La licencia MIT se aplica al repositorio NeuralOps; deben revisarse las condiciones del modelo base Qwen2.5-0.5B para uso comercial.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- No se proporcionan artefactos cuantizados (GGUF, GPTQ, AWQ), lo que limita el despliegue en entornos sin FP16.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-cluster-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de ClusterAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/cluster_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
