# Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2

## Resumen

Este checkpoint es una variante experimental de Qwen/Qwen2.5-0.5B publicada por el usuario Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). El autor ha sustituido 18 de las 24 capas de atencion del transformer original por el operador `BlockTransformerHIBA`, una atencion jerarquica por bloques de complejidad subcuadratica, manteniendo 6 capas con la atencion GQA original de Qwen2 como anclas de recuperacion global. Posteriormente aplico una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar el rendimiento perdido tras la cirugia de atencion.

El modelo tiene 535.364.224 parametros segun los metadatos del Hub (frente a los 494M del Qwen2.5-0.5B base), un tamano de repositorio de 1,3 GB y se distribuye bajo licencia MIT. Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para evaluar si operadores de atencion subcuadratica pueden injertarse en modelos causales pequenos y recuperarse mediante destilacion, aunque su perplexity final (399,26) sigue muy lejos de la linea base del profesor (15,38), por lo que no es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 18/24 capas con `BlockTransformerHIBA` (atencion jerarquica por bloques) + 6/24 capas con GQA Softmax nativa de Qwen2 |
| Parametros totales | 535.364.224 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Libreria | neuralops |
| Dimensiones internas | D=896, H_q=14, H_kv=2, d_h=64, 24 capas, RoPE con theta=1.000.000 |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B (24 bloques decodificadores, GQA con 14 cabezas de consulta y 2 de clave/valor, RoPE) y aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `BlockTransformerHIBA` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA original como anclas de enrutamiento contextual global. El operador `BlockTransformerHIBA` combina atencion densa intra-bloque con atencion dispersa top-k inter-bloque bajo un unico softmax sobre las puntuaciones combinadas, con soporte causal autoregresivo, manejo de GQA (expansion de KV de 2 a 14 cabezas) y despacho de kernels en tres niveles (CUDA/Triton/PyTorch). Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor.

El entrenamiento consistio en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), realizada en una RTX 3090 de 24 GB con cacheado offline de representaciones del profesor: la etapa 1 (30% del presupuesto, 124 pasos) congela el backbone y alinea solo modulos de atencion y layernorms con una perdida combinada de MSE por capas mas 0,25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor; la etapa 2 (70% del presupuesto, 287 pasos) aplica destilacion de representaciones extremo a extremo con un objetivo mas estricto. Se uso AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0) con pesos maestros FP32 y AMP FP16.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la destilacion incompleta.
- Soporte de conversacion multi-turno (etiqueta `conversational` en el Hub).
- Atencion subcuadratica con atencion densa intra-bloque y dispersa top-k inter-bloque, pensada para reducir el coste computacional frente a la atencion cuadratica completa.
- Compatibilidad con GQA y RoPE mediante adaptador.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint permite reproducir el injerto de `BlockTransformerHIBA` en un modelo causal pequeno y medir la caida de perplexity antes y despues de la destilacion, comparando con la linea base del profesor (15,38 frente a 399,26).
- Estudio de recuperacion tras cirugia de atencion: sirve para evaluar protocolos de destilacion de representaciones en dos etapas con presupuestos de pasos fijos (124 + 287) y determinar cuanta capacidad se recupera al congelar o descongelar el backbone.
- Banco de pruebas de kernels CUDA/Triton: el despacho en tres niveles del operador permite comparar rendimiento y correccion numerica de implementaciones de atencion por bloques en una GPU consumer como la RTX 3090.
- Experimentos de ablacion de topologia hibrida: cambiando el ratio 3:1 o los indices de las capas ancla se puede estudiar el equilibrio entre eficiencia lineal y recuperacion de cabezas de induccion.
- Docencia y formacion: ejemplo reproducible de cirugia de arquitectura y destilacion con telemetria completa (PPL pre-KD de 114.801,79 y post-KD de 399,26).
- Generacion de texto exploratoria en ingles: puede usarse para prototipos de generacion causal en entornos de investigacion donde la calidad no sea critica, dado su bajo coste de inferencia (0,5B parametros, FP16 de ~1 GB).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`, split de validacion, longitud de secuencia 512, batch_size=8, grad_accum=4):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexity del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA Softmax causal exacta |
| Perplexity del estudiante zero-shot tras cirugia (pre-KD) | 114.801,79 | Inmediatamente despues del transplante de 18/24 capas |
| Perplexity del estudiante destilado (post-KD) | 399,26 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplexity | -114.402,54 | Cambio logrado mediante destilacion |
| Reduccion relativa de PPL | 99,65% | Recuperacion desde el pico zero-shot post-cirugia |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,1 GB en FP16 (pesos de 1021,18 MB mas adaptador y overhead de activaciones); ~0,6 GB en cuantizacion de 8 bits y ~0,35 GB en 4 bits, aunque no se publican checkpoints cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor realizo la destilacion en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM del profesor gracias al cacheado offline de representaciones.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o superiores; tambien en GPUs integradas con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: la libreria `neuralops` es la via documentada; al estar basado en Qwen2 con adaptador de atencion, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada ni documentada, ya que los kernels personalizados de `BlockTransformerHIBA` requieren el runtime de NeuralOps.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WikiText-2 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2 | 535M | No disponible | 399,26 (post-KD, autor) | MIT | Hugging Face, libreria neuralops |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | 15,38 (referencia del autor) | Apache 2.0 | Hugging Face, amplio soporte (vLLM, llama.cpp, etc.) |
| Qwen/Qwen2.5-0.5B-Instruct | ~494M | 32.768 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La perplexity post-destilacion (399,26) es aproximadamente 26 veces peor que la del modelo base (15,38); la calidad de generacion es muy baja y no es apta para uso en produccion.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- La longitud de contexto efectiva no esta documentada y la evaluacion se limita a secuencias de 512 tokens.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- Requiere la libreria `neuralops` y kernels personalizados (CUDA/Triton/PyTorch); no hay evidencia de compatibilidad con runtimes estandar como llama.cpp, vLLM u Ollama.
- Riesgo elevado de alucinacion y degeneracion de texto coherente con la perplexity reportada.
- La licencia MIT del repositorio se enlaza al proyecto NeuralOps; el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0, por lo que conviene revisar las condiciones de ambas antes de cualquier uso comercial.
- Sesgos no evaluados: no se publican analisis de sesgo ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
