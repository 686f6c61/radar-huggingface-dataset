# BlairQ/qwen3.8_27b_idiotSavant_sm_86

## Resumen

`qwen3.8_27b_idiotSavant_sm_86` es un checkpoint cuantizado a int4 del modelo orcarouter/Qwen3.8-27B-Uncensored (a su vez derivado de Qwen3.8-27B de Qwen), publicado por el usuario BlairQ. Su objetivo es reducir el peso de BF16 (55 GB) hasta unos 18,6 GB con pesos int4 simétricos (grupo 128) y activaciones int8 (esquema W4A8), manteniendo una calidad cercana al original mediante la rotación del residual stream con transformadas de Hadamard. Está afinado específicamente para GPUs Ampere con compute capability sm_86, en particular la RTX 3090.

La relevancia de esta ficha radica en que no es un checkpoint int4 convencional: los pesos viven en una base rotada y requieren Hadamards online (bloque de 512 antes de `down_proj`, una por cabeza antes de `o_proj`/`out_proj`) aplicados por el servidor de inferencia. Sin esos hooks el modelo produce salida basura. El autor proporciona un fork de vLLM (`vllm-idiotsavant`) que activa las rotaciones desde `config.json`, junto con un drafter DFlash2 específico y un informe técnico con datos por capa.

El modelo conserva las capacidades multimodales (pipeline `image-text-to-text`), el soporte multilingüe (en, es, zh) y el enfoque de razonamiento de la familia Qwen3.8, con la particularidad de estar "abliterated" y sin censura. Las cifras de rendimiento publicadas (238 tok/s en decodificación, 2.514 tok/s de prefill en frío a 11k) corresponden a un despliegue de 2× RTX 3090 con el stack propietario del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.8; etiqueta `qwen3_5` en el repo), con capas GDN (`in_proj_a/b`) y proyecciones de atención `o_proj`/`out_proj`; detalles completos de la arquitectura base no disponibles |
| Parámetros totales | 27B (según el nombre del modelo y el modelo base); recuento no verificado |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (los benchmarks se ejecutaron con límite de 200k tokens) |
| Tipos de cuantización | W4A8: pesos int4 simétricos (grupo 128) × activaciones int8; GPTQ/Marlin; `compressed-tensors`; rotación Hadamard del residual stream |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repo 31,2 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint BF16 orcarouter/Qwen3.8-27B-Uncensored, que a su vez parte de Qwen3.8-27B. La cuantización emplea pesos int4 simétricos con grupo de 128 y activaciones int8, ejecutadas en los tensor cores mediante kernels Marlin en vLLM. La innovación técnica principal es la rotación del residual stream: se aplica una transformada de Hadamard de bloques de 512 antes de `down_proj` y una Hadamard por cabeza (256/128) antes de `o_proj`/`out_proj`, lo que reduce la sensibilidad por capa a la cuantización. Según el autor, esto baja la KL frente a BF16 en tokens del asistente de 0,0385 (AutoRound int4) a 0,0178, una reducción del 54 %. Los pesos se actualizaron in situ el 2026-09-28 para incluir la Hadamard por cabeza en `o_proj`/`out_proj` y en las puertas GDN `in_proj_a/b` en int4 (KL 0,0194 → 0,0178).

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni sobre si hubo RLHF o DPO; la model card solo documenta el proceso de cuantización y el stack de servicio. El autor publica además un drafter DFlash2 reajustado contra este modelo (5,62 tokens aceptados por paso en coding agéntico) y un fork de vLLM (`vllm-idiotsavant`) con kernels CUDA 13.5 para sm_86, caché de `.cubin` en disco, SageAttention `s8+f16`, FWHT-256 sobre K y V, vocabulario de draft recortado a 140k (latín+código) y proyecciones del drafter cuantizadas a Marlin W8A16.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), con soporte de `reasoning_effort=xhigh` según los benchmarks del autor.
- Generación de código y coding agéntico, con soporte de decodificación especulativa mediante el drafter DFlash2.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), aunque el autor reporta pérdida de calidad en visión fina frente a BF16.
- Soporte multilingüe en inglés, español y chino.
- Modelo "uncensored" y "abliterated": sin las restricciones de rechazo típicas de los modelos alineados.
- Compatible con endpoints (`endpoints_compatible`) y con vLLM mediante el fork del autor.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Coding agéntico en local: el modelo está optimizado para flujos de agente con múltiples pasos y decodificación especulativa (5,62 tokens aceptados por paso con el drafter DFlash2), lo que permite ejecutar tareas de edición de código en 2× RTX 3090 a 217-244 tok/s.
- Asistente de razonamiento con modo thinking: los benchmarks muestran 91,9 en GPQA Diamond y 90,8 en LiveCodeBench v6, adecuado para tareas de razonamiento científico y matemático de un solo turno con presupuesto de contexto amplio.
- Despliegue en hardware consumer de gama alta: al ocupar 18,6 GB en int4, cabe en una RTX 3090 (24 GB) o en un par de ellas para mayor contexto y throughput, sin necesidad de A100/H100.
- Evaluación de cuantización W4A8 con rotación Hadamard: el informe técnico del autor y los datos por capa lo convierten en referencia para investigar cuantización de modelos de 27B en Ampere.
- Generación de texto sin filtros de contenido: al ser abliterated, puede usarse en investigación sobre seguridad, red teaming o generación de contenido que los modelos alineados rechazan, siempre dentro de la licencia Apache 2.0.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite tareas de VQA y descripción, aunque con menor precisión en visión fina que el BF16 (MathVision 81,9 frente a 90,0; BabyVision 46,1 frente a 65,7).

## Benchmarks y rendimiento

