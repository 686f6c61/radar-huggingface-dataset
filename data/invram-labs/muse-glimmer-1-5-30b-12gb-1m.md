# InVRAM-Labs/Muse-Glimmer-1.5-30B-12GB-1M

## Resumen

Muse-Glimmer-1.5-30B-12GB-1M es una compresión del modelo denso multimodal Muse-Glimmer-1.5-30B de Meta, publicada por InVRAM Labs bajo el formato propietario `.g8d`. El objetivo es ejecutar un modelo de 29,78B parámetros densos con visión y 1.048.576 tokens de contexto completo en una única GPU de 12 GB (RTX 3060), sin descargar capas de transformer a CPU ni SSD.

La pieza diferencial es la integración del borrador especulativo paralelo oficial de Meta, DFlash-2 (5 capas), dentro del mismo contenedor que los pesos objetivo, junto con un sidecar opcional de visión de 50 capas (1,80 GiB) que se libera a 0 MiB de VRAM en reposo. InVRAM estima 9,17 GiB de pesos y 11,30 GiB de asignación con el contexto de 1M activo.

Es relevante porque demuestra que el cuello de botella de memoria en cargas densas de gran tamaño puede mitigarse con compresión agresiva y decodificación especulativa emparejada, manteniendo capacidades de tool calling en JSON estricto, recuperación en contexto largo y entendimiento de imagen y vídeo. La licencia es propia (invram-binary-license) y requiere el runtime `invram-run`, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Muse-Glimmer-1.5-30B) con block drafter especulativo DFlash-2 de 5 capas y vision encoder de 50 capas |
| Parametros totales | 29,78B (modelo base denso); pesos comprimidos ~8,35 GiB de backbone de texto + 1,80 GiB sidecar de visión |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Formato propietario `.g8d` (compresión ~3x–5,5x según InVRAM); no se documentan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponibles en la información proporcionada (la model card no enumera idiomas; la evaluación pública se centra en inglés) |
| Licencia | invram-binary-license (`license: other`, enlace LICENSE en el repo) |
| Formato de pesos | Contenedor `.g8d` (runtime `invram-run`); sidecar `Muse-Glimmer-1.5-30B-vision.g8d` |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-assistant de Meta, ambos de arquitectura densa multimodal con codificador de visión. InVRAM no reentrena los pesos: aplica una compresión con pérdida sobre el backbone textual (~55,46 GiB en BF16 a ~8,35 GiB, ratio ~6,6x) y empaqueta en el mismo contenedor el drafter especulativo DFlash-2 de Meta, formado por 5 capas que generan bloques de borrador de 16 tokens en paralelo. La verificación por parte del modelo objetivo ocurre en un solo paso de lectura de pesos, de modo que la distribución de salida es matemáticamente idéntica a la del objetivo sin modificar los pesos.

El codificador de visión, de 50 capas, se distribuye como sidecar opcional que se carga por capas bajo demanda durante la codificación del prompt (~0,7–0,9 s en RTX 3060) y se descarga inmediatamente después. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; son los del modelo base de Meta, no publicados aquí. El repo ocupa 14,7 GB e incluye checksums SHA256SUMS.

## Capacidades

