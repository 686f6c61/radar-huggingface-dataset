# Hooshaai/qwen-2.5-0.5b-halo-regla-wikitext2

## Resumen

`qwen-2.5-0.5b-halo-regla-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` (494 millones de parametros, 24 capas, dimension oculta de 896, 14 cabezas de consulta y 2 de clave/valor) en el que el autor, Hooshaai, ha sustituido 18 de las 24 capas de atencion por el operador `HALOReGLAAttention` de la libreria NeuralOps. El objetivo es estudiar si una atencion hibrida que combina softmax densa con atencion lineal rectificada (ELU+1) puede reducir la complejidad cuadratica del prefill a O(N) manteniendo la capacidad de recuperacion de informacion a larga distancia.

El modelo se ha sometido despues a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validacion) con el modelo original como profesor. El resultado publicado es, sin embargo, un caso de fallo documentado: la perplejidad del estudiante tras la destilacion es de 469.420,98 frente a los 15,38 del profesor, es decir, no se ha producido ninguna recuperacion respecto al estado posterior a la cirugia de atencion. Es relevante ahora precisamente por eso: sirve como referencia negativa y como banco de pruebas reproducible para investigar tecnicas de transplante de atencion y destilacion de representaciones en modelos pequenos.

La ficha se limita a describir lo que el autor declara; no hay validacion independiente de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: 18/24 capas con `HALOReGLAAttention` (softmax densa + atencion lineal rectificada ELU+1) y 6/24 capas con GQA softmax nativa de Qwen2 (patron `hybrid_3_1`) |
| Parametros totales | 494 millones (modelo base `Qwen/Qwen2.5-0.5B`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens, pero la ficha no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible; el autor publica pesos completos en FP16 (1021,81 MB) mas un adaptador |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Pesos completos FP16 mas adaptador; libreria `neuralops` (tamano del repo: 1,6 GB) |

## Arquitectura y entrenamiento

El operador `HALOReGLAAttention` mantiene dos flujos paralelos fusionados por una puerta aprendida por cabeza: una rama de atencion softmax causal con cache KV convencional y una rama de atencion lineal con rectificacion ELU+1, que ofrece prefill O(N) y decodificacion O(1). La cache resultante es una tupla `(K_dense, V_dense, linear_state)`, donde `linear_state` contiene la matriz de estado recurrente `S_mat` y el vector `Z_vec`. El transplante se aplica de forma determinista: las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` usan `halo_regla` envuelto en `QwenAttentionAdapter`, mientras que `[3, 7, 11, 15, 19, 23]` conservan la GQA softmax preentrenada como anclas de recuperacion global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica proyeccion de salida sin duplicar. El RoPE se gestiona mediante adaptador con theta de 1.000.000, y el despacho de kernels es de tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistio en una destilacion de representaciones ocultas en dos etapas ejecutada con la arquitectura de cacheado offline de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, sin VRAM de profesor en GPU. La etapa 1 (30% del presupuesto, 105 pasos) congela embeddings, MLP y `lm_head` y entrena solo modulos de atencion y normalizaciones con AdamW (lr 2.0e-4, weight decay 0.01, clipping de gradiente 1.0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando un MSE por capa mas 0,25 veces (1 menos el coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70% del presupuesto) realiza destilacion de representaciones de extremo a extremo. El autor no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset, mas alla de WikiText-2.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Soporte de atencion causal con cache KV y de Grouped-Query Attention (GQA) en las capas ancla.
- Decodificacion con coste O(1) por token en las ramas lineales, lo que en teoria favorece contextos largos.
- Capacidad de recuperacion de informacion a larga distancia preservada solo en las 6 capas ancla con softmax nativa.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explicito ni capacidades de vision o audio.
- Multilingue: no; el modelo esta etiquetado unicamente como ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint permite reproducir el transplante `hybrid_3_1` y medir el impacto de sustituir capas softmax por atencion lineal en un modelo de 494 millones de parametros, comparando perplejidad antes y despues de la destilacion.
- Referencia negativa en destilacion de conocimiento: sirve como caso documentado de destilacion que no recupera la perplejidad tras una cirugia de atencion (delta de +0,00), util para calibrar expectativas y disenar protocolos de recuperacion mas robustos.
- Banco de pruebas de operadores en NeuralOps: al usar la clave de registro `halo_regla`, permite validar el despacho de kernels CUDA, Triton y PyTorch y la serializacion determinista de pesos dentro de la libreria.
- Estudio de fusion de ramas paralelas: la puerta aprendida por cabeza entre softmax densa y atencion lineal rectificada es un objeto de analisis directo para entender como se reparte la carga entre ambas ramas en modelos pequenos.
- Prototipado de inferencia con cache hibrida: la estructura `(K_dense, V_dense, linear_state)` permite experimentar con esquemas de cache mixtos en entornos de investigacion con una sola GPU de 24 GB.
- Evaluacion de tecnicas de inicializacion por herencia de pesos: el mecanismo de herencia de `q_proj`, `k_proj`, `v_proj` y `o_proj` con expansion de cabezas KV de 2 a 14 es replicable en otros modelos Qwen2 para estudiar colapso de proyecciones no inicializadas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante antes de destilacion | 469.420,98 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion | 469.420,98 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | +0,00 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 0,00% | Recuperacion respecto al pico posterior a la cirugia |

Evaluacion sobre WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los pesos (1021,81 MB) mas la cache KV y el estado recurrente; el repo completo ocupa 1,6 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para inferencia en FP16; el autor uso una RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: la libreria `neuralops` es la via documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Hooshaai/qwen-2.5-0.5b-halo-regla-wikitext2` | 494 M | No disponible | 469.420,98 (declarada) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 tokens (segun modelo base) | 15,38 (declarada por el autor) | Apache 2.0 (modelo base) | Hugging Face, amplio ecosistema |
| `Qwen/Qwen2.5-1.5B` | 1.540 M | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante de mayor tamano de la misma familia, porque no se han proporcionado datos de otros modelos con atencion hibrida comparable.

## Limitaciones y advertencias

- Perplejidad extremadamente alta (469.420,98 frente a 15,38 del profesor): el modelo no es utilizable para generacion de texto en produccion en su estado actual.
- La destilacion no ha recuperado nada de rendimiento (delta de +0,00 y reduccion relativa de 0,00%), lo que sugiere un fallo en el protocolo o en la inicializacion del transplante.
- Los resultados son declarados por el autor y no estan verificados de forma independiente.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- La longitud de contexto efectiva no esta documentada para este checkpoint.
- El despliegue depende de la libreria `neuralops`, con un ecosistema mucho menor que el de `transformers`, vLLM o llama.cpp.
- La licencia MIT del checkpoint no exime de revisar las condiciones del modelo base Qwen2.5-0.5B (Apache 2.0) si se redistribuye o se usa comercialmente.
- Riesgo de alucinacion elevado por la degradacion de la perplejidad; no se recomienda su uso en tareas de atencion al cliente, generacion de codigo ni agentes.
- Las 6 capas ancla con GQA softmax nativa son el unico mecanismo de recuperacion global; su eliminacion o modificacion degradaria aun mas el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-halo-regla-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `HALOReGLAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/halo_regla.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
