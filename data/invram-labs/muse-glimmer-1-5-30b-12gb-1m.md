# InVRAM-Labs/Muse-Glimmer-1.5-30B-12GB-1M

## Resumen

Muse-Glimmer-1.5-30B-12GB-1M es una compresión cuantizada del modelo multimodal denso Muse-Glimmer-1.5-30B de Meta (29,78B parámetros), publicada por InVRAM Labs en un formato propietario `.g8d` que reduce el peso en disco a 14,7 GB (9,17 GiB en VRAM) para ejecutarlo íntegramente en una única GPU de 12 GB. El objetivo declarado es ejecutar un modelo denso de 30B con visión y vídeo, más 1.048.576 tokens de contexto, sin descargar capas a CPU o SSD, algo imposible con las versiones BF16 (59,04 GiB) o INT4/NVFP4 oficiales (14,9-16,2 GiB) del modelo base.

La innovación principal es la inclusión de un borrador paralelo DFlash-2 de 5 capas (decodificación especulativa) empaquetado en el mismo contenedor, que permite verificar bloques de 16 tokens en paralelo y elevar el decode en una RTX 3060 de 12 GB (limitada a 115 W) a 33-49 tok/s en código, matemáticas y QA visual. El codificador de visión se sirve como sidecar opcional de 1,80 GiB que se carga bajo demanda y libera la VRAM antes de la decodificación. La licencia es propietaria (`invram-binary-license`) con patente pendiente, y el runtime necesario es `invram-run >= 0.2.10`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base: Muse-Glimmer-1.5-30B) con borrador especulativo DFlash-2 de 5 capas y codificador de visión de 50 capas (sidecar opcional) |
| Parametros totales | 29,78B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Formato propietario `.g8d` (compresión ~6,6x del backbone de texto); sin cuantizaciones estándar GGUF/AWQ/GPTQ publicadas |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | `invram-binary-license` (propietaria, con patente pendiente); pesos base derivados de Meta bajo licencia no especificada en el extracto |
| Formato de pesos | `.g8d` (contenedor propio); sidecar de visión `.g8d` de 1,80 GiB; checksums SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es una compresión de pesos del backbone denso de Muse-Glimmer-1.5-30B (55,46 GiB en BF16) a unos 8,35 GiB de pesos objetivo, más el borrador DFlash-2 y la caché KV, para un total de 9,17 GiB en reposo y 11,30 GiB con el contexto completo de 1M tokens. La decodificación especulativa DFlash-2 lee los pesos del modelo objetivo una vez y verifica un bloque de 16 tokens en paralelo en Tensor Cores ociosos, con una distribución de salida matemáticamente idéntica a la del modelo objetivo según el autor. El codificador de visión de 50 capas más el adaptador se carga capa a capa durante la codificación del prompt (0,69-0,88 s en RTX 3060) y se libera antes del decode, dejando 0,0 MiB de VRAM en reposo.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO). Tampoco se especifica el método exacto de compresión más allá de la etiqueta `g8d` y del ratio de compresión declarado.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas (evaluado con HumanEval-40 y GSM8K-50).
- Comprensión de imagen (image-text-to-text) y de vídeo multi-fotograma (video-text-to-text) mediante el sidecar de visión opcional.
- Tool calling / function calling con salida JSON estricta (ToolCall-20: 20/20, sin bucles).
- Razonamiento multi-paso y uso en agentes de código (compatible con Claude Code, Cursor, Codex, Antigravity, Cline según AGENTS.md).
- Recuperación en contexto largo (NIAH 16K/32K/64K/128K: 4/4).
- API compatible con OpenAI (incluidos bloques `image_url` y `video`) y con Anthropic.
- Decodificación especulativa integrada (DFlash-2) para acelerar el decode sin pérdida de distribución.

## Casos de uso

- Asistente de código en local sobre GPU de 12 GB: el modelo mantiene 90,0% en HumanEval-40 y tool calling JSON estricto 20/20, por lo que puede integrarse en un flujo tipo Cursor o Claude Code apuntando a `http://127.0.0.1:8088` sin depender de la nube.
- QA sobre documentos largos (hasta 1M tokens): con NIAH 4/4 en 16K-128K y 11,30 GiB de caché KV completa, sirve para analizar contratos, expedientes o repositorios enteros en una sola pasada.
- Análisis de imágenes en producción con presupuesto de VRAM ajustado: el sidecar de visión de 1,80 GiB se carga solo durante la codificación (0,69-0,75 s) y libera la VRAM antes del decode, permitiendo OCR y VQA en tarjetas de 12 GB.
- Inspección de vídeo de clips cortos: con 10 fotogramas, 0,88 s de codificación y 23,11 tok/s en RTX 3060, es viable para revisión de grabaciones de vigilancia o control de calidad en línea.
- Agentes autónomos con tool calling: el 20/20 en ToolCall-20 sin bucles y la compatibilidad OpenAI/Anthropic permiten orquestar llamadas a APIs y herramientas en pipelines multi-paso.
- Despliegue en entornos air-gapped: el runtime `invram-run` y los pesos locales permiten ejecución sin conexión, orientado a organizaciones con requisitos de retención cero.
- Prototipado de asistentes multimodales en estaciones de trabajo con RTX 3060/4070/5070: cubre texto, imagen y vídeo con un único modelo y una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Meta BF16 | InVRAM 12GB-1M (RTX 3060 12GB, 115 W) |
|---|---|---|
| MMLU-200 | 84,5% | 75,0% |
| GSM8K-50 | No disponible | 49/50 (98,0%) |
| HumanEval-40 | No disponible | 36/40 (90,0%) |
| ToolCall-20 (JSON estricto) | 20/20 (100%) | 20/20 (100%, 20/20 sin bucles) |
| NIAH 16K/32K/64K/128K | No disponible | 4/4 (100%) |
| WT2-8K Perplexity | 8,30 | 10,18 |
| Paridad de embeddings de visión vs BF16 | 1,000 | 0,973 (imagen) / 0,977 (vídeo) |
| QA de imagen (tok/s) | OOM en 12 GB | 44,37-49,88 |
| QA de vídeo 10 fotogramas (tok/s) | OOM en 12 GB | 23,11 |
| Matemáticas / código texto (tok/s) | OOM en 12 GB | 45,63 / 33,97-39,04 |
| Chat en inglés (tok/s) | OOM en 12 GB | 25,80-33,47 |

