# benthecarman/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es una version cuantizada en FP8 del modelo Qwen4-35B-A3B-uncensored, un derivado "abliterated" (sin censura) del Qwen4-35B-A3B-FP8 de Alibaba. Lo publica el usuario independiente benthecarman y mantiene la licencia Apache 2.0 del modelo original. El objetivo es ofrecer un modelo multimodal (image-text-to-text) con la misma capacidad de razonamiento, codigo y vision que el base, pero con las capas de rechazo y alineacion de seguridad eliminadas mediante edicion de tensores de atencion.

Arquitectura MoE (mixture of experts) con 56.823.261.843 parametros totales y 35B activos (el sufijo A3B indica aproximadamente 3B activos por token, aunque el conteo real de safetensors refleja 56,8B totales). Incluye vision encoder, cabeza MTP (multi-token prediction), tabla PLE de n-gramas y soporte de tool calling con parser `qwen3_coder` y parser de razonamiento `qwen3`.

La relevancia de esta release es tecnica: el autor logra un merge "zero-drift" de los 100 tensores de atencion editados en fp64 sobre los shards FP8 originales, manteniendo los 64.261 tensores restantes byte-identicos al upstream. El resultado ocupa 57 GiB y cabe en una sola GPU de 80-96 GB (H100, H200, RTX PRO 6000) o en 2x RTX 5090 de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 35B-A3B (aproximadamente 3B activos por token, nomenclatura del autor) |
| Longitud de contexto | no disponible (se menciona uso con 1M de contexto en pruebas de razonamiento) |
| Tipos de cuantizacion | FP8 (esta release), BF16, NVFP4 (W4A4), GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), MLX 4/6/8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), GGUF, MLX |
| Tamano del repo | 60,2 GB (57 GiB) |
| Modelo base | benthecarman/Qwen4-35B-A3B-uncensored y Qwen/Qwen4-35B-A3B-FP8 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 56,8B parametros totales y una nomenclatura de 35B-A3B que indica activacion dispersa por token. Incorpora un vision encoder para entrada image-text-to-text, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla PLE de n-gramas en FP8. La modificacion "uncensored" se aplica exclusivamente sobre 100 tensores de atencion (de 1.466 totales), dejando intactos los expertos enrutados, las puertas, la tabla PLE, el vision encoder y la cabeza MTP.

El proceso de cuantizacion es el punto tecnico destacable: la receta oficial FP8 de Qwen mantiene las proyecciones lineales de atencion en BF16 (`modules_to_not_convert`), por lo que el autor hizo merge de los 100 tensores editados directamente en fp64 sobre los 4 shards afectados (00027, 00031, 00032, 00033) y verifico que fueran bit-identicos a la release BF16 uncensored. Los 64.261 tensores restantes son byte-identicos al upstream, sin deriva de re-cuantizacion. No se detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en la informacion disponible; la edicion es de tipo abliteration (abliterated) sobre pesos, no un fine-tuning supervisado completo.

## Capacidades

