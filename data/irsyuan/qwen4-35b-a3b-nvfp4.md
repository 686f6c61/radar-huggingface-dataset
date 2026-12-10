# irsyuan/Qwen4-35B-A3B-NVFP4

## Resumen

El modelo `irsyuan/Qwen4-35B-A3B-NVFP4` es una versión cuantizada en NVFP4 del modelo multimodal `Qwen/Qwen4-35B-A3B` de Alibaba Qwen. La cuantización fue producida por RadixArk (el espacio de nombres de Hugging Face es `irsyuan`, un espejo del repositorio original) empleando NVIDIA Model Optimizer v0.48.0. Se trata de un checkpoint derivado: no entrena ni ajusta nada nuevo, sino que comprime los pesos del modelo base para reducir su huella de memoria y hacer viable el despliegue en hardware Blackwell.

El modelo base es un transformer híbrido de atención dispersa con mezcla de expertos (MoE) y naturaleza multimodal nativa (texto, imagen y vídeo como entrada; solo texto como salida). Declara 35B parámetros totales con aproximadamente 3B activos por token, más una embedding n-gram PLE de 20B y una capa MTP de 2B. El contexto nativo alcanza 1.048.576 tokens. Esta variante NVFP4 reduce el checkpoint de 113,6 GB (33 shards) a 46,9 GB (11 shards), lo que permite servirlo en dos GPU Blackwell (GB300) con tensor parallelism 2.

La relevancia de esta ficha radica en que muestra el estado del arte en cuantización FP4 para modelos MoE multimodales de contexto largo: cuantiza únicamente los expertos enrutados (W4A4, grupo 16, 30.720 entradas lineales) y la embedding PLE (FP8-E4M3), mientras conserva en BF16 el resto de componentes críticos (atención, routers, shared experts, visión, MTP). El resultado es un modelo desplegable con SGLang que mantiene decodificación especulativa NEXTN funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Sparse Mixture-of-Experts con atención híbrida (Gated DeltaNet + Qwen Sparse Attention), multimodal nativo |
| Parametros totales | 56.823.261.843 (según safetensors); 35B declarados en la model card, más 20B de embedding PLE y 2B de MTP |
| Parametros activos | ~3B por token (MoE top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, grupo 16, escalas FP8-E4M3), FP8-E4M3 (embedding PLE n-gram); resto en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` emplea la clase `Qwen4MoeForConditionalGeneration` con 40 capas de lenguaje organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE)`, es decir, 30 capas de atención lineal GDN y 10 de atención completa QSA. Cada capa MoE contiene 256 expertos enrutados (top-8) más un experto compartido. Incorpora además 4-stream gated residual hyper-connections con rango de cuello de botella 256, una embedding PLE n-gram de 128 shards (10 millones de bigramas/trigramas en la capa 2), un codificador de visión de 27 bloques y 1 capa MTP/NextN nativa.

Esta variante NVFP4 no entrena ni ajusta el modelo: es una cuantización post-entrenamiento (PTQ) realizada con NVIDIA Model Optimizer. La calibración usó 512 muestras empaquetadas con zero-padding a longitud 2.048 del dataset `nvidia/Nemotron-Post-Training-Dataset-v3`, con calibración `local_hessian` y propagación de activaciones QDQ por capas. Solo se cuantizan los 30.720 tensores lineales de expertos enrutados (NVFP4 W4A4, grupo 16, escalas de bloque FP8-E4M3 y escalas de activación estáticas por tensor) y la embedding PLE (FP8-E4M3 con escala escalar). Los 1.258 tensores restantes (atención GDN y QSA incluido el indexer, hyper-connections, shared experts, routers, normas, token embeddings, `lm_head`, codificador de visión y los 31 tensores MTP/NextN) se conservan en BF16 byte a byte. La KV cache no se cuantiza. El 12/07/2026 se sincronizaron los tensores MTP BF16 sin cuantizar desde el commit `e45bb9529f2e` del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking y parámetros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20, min_p 0.0).
- Comprensión multimodal de imagen y vídeo como entrada (pipeline `image-text-to-text`), salida solo texto.
- Codificación de software y uso de terminal, evaluado en Terminal-Bench 2.1.
- Razonamiento matemático, evaluado en GSM8K y AIME 2025.
- Tool calling / function calling, con parser `qwen4` en SGLang.
- Razonamiento de agentes y flujos multi-paso, orientado a workflows agénticos según la model card.
- Contexto largo de hasta 1.048.576 tokens para razonamiento sobre documentos extensos.
- Decodificación especulativa NEXTN/MTP funcional al conservar la capa MTP en BF16.
- Capacidades multilingües: no disponible (los idiomas no están declarados).

## Casos de uso

