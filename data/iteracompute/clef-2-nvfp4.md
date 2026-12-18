# IteraCompute/clef-2-NVFP4

## Resumen

IteraCompute/clef-2-NVFP4 es una cuantización mixta en NVFP4 del modelo multimodal Cloudflare/clef-2, un modelo de decisión (decision model) basado en la arquitectura Qwen4MoeForConditionalGeneration (SystemOne). El modelo original evalúa texto, JSON, imágenes o vídeo frente a un esquema de pregunta tipado en un único forward pass, devolviendo probabilidades calibradas. IteraCompute comprime los 80 stacks 3D FusedMoE (40 capas × 256 expertos = 20.480 slices) a NVFP4 con group_size=16 y la tabla Per-Layer Embedding (PLE) de 20B a FP8-E4M3, reduciendo los pesos residentes en GPU de ~67,69 GiB a 24,57 GiB.

La relevancia de esta versión radica en que permite ejecutar un modelo multimodal MoE de gran tamaño en una única GPU de 32 GB (RTX 5090) o 40 GB (A100), con la tabla PLE de 19,07 GiB offloaded a RAM de host o SSD mediante vLLM. El repositorio pesa 47,1 GB en disco y mantiene intactos en BF16 nativo el joint_head de 208,25 MiB, las capas de atención lineal Gated DeltaNet, las capas de atención dispersa QSA, los expertos compartidos, los routers MoE y el encoder de visión, con un SQNR medio de 20,476 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE híbrido: 30 capas Gated DeltaNet + 10 capas QSA sparse attention, 40 capas MoE con 256 expertos enrutados) |
| Parametros totales | no disponible (el repo indica 20B en la tabla PLE y 40 capas × 256 expertos; el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, group_size=16, escalas FP8-E4M3 por bloque, weight_global_scale FP32 por experto), FP8-E4M3 para la tabla PLE; resto en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 emplea la arquitectura Qwen4MoeForConditionalGeneration, un transformer MoE híbrido que combina 30 capas de Gated DeltaNet (atención lineal) con 10 capas de QSA sparse attention (self_attn con Indexer), 40 capas MoE con 256 expertos enrutados más expertos compartidos, 334 hyper-connections y un encoder de visión con 333 tensores. El modelo está diseñado como "decision model": evalúa una entrada multimodal (texto, JSON, imagen o vídeo) contra un esquema de pregunta tipado y produce logits calibrados mediante un joint_head específico.

Esta versión NVFP4 de IteraCompute cuantiza los 80 stacks 3D FusedMoE a NVFP4 con group_size=16 y comprime la tabla PLE de 20B (128 shards, 38,15 GiB en BF16) a FP8-E4M3 (19,07 GiB), mientras preserva byte a byte en BF16 nativo el joint_head de 208,25 MiB, las 30 capas Gated DeltaNet, las 10 capas QSA con Indexer, los 334 hyper-connections, los 40 expertos compartidos, los routers MoE, el encoder de visión, embed_tokens, lm_head y 31 tensores mtp. La cuantización se construyó desde el commit 0fe0dd34811ce7402715d7f37ea48ae3147394df con verificación estructural y SHA256SUMS. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Evaluación multimodal de decisión: evalúa texto, JSON, imágenes o vídeo contra un esquema de pregunta tipado en un único forward pass con probabilidades calibradas.
- Salida estructurada (structured output) mediante el joint_head nativo en BF16 con logits calibrados por opción.
- Procesamiento image-text-to-text (pipeline declarado).
- Soporte multilingüe: inglés, chino y multilingüe.
- Razonamiento multi-paso y agentes: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de visión: sí, incluye encoder de visión (333 tensores preservados en BF16).
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Moderación y clasificación de contenido multimodal: el modelo evalúa imágenes, vídeo o texto frente a un esquema de pregunta tipado y devuelve probabilidades calibradas, lo que permite construir pipelines de moderación con umbrales ajustables en una sola GPU de 32 GB.
- Enrutamiento y toma de decisiones en agentes: al producir logits calibrados sobre opciones tipadas, puede usarse como cabeza de decisión en sistemas de agentes que eligen entre acciones o rutas predefinidas.
- Verificación de cumplimiento documental con imágenes: el pipeline image-text-to-text permite comprobar si una imagen o captura cumple condiciones definidas en un esquema JSON, con salida estructurada.
- Extracción de decisiones sobre JSON: al aceptar entradas JSON y esquemas tipados, es adecuado para validar registros estructurados contra reglas de negocio en un único forward pass.
- Clasificación de vídeo con baja latencia: el soporte de vídeo y la arquitectura MoE con solo una fracción de expertos activos por token permiten procesar clips en despliegues de una sola GPU.
- Despliegue en estaciones de trabajo con RTX 5090: con 24,57 GiB de backbone en VRAM y la tabla PLE offloaded a RAM/SSD, permite prototipar y servir el modelo en hardware consumer de 32 GB.
- Evaluación de calidad de datos sintéticos: como decision model con probabilidades calibradas, puede puntuar pares pregunta-respuesta o imagen-pregunta en pipelines de curación de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es la fidelidad de cuantización: SQNR medio de 20,476 dB y mínimo de 20,41 dB en los pesos lineales cuantizados, con RMSE aproximado del 9,47 %.

