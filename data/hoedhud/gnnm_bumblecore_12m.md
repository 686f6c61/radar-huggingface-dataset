# Hoedhud/GNNM_bumblecore_12m

## Resumen

GNNM-BumbleCore-12M (identificador interno `BumbleCore-12M-GK-v1.1`) es un modelo de lenguaje decoder-only de 11,24 millones de parametros desarrollado por el autor independiente Hoedhud dentro del proyecto GajahMada AI. Se trata de un checkpoint experimental entrenado desde cero en una unica GPU Tesla T4 y disenado especificamente para el runtime propietario `GNNMTransformer` (Pre-Norm RMSNorm, RoPE, atencion causal multi-cabeza y SwiGLU), no para la pila estandar de Hugging Face `AutoModelForCausalLM`.

El modelo es bilingue indonesio-ingles, con un tokenizador BPE a nivel de byte propio de vocabulario reducido (1.619 tokens) y una ventana de contexto de solo 512 tokens. Su proposito declarado no es funcionar como oraculo factual autonomo, sino integrarse como componente generativo detras del motor de arbitraje de respuestas (U-UAAE) y del sistema de RAG hibrido con inteligencia web automatica (AWI) del proyecto GajahMada AI.

Es relevante ahora unicamente como pieza de investigacion sobre entrenamiento de transformers de escala muy reducida: demuestra que con 19,36 millones de tokens procesados y dos fases (pretraining continuado y SFT) se puede reducir la perplexity de validacion de 1.850 a 7,73, aunque la precision generativa real medida sobre 105 preguntas se queda en el 4,76 % y la tasa de alucinacion en el 95,24 %. No es un modelo apto para produccion sin retrieval obligatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only propietario `GNNMTransformer` (Pre-Norm RMSNorm, RoPE, MHA causal, SwiGLU, embeddings atados) |
| Parametros totales | 11.243.520 (11,24 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | Indonesio (`id`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `model.pt` en FP32 (~45 MB); no usa safetensors ni GGUF |
| Dimension oculta (`d_model`) | 384 |
| Capas (`n_layers`) | 6 |
| Cabezas de atencion / KV | 6 / 6 (`head_dim = 64`) |
| Feed-forward (`d_ff`) | 1.024 (SwiGLU) |
| Tokenizador | Byte-Level BPE nativo `GNNMBPETokenizer`, `vocab_size = 1.619` |
| SHA-256 del modelo | `013e19a1badfe2599d3820e75442d50fd149e1ea6503640b212faea6f7f89e3d` |
| SHA-256 del tokenizador | `bbe62059ee06e1e6f348425c5d5fad788a321ba621c82c1fdd3e40aaae3a0014` |
| Libreria | `gajahmada-gnnm` (runtime propio `BumbleCoreInferenceRuntime`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico de 6 capas y 384 dimensiones ocultas, con normalizacion previa mediante RMSNorm, embeddings posicionales rotatorios (RoPE), atencion multi-cabeza causal con 6 cabezas de dimension 64 (sin GQA, ya que `n_kv_heads = 6`), capa feed-forward SwiGLU de 1.024 unidades y embeddings de entrada y salida atados. El tokenizador es un BPE a nivel de byte propio con un vocabulario muy pequeno de 1.619 tokens, lo que reduce el coste de la matriz de embeddings pero penaliza la eficiencia de compresion del texto.

El entrenamiento se realizo en una Tesla T4 (14,56 GB de VRAM) en Google Colab y consta de dos fases. La primera, pretraining continuado (CPT), duro 4.000 pasos con `lr = 5e-4` (coseno), `batch_size = 12`, `seq_len = 512`, `weight_decay = 0.02` y `grad_clip = 1.0`, y llevo la perdida de entrenamiento de 7,44451 a 2,00987 con `val_loss = 2,40291`. La segunda, SFT, duro 800 pasos con `lr = 2e-4`, alcanzando `train_loss` de 2,46931 a 1,99858 y `val_loss = 2,04544` (mejor perplexity de validacion 7,733). En total se procesaron 19.362.806 tokens a 21.769,5 tokens/s durante 889,45 s.

El corpus de conocimiento es el `Shared Knowledge Corpus v1.1`, con 25.294 registros validados en 12 dominios: 25.000 proceden de `wikimedia/wikipedia` (versiones `20231101.id` y `20231101.en`, licencia CC-BY-SA-4.0) y 294 de `gajahmada_curated_gk_v1` (Apache 2.0). Los splits son 90/5/5 agrupados (22.718 de entrenamiento, 1.202 de validacion, 1.374 de test), con auditoria de fuga y contradiccion a cero. La distribucion linguistica es 70,3 % indonesio (17.788 registros) y 29,7 % ingles (7.506). No se documenta RLHF ni DPO; solo SFT supervisado. El presupuesto de tokens esta muy por debajo del criterio Chinchilla: 19,36 M frente a los ~225 M recomendados para 11,2 M de parametros, es decir, un 8,6 %.

## Capacidades

- Generacion de texto bilingue indonesio-ingles en dominios de conocimiento general.
- Respuesta a preguntas factuales simples extraidas del corpus de Wikipedia, con calidad limitada (4,76 % de acierto generativo real medido).
- Cierta resistencia a la alucinacion en la suite especifica del benchmark (20,0 % en `hallucination_resist`), aunque la tasa global de alucinacion sigue siendo del 95,24 %.
- Generacion condicionada por prompt con control de temperatura y `max_new_tokens` a traves del runtime `BumbleCoreInferenceRuntime`.
- Despliegue como servicio HTTP mediante el `BumbleCore Inference Gateway` (script `run_bumblecore_inference_server.py`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explicito (no hay etiquetas think).
- No dispone de vision, audio ni otras modalidades.
- No se documenta capacidad de agente ni de planificacion.

## Casos de uso

- Investigacion sobre entrenamiento de transformers de escala minima: el checkpoint sirve como referencia reproducible para estudiar la relacion entre presupuesto de tokens, perplexity y precision generativa en modelos de ~11 M de parametros, con todos los hiperparametros y hashes publicados.
- Pruebas de integracion del runtime GajahMada: util para validar el pipeline `download_hf_checkpoint` + `BumbleCoreInferenceRuntime` antes de desplegar checkpoints mayores del mismo proyecto, ya que el modelo pesa solo ~45 MB y arranca en cualquier GPU.
- Generacion de texto de relleno o sintetico en indonesio para tareas de data augmentation o pruebas de carga de sistemas downstream, aceptando que el contenido no sea factualmente fiable.
- Componente generativo dentro de una arquitectura RAG obligatoria: el propio autor lo disena para operar detras del motor U-UAAE y del sistema AWI, donde el retrieval aporta los hechos y el modelo solo reformula; en ese rol su tamano minimo reduce coste y latencia.
- Servicio HTTP ligero en entornos con recursos muy limitados (por ejemplo, una instancia pequeña de Vercel o un contenedor sin GPU) mediante el gateway incluido, para demos o tests de extremo a extremo del stack GajahMada.
- Banco de pruebas de evaluacion de alucinacion y abstención: dado que el benchmark `GNNM-GK-Benchmark-v1.1` mide resistencia a la alucinacion y abstención, el modelo puede usarse como caso base negativo (abstention accuracy 0,00 %) al comparar futuros checkpoints.
- Educacion y divulgacion: ejemplo didactico de un transformer completo (tokenizador BPE a nivel de byte, RoPE, SwiGLU, RMSNorm) con pesos y codigo disponibles para explicar cada componente.

## Benchmarks y rendimiento

Resultados sobre el `GNNM-GK-Benchmark-v1.1` (1.000 preguntas held-out, 7 suites, sin solapamiento con entrenamiento), comparando el checkpoint base `gnnm-01-12m` con `BumbleCore-12M-GK-v1.1`:

| Metrica | Baseline `gnnm-01-12m` | `BumbleCore-12M-GK-v1.1` | Delta |
|---|---|---|---|
| Perdida CE / PPL de validacion | 7,52295 / 1.850,0 | 2,04544 / 7,733 | -5,478 |
| Perdida CE en benchmark (1.000 preguntas) | 7,49138 | 3,35551 | -4,136 |
| Perplexity en benchmark | 1.792,524 | 28,66 | 62,5x mejor |
| Precision generativa real (105 preguntas) | 0,00 % | 4,76 % (`static` 13,33 %, `hallucination_resist` 20,0 %) | +4,76 pp |
| Tasa de alucinacion | 100,0 % | 95,24 % | -4,76 pp |
| Precision de abstención | 0,00 % | 0,00 % | 0,00 pp |

No se han publicado resultados en benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K, ARC, HellaSwag) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~45 MB de pesos mas activaciones para 512 tokens); cabe holgadamente en cualquier GPU consumer, iGPU o incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el entrenamiento se realizo en una NVIDIA Tesla T4 (14,56 GB), pero la inferencia no requiere esa clase de hardware.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: exclusivamente el runtime nativo `gajahmada_ai.gnnm.inference.BumbleCoreInferenceRuntime` y el `BumbleCore Inference Gateway` (script `scripts/run_bumblecore_inference_server.py`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque los pesos usan nombres de tensor propios y no el formato `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponibles para inferencia; el autor solo reporta throughput de entrenamiento de 21.769,5 tokens/s en Tesla T4.
- Instalacion: `pip install torch git+https://github.com/hoed/gajahmada-ai.git`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime | Rendimiento publicado |
|---|---|---|---|---|---|---|
| GNNM-BumbleCore-12M | 11,24 M | 512 | id, en | Apache 2.0 | PyTorch `.pt`, runtime propio | PPL 7,733 en validacion; 4,76 % de acierto generativo |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 | en (multilingue limitado) | Apache 2.0 | safetensors, transformers/vLLM/llama.cpp | Benchmarks publicos disponibles en su model card |
| Pythia-14M (EleutherAI) | 14 M | 2.048 | en | Apache 2.0 | safetensors, transformers | Benchmarks publicos (Pythia suite) |
| TinyLlama-1.1B | 1,1 B | 2.048 | en (multilingue parcial) | Apache 2.0 | safetensors, GGUF, amplio ecosistema | Benchmarks publicos |

La comparacion directa con SmolLM-135M, Pythia-14M o TinyLlama no es homogenea: BumbleCore-12M esta entrenado con un presupuesto de tokens muy inferior y con un tokenizador de vocabulario mucho mas pequeno, y solo es ejecutable con su runtime propietario. Frente a Pythia-14M, el tamano es similar pero la cobertura linguistica (indonesio) y el ecosistema de despliegue son mucho mas limitados. No se dispone de datos de benchmarks estandar para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Capacidad muy reducida: 11,24 M de parametros y 19,36 M de tokens de entrenamiento, aproximadamente el 8,6 % del presupuesto Chinchilla para ese tamano; la recall factual autonoma es del 4,76 %.
- Tasa de alucinacion del 95,24 % sin retrieval; el autor prohibe explicitamente su uso como oraculo factual, medico, legal o financiero.
- Precision de abstención del 0,00 %: el modelo no sabe decir "no lo se" y responde aunque no tenga la informacion.
- Ventana de contexto de solo 512 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Tokenizador de vocabulario muy pequeno (1.619 tokens), lo que degrada la eficiencia y puede fragmentar agresivamente texto fuera de indonesio e ingles.
- Cobertura linguistica limitada a indonesio e ingles; no se documenta comportamiento en castellano ni en otras lenguas.
- Pesos en formato propietario (`.pt` con nombres de tensor `GNNMTransformer`): no es compatible con `AutoModelForCausalLM`, vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks estandar.
- Dependencia del repositorio `github.com/hoed/gajahmada-ai` y de su runtime para cualquier uso; riesgo de mantenimiento al ser un proyecto unipersonal.
- Estado experimental (`Release GK 1.1`): no hay garantia de estabilidad de API ni de soporte a largo plazo.
- Licencia Apache 2.0 permite uso comercial, pero el corpus de Wikipedia subyacente es CC-BY-SA-4.0; conviene revisar obligaciones de atribucion si se redistribuyen derivados.
- No se documentan sesgos especificos mas alla de los inherentes al corpus de Wikipedia en indonesio e ingles; no hay evaluacion de sesgo publicada.
- Cero descargas y cero likes en Hugging Face en el momento de la consulta: no hay validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_12m
- Repositorio del proyecto: https://github.com/hoed/gajahmada-ai
- Space de ejemplo del gateway: https://huggingface.co/spaces/Hoedhud/gajahmada-bumblecore-12m-gateway
- Dataset de Wikipedia en indonesio: https://huggingface.co/datasets/wikimedia/wikipedia (config `20231101.id`)
- Dataset de Wikipedia en ingles: https://huggingface.co/datasets/wikimedia/wikipedia (config `20231101.en`)
