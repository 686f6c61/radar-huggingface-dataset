# CrowdGPT/Crowd-v1.7

## Resumen

Crowd-v1.7 es la version preliminar de la arquitectura del modelo comunitario de CrowdGPT, un LM conversacional de aproximadamente 1,01 mil millones de parametros totales (~661M en el nucleo fisico + ~350M en una tabla Engram de memoria lexica). Lo desarrolla el proyecto CrowdGPT dentro de un esquema de entrenamiento descentralizado (DiLoCo) pensado para contribuyentes con GPUs de consumo heterogeneas, tanto AMD ROCm como NVIDIA CUDA, con un ancho de banda de subida limitado.

La arquitectura destaca por combinar un nucleo Transformer con pesos compartidos a traves de dos bucles (20 capas fisicas que rinden 28 capas efectivas), un hibrido 3:1 de Gated DeltaNet y GQA completo en el nucleo, y una memoria Engram activa de n-gramas 2/3 que se inyecta tras la capa 2. La ventana nativa es de 4.096 tokens, con RoPE extendido hasta 16.384, y el tokenizador BPE de 65.536 tokens cubre ingles, aleman y codigo. Es relevante ahora como vista previa verificable de una receta arquitectonica abierta (Apache-2.0) que prioriza profundidad efectiva y capacidad de contexto por byte transmitido en entrenamiento descentralizado.