| Metrica de cuantizacion | Valor |
|---|---|
| SQNR medio (pesos lineales) | 20,476 dB |
| SQNR minimo | 20,41 dB |
| RMSE | ~9,47 % |
| Backbone en disco | 43,64 GiB (-58,8 % frente a 105,84 GiB BF16) |
| Backbone residente en GPU | 24,57 GiB |
| Joint head (BF16 nativo) | 208,25 MiB |
| Tabla PLE (FP8-E4M3) | 19,07 GiB (offload a RAM/SSD) |

## Requisitos de hardware

- VRAM estimada para inferencia: 24,57 GiB de backbone en GPU más 0,20 GiB del joint_head; la tabla PLE de 19,07 GiB se offloada a RAM de host o SSD con `--engram-config '{"disk_offload":true}'` en vLLM.
- GPU recomendadas: 1× RTX 5090 (32 GB) o 1× A100 (40 GB) según la model card; el modelo base BF16 requiere ~67,69 GiB en GPU (1× 96 GB o 2× 48/80 GB).
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB (arquitectura Blackwell, requisito para NVFP4).
- Opciones de despliegue: vLLM con soporte compressed-tensors y NVFP4; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Almacenamiento: 47,1 GB de tamaño de repositorio; 43,64 GiB de backbone en disco.
- Requisito de arquitectura: NVFP4 requiere GPU Blackwell (RTX 5090); existe una variante gemela MXFP4 (IteraCompute/clef-2-MXFP4) para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | BF16 | ~67,69 GiB + 0,20 GiB head | Apache-2.0 | Hugging Face |
| IteraCompute/clef-2-NVFP4 | no disponible (20B PLE, 40 capas × 256 expertos) | no disponible | NVFP4 + FP8 PLE, resto BF16 | 24,57 GiB + 0,20 GiB head | Apache-2.0 | Hugging Face |
| IteraCompute/clef-2-MXFP4 | no disponible | no disponible | MXFP4 | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base presentes en la información; no se dispone de datos de benchmarks ni de modelos de decisión alternativos comparables.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de fidelidad en los pesos lineales (SQNR medio 20,476 dB, RMSE ~9,47 %), lo que puede afectar a tareas sensibles a precisión numérica.
- Requiere GPU Blackwell (RTX 5090) para NVFP4; en otras arquitecturas debe usarse la variante MXFP4.
- La tabla PLE de 19,07 GiB debe residir en RAM de host o SSD, por lo que el rendimiento depende del ancho de banda de memoria del sistema y del almacenamiento.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- El modelo está orientado a evaluación de decisiones con esquema tipado, no a generación de texto abierta; su uso fuera de ese paradigma no está documentado.
- Idiomas soportados limitados a inglés, chino y multilingüe genérico; no hay datos de cobertura específica para español.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- El joint_head debe permanecer en BF16 nativo; cuantizarlo degradaría la calibración de los logits de decisión.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de atribución del modelo base Cloudflare/clef-2.
- El número de descargas (37) y likes (0) indica un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/clef-2-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante MXFP4: https://huggingface.co/IteraCompute/clef-2-MXFP4
- Colección NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