Datos publicados por el autor contra la model card de Qwen3.8-27B BF16, ejecutados con W4A8, KV int8, especulación DFlash2 y 2× RTX 3090 (una muestra por ítem, `temperature=1.0, top_p=0.95, top_k=20`, `reasoning_effort=xhigh`):

| Benchmark | idiotSavant | Qwen3.8-27B BF16 | Δ | n |
|---|---|---|---|---|
| IFBench (prompt-level loose) | 83,0 ±4,3 | 79,5 | +3,5 | 300 |
| GPQA Diamond | 91,9 ±3,8 | 89,2 | +2,7 | 198 |
| HLE (muestra fija) | 23,6 ±3,7 (28,2 cerrando etiqueta think) | 30,8 | −7,2 | 500 de 2500 |
| LiveCodeBench v6 (2025-02..05) | 90,8 ±5,0 | 90,3 | +0,5 | 131 |
| MathVision (sin intérprete) | 81,9 ±4,3 | 90,0 | −8,1 | 304 (testmini) |
| BabyVision (sin intérprete) | 46,1 ±5,0 | 65,7 | −19,6 | 388 |
| CharXiv (RQ, sin intérprete) | 81,3 ±2,4 | 83,7 | −2,4 | 1000 |
| RealWorldQA | 82,0 ±2,7 | 85,9 | −3,9 | 765 |
| ERQA | 67,5 ±4,6 | 65,5 | +2,0 | 400 |

Rendimiento de servicio (2× RTX 3090, `spec=7`, `vivo=1`, stack 2026-12-20): 238,1 tok/s en prosa (2k), 217,5 tok/s en código con thinking (2k), 241-244 tok/s en código puro, 227,6 tok/s a 9k de contexto; prefill en frío de 2.514 tok/s a 11k y 2.548 tok/s a 22k (2.862 a 9k en caliente); 10,37 GiB de RAM host con una petición.

## Requisitos de hardware

- VRAM estimada: unos 18,6 GB para los pesos int4; el repo ocupa 31,2 GB (incluye pesos y artefactos adicionales). El drafter DFlash2 añade VRAM, con sus proyecciones cuantizadas a Marlin W8A16 (−65 MB por tarjeta).
- GPU recomendadas: RTX 3090 (sm_86, Ampere) es el objetivo declarado; el stack está afinado para sm_86 con CUDA 13.5. No se documenta soporte para A100/H100 ni para Ada/Hopper.
- Cabe en GPU consumer: sí, en una RTX 3090 (24 GB) para inferencia básica; el autor mide con 2× RTX 3090.
- Opciones de despliegue: vLLM mediante el fork `blairq/vllm-idiotsavant` (imagen Docker `ghcr.io/blairq/vllm-idiotsavant`), con las Hadamards activadas desde `config.json`. No es compatible con llama.cpp, Ollama ni TGI sin reimplementar las rotaciones.
- Latencia y throughput: 238,1 tok/s (prosa, 2k), 217,5 tok/s (código con thinking, 2k), 241-244 tok/s (código puro), 227,6 tok/s (9k); prefill 2.514 tok/s (11k) y 2.548 tok/s (22k) en frío.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.8_27b_idiotSavant_sm_86 | 27B (int4, 18,6 GB) | No disponible | Apache 2.0 | HF (35 descargas, 3 likes) | W4A8 con rotación Hadamard; requiere vLLM-idiotsavant |
| orcarouter/Qwen3.8-27B-Uncensored | 27B (BF16, 55 GB) | No disponible | No disponible | HF | Modelo base sin cuantizar; uncensored/abliterated |
| Qwen/Qwen3.8-27B | 27B (BF16) | No disponible | No disponible | HF | Modelo original de Qwen; referencia de los benchmarks |
| AutoRound int4 (mencionado por el autor) | 27B (int4) | No disponible | No disponible | No disponible | KL 0,0385 frente a BF16; el doble de error que idiotSavant |

## Limitaciones y advertencias

- No es un checkpoint int4 de uso directo: sin las Hadamards online (bloque de 512 antes de `down_proj`, una por cabeza antes de `o_proj`/`out_proj`) el modelo genera salida basura. Requiere el fork `vllm-idiotsavant` o hooks equivalentes.
- Pérdida de calidad en visión fina y razonamiento largo: HLE −7,2, MathVision −8,1, BabyVision −19,6 y RealWorldQA −3,9 frente a BF16.
- El modelo base es "uncensored" y "abliterated": puede producir contenido que los modelos alineados rechazan; conviene evaluar riesgos antes de usarlo en producción orientada al público.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.8 y de un checkpoint abliterated, es esperable la ausencia de filtros de seguridad.
- Riesgo de alucinación: no disponible; los benchmarks de HLE y visión sugieren mayor degradación en tareas de razonamiento complejo y percepción fina.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el original de Qwen pueden tener condiciones adicionales no documentadas aquí.
- Soporte de hardware limitado: afinado para sm_86 (Ampere, RTX 3090); no se documenta funcionamiento en Ada, Hopper ni en GPUs sin tensor cores compatibles con Marlin.
- Comunidad muy pequeña (35 descargas, 3 likes) y fechas de creación/actualización en 2026: verificar la reproducibilidad y el mantenimiento del stack antes de adoptarlo.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter DFlash2: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86_dflash2
- Informe técnico: https://huggingface.co/spaces/BlairQ/idiotSavant-sm86-report
- Informe técnico (original en español): https://claude.ai/artifact/3SYMzZ8Pr233XH1VU9biAT
- Stack de servicio: https://github.com/blairq/vllm-idiotsavant
- Compose de ejemplo: https://github.com/blairq/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen38-27b-sm86.yml
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Papers referenciados en los tags: arXiv:2404.00456, arXiv:2405.16406, arXiv:2501.13484, arXiv:2604.13440