- Generación de texto en modalidad conversacional multi-turno.
- Razonamiento matemático: 49/50 en GSM8K-50 según el autor.
- Generación de código: 36/40 en HumanEval-40 según el autor.
- Tool calling y function calling con salida JSON estricta: 20/20 en ToolCall-20, sin bucles.
- Razonamiento multi-paso y uso en agentes (compatible con clientes OpenAI y Anthropic; hay AGENTS.md para Claude Code, Cursor, Codex, Antigravity, Cline).
- Entendimiento de imagen (image-text-to-text) mediante sidecar de visión opcional.
- Entendimiento de vídeo multi-fotograma (video-text-to-text), con clips de 10 fotogramas según la model card.
- Recuperación en contexto largo: 4/4 en NIAH a 16K, 32K, 64K y 128K.
- Decodificación especulativa integrada (DFlash-2) con 4,4–6,4 tokens aceptados por paso en código, matemáticas y OCR visual; ~3,3–4,5 en prosa abierta.
- API compatible con OpenAI (`/v1`) y Anthropic vía `invram-run serve`.
- Modo "thinking" u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre hardware de gama media: con 36/40 en HumanEval-40 y soporte de tool calling en JSON estricto, el modelo puede servir como backend de un agente de programación (Claude Code, Cline, Cursor) en una estación con RTX 3060/4070, sin envío de código a la nube.
- Atención al cliente multi-turno con contexto largo: la ventana de 1.048.576 tokens permite mantener el histórico completo de una conversación y documentos de referencia en una sola GPU de 12 GB, con respuesta a 25,8–33,5 tok/s en chat inglés.
- Recuperación y Q&A sobre documentación extensa: los 4/4 en NIAH hasta 128K soportan casos de búsqueda de evidencias en repositorios o bases de conocimiento, con el runtime aparcando el drafter en RAM por encima de 768K tokens.
- Análisis de imágenes en flujo con OCR: 44,4–49,9 tok/s en Q&A de imagen con 0,69–0,75 s de codificación, adecuado para lectura de tickets, facturas o capturas de pantalla en pipelines locales.
- Análisis de vídeo de clips cortos: 23,1 tok/s en clips de 10 fotogramas y 0,0 MiB de VRAM en reposo tras la codificación, apto para inspección de grabaciones de vigilancia o clips de producto sin GPU dedicada de gama alta.
- Automatización de tareas estructuradas con salida JSON: 20/20 en ToolCall-20 sin bucles permiten integrar el modelo como planificador en flujos RPA o en pipelines de CI que consuman una API compatible con OpenAI en localhost.
- Entorno aislado y con retención cero: la model card anuncia despliegue air-gapped sin retención de datos, relevante para sectores con requisitos de confidencialidad que no pueden usar APIs externas.
- Cálculo y tutoría matemática asistida: 98% en GSM8K-50 lo hace viable para resolución guiada de problemas aritméticos en aplicaciones educativas locales.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una RTX 3060 12GB con límite de 115 W en estado P2:

| Benchmark | Meta BF16 | InVRAM 12GB-1M |
|---|---|---|
| MMLU-200 | 84,5% | 75,0% |
| GSM8K-50 | — | 49/50 (98,0%) |
| HumanEval-40 | — | 36/40 (90,0%) |
| ToolCall-20 (JSON estricto) | — | 20/20 (100%, 20/20 sin bucles) |
| NIAH 16K/32K/64K/128K | — | 4/4 (100%) |
| WT2-8K Perplexity | 8,30 | 10,18 |
| Paridad de embeddings de visión vs BF16 | 1,000 | 0,973 (imagen) / 0,977 (vídeo) |

Rendimiento en RTX 3060 12GB, 115 W, P2:

| Escenario | Tokens/s | Pico de VRAM |
|---|---|---|
| Chat inglés | 25,80–33,47 | 9,78 GiB |
| Matemáticas | 45,63 | — |
| Código | 33,97–39,04 | — |
| Q&A de imagen | 44,37–49,88 | 9,95 GiB |
| Q&A de vídeo (10 fotogramas) | 23,11 | 10,13 GiB (0,0 MiB en reposo) |

No se han publicado resultados de benchmarks de terceros en la información disponible.

## Requisitos de hardware

- VRAM mínima para inferencia: 12 GB. Pesos 9,17 GiB (11,86 GiB si se prescinde del sidecar de visión), asignación total 11,30 GiB con contexto de 1M, 11,63 GiB usables.
- GPU recomendadas por el autor: RTX 3060 12GB (mínimo verificado), RTX 4070 y RTX 5070; el rendimiento escala con el ancho de banda de memoria en 4070, 4090 y 5090.
- Cabe en GPU de consumo: sí, en modelos de 12 GB o más. No cabe en GPUs de 8 GB ni en modelos de 12 GB con menos de 11,63 GiB utilizables.
- Opciones de despliegue: runtime propietario `invram-run==0.2.21` (`invram-run serve`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. La model card menciona un pack nativo v0.3.x pendiente.
- Latencia: codificación de imagen 0,69–0,75 s y de vídeo de 10 fotogramas 0,88 s en RTX 3060.
- Throughput: ver tabla de benchmarks; entre 23 y 50 tok/s según modalidad en RTX 3060 a 115 W.
- Para contexto superior a 768K tokens, el runtime mueve el drafter (0,81 GiB) a RAM del host para que la caché KV de 1.048.576 tokens quepa en 11,30 GiB.
- Consumo: mediciones realizadas con la GPU limitada a 115 W; con 170 W de serie el rendimiento debería ser mayor según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM mínima | Licencia | Disponible en 12 GB |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Meta BF16 con visión) | 29,78B densos | no disponible en la información | 80 GB (59,04 GiB de pesos) | la de Meta (no detallada) | No (OOM) |
| Muse-Glimmer-1.5-30B INT4/NVFP4 oficial de Meta | 29,78B densos | no disponible en la información | 24 GB (14,9–16,2 GiB) | la de Meta (no detallada) | No (OOM) |
| Muse-Glimmer-1.5-30B-12GB-1M (este) | 29,78B densos | 1.048.576 tokens | 12 GB (9,17 GiB) | invram-binary-license | Sí |
| InVRAM Qwen4-35B-A3B (producto previo citado en la model card) | MoE ~35B totales, ~3B activos | no disponible | 12 GB | invram-binary-license | Sí, 96–108 tok/s |

