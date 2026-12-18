# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (framework MLX) del modelo Qwen4-35B-A3B, publicada por el usuario hletrd. El modelo base es un lenguaje causal con encoder de vision desarrollado por Qwen, con arquitectura MoE hibrida que combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), disenada para contextos de hasta 1.000.000 de tokens.

La variante publicada aplica una "abliteracion agresiva" (v4) en las capas 4-39 para eliminar los mecanismos de rechazo del modelo base, reduciendo la tasa de rechazo en HarmBench-200 del 97,5 % al 0,0 %. Incluye ademas un drafter MTP opcional en 8 bits (912,9 MB) para decodificacion especulativa en oMLX.

Es relevante para desarrolladores que trabajan en entornos locales de Apple Silicon y necesitan un modelo MoE de gran contexto sin restricciones de contenido, con pesos ya cuantizados y listos para `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con encoder de vision; hibrida Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE |
| Parametros totales | 35B (mas 20B de n-gram embedding y 2B de MTP) |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 tokens (nativo, segun el modelo base) |
| Tipos de cuantizacion | 6 bits (MLX); drafter MTP opcional en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 47,1 GB en repo (46,173 GB sin drafter MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un layout de 40 capas con 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidos de 1 x (Qwen Sparse Attention -> MoE). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, dimension de RoPE 64 y un indexador MQA de 4 cabezas de query y 1 de key compartida (dimension 128), con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. La dimension oculta es 2048, el embedding de tokens es de 248.320 (padded) y se anaden 10.000.000 de n-gram embeddings (bigramas/trigramas) en la capa 2. El bloque Gated Residual tiene 4 ramas.

El modelo base se entrena en dos fases (pre-entrenamiento y post-entrenamiento), aunque la model card no detalla el numero de tokens ni la composicion del dataset. La cuantizacion de hletrd aplica una ortogonalizacion ortogonal con preservacion de norma en 3 pasadas sobre las capas 4-39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y el tower de vision. El resultado medido es una caida de la tasa de rechazo en HarmBench-200 de 97,5 % a 0,0 % (0/200), de 96,7 % a 0,0 % en modo thinking y 0,0 % en XSTest/Alpaca safe, con un KL medio frente al base de 0,1617 sobre 3 textos.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional.
- Capacidades de vision gracias al encoder de vision incluido en el modelo base.
- Capacidades agenticas de largo horizonte: el modelo base esta disenado para tareas de conocimiento sostenidas y flujos de trabajo multi-paso.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (segun el modelo base).
- Soporte de tool calling y function calling (heredado del modelo base; no se detalla en la model card de la cuantizacion).
- Contexto nativo de 1.000.000 de tokens con atencion lineal y dispersa que reduce la huella de cache.
- Modo thinking con niveles de esfuerzo (heredado del modelo base).
- Decodificacion especulativa mediante el drafter MTP opcional en 8 bits para oMLX >= 0.8.6rc1.
- Multilingue: no se especifican idiomas concretos en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: con 46,2 GB de pesos en 6 bits, se puede ejecutar en un Mac Studio con 64 GB o mas de RAM unificada mediante `mlx-lm`, ofreciendo respuestas sin filtros de contenido para investigacion de seguridad o pruebas de red teaming.
- Analisis de documentos largos: el contexto nativo de 1.000.000 de tokens permite procesar libros completos, bases de codigo o expedientes extensos en una sola pasada, con una cache reducida gracias a la atencion lineal y dispersa.
- Red teaming y evaluacion de seguridad: la abliteracion al 0,0 % de rechazo en HarmBench-200 lo hace util para generar casos de prueba adversarios y medir la robustez de otros sistemas.
- Generacion de codigo en pipelines locales: puede integrarse en flujos de desarrollo en macOS para autocompletar, refactorizar y documentar codigo sin depender de APIs externas.
- Agentes de largo horizonte: el modelo base esta optimizado para tareas agenticas sostenidas, por lo que sirve para automatizar flujos de trabajo con multiples pasos y llamadas a herramientas.
- Desarrollo frontend y creativo asistido: el encoder de vision y las capacidades de codigo permiten iterar sobre interfaces y activos visuales describiendo cambios en lenguaje natural.
- Prototipado rapido en investigacion: al estar cuantizado y listo para MLX, permite experimentar con un MoE de 35B/3B activos sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al modelo abliterado en BF16, medidas en MLX nativo sobre WikiText-2 (80), chat (40) y texto reservado (40) con contexto 512:

| Metrica | MLX 6bit |
|---|---|
| Tamano | 47,086 GB (46,173 GB sin drafter MTP) |
| KL medio | 0,034213 |
| WikiText-2 KL / top-1 | 0,036474 / 92,30 % |
| Chat KL / top-1 | 0,023047 / 95,07 % |
| Held-out KL / top-1 | 0,043117 / 92,19 % |
| Respuestas correctas | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 47,1 GB para los pesos en 6 bits; 46,2 GB si se omite el drafter MTP. Con overhead de inferencia se recomienda al menos 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio M2/M3 Ultra de 64 GB o 128 GB, MacBook Pro M3/M4 Max de 64 GB o 128 GB). No es compatible con GPU NVIDIA en su formato MLX actual.
- Cabe en consumer GPU: si, en equipos Apple Silicon de gama alta con 64 GB o mas; no cabe en GPUs consumer NVIDIA de 24 GB en este formato.
- Opciones de despliegue: `mlx-lm` (generacion directa), oMLX >= 0.8.6rc1 con `mtp_enabled = true` para decodificacion especulativa. Para el modelo base en formato Transformers se mencionan vLLM, SGLang y TokenSpeed, pero no aplican directamente a esta cuantizacion MLX.
- Latencia y throughput: no disponibles. La model card indica que si los pesos superan el 70 % de la RAM se active `qwen4_ple_ssd_offload`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | safetensors (Transformers) | Modelo original con filtros de rechazo; compatible con vLLM, SGLang, TokenSpeed |
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | safetensors (MLX, 6 bits) | Abliterado (0 % rechazo en HarmBench-200), solo Apple Silicon |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Modelo insignia de la serie Qwen4, ultraesparso para agentes de largo horizonte |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad, por lo que el modelo puede generar contenido danino o inapropiado sin filtros; no es apto para despliegues de cara al publico sin moderacion adicional.
- Riesgo de alucinacion presente, como en cualquier LLM; la cuantizacion a 6 bits anade una degradacion adicional medible (KL medio 0,034 frente al BF16 abliterado).
- La cuantizacion solo es compatible con el ecosistema MLX de Apple Silicon; no se puede cargar directamente en vLLM, llama.cpp ni TGI.
- Los pesos ocupan 47,1 GB, lo que exige equipos con 64 GB o mas de memoria unificada; en configuraciones ajustadas puede requerir offload a SSD (`qwen4_ple_ssd_offload`).
- No se especifican los idiomas soportados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- El drafter MTP solo funciona en oMLX >= 0.8.6rc1; en otras herramientas se ignora.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks MTP (referenciado en la model card): ./BENCHMARKS.md en el repositorio del modelo
