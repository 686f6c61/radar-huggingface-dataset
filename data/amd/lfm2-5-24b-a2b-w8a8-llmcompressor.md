# amd/LFM2.5-24B-A2B-w8a8-llmcompressor

## Resumen

LFM2.5-24B-A2B-w8a8-llmcompressor es una version cuantizada a 8 bits del modelo LiquidAI/LFM2.5-24B-A2B, publicada por AMD el 22 de diciembre de 2026. El modelo base es un transformer hibrido de tipo MoE (arquitectura `Lfm2MoeForCausalLM`) con 23.971.587.712 parametros totales, del que no se especifica el numero de parametros activos en la informacion disponible. La cuantizacion la ha realizado AMD con LLM Compressor v0.14.0 mediante el algoritmo Round-to-Nearest (RTN), sin necesidad de conjunto de calibracion.

El objetivo de esta variante es habilitar inferencia en CPU sobre procesadores AMD EPYC mediante ZenDNN, reduciendo el peso en disco de 44,7 GiB a 22,6 GiB (aproximadamente un 49 % menos). El checkpoint usa el formato `compressed-tensors` con pesos INT8 simetricos por canal (estaticos) y activaciones INT8 simetricas por token (dinamicas), con 7.402 tensores cuantizados: los 64 expertos de cada una de las 38 capas MoE, el feed-forward denso de las capas 0 y 1, las proyecciones de las 30 capas de convolucion corta y las proyecciones q/k/v/out de las 10 capas de atencion completa.

Es relevante porque demuestra un flujo de cuantizacion W8A8 de un modelo MoE hibrido grande pensado para servidores de CPU, un nicho donde las alternativas cuantizadas suelen limitarse a GPUs. La evaluacion publicada en GSM8K (5-shot) muestra una recuperacion del 100,66 % frente al baseline BF16 (0,9257 frente a 0,9196).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2MoeForCausalLM (transformer hibrido MoE: 30 capas de convolucion corta + 10 capas de atencion completa, 40 capas en total) |
| Parametros totales | 23.971.587.712 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 (INT8 pesos simetricos por canal estaticos + INT8 activaciones simetricas por token dinamicas); routers, sesgos de experto, kernel de convolucion depthwise, embeddings y normas en BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors en formato compressed-tensors (repo de 24,3 GB) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B emplea una arquitectura MoE hibrida con 40 capas: 30 usan un mixer de convolucion corta y 10 usan atencion completa. El bloque MoE contiene 64 expertos por capa en 38 capas, ademas de un feed-forward denso en las capas 0 y 1. Los routers (`feed_forward.gate`) y el sesgo por experto (`feed_forward.expert_bias`) se mantienen en BF16 porque sus logits determinan la seleccion top-4 de expertos y un error de redondeo a 8 bits podria alterar que expertos se ejecutan. Tambien permanecen en BF16 el kernel depthwise de convolucion, `embed_tokens` (atado a `lm_head`, por lo que el checkpoint no guarda una cabeza separada) y todas las normas (`operator_norm`, `ffn_norm`, `embedding_norm` y layer norms de q/k).

La cuantizacion se aplico con LLM Compressor v0.14.0 usando el modificador `QuantizationModifier(scheme="W8A8", targets=["Linear"])` e ignorando `lm_head`. Al ser RTN un metodo data-free, no se requirio conjunto de calibracion. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. Las innovaciones tecnicas destacables son la intercalacion de convolucion corta y atencion completa (un diseno hibrido de mezcladores de tokens) y el esquema de cuantizacion selectiva que preserva en BF16 los modulos sensibles a la precision.

## Capacidades