La ventaja de este pack es la combinación de densidad completa, multimodalidad y 1M de contexto en 12 GB; el coste es una pérdida de ~9,5 puntos en MMLU-200 y una perplejidad WT2-8K de 10,18 frente a 8,30 en BF16. El producto previo de InVRAM con arquitectura MoE es sustancialmente más rápido (96–108 tok/s) pero no es denso ni ofrece las mismas prestaciones de visión y contexto en el mismo envelope.

## Limitaciones y advertencias

- Sesgos: no se documenta análisis de sesgos; al derivar de un modelo base de Meta sin información sobre fine-tuning de alineación específica, hereda los sesgos del checkpoint original.
- Alucinación: no se publican tasas de tasa de alucinación; la pérdida de ~9,5 puntos en MMLU sugiere mayor riesgo en recall enciclopédico que la versión BF16.
- Contexto: por encima de 768K tokens el drafter se mueve a RAM del host, lo que previsiblemente reduce la aceleración especulativa. Los resultados de NIAH publicados solo cubren hasta 128K, no el máximo de 1.048.576.
- Idiomas: la model card no declara cobertura multilingüe; las pruebas públicas están en inglés. No se recomienda asumir calidad en castellano sin evaluar.
- Licencia: `invram-binary-license` con `license: other`. Las restricciones comerciales no están detalladas en la información proporcionada; además, los términos de uso comercial del modelo base de Meta deben consultarse por separado.
- Dependencia de runtime: solo funciona con `invram-run`, no con ecosistemas estándar de inferencia, lo que limita la portabilidad y el soporte de la comunidad.
- Madurez: repositorio con 33 descargas y 0 likes en el momento de la consulta; verificar SHA256SUMS y auditar el binario antes de usarlo en producción.
- Rendimiento variable: 33,97–39,04 tok/s en código y 25,8–33,47 en chat indican dependencia de la aceptación del drafter; en texto muy impredecible la ganancia especulativa se reduce (~3,3–4,5 tok/step).
- Visión opcional: sin el sidecar no hay soporte de imagen ni vídeo; con él, la codificación añade ~0,7–0,9 s al prompt.
- Calidad de visión: paridad de embeddings de 0,973 (imagen) y 0,977 (vídeo) frente a BF16, no idéntica.
- El fabricante ofrece packs "Crusher Pro" para 24–48 GB con presupuestos de precisión mayores orientados a igualar o superar BF16 en evaluaciones empresariales; este 12GB-1M está optimizado para el mínimo de VRAM, no para la máxima calidad.

## Enlaces

- [Hugging Face: InVRAM-Labs/Muse-Glimmer-1.5-30B-12GB-1M](https://huggingface.co/InVRAM-Labs/Muse-Glimmer-1.5-30B-12GB-1M)
- [Sitio de InVRAM Labs](https://invram.ai)
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B`
- Modelo base asistente: `meta-models/Muse-Glimmer-1.5-30B-assistant`
- AGENTS.md en el repositorio de Hugging Face (guía para agentes de código)
- LICENSE en el repositorio de Hugging Face (`invram-binary-license`)
- SHA256SUMS en el repositorio de Hugging Face para verificación de integridad
- Contacto empresarial indicado en la model card: enterprise@invram.ai