## Requisitos de hardware

- VRAM mínima: 12 GB (9,17 GiB de pesos + caché KV; 11,30 GiB asignados con contexto de 1M tokens; 11,63 GiB utilizables).
- GPU recomendadas: RTX 3060 12 GB (medido a 115 W en estado P2), RTX 4070, RTX 5070; el autor indica que 4070/4090/5090 escalan con el ancho de banda de memoria.
- No cabe en GPUs de menos de 12 GB; las versiones BF16 (59,04 GiB) e INT4/NVFP4 oficiales (14,9-16,2 GiB) no caben en 12 GB.
- Despliegue: exclusivamente mediante `invram-run >= 0.2.10` (`invram-run serve ./Muse-Glimmer-1.5-30B-12GB-1M --host 127.0.0.1 --port 8088`). No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33-49 tok/s en código, matemáticas y QA visual; 25,80-33,47 tok/s en chat en inglés; 23,11 tok/s en vídeo de 10 fotogramas; 44,37-49,88 tok/s en QA de imagen; codificación de imagen 0,69-0,75 s y de vídeo 0,88 s en RTX 3060.
- Por encima de 768K tokens de contexto, el runtime aparca el borrador DFlash-2 (0,81 GiB) en RAM del host para que la caché KV completa quepa en 11,30 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM mínima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Meta, BF16) | 29,78B denso | 1M (según base) | 1x 80 GB | Licencia de Meta (no detallada) | Pesos oficiales |
| Muse-Glimmer-1.5-30B INT4/NVFP4 (Meta) | 29,78B denso | 1M (según base) | 1x 24 GB | Licencia de Meta (no detallada) | Pesos oficiales |
| InVRAM Muse-Glimmer-1.5-30B-12GB-1M | 29,78B denso + DFlash-2 | 1.048.576 | 1x 12 GB | `invram-binary-license` (propietaria) | Hugging Face, runtime `invram-run` |
| Qwen4-35B-A3B (mencionado por el autor) | 35B MoE (~3B activos) | No disponible | 12 GB (según el autor) | No disponible | No disponible en esta ficha |

## Limitaciones y advertencias

- La compresión cuesta unos 9,5 puntos en MMLU-200 (75,0% frente a 84,5% en BF16) y empeora la perplejidad en WT2-8K (10,18 frente a 8,30); el propio autor lo reconoce como un compromiso.
- La licencia `invram-binary-license` es propietaria y tiene patente pendiente; las condiciones de uso comercial no se detallan en el extracto y deben revisarse en el archivo LICENSE del repositorio.
- El modelo depende exclusivamente del runtime `invram-run >= 0.2.10`; no hay pesos en safetensors, GGUF ni formatos estándar, lo que impide usarlo con vLLM, llama.cpp u Ollama.
- La velocidad de DFlash-2 depende de la previsibilidad del prompt: acepta 4,4-6,4 tokens por paso en código, matemáticas y OCR, pero solo ~3,3-4,5 en prosa abierta.
- Por encima de 768K tokens de contexto en tarjetas de 12 GB, el borrador se mueve a RAM del host, lo que reduce la aceleración.
- El sidecar de visión es opcional: sin él, el modelo es solo texto y la configuración pasa a 11,86 GiB; con él, la VRAM pico sube a 9,95 GiB (imagen) y 10,13 GiB (vídeo).
- No se enumeran los idiomas soportados ni los sesgos conocidos en la información disponible.
- Los benchmarks se han medido en una RTX 3060 de 12 GB limitada a 115 W en estado P2; los resultados en otras GPUs no se han publicado.
- Riesgo de alucinación no cuantificado en la información disponible; la caída de 9,5 puntos en MMLU sugiere menor fidelidad en conocimiento enciclopédico general.
- El repositorio tiene 17 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Muse-Glimmer-1.5-30B-12GB-1M
- Sitio del autor: https://invram.ai
- Contacto enterprise: enterprise@invram.ai
- Modelo base (Meta): meta-models/Muse-Glimmer-1.5-30B y meta-models/Muse-Glimmer-1.5-30B-assistant (referenciados en la model card; sin URL directa en la información disponible)
- AGENTS.md del repositorio (guía para agentes de código): incluido en el repo de Hugging Face
- SHA256SUMS del repositorio: incluido en el repo de Hugging Face