- Generacion de texto en ingles con pipeline `text-generation` y soporte de plantilla de chat (conversacional, segun los tags del Hub).
- Razonamiento y matematicas: la evaluacion publicada en GSM8K 5-shot alcanza 0,9257, lo que indica capacidad solida de resolucion de problemas matematicos de varios pasos.
- Razonamiento multi-paso y uso conversacional multi-turno, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Capacidad MoE con 64 expertos por capa en 38 capas, lo que permite enrutamiento disperso por token (numero de parametros activos no disponible).
- Compatibilidad con `endpoints_compatible` segun los tags del Hub.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Inferencia en servidores AMD EPYC sin GPU: el modelo esta optimizado para CPU via ZenDNN v6.2.0, con un peso en disco de 22,6 GiB que cabe en la memoria de un nodo EPYC tipico y evita el coste de aceleradores dedicados.
- Atencion al cliente automatizada en ingles: el modelo es conversacional y soporta plantilla de chat, por lo que puede gestionar dialogos multi-turno; la ventana de contexto no esta documentada, asi que habria que validarla antes de desplegar historiales largos.
- Resolucion de problemas matematicos en pipelines de analisis: con 0,9257 en GSM8K 5-shot, es adecuado para tareas de aritmetica de varios pasos en procesos batch sobre CPU.
- Servicio de generacion de texto en entornos con restricciones de GPU: al ejecutarse con vLLM v0.35.0 sobre CPU, encaja en infraestructuras donde no hay aceleradores disponibles o donde se quiere liberar GPU para otras cargas.
- Evaluacion comparativa de cuantizacion: sirve como referencia reproducible de un flujo W8A8 con LLM Compressor sobre un MoE hibrido, util para equipos que quieran replicar la receta en otros modelos.
- Despliegue en contenedores Linux con stack fijado: la combinacion de versiones (PyTorch 2.13.0+cpu, ZenTorch 2.14.0.5, Transformers 5.17.0) permite empaquetar una imagen determinista para inferencia en produccion.
- Procesamiento por lotes de texto en ingles en nodos de CPU: el formato compressed-tensors y la integracion con vLLM facilitan el batching automatico (`--batch_size auto` en lm-evaluation-harness).

## Benchmarks y rendimiento

| Benchmark | BF16 Baseline | W8A8 (este modelo) | Recuperacion |
|---|---|---|---|
| GSM8K (5-shot) | 0.9196 | 0.9257 | 100.66% |

Evaluado con lm-evaluation-harness y el motor vLLM, con `max_gen_toks=2048` y plantilla de chat aplicada. No se han publicado resultados de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para inferencia en CPU y la model card indica explicitamente que no esta pensado para GPU.
- GPU recomendadas: ninguna; el hardware soportado es AMD EPYC (CPU inference).
- Cabe en consumer GPU: no procede, al estar orientado a CPU y no estar destinado a GPU.
- Memoria en disco: 22,6 GiB (frente a 44,7 GiB del BF16); el repo del Hub ocupa 24,3 GB.
- Opciones de despliegue: vLLM v0.35.0 sobre CPU con ZenDNN v6.2.0, ZenTorch v2.14.0.5, PyTorch v2.13.0+cpu y Transformers v5.17.0. Tambien es cargable con la libreria transformers.
- Sistema operativo preferido: Linux.
- Configuracion de OpenMP: requiere `LD_PRELOAD` con `libomp.so` (LLVM OpenMP) o `libiomp5.so` (Intel OpenMP) antes de lanzar vLLM o cualquier script de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| amd/LFM2.5-24B-A2B-w8a8-llmcompressor | 23.971.587.712 | no disponible | W8A8 INT8 (compressed-tensors) | lfm1.0 | AMD EPYC (CPU) |
| LiquidAI/LFM2.5-24B-A2B | no disponible en la informacion | no disponible | BF16 | lfm1.0 | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion es el modelo base sin cuantizar, del que se conoce el peso en disco (44,7 GiB) pero no sus especificaciones completas de parametros activos ni contexto. No se dispone de datos de otros modelos de la misma categoria para comparar.

## Limitaciones y advertencias

- Bloqueo de version: compatible con ZenDNN v6.2.0, ZenTorch v2.14.0.5 y PyTorch v2.13.0+cpu; puede no cargar correctamente en otras versiones.
- Solo CPU: optimizado para inferencia en AMD EPYC via ZenDNN; no esta destinado a inferencia en GPU.
- Idiomas: solo ingles segun los metadatos; no se documenta soporte multilingue.
- Longitud de contexto no documentada, lo que limita la planificacion de cargas con historiales largos.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los modelos de lenguaje generativos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia lfm1.0 (etiquetada como "other"): hay que revisar el archivo LICENSE antes de uso comercial, ya que no se detallan las restricciones en la model card.
- La cuantizacion W8A8 puede degradar tareas distintas de GSM8K; solo se ha publicado la recuperacion en ese benchmark.
- Requiere configurar `LD_PRELOAD` con la libreria OpenMP adecuada para un rendimiento optimo, lo que anade complejidad operativa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/amd/LFM2.5-24B-A2B-w8a8-llmcompressor
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- vLLM: https://docs.vllm.ai/en/latest/
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
