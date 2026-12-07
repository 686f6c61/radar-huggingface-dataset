# doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw` es una cuantizacion asimetrica de alta fidelidad del modelo multimodal y MoE `Qwen/Qwen4-35B-A3B`, publicada por el usuario doth4580 (no por el equipo oficial de Qwen). Emplea una tecnica propietaria denominada TFQ5 (Trellis Quantization) con ventana de 16 estados, calibracion mediante Hessianos y asignacion asimetrica de bits entre las matrices `gate_proj`, `up_proj` y `down_proj` de los expertos SwiGLU. El resultado comprime los 113,68 GB en BF16 originales hasta 34,88 GB (3,26x), manteniendo un contenedor nativo orientado a Tensor Cores Blackwell (TFP5/PWV5 v5).

El modelo base combina una arquitectura hibrida de capas Gated DeltaNet (GDN) y QSA (atencion dispersa con contexto de hasta 1M tokens), un MoE de 256 expertos con top-8, conexiones residuales de 4 flujos (hyper-connections), embeddings por capa (PLE) de 128 dimensiones, un ViT de vision de 27 capas y Multi-Token Prediction (MTP) nativo. La relevancia de esta publicacion radica en que demuestra que es posible reducir drasticamente el peso de un modelo de 35B activos manteniendo una perplejidad practicamente identica a la del BF16 de referencia (6,2198 frente a 6,2606, es decir, una diferencia de -0,0413), lo que permite desplegarlo en hardware de gama alta de consumo o en una unica GPU GB10 de 128 GiB.

Esta ficha describe la variante "Ultra" (4,00 bpw) de una escalera de cinco cuantizaciones publicadas por el mismo autor. Es la opcion de mayor calidad de la familia y la recomendada cuando la fidelidad es prioritaria sobre el ahorro de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet (GDN) + 10 capas QSA (atencion dispersa), 4-stream hyper-connections, PLE de 128 dim, ViT de vision de 27 capas, MTP nativo |
| Parametros totales | 3.325.242.003 (dato real de safetensors); el nombre comercial indica 35B en BF16, la discrepancia se explica por la cuantizacion de expertos y PLE |
| Parametros activos | Top-8 de 256 expertos por capa (arquitectura A3B) |
| Longitud de contexto | Hasta 1M tokens (segun capas QSA del modelo base) |
| Tipos de cuantizacion | TFQ5 asimetrica (4,00 bpw uniforme en gate/up/down), PLE en NVFP4 a 4,50 bpw, resto en BF16 |
| Idiomas soportados | Ingles (en), chino (zh), codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (contenedor TFP5/PWV5 v5 nativo para Tensor Cores Blackwell) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer hibrido que intercala 30 capas de Gated DeltaNet (mecanismo de estado recurrente lineal) con 10 capas de atencion QSA dispersa, lo que permite contexto de hasta 1M tokens con coste subcuadratico. El bloque MoE contiene 256 expertos SwiGLU con enrutamiento top-8, complementados por expertos compartidos con compuerta. Incorpora ademas conexiones residuales de 4 flujos (hyper-connections), una tabla de embeddings por capa (PLE) de 128 dimensiones con 160 millones de filas, un ViT de 27 capas para vision y un modulo de Multi-Token Prediction (MTP) para decodificacion especulativa.

La cuantizacion de doth4580 aplica TFQ5 (Trellis Quantization) con ventana de 16 estados sobre las 31.488 matrices de expertos enrutados (40 capas + 1 MTP), usando calibracion Hessiana de segundo orden (Hessian-LDLQ) y decodificacion Viterbi. La asignacion de bits es asimetrica: en esta variante "Ultra" las tres proyecciones (`gate_proj`, `up_proj`, `down_proj`) reciben 4,00 bpw uniformes, mientras que en las variantes inferiores se reduce la tasa en `gate`/`up` y se mantiene `down` a 3,5 bpw. Todos los subespacios criticos no enrutados (embeddings, lm_head, atencion, routers, expertos compartidos, MTP y ViT completo) se conservan en BF16 sin cuantizar. La tabla PLE se comprime a NVFP4 (4,50 bpw) con escalas de bloque de 16 y escala global FP32, alcanzando 21,21 dB de SNR medio. La calibracion se realizo sobre un corpus de 393.216 tokens de cuatro dominios (prosa, codigo con tool calling, matematicas con etiquetas think, y chat).

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1M tokens).
- Generacion y comprension de codigo, incluido tool calling en formato XML `<tool_call>`.
- Razonamiento matematico con modo thinking (etiquetas think).
- Capacidades multimodales de vision (image-text-to-text) gracias al ViT de 27 capas conservado en BF16.
- Soporte de function calling y agentes multi-paso.
- Capacidades multilingues limitadas a ingles, chino y codigo.
- Decodificacion especulativa nativa via MTP.
- Inferencia optimizada para Tensor Cores Blackwell (formato TFP5/PWV5 v5).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, manteniendo el historial completo de un cliente sin truncamiento y con fidelidad practicamente identica al BF16.
- Generacion de codigo en produccion: soporta tool calling en formato XML y puede integrarse en pipelines de CI/CD para revision automatica de parches, dado que la cuantizacion preserva la fidelidad en el dominio `code_tools` (evaluado en el calibrado).
- Razonamiento matematico asistido: el modo thinking con etiquetas think permite resolver problemas de varios pasos; la variante Ultra mantiene el 92,51% de acuerdo top-1 con el modelo original, adecuado para tareas donde la precision importa.
- Analisis de documentos e imagenes: el ViT en BF16 sin cuantizar permite procesar capturas, diagramas o formularios junto a texto largo en una sola pasada.
- Despliegue en una unica GB10 de 128 GiB: el tamano de 34,88 GB y el contenedor nativo Blackwell permiten servir el modelo en hardware de escritorio profesional sin offload a CPU.
- Agentes de investigacion multi-paso: la combinacion de contexto largo, tool calling y MTP para decodificacion rapida lo hace apto para pipelines de busqueda y sintesis con multiples llamadas a herramientas.
- Prototipado local de asistentes multimodales: al caber en una GPU de consumo de gama alta (con cuantizacion adicional o en GB10), sirve para validar productos antes de escalar a infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona metricas de fidelidad frente al BF16 de referencia:

| Metrica | Valor |
|---|---|
| Perplejidad (held-out, 4 dominios, FP64) | 6,2198 (Δ -0,0413 vs. BF16) |
| KL divergencia (T=1,0) | 0,07273 nats |
| KL divergencia (T=0,7) | 0,10303 nats |
| Acuerdo top-1 | 92,51% |
| Compresion vs. BF16 | 3,26x (113,68 GB → 34,88 GB) |
| SNR medio PLE (NVFP4) | 21,21 dB |
| H_SNR down_proj | 24,6-29,0 dB (media 25,39 dB) |

Comparativa interna de la escalera de cuantizaciones del mismo autor:

| Variante | bpw (gate/up/down) | Tamano | PPL | KL(T=1) | Top-1 |
|---|---|---|---|---|---|
| Ultra (esta) | 4,0/4,0/4,0 | 34,88 GB | 6,2198 | 0,07273 | 92,51% |
| Pro | 3,0/3,5/3,5 | 32,13 GB | 6,2206 | 0,09584 | 91,15% |
| Balanced | 2,5/3,0/3,5 | 30,75 GB | 6,1763 | 0,11060 | 90,28% |
| Compact | 2,0/2,5/3,5 | 29,48 GB | 6,1134 | 0,14763 | 88,74% |
| Eco | 2,0/2,0/3,0 | 28,17 GB | 6,1805 | 0,17015 | 87,80% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 35 GB para los pesos en formato TFP5/PWV5; el modelo cabe en una unica GPU con 48 GB o mas.
- GPU recomendadas: NVIDIA GB10 (128 GiB, objetivo nativo del contenedor), A100 80 GB, H100 80 GB, RTX 6000 Ada 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantizacion adicional o descarga parcial de capas a CPU; no cabe completo en 24 GB.
- Opciones de despliegue: el formato TFP5/PWV5 v5 requiere runtime propio (libreria `custom`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion. Existe la opcion `--ple-offload ssd` para descargar la tabla PLE a disco.
- Latencia y throughput: no disponibles en la informacion proporcionada; el MTP nativo y el formato orientado a Tensor Cores Blackwell sugieren mejoras de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, original) | 35B A3B | 1M | Apache 2.0 | Hugging Face | 113,68 GB, referencia de calidad |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B A3B | 1M | Apache 2.0 | Hugging Face | 46,92 GB, formato NVFP4 estandar |
| doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw (esta) | 3,3B safetensors | 1M | Apache 2.0 | Hugging Face | 34,88 GB, formato propietario Blackwell |

Frente al NVFP4 de RadixArk, esta variante es un 25,7% mas pequena y mantiene fidelidad medida frente al BF16. Frente al modelo original, ofrece una reduccion de 3,26x en disco con una perdida de perplejidad de solo 0,0413.

## Limitaciones y advertencias

- El formato TFP5/PWV5 v5 es propietario y requiere un runtime especifico; no funciona con las herramientas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) sin conversion previa.
- El modelo solo soporta ingles, chino y codigo; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La fidelidad medida (92,51% de acuerdo top-1) implica que aproximadamente 1 de cada 13 tokens difiere del BF16, lo que puede afectar a tareas de alta precision.
- La discrepancia entre el nombre comercial (35B) y los parametros reales en safetensors (3,3B) debe tenerse en cuenta al planificar memoria y throughput.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El autor es un particular, no el equipo oficial de Qwen; no hay garantias de mantenimiento ni soporte.
- La calibracion se realizo sobre cuatro dominios concretos; el rendimiento fuera de ellos (por ejemplo, dominios cientificos especializados) no esta medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Pro (3,33 bpw): https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Variante Balanced (3,00 bpw): https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Variante Compact (2,67 bpw): https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Variante Eco (2,33 bpw): https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Referencia NVFP4 alternativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper SealKV (base teorica de la cuantizacion): https://arxiv.org/abs/2612.02036
- Paper adicional citado: https://arxiv.org/abs/2611.22019