El estado actual es trabajo en progreso: se ha entrenado sobre 13B tokens y, segun la propia model card, no existen todavia pesos entrenados publicados; la instantiation se realiza a partir del `config.json` para inspeccionar y evaluar la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: nucleo con pesos compartidos en 2 bucles (entry 6 + core 8x2 + exit 6 = 20 capas fisicas, 28 efectivas), 3:1 Gated DeltaNet / GQA, Engram de 2/3-gramas, MTP de entrenamiento |
| Parametros totales | 1.011.048.849 (~1,01B) |
| Parametros activos | No es MoE. Nucleo fisico: 661.049.233; tabla Engram activa: 349.999.616 |
| Longitud de contexto | 4.096 nativa; 16.384 max_position_embeddings (RoPE base 50.000) |
| Tipos de cuantizacion | No disponible (solo se menciona BF16 para pesos: `model_bf16.safetensors` y `engram_bf16.safetensors`) |
| Idiomas soportados | Ingles (en), aleman (de) y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (split core/Engram: `model_bf16.safetensors` + `engram_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo organiza su profundidad en tres tramos. El tramo de entrada consta de 6 bloques GQA estandar (entrada 0 genera `v0` para Value Residuals estilo ResFormer; la Engram se inyecta estrictamente tras la capa 2). El nucleo consta de 8 bloques fisicos compartidos entre 2 bucles, con FiLM AdaRMSNorm por bucle (`loop_film_attn`, `loop_film_mlp`), embeddings de bucle aprendidos (`loop_emb`) y mezcla residual (`loop_alpha`). El tramo de salida tiene 6 bloques GQA, RMSNorm y una LM head atada, mas una cabecera de Multi-Token Prediction `t+2` solo de entrenamiento que se desactiva automaticamente en `eval()`. El enrutamiento es 100% causal, con profundidad de recursion fija.

Del nucleo, 6 bloques usan Gated DeltaNet paralelizable por trozos con estado recurrente O(1) por cabeza y recurrencia interna estrictamente en `float32` para estabilidad FP16/BF16; cada cuarto bloque usa GQA completo (16 cabezas de consulta, 4 KV, `head_dim` 96, QK-Norm, RoPE). El despacho usa kernels Triton de `fla-core` en CUDA/ROCm compatibles y, si no, un solver triangular WY chunkwise en PyTorch puro en CPU, MPS o Windows. La memoria Engram es una tabla hash de 683.593 x 512 para 2-gramas y 3-gramas, inyectada con `RMSNorm -> Linear(512, 1536) -> tanh(gate)` tras la capa 2; se inicializa con gate a 0.0 (identidad exacta en el paso 0) y admite offload a CPU con `model.set_engram_cpu_offload(True)`.

Hiperparametros clave: `hidden_size` 1536, SwiGLU `d_ff` 4352, `max_loops` 3 (configuracion activa en 2), `deltanet_chunk_size` 64, tokenizador BPE byte-level de 65.536 tokens en `uint16` (bos=65472, eos=65473, pad=65474). En entrenamiento se aplican `mtp_weight` 0.2 y `z_loss_weight` 1e-4, desactivados en evaluacion. El modelo se entrena de forma descentralizada con DiLoCo; no se detallan composicion del dataset, ni si hay RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (plantilla de chat incluida en `chat_template.jinja`).
- Soporte para codigo y razonamiento matematico, segun la cobertura del tokenizador y las etiquetas reservadas de chat, tool y razonamiento.
- Capacidad multilingue limitada: ingles y aleman.
- Contexto nativo de 4.096 tokens (hasta 16.384 con RoPE).
- Memoria lexica activa de n-gramas 2/3 via Engram, con posibilidad de descargarla a CPU.
- Multi-Token Prediction solo durante entrenamiento (no inferencia).
- Tool calling / function calling: etiquetas reservadas presentes, pero capacidad no verificable sin pesos entrenados.
- Agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el autor describe el modelo como vista previa de arquitectura.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Prototipado de arquitecturas largas y profundas: usando `config.json` y `CrowdV17ForCausalLM.param_breakdown()`, el modelo sirve como banco de pruebas de un nucleo de pesos compartidos con 28 capas efectivas antes de asignar presupuesto de entrenamiento.
- Investigacion en entrenamiento descentralizado (DiLoCo): el layout de checkpoint partido permite a contribuyentes con GPUs de consumo subir y descargar solo el nucleo BF16 o la tabla Engram segun ancho de banda y VRAM.
- Comparativas de eficiencia DeltaNet vs GQA: el hibrido 3:1 con conmutacion automatica entre kernels Triton y PyTorch puro permite medir throughput y calidad por bloque en CUDA/ROCm y CPU.
- Benchmarking de memoria Engram: la tabla de n-gramas con offload a CPU es adecuada para estudiar el impacto de memoria lexica explicita en perplejidad y latencia con equipos de poca VRAM.
- Desarrollo de pipelines de tokenizacion code/multilingue: el BPE de 65.536 tokens en uint16 se puede evaluar en fertilidad sobre corpus de codigo y aleman para validar el costo cero de almacenamiento.
- Evaluacion de estabilidad numerica en hipotesis de cuantizacion: las recurrencias DeltaNet en float32 y el gate inicializado a cero permiten reproducir condiciones controladas de entrenamiento e inferencia mixta FP16/BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card es explicita: aun no existen pesos entrenados, solo el configuracion de la arquitectura y el tokenizador. Se ha entrenado sobre 13B tokens, pero no se reportan metricas de evaluacion ni comparaciones numericas.

## Requisitos de hardware

- VRAM para inferencia (estimacion a partir del tamano): ~2,0 GB en BF16 para ~1,01B parametros, mas cache KV de 16 cabezas de consulta y 4 KV con contexto de 4.096 a 16.384 tokens. Con cuantizacion a 4 bits el peso rondaria ~0,5-0,6 GB, aunque no se publican pesos cuantizados.
- GPUs recomendadas: H100, A100 o L40S para entrenamiento y evaluacion a escala; RTX 4090 o GPUs AMD Radeon con ROCm para contribuyentes y pruebas de consumo.
- ¿Cabe en GPU de consumo? Si: los 1,01B en BF16 caben en cualquier GPU con 4 GB o mas; el offload de Engram a CPU reduce aun mas el requisito de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere codigo custom). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no haber pesos, esos backends no son aplicables todavia.
- Latencia y throughput: no disponibles. El autor indica que los kernels `fla-core` aceleran los bloques DeltaNet en CUDA/ROCm, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Crowd-v1.7 | ~1,01B (661M nucleo + 350M Engram) | 4.096 nativo / 16.384 RoPE | Apache-2.0 | Vista previa de arquitectura, sin pesos entrenados |
| Llama 3.2 1B | ~1,24B | 128.000 tokens | Llama 3.2 Community | Pesos entrenados disponibles |
| Gemma 3 1B | ~1,0B | 32.000 tokens | Gemma Terms of Use | Pesos entrenados disponibles |
| Mamba-2 1.3B (referencia) | ~1,3B | 2.048-16.384 segun config | Apache-2.0 | Pesos disponibles en versiones de investigacion |

La comparativa es cualitativa: Crowd-v1.7 no tiene aun los tiempos ni los pesoss para medir calidad frente a Llama 3.2 1B o Gemma 3 1B. Su ventaja documentada es arquitectonica (28 capas efectivas, hibrido DeltaNet/GQA y memoria Engram offloadable) y de entrenamiento descentralizado; sus desventajas son la falta de pesos y un contexto nativo menor.

## Limitaciones y advertencias

- Sin pesos entrenados publicados: la model card declara que no existen todavia; el repositorio se describe como vista previa de arquitectura y trabajo en progreso.
- Entrenamiento incompleto: solo 13B tokens, muy por debajo de los regimenes tipicos para modelos de 1B; las capacidades no se pueden evaluar.
- Cobertura de idiomas limitada: solo ingles, aleman y codigo; no hay soporte verificado de castellano.
- Riesgo de alucinacion y sesgos: no evaluado; al no haber pesos ni benchmarks no hay evidencias sobre sesgos de generacion.
- Requiere codigo custom (`trust_remote_code=True`): la arquitectura no es compatible con Transformers estandar ni con backends de inferencia habituales sin portar el codigo.
- Restriccion de licencia: Apache-2.0 permite uso comercial, pero el codigo custom y los kernels `fla-core` deben auditarse antes de produccion.
- Contexto nativo de 4.096 tokens: aunque RoPE llega a 16.384, no hay validacion de calidad en longitudes extendidas.
- La tabla Engram tiene 683.593 buckets con hash determinista de n-gramas: colisiones y cobertura lexica desconoocidas, sin evaluacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/CrowdGPT/Crowd-v1.7
- Repositorio del constructor de dataset (tokenizador 65k): https://github.com/drluc1/CrowdGPT-Dataset-Builder
- Carpeta del tokenizador: https://github.com/drluc1/CrowdGPT-Dataset-Builder/tree/main/reference/65k
- Perfil de CrowdGPT en Hugging Face: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
