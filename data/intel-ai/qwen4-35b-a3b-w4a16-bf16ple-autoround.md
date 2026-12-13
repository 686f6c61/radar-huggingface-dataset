# intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound es una version cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el equipo intel-ai. Se trata de una cuantizacion de solo pesos (W4A16) en INT4 con grupo de tamano 128 y simetria, generada con la herramienta AutoRound de Intel mediante 200 iteraciones de ajuste SignRound y exportada al formato compressed-tensors (pack-quantized). El objetivo es reducir el peso del modelo de 113,65 GB en BF16 a 65,83 GB sin degradar de forma apreciable la calidad respecto al original.

El modelo base es un transformer disperso de tipo MoE (mezcla de expertos) con 40 capas de decoder, 256 expertos enrutados por capa y un total de 28.030.633.875 parametros segun los safetensors reales del repositorio. Incluye componentes arquitectonicos propios de la familia Qwen4: atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexer, una capa MTP (prediccion de siguiente token para decodificacion especulativa), hiper-conexiones y una tabla de embeddings PLE por n-gramas de 20,48B parametros. Ademas incorpora una torre de vision, por lo que el pipeline es image-text-to-text.

La relevancia de esta ficha es practica: demuestra que una cuantizacion INT4 bien ajustada puede recuperar el rendimiento del modelo BF16 en tareas de razonamiento y matematicas, algo que las cuantizaciones RTN o AWQ+RTN no consiguen segun los datos del autor. Esta pensada para despliegues en produccion con vLLM donde el ahorro de memoria y el throughput importan, siempre que se acepten sus requisitos de compatibilidad (parche de vLLM 0.34) y su licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (qwen4_moe) con atencion lineal Gated DeltaNet, atencion dispersa Qwen + indexer, MTP, hiper-conexiones y torre de vision |
| Parametros totales | 28.030.633.875 (segun safetensors del repo) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B, lo que sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible en la model card; los benchmarks se ejecutaron con max_model_len=4096 |
| Tipos de cuantizacion | W4A16 (INT4 solo pesos, group_size 128, simetrico) en las proyecciones de expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14 shards, 94.312 tensores), formato compressed-tensors pack-quantized |
| Tamano del repo | 65,83 GB (frente a 113,65 GB en BF16) |
| Modelo base | Qwen/Qwen4-35B-A3B (revision c93e56b8, 2026-12-08) |
| Herramienta de cuantizacion | intel/auto-round, 200 iteraciones SignRound, nsamples 128 |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer MoE con 40 capas de decoder y 256 expertos enrutados por capa, complementado con una capa MTP para decodificacion especulativa, atencion lineal Gated DeltaNet, atencion dispersa Qwen con indexer, hiper-conexiones y una tabla de embeddings PLE por n-gramas de 20,48B parametros distribuida en 128 tablas de [1.250.028, 128]. La torre de vision habilita la entrada image-text-to-text. En esta version cuantizada, solo las proyecciones de los expertos enrutados (gate_proj, up_proj, down_proj) se almacenan en INT4; el resto de componentes (PLE, MTP, atencion, router, shared expert, embeddings, LM head y torre de vision) permanece en BF16.

El proceso de cuantizacion no es un simple redondeo: se aplica AutoRound con 200 iteraciones de SignRound sobre 128 muestras de calibracion, con un scope de capas explicitamente ignoradas (mtp, self_attn, linear_attn, shared_expert, mlp.gate, shared_expert_gate, hyper_connection, ple.conv1d, ple.key_proj, ple.value_proj, ple.norm_, visual, embed_tokens, lm_head, ple_embedding). El autor reporta que solo este ajuste de 200 iteraciones recupera MMLU y GSM8K; RTN simple y AWQ+RTN pierden entre 0,7 y 1,8 puntos en GSM8K. El coste de ajuste fue de aproximadamente 50 minutos en una H200. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento en MMLU y GSM8K practicamente identico al modelo BF16.
- Razonamiento matematico de varios pasos (GSM8K strict, 5-shot, 92,95 frente a 92,65 del BF16).
- Comprension multimodal image-text-to-text gracias a la torre de vision conservada en BF16.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque es esperable en la familia Qwen4; no se debe asumir sin validacion.
- Capacidades de agente y razonamiento multi-paso: el modelo base incluye MTP y atencion dispersa, pero la model card advierte que la capa MTP no fue validada en esta version.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: los benchmarks se ejecutaron con thinking off; no se documenta el comportamiento con thinking activado en esta cuantizacion.

## Casos de uso

- Despliegue de inferencia en produccion con vLLM: el modelo esta pensado para servirse con `vllm serve` usando `--moe-backend marlin`; el ahorro de 47,82 GB frente al BF16 permite usar menos GPUs o GPUs de menor VRAM para el mismo modelo.
- Razonamiento matematico y resolucion de problemas: GSM8K strict se mantiene en 92,95, por lo que es adecuado para asistentes de calculo, tutoria STEM y verificacion de operaciones donde no se puede permitir la perdida de precision tipica de cuantizaciones RTN.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible (AutoRound W4A16 frente a RTN y AWQ+RTN) para equipos que investigan compresion de modelos MoE.
- Procesamiento de documentos con imagen y texto: al conservar la torre de vision en BF16, puede usarse para extraccion de informacion de capturas, formularios o graficos, aunque el autor no publica benchmarks de vision.
- Clasificacion y respuesta a preguntas sobre conocimiento general: PIQA (80,25) y MMLU (82,02) estan al nivel o por encima del BF16, lo que lo hace apto para sistemas de QA y filtrado semantico.
- Base para fine-tuning ligero o adaptacion con LoRA: al estar en formato compressed-tensors y transformers, puede integrarse en pipelines de ajuste eficiente, aunque la cuantizacion INT4 de los expertos limita el ajuste completo de esos pesos.
- Servicio de chat multi-turno con contexto moderado: con max_model_len=4096 validado, es adecuado para conversaciones de atencion al cliente o asistentes internos que no requieran ventanas muy largas.