- Agentes de terminal y automatización de DevOps: el modelo se evaluó en Terminal-Bench 2.1 y soporta tool calling con parser `qwen4`, por lo que puede integrarse en agentes que ejecutan comandos, interpretan salida y encadenan pasos en pipelines de CI/CD.
- Razonamiento sobre repositorios y documentación extensa: con 1.048.576 tokens de contexto nativo puede ingerir codebases completos o manuales técnicos y responder preguntas cruzadas sin trocear el material.
- Asistencia a la codificación en producción: el checkpoint NVFP4 cabe en 2× GB300 con TP=2, lo que permite servir un modelo de 35B con ~3B activos por token a bajo coste por token en plataformas de autocompletado y revisión de código.
- Análisis de documentos con imágenes y vídeo: al aceptar imagen y vídeo como entrada, sirve para extraer información de capturas, diagramas, facturas escaneadas o fotogramas de vídeo en flujos de back-office.
- Atención al cliente multimodal multi-turno: la ventana de contexto larga y la entrada visual permiten gestionar conversaciones con historial extenso e imágenes adjuntas del usuario en un solo pase.
- Investigación matemática y tutoría: evaluado en GSM8K y AIME 2025, es adecuado para resolución de problemas paso a paso con modo thinking activado.
- Despliegue de bajo coste en hardware Blackwell: la reducción de 113,6 GB a 46,9 GB permite servir el modelo en dos GPU GB300 en lugar de requerir un clúster mayor, útil para equipos que quieren un modelo multimodal grande con presupuesto de VRAM acotado.

## Benchmarks y rendimiento

Resultados publicados en la model card, obtenidos con este checkpoint NVFP4 en 2× NVIDIA GB300 con SGLang (TP=2, NEXTN 3/1/4):

| Benchmark | Protocolo | NVFP4 | Referencia BF16 |
|---|---|---:|---:|
| GSM8K | 200 ejemplos (protocolo truncado en la información disponible) | no disponible | no disponible |
| AIME 2025 | no disponible | no disponible | no disponible |
| Terminal-Bench 2.1 | no disponible | no disponible | no disponible |

La model card menciona que el modelo fue evaluado en GSM8K, AIME 2025 y Terminal-Bench 2.1, pero los valores numéricos concretos no están disponibles en la información proporcionada. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 46,9 GB en disco; en carga con overhead de activaciones, KV cache y buffers de decodificación especulativa se recomienda al menos 2 GPU con 80 GB o más cada una para el despliegue de referencia.
- GPU recomendadas: NVIDIA Blackwell (GB300) es el hardware validado; la model card indica que el checkpoint se produjo y validó en GB300. No se declara compatibilidad con generaciones anteriores (Hopper/Ada) en la información disponible.
- ¿Cabe en GPU consumer? No disponible; el modelo requiere tensor parallelism 2 en el despliegue de referencia y hardware Blackwell, por lo que no se documenta su viabilidad en RTX 4090 u otras consumer.
- Opciones de despliegue: SGLang es el único motor soportado según la model card, con el comando de lanzamiento documentado (`--tp 2`, `--qsa-indexer-dtype fp8_e4m3`, backends flashinfer para atención lineal, `--mamba-ssm-dtype bfloat16`, NEXTN 3/1/4, parsers `qwen4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican métricas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `irsyuan/Qwen4-35B-A3B-NVFP4` (esta ficha) | 56,8B totales (35B declarados, ~3B activos) | 1.048.576 | NVFP4 W4A4 + FP8 PLE | Apache 2.0 | Hugging Face, solo SGLang |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales, ~3B activos | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| `RadixArk/Qwen4-35B-A3B-NVFP4` (original de la cuantización) | 35B totales, ~3B activos | 1.048.576 | NVFP4 W4A4 + FP8 PLE | Apache 2.0 | Hugging Face |

El checkpoint de esta ficha es un espejo del repositorio `RadixArk/Qwen4-35B-A3B-NVFP4` bajo el espacio de nombres `irsyuan`. No se dispone de datos de benchmarks de terceros para comparar rendimiento entre estas variantes más allá de la referencia BF16 mencionada en la model card. No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint derivado: no ha sido entrenado ni ajustado por RadixArk; hereda todas las limitaciones, sesgos y riesgos del modelo base `Qwen/Qwen4-35B-A3B`, que no se detallan en la información disponible.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta variante.
- La cuantización NVFP4 puede introducir degradación respecto al BF16 en tareas sensibles; la model card no publica comparativas numéricas completas para cuantificar la pérdida.
- Solo se soporta SGLang como motor de inferencia; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- Requiere hardware NVIDIA Blackwell (validado en GB300); no se declara compatibilidad con generaciones anteriores.
- Los idiomas soportados no están declarados, por lo que no se puede garantizar cobertura multilingüe.
- La KV cache no está cuantizada, por lo que el ahorro de memoria aplica a pesos, no a la caché de contexto largo; con 1M de tokens de contexto el consumo de KV cache puede ser elevado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado conviene revisar los términos del modelo base y de los datasets de calibración (`nvidia/Nemotron-Post-Training-Dataset-v3`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo reciente sin validación comunitaria independiente.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/irsyuan/Qwen4-35B-A3B-NVFP4
- Repositorio original de la cuantización: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base con pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v3
- Licencia Apache 2.0: https://huggingface.co/irsyuan/Qwen4-35B-A3B-NVFP4/blob/main/LICENSE