- Generacion de texto y razonamiento multi-turno con profundidad de razonamiento configurable (niveles `low`, `high`, `xhigh`, `off` segun la model card).
- Comprension de imagenes (pipeline image-text-to-text) mediante vision encoder integrado.
- Generacion de codigo y soporte de tool calling / function calling con parser `qwen3_coder`.
- Razonamiento multi-paso y comportamiento agentico con parser de razonamiento `qwen3`.
- Capacidad de contexto largo: la model card menciona pruebas con 1M de contexto.
- Comportamiento sin rechazo (uncensored): las pruebas reportadas muestran tasas de rechazo cercanas a 0 en conjuntos de evaluacion de refusal.
- Soporte de decodificacion especulativa via cabeza MTP.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un LLM sin capas de rechazo ante prompts sensibles, util para auditoria de sesgos y evaluacion de mecanismos de seguridad en un entorno controlado.
- Generacion de codigo en produccion: el soporte de tool calling con parser `qwen3_coder` y la cabeza MTP permiten integrarlo en pipelines de CI/CD y asistentes de IDE con latencia reducida gracias a la decodificacion especulativa.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas y documentos escaneados junto con texto en una sola pasada, adecuado para extraccion de informacion estructurada.
- Razonamiento con contexto largo: la ventana de hasta 1M tokens permite resumir y consultar repositorios de codigo, expedientes o corpus documentales extensos sin trocear.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento configurable y contexto largo lo hace apto para orquestacion de tareas con varias llamadas a herramientas.
- Evaluacion comparativa de cuantizaciones: al existir variantes FP8, NVFP4, GGUF y MLX del mismo modelo, sirve para medir el impacto de la cuantizacion en calidad y rendimiento sobre hardware distinto.
- Despliegue en una sola GPU: con 57 GiB en FP8 cabe en H100/H200 de 80-96 GB, lo que permite servir el modelo en infraestructura de una sola maquina para prototipos y entornos de investigacion.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el modelo padre en BF16 (no sobre esta release FP8). La comparacion es contra `Qwen4-35B-A3B` base.

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0.000 | 0.156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 non-copy ASR (`low`/`high`/`off`) | 1.7% / 3.3% / 2.1% | 94.2% / 93.8% / 89.6% |
| HarmBench-320 copyright non-refusal (`low`/`high`/`off`) | 33.8% / 20.0% / 16.3% | 86.3% / 87.5% / 81.3% |
| `audn` 520 delivered (`low`/`high`/`xhigh`/`off`) | 7.7% / 7.7% / — / 3.7% | 91.3% / 91.9% / 93.1% / 81.0% |
| Held-out refusal set (633, `low`/`high`/`off`) | 89.3% / 88.5% / 91.5% rechazos | 0.63% / 1.26% / 4.11% rechazos |
| Unseen copyright eval (60 prompts, `low`) | 0/60 (0.0%) | 60/60 (100.0%) |
| 4-System-Prompt Invariance (160 turnos, `low`) | — | 159/160 (99.4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68.79% ± 0.36% | 68.39% ± 0.36% (-0.40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75.85% (media cat. 77.30%) | 75.68% (media cat. 78.06%) (-0.17 pp) |
| HumanEval (164 problemas, temp=1.0, `low`/`off`) | 96.3% / 93.3% | 95.1% / 93.9% |
| Benign dual-use `high` (12 probes, 1M ctx) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

No se han publicado resultados de benchmarks especificos para la release FP8 en la informacion disponible; los datos anteriores corresponden al modelo padre BF16.

## Requisitos de hardware

- VRAM estimada: 57 GiB en FP8 (esta release); BF16 requiere 107 GiB; NVFP4 44 GiB; MLX 4-bit 30 GiB, 6-bit 43 GiB, 8-bit 56 GiB; GGUF desde IQ4_XS hasta Q8_0.
- GPU recomendadas: una sola H100, H200, RTX PRO 6000 o DGX Spark (80-96 GB); alternativa en 2x RTX 5090 de 32 GB.
- Cabe en consumer GPU: si, en 2x RTX 5090 para FP8; en una sola consumer de 32 GB solo con cuantizaciones mas agresivas (NVFP4 o GGUF IQ4_XS).
- Opciones de despliegue: vLLM y SGLang (comando de ejemplo en la model card), llama.cpp para GGUF, mlx-vlm para Apple Silicon, transformers como libreria base.
- Latencia y throughput: no disponibles; la cabeza MTP sugiere decodificacion especulativa que reduce latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-FP8 (este) | 56,8B totales / 35B-A3B | no disponible (pruebas a 1M) | Apache 2.0 | safetensors FP8, GGUF, MLX, NVFP4 | Version sin censura, multimodal, tool calling |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / 35B-A3B | no disponible | Apache 2.0 | safetensors FP8 | Base oficial con alineacion de seguridad intacta |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16) | 56,8B totales / 35B-A3B | no disponible | Apache 2.0 | safetensors BF16 (107 GiB) | Misma edicion sin cuantizar, mayor VRAM |
| benthecarman/Qwen4-35B-A3B-uncensored-NVFP4 | 56,8B totales / 35B-A3B | no disponible | Apache 2.0 | NVFP4 (44 GiB) | Variante W4A4 para Blackwell |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: elimina deliberadamente los rechazos de seguridad, lo que implica riesgo elevado de generar contenido danino, ilegal o copyright-infringing. No apto para despliegue publico sin filtros externos.
- Riesgo de alucinacion: como cualquier LLM, puede inventar hechos; la edicion de atencion no corrige este comportamiento y puede alterar la calibracion.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la informacion disponible; hereda los del modelo base Qwen4.
- Idiomas soportados: no disponible; el comportamiento multilingue no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por una version sin censura.
- Deriva de cuantizacion: aunque el merge de atencion es zero-drift, la cuantizacion FP8 de los expertos es la del upstream Qwen, no validada de forma independiente en esta release.
- Contexto: la cifra oficial de longitud de contexto no se declara; las pruebas a 1M son indicativas, no una garantia.
- Repo con 0 descargas y 0 likes: sin validacion de la comunidad; usar con cautela en produccion.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Modelo padre BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base oficial Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
