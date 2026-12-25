# Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2-PTQ1_0-MoTE es un modelo multimodal (image-text-to-text) de tipo Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium a partir de Qwen/Qwen4-35B-A3B. Se trata de una cuantización extrema de precisión ternaria (PTQ1_0, 1,75 bits por peso en los expertos enrutados) combinada con entrenamiento consciente de cuantización (QAT) y destilación secuencial en dos etapas, orientada a ejecución local en GPU de consumo y estaciones de trabajo con 12–32 GB de VRAM.

El modelo destaca por comprimir un modelo MoE de 39.401.452.672 parámetros totales hasta unos 8,81 GiB de pesos en GPU (21,93 GiB de GGUF completo, con 13,11 GiB de embeddings por capa en Q5_0 alojados en RAM del host), manteniendo visión nativa mediante proyector ViT de 27 capas, decodificación especulativa MTP sin pérdida y una ventana de contexto declarada de hasta 1M de tokens. Está publicado en formato GGUF con licencia propia orrl-1.0 y solo soporta inglés.

Su relevancia actual reside en que permite desplegar un modelo de razonamiento agéntico y visión en hardware de consumo (RTX 5090, portátiles de 12 GB) con velocidades declaradas de 148–179 tok/s y tool-calling OpenAI-compatible, un caso de uso históricamente reservado a GPUs de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), derivada de Qwen4-35B-A3B; transformer MoE con cuantización ternaria PTQ1_0 y rotación Walsh-Hadamard por bloques de 512 |
| Parámetros totales | 39.401.452.672 (metadatos del Hub) |
| Parámetros activos | no disponible (el modelo base se denomina 35B-A3B, pero no se detalla el número exacto de activos en la información proporcionada) |
| Longitud de contexto | Hasta 1.016.167 tokens (1M+) verificados en la model card |
| Tipos de cuantización | PTQ1_0 (tipo GGUF 143, 1,75 bpw en expertos enrutados); embeddings por capa en Q5_0; KV cache en tq2; proyector visual en Q8_0 y F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | orrl-1.0 (other) |
| Formato de pesos | GGUF (archivo principal, MTP drafters, mmproj y variante pruned 128E) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (Apache-2.0) y se construye mediante dos etapas: destilación secuencial a nivel de secuencia (SFT) y Quantization-Aware Training (QAT) con profesor congelado y divergencia KL simétrica. Durante el QAT se aplica dropout estocástico de router con probabilidad 0,08 y exportación a escala entrenada en formato PTQ1_0, con rotación Walsh-Hadamard por bloques de 512 y pesos ternarios de 1,75 bpw en los expertos enrutados.

La suite incluye además un proyector visual nativo (ViT de 27 capas con merger espacial 2×2, en variantes Q8_0 de 580,7 MiB y F16 de 855,9 MiB), cabezas de predicción multi-token (MTP) para decodificación especulativa de una capa en PTQ1_0 (236–253 MiB) y una variante podada de 128 expertos (5,49 GiB en GPU) para portátiles de 12 GB. El repositorio pesa 45,6 GB e incluye checksums SHA256.

## Capacidades

