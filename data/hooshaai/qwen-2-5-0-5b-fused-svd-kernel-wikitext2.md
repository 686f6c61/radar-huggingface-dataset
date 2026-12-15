# Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2

## Resumen

`qwen-2.5-0.5b-fused-svd-kernel-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro del proyecto NeuralOps Attention Surgery Zoo. Parte del modelo base `Qwen/Qwen2.5-0.5B` y sustituye 18 de sus 24 bloques de atencion por el operador `FusedSVDKernelAttention` (atencion lineal basada en SVD y kernel), manteniendo 6 capas con la atencion GQA softmax original en una topologia hibrida 3:1. Tras la cirugia se aplica una destilacion de conocimiento en dos etapas sobre WikiText-2.

El modelo tiene 533.299.840 parametros segun los metadatos del Hub (494M en la descripcion del autor), una ventana de contexto heredada de Qwen2.5-0.5B (32.768 tokens en el modelo base) y se distribuye en safetensors en FP16 con un adaptador asociado. Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para evaluar si la atencion subcuadratica puede sustituir a la atencion softmax en modelos causales pequenos y que coste de perplexidad implica.

El resultado medido por el autor es una perplexidad de 364,46 en WikiText-2 tras la destilacion, frente a 15,38 del profesor original y 821.427,41 inmediatamente despues de la cirugia. Es, por tanto, un artefacto de experimentacion sobre eficiencia de atencion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `FusedSVDKernelAttention` y 6/24 con GQA softmax nativa |
| Parametros totales | 533.299.840 (metadatos del Hub); 494M segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-0.5B soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo, 1017,23 MB) mas adaptador |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: 24 capas de decoder, dimension oculta D=896, 14 cabezas de consulta, 2 cabezas KV (GQA) y dimension de cabeza 64, con RoPE (theta = 1.000.000). Sobre esa base, NeuralOps aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] pasan a usar `fused_svd_kernel` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada como anclas de recuperacion global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), realizada en una RTX 3090 de 24 GB con cacheado offline de representaciones del profesor. La etapa 1 (30% del presupuesto, 129 pasos) congela embeddings, MLP y `lm_head` y entrena solo atencion y layernorm con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y perdida MSE mas 0.25 por (1 - coseno). La etapa 2 (70% del presupuesto, 296 pasos) hace destilacion end-to-end sobre los 24 flujos residuales con lr=6.0e-5 y peso coseno de 0.50. La model card se corta antes de detallar el numero total de tokens vistos ni la composicion completa del dataset.

## Capacidades

- Generacion de texto causal autorregresiva en ingles, heredada del modelo base.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo basicos a nivel de un modelo de 0,5B, aunque degradados por la perplexidad tras la cirugia.
- Soporte de GQA y RoPE mediante adaptador en las capas transplantadas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en atencion subcuadratica: comparar la perplexidad de WikiText-2 entre este checkpoint y el Qwen2.5-0.5B original para medir el coste de sustituir softmax por atencion SVD-kernel en 18 de 24 capas.
- Reproduccion de experimentos de cirugia de atencion: el repositorio NeuralOps y la topologia `hybrid_3_1` permiten replicar la sustitucion capa a capa y estudiar el efecto de distintas ratios hibridas.
- Validacion de pipelines de destilacion: sirve como caso de prueba para el protocolo de destilacion en dos etapas con cacheado offline de representaciones y 0 MB de VRAM del profesor.
- Benchmarking de operadores: evaluar el rendimiento de `FusedSVDKernelAttention` con despacho CUDA/Triton/PyTorch en un modelo causal real de 0,5B.
- Prototipado educativo: ilustrar el impacto de una cirugia agresiva de atencion (perplexidad de 821.427 antes de destilar) y la recuperacion parcial mediante destilacion.
- Pruebas de inferencia en hardware de consumo: al caber en FP16 en torno a 1 GB de pesos, permite experimentar en GPU consumer sin infraestructura dedicada.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas que requieran calidad linguistica, dado su nivel de perplexidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplexidad del estudiante antes de destilar | 821.427,41 | Tras transplantar 18/24 capas |
| Perplexidad del estudiante tras destilar | 364,46 | Tras destilacion en dos etapas |
| Delta absoluto de perplexidad | -821.062,95 | Cambio logrado por la destilacion |
| Reduccion relativa | 99,96% | Recuperacion desde el pico post-cirugia |

Evaluacion sobre WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, batch_size=8, grad_accum=4, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB en FP16 (pesos de 1017,23 MB mas adaptador y overhead de activaciones), alrededor de 0,5-0,7 GB en cuantizacion de 8 bits y 0,3-0,4 GB en 4 bits si se convierte a GGUF.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor uso una RTX 3090 de 24 GB para la destilacion, no para inferencia.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria compartida.
- Opciones de despliegue: la libreria nativa es `neuralops`; al estar en safetensors con arquitectura Qwen2 modificada, requiere el adaptador de NeuralOps para cargar las capas `fused_svd_kernel`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; seria necesario exportar a GGUF o portar el operador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2` | 533M | No disponible (base: 32.768) | 364,46 (autor) | MIT | Hugging Face, libreria neuralops |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 | 15,38 (referencia del autor) | Apache 2.0 | Hugging Face, ampliamente soportado |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 | No disponible | Apache 2.0 | Hugging Face, vLLM, llama.cpp, Ollama |

La comparativa con otros modelos de atencion subcuadratica (por ejemplo, variantes lineales de Mamba o RWKV de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La perplexidad de 364,46 es mas de 23 veces la del modelo base (15,38): la calidad de generacion esta severamente degradada y no es apta para uso en produccion.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Riesgo alto de alucinacion y texto incoherente por la degradacion de la atencion en 18 de 24 capas.
- La model card esta truncada: faltan detalles del numero de tokens de entrenamiento, composicion del dataset y evaluacion cualitativa.
- La licencia MIT es permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene revisar la compatibilidad de obligaciones al redistribuir.
- Requiere la libreria `neuralops` y el adaptador `QwenAttentionAdapter` para cargar los pesos; no es un checkpoint Qwen2 estandar.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El modelo no documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse en integraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-fused-svd-kernel-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