## Benchmarks y rendimiento

Datos publicados por el autor con lm-evaluation-harness 0.4.13 sobre vLLM 0.34, 2x H200, TP=2, language_model_only=true, max_model_len=4096, max_num_seqs=24, thinking off, seed 42.

| Benchmark | BF16 | W4A16 tuned | Recuperacion |
|---|---:|---:|---:|
| PIQA (acc) | 79,87 | 80,25 | 100,48% |
| HellaSwag (acc) | 65,19 | 64,64 | 99,16% |
| MMLU (acc) | 81,85 | 82,02 | 100,21% |
| GSM8K (strict, 5-shot) | 92,65 | 92,95 | 100,32% |
| Media | 79,89 | 79,96 | 100,09% |

Comparativa interna del autor con otras tecnicas de cuantizacion sobre el mismo scope y harness:

| Metodo | PIQA | HellaSwag | MMLU | GSM8K | Media |
|---|---:|---:|---:|---:|---:|
| BF16 | 79,87 | 65,19 | 81,85 | 92,65 | 79,89 |
| RTN simple | 79,87 | 64,81 | 81,15 | 91,21 | 79,26 |
| AWQ+RTN | 80,03 | 64,94 | 81,19 | 91,21 | 79,34 |
| AutoRound W4A16 (200 iters) | 80,25 | 64,64 | 82,02 | 92,95 | 79,96 |

La mayor caida individual es HellaSwag con 0,55 puntos porcentuales; el gate con max_accuracy_drop=0.01 por tarea resulto GO.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 65,83 GB en safetensors; con overhead de activaciones y cache KV para 4096 tokens, el consumo real supera esa cifra. Para TP=2 en 2x H200 (141 GB cada una) hay margen amplio.
- GPU recomendadas: H200 (configuracion validada por el autor), H100 y A100 80 GB para despliegue en una o dos tarjetas. El autor solo valido TP=2 y probo single-card de forma superficial (smoke test).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) por el tamano del repo; requeriria offload a CPU/RAM, lo que degradaria la latencia.
- Opciones de despliegue: vLLM 0.34.0 con el parche de compatibilidad `patches/evaluate/vllm_qwen4_moe_mxfp8_ple.patch` (alias Qwen4Moe a Qwen4Exp y shim de padding de hiper-conexion), backend MoE marlin, `--enforce-eager` y `--no-enable-prefix-caching`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 28,03B (safetensors) | no disponible | safetensors BF16 | Apache 2.0 | Referencia de calidad; 113,65 GB |
| Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 28,03B | no disponible | compressed-tensors INT4 | Apache 2.0 | 65,83 GB; recupera MMLU y GSM8K |
| Qwen4-35B-A3B W4A16 RTN (misma scope) | 28,03B | no disponible | INT4 | Apache 2.0 | Media 79,26; GSM8K -1,8 pp |
| Qwen4-35B-A3B W4A16 AWQ+RTN (misma scope) | 28,03B | no disponible | INT4 | Apache 2.0 | Media 79,34; GSM8K -1,44 pp |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, alternativas MoE de otros laboratorios) en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte explicitamente que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion fiable sin verificacion.
- Sesgos y contenido ofensivo: la model card reconoce la posibilidad de generar salidas obscenas, sesgadas u ofensivas por las limitaciones del modelo base y sus datasets; se recomienda realizar pruebas de seguridad antes de desplegar.
- Idiomas: no se documenta la cobertura linguistica; no se puede asumir soporte multilingue sin validacion.
- Contexto: los benchmarks se ejecutaron con max_model_len=4096; no se valido el rendimiento con ventanas mas largas, aunque el modelo base probablemente soporte mas.
- MTP no validado: la capa MTP (decodificacion especulativa) permanece en BF16 pero no fue probada; no se debe asumir aceleracion por especulacion.
- PLE solo validado en modo device-resident (pinned=False); el modo con memoria fijada no esta verificado.
- Compatibilidad: requiere el parche de vLLM 0.34 porque no hay registro nativo de Qwen4MoeForConditionalGeneration; sin el parche, el servicio falla.
- Backend MoE: es necesario fijar `--moe-backend marlin`; de lo contrario, compressed-tensors puede elegir HUMMING y compilar con NVRTC en el primer uso.
- Single-card: solo se hizo smoke test; el rendimiento en una sola GPU no esta caracterizado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor recomienda consultar a un abogado antes de usos comerciales y no ofrece asesoramiento legal.
- Vision: la torre de vision se conserva en BF16 pero no se publican benchmarks multimodales; su calidad en esta cuantizacion no esta medida.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound (arXiv 2309.05516): https://arxiv.org/abs/2309.05516