- Generación de texto conversacional en inglés con modo agéntico.
- Razonamiento multi-paso y uso de herramientas con tool-calling compatible con la API de OpenAI (declarado 5/5 en pruebas de tool-calling y 93,33% en las dimensiones tool_reach, workflow y routing_model de AitherBench).
- Comprensión de imágenes nativa: OCR de planos de ingeniería e indicadores (4/4 en las pruebas declaradas), con proyector ViT y merger 2×2.
- Procesamiento de contexto largo de hasta 1M+ tokens, con 24/24 pruebas superadas en el rango 36K–1.016.167 tokens.
- Decodificación especulativa sin pérdida mediante cabezas MTP (paridad greedy 18/18 hasta 16K de contexto; 2,8–4,3 tok/step con el drafter v2).
- Soporte de LoRA intercambiables en caliente (25–36 MiB).
- Capacidad de cuantización ternaria de alto rendimiento para despliegue local con awzeal-core.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite incorporar historiales largos, documentación de producto y transcripciones sin truncar, manteniendo tool-calling compatible con OpenAI para consultar sistemas internos.
- Generación de código agéntico en producción: con tool-calling 5/5 y soporte de razonamiento multi-paso, puede integrarse en pipelines de CI/CD para proponer parches, ejecutar pruebas mediante llamadas a herramientas y refactorizar archivos, con latencias declaradas de 148–179 tok/s en RTX 5090.
- Análisis de planos y diagramas técnicos: la visión nativa con OCR de planos y medidores (4/4) permite extraer anotaciones de esquemas eléctricos o de ingeniería a partir de imágenes, digitalizando documentación en flujos de mantenimiento industrial.
- Asistente de escritorio local con memoria de código: la combinación de LoRA intercambiables en caliente (25–36 MiB) y contexto largo permite mantener especializaciones por proyecto (por ejemplo, un LoRA para Python y otro para SQL) sin recargar los pesos base.
- Extracción estructurada de datos desde documentos escaneados: la pipeline image-text-to-text posibilita tareas de OCR y formateo JSON en entornos con 12 GB de VRAM usando la variante pruned 128E, reduciendo costes de infraestructura.
- Prototipado de agentes autónomos en portátil: con 5,49 GiB de GPU en la variante podada y 55–73 tok/s, un desarrollador puede ejecutar localmente un agente con visión y tool-calling en un portátil de 12 GB, sin depender de API externas.
- Investigación de cuantización y decodificación especulativa: la presencia de cabezas MTP, configuración PTQ1_0 con rotación Walsh-Hadamard y documentación de paridad greedy la convierten en una referencia reproducible para estudiar el impacto de la cuantización ternaria en modelos MoE.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AitherBench (345 tareas, 23 dimensiones) | 0,7377 ± 0,0029 | 345/345 evaluadas; tool_reach 0,9333; workflow 0,9333; routing_model 0,9333 |
| Contexto largo (36K → 1.016.167 tokens) | 24/24 (100%) | 86,9–90,1 tok/s a batch=1; TTFT cacheado 116–218 ms; KV tq2 de 4,805 GiB en RTX 5090 |
| Tool-calling OpenAI | 5/5 | Pruebas declaradas |
| Visión (OCR de planos y medidores) | 4/4 (100%) | Codificación 118–127 ms; 57,1–57,7 tok/s decodificación; 132,93 tok/s E2E |
| Paridad greedy con MTP v1 | 18/18 sin pérdida | Hasta 16K de contexto |
| Throughput MTP v1 | 168,17 tok/s (código nuevo) / 179,33 tok/s (edición de JSON/código) | RTX 5090 |
| Throughput MTP v2 (blk.40) | 2,8–4,3 tok/step | 0 divergencias greedy en RTX 5090 y DGX Spark |
| Variante 128E en AitherBench | 66,7% (228/345) | 5,49 GiB en GPU; 55–73 tok/s en portátiles de 12 GB |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 8,81 GiB de pesos en GPU para la versión completa (más 13,11 GiB de embeddings por capa en RAM del host y 4,805 GiB de KV cache en tq2 para 1M de contexto); 5,49 GiB para la variante pruned 128E.
- Proyector visual: 580,7 MiB (Q8_0) o 855,9 MiB (F16) adicionales.
- Cabeza MTP: 236–253 MiB adicionales si se usa decodificación especulativa.
- GPU recomendadas: RTX 5090 (148–179 tok/s), DGX Spark (paridad greedy verificada con MTP v2); para la variante 128E, portátiles de 12 GB.
- Compatibilidad con GPU de consumo: sí, en GPUs de 12–32 GB según la model card; el rango objetivo es 12–32 GB de VRAM.
- Despliegue: runtime awzeal-core (instalación mediante `curl -fsSL a30.sh/zeal | sh`), formato GGUF compatible con endpoints de la API OpenAI; la model card no detalla soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: TTFT cacheado de 116–218 ms; decodificación de 86,9–90,1 tok/s a batch=1 con 1M de contexto en RTX 5090; 168–179 tok/s con MTP v1; 55–73 tok/s en portátiles con la variante 128E; visión E2E de 132,93 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-PTQ1_0-MoTE | 39.401.452.672 totales | 1M+ | 73,77% en AitherBench (345 tareas), 5/5 tool-calling | orrl-1.0 | Hugging Face |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | no disponible | no disponible | 0,8894 en AitherBench de 65 ítems (según la model card) | orrl-1.0 | Hugging Face |
| AitherZeal-35B-Engineer-v1-Mixed | no disponible | no disponible | 75,42% de precisión en código (35B) | no disponible | Hugging Face (24–32 GB de GPU) |
| AitherZeal-35B-v2-128E-PTQ1_0-MoTE (variante pruned) | no disponible | no disponible | 66,7% en AitherBench (228/345) | orrl-1.0 | Incluido en el mismo repo |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |

Las comparaciones entre variantes de la misma familia proceden de la model card de Aitherium; no se dispone de datos frente a modelos de otros fabricantes.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: orrl-1.0, una licencia propia no estándar (no Apache-2.0 como el modelo base); hay que revisar el archivo LICENSE antes de cualquier uso comercial o redistribución.
- Cuantización ternaria agresiva: PTQ1_0 con 1,75 bpw puede degradar tareas fuera del dominio evaluado; los benchmarks publicados son internos (AitherBench) y no se comparan con MMLU, HumanEval o GSM8K.
- Riesgo de alucinación: no se proporcionan datos específicos de tasas de alucinación, aunque es esperable en modelos cuantizados y agentes con tool-calling.
- Métricas autoevaluadas: los resultados de AitherBench, MTP y visión proceden de evaluaciones internas del autor; conviene verificarlos de forma independiente antes de desplegar en producción.
- Requisitos de runtime: la model card recomienda usar awzeal-core; se desconoce el soporte completo en runtimes estándar (llama.cpp, vLLM, Ollama, TGI) para las extensiones MTP, MoTE y vision.
- Ramificación del repositorio: el repo incluye múltiples artefactos (modelo base, MTP v1/v2, mmproj Q8_0/F16 y variante 128E) en un total de 45,6 GB; es necesario seleccionar el archivo correcto y comprobar los checksums SHA256.
- Sesgos y datos de entrenamiento: no se detalla la composición del dataset de SFT/QAT ni los datos de preentrenamiento originales de Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante v2.1: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Variante Engineer: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Variante Orchestrator v2: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- AitherCore Anima 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- AitherApex 552B: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Instalador del runtime: https://a30.sh/zeal
- Forge de modelos: https://app.aitherium.com/forge/models
- Blog técnico: https://blog.aitherium.com/blog
- Receipts Omni: https://omni.a30.run/
- Run de GitHub Actions referenciado: https://github.com/Aitherium/aitherkvcache/actions/runs/49525330899
- Paper citado en metadatos (arXiv:2504.11651): https://arxiv.org/abs/2504.11651
