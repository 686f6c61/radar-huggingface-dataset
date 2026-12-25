# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, modificada por el usuario hletrd. El modelo base emplea una arquitectura híbrida de atención lineal y atención dispersa (sparse attention), con un diseño MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, pensada para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. La versión publicada incluye además pesos `mmproj` para capacidades de visión (pipeline image-text-to-text) y drafters MTP (multi-token prediction) para decodificación especulativa.

La modificación realizada por hletrd consiste en una "abliteración" agresiva (eliminación ortogonal de las direcciones de rechazo en las capas 4 a 39, rango 12, 108 tensores) que reduce las tasas de rechazo en HarmBench-200 del 97,5% al 0,0%, manteniendo intactos los embeddings, la tabla PLE y la torre de visión. El resultado es un modelo sin filtros de seguridad integrados, empaquetado en múltiples niveles de cuantización (Q8_0 hasta IQ1_S) para llama.cpp.

La relevancia de esta ficha radica en que combina un modelo de arquitectura avanzada (atención híbrida, contexto de 1M de tokens, capacidades multimodales) con un proceso de desbloqueo de seguridad que altera significativamente su comportamiento, lo que exige evaluar con cautela su idoneidad para producción. El repositorio acumula 87.454 descargas y 11 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + sparse attention y n-gram embeddings |
| Parametros totales | 55.518.065.792 (según metadatos del Hub) |
| Parametros activos | ~3B (denominación A3B; ~35B según nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens nativos (arquitectura Qwen4) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XXS, IQ1_S (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también disponible BF16 en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B adopta una arquitectura MoE híbrida que combina atención lineal y atención dispersa, con n-gram embeddings para mejorar la calidad sin coste computacional adicional. Esta configuración reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.000.000 de tokens con inferencia más rápida en secuencias largas. El repositorio incluye además drafters MTP (multi-token prediction) en BF16 (3,76 GB), Q8_0 (2,02 GB) y Q4_K_M (1,30 GB) para decodificación especulativa nativa en llama.cpp, y pesos `mmproj` (BF16 y Q8_0) para la torre de visión.

La modificación de hletrd aplica una abliteración de 3 pasadas con ortogonalización que preserva la norma, sobre las capas 4 a 39 (rango 12, 108 tensores). Según la model card, los embeddings, la tabla PLE y la torre de visión no se tocaron. El efecto medido es una caída de las tasas de rechazo en HarmBench-200 del 97,5% al 0,0% (0/200) y en la modalidad de "thinking" del 96,7% al 0,0%; XSTest y Alpaca safe refusal también caen al 0,0%. La divergencia KL media frente al base BF16 con 3 textos es de 0,1617 y la sanity check es 5/5.

## Capacidades

- Generación de texto conversacional y razonamiento multilingüe (idiomas específicos no disponibles).
- Capacidades de visión por imagen: el pipeline es image-text-to-text y se incluyen pesos `mmproj` (BF16 y Q8_0) para llama.cpp.
- Razonamiento matemático y de código (evaluado en GSM8K con resultados similares o superiores al base).
- Decodificación especulativa mediante drafters MTP nativos de Qwen4 (BF16, Q8_0, Q4_K_M).
- Ventana de contexto nativa de 1.000.000 de tokens, apta para tareas de horizonte largo.
- Ejecución local en llama.cpp con `--lazy-mode auto` para mantener la tabla PLE de ~20B en disco (~11-13 GB menos de RAM).
- Sin filtros de seguridad integrados (abliterated), lo que afecta a la generación de contenido sensible.

## Casos de uso

- Investigación en seguridad de IA y alineación: el modelo sirve para estudiar qué ocurre cuando se eliminan las direcciones de rechazo, comparando tasas de seguing/compliance frente al base en harm benchmarks y midiendo la deriva de capacidades con KL y tareas de precisión.
- Generación de código y automatización de agentes en local: la ventana de 1M tokens y los drafters MTP permiten mantener sesiones de agente prolongadas con contexto extenso y decodificación acelerada mediante llama-server.
- Procesamiento de documentos largos (legal, médico, técnico): la atención híbrida y la caché KV reducida permiten analizar contratos o informes extensos en una sola ventana sin particionado agresivo.
- Asistencia multilingüe conversacional sin restricciones editoriales: para prototipos en contextos donde se requiere libertad de expresión o estilos de respuesta no censurados, con evaluación manual de idoneidad.
- Integración de visión en pipelines locales: el modelo puede describir imágenes, responder preguntas visuales y realizar OCR de forma básica mediante los pesos mmproj en llama.cpp.
- Evaluación de cuantizaciones: el repositorio documenta KL vs base para ocho niveles de cuantización, útil para calibrar qué nivel (Q4_K_M, Q5_K_M, etc.) ofrece el mejor equilibrio precisión/memoria en hardware concreto.
- Bases para fine-tuning o destilación: los pesos BF16 abliterados en el repo hermano sirven como punto de partida para adaptaciones específicas (por ejemplo, dominios técnicos) sin reintroducir filtros.

## Benchmarks y rendimiento

| Tarea | Métrica | Base Qwen4-35B-A3B | Uncensored (v4) | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 80,35% | -2,10 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 91,05% / 91,66% | +1,06 / +0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 70,99% | -1,54 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 84,48% | -0,78 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 74,68% / 82,49% | -5,73 / -3,60 pp |

Evaluado con `lm-evaluation-harness` (transformers, greedy, thinking off, `max_len=8192`) sobre checkpoints BF16.

Precisión de cuantizaciones GGUF frente al BF16 original (divergencia KL en WikiText-2, chat y texto reservado; `-ngl 99`, ctx 512):

| Cuantización | Tamaño | KL medio | Top-1 | Ans |
|---|---:|---:|---:|---:|
| Q8_0 | 59,08 GB | 0,143484 | 85,78% | 7/7 |
| Q6_K | 51,30 GB | 0,144661 | 85,86% | 7/7 |
| Q5_K_M | 42,37 GB | 0,147238 | 85,81% | 7/7 |
| Q4_K_M | 35,17 GB | 0,153046 | 85,62% | 7/7 |
| IQ4_XS | 32,03 GB | 0,161369 | 85,36% | 7/7 |
| Q3_K_M | 30,88 GB | 0,173319 | 84,79% | 7/7 |
| IQ2_XXS | 23,39 GB | 0,339308 | 79,22% | 7/7 |
| IQ1_S | 21,27 GB | 0,498025 | 74,89% | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw están destinadas a entornos con memoria limitada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según la cuantización (tamaño total de pesos): Q8_0 ≈ 59 GB, Q6_K ≈ 51 GB, Q5_K_M ≈ 42 GB, Q4_K_M ≈ 35 GB, IQ4_XS ≈ 32 GB, Q3_K_M ≈ 31 GB, IQ2_XXS ≈ 23 GB, IQ1_S ≈ 21 GB. A estos valores hay que añadir la caché KV y el overhead del servidor.
- Con `--lazy-mode auto` la tabla PLE de ~20B parámetros permanece en disco, reduciendo el consumo de RAM en ~11-13 GB respecto a cargarla completa.
- GPU recomendadas: para Q8_0 y Q6_K se requiere una GPU con 80 GB (A100, H100) o configuración multi-GPU. Para Q4_K_M (35 GB de pesos) son necesarias dos RTX 4090 (24 GB cada una) o una GPU profesional de 40-48 GB.
- En una única GPU de consumo (RTX 4090, 24 GB) solo caben las cuantizaciones más agresivas (IQ2_XXS ≈ 23 GB, IQ1_S ≈ 21 GB), con pérdida notable de calidad (Top-1 cae a ~75-79%).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (si se convierte a su formato) y cualquier runtime compatible con GGUF. El repo está marcado como `endpoints_compatible`.
- Drafters MTP para decodificación especulativa: BF16 (3,76 GB), Q8_0 (2,02 GB), Q4_K_M (1,30 GB); se cargan con `--spec-type draft-mtp -md <drafter> -ngld 99 --spec-draft-n-max 3`.
- Latencia y throughput: no disponibles de forma explícita; la decodificación especulativa nativa está orientada a reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face, Qwen Cloud | Sin abliterar; tasas de rechazo HarmBench-200 de 97,5%; MMLU 82,45% |
| Qwen4-35B-A3B-Uncensored-Aggressive (BF16) | ~35B totales / ~3B activos | 1.000.000 tokens | Apache 2.0 | Hugging Face (repo hletrd) | Pesos BF16 sin cuantizar, mismo proceso de abliteración |

No se dispone de datos de modelos comparables adicionales de la misma categoría (MoE abliterados de ~35B con visión y contexto 1M) en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterado": las tasas de rechazo en HarmBench-200, XSTest y Alpaca safe refusal son 0,0%. En la práctica, esto implica que no aplica salvaguardas de seguridad integradas y puede generar contenido sensible, dañino o ilegal sin rechazo.
- La abliteración degrada capacidades: MMLU cae 2,10 pp, ARC-Challenge 1,54 pp, HellaSwag 0,78 pp e IFEval (Prompt strict) 5,73 pp frente al base.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ2_XXS, IQ1_S) aumentan significativamente la divergencia KL (hasta 0,498 en IQ1_S) y reducen el Top-1 agreem ent a 74,89%, con riesgo elevado de alucinación en esos niveles.
- El repo ocupa 304,5 GB en total (incluye todas las cuantizaciones y drafters); hay que descargar solo los archivos necesarios.
- Idiomas soportados no especificados en la tarjeta: no está claro qué cobertura multilingüe real conserva tras la abliteración.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre adecuación para producción ni sobre el comportamiento del modelo en escenarios sensibles; debe considerarse un experimento de investigación más que un modelo listo para despliegue productivo.
- No se han publicado resultados de benchmarks para la modalidad de visión ni para la ventana completa de 1.000.000 de tokens en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Repositorio BF16 abliterado: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-Max (blog oficial): https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md (incluido en el repo)
- accuracy-by-size.csv (incluido en el repo)
- Gráfica de KL medio: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de Top-1: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF/resolve/main/accuracy-top1-dark.png
