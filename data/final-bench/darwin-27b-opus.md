# FINAL-Bench/Darwin-27B-Opus

## Resumen

Darwin-27B-Opus es un modelo de lenguaje de 27.781 millones de parámetros desarrollado por FINAL-Bench, construido sobre la familia Qwen 3.5 (tag `qwen3_5`) y distribuido bajo licencia Apache 2.0. Se presenta como un modelo orientado a razonamiento, con soporte de modo thinking (etiquetas think) y capacidades multimodales de entrada imagen-texto, según declara su pipeline `image-text-to-text`. El modelo se distribuye en formato safetensors para la librería transformers y su acceso está restringido (gated) en Hugging Face.

La propuesta técnica del modelo no es un entrenamiento desde cero, sino una fusión evolutiva de pesos (evolutionary merge) guiada por información de MRI, combinando técnicas DARE-TIES. Los tags de la model card mencionan conceptos como `darwin-v6`, `mri-guided`, `hybrid-vigor`, `proto-agi` y `vidraft`, que describen el pipeline de merge y las variantes internas del autor. Es relevante para desarrolladores que siguen técnicas de model merging como alternativa a los pipelines clásicos de SFT/RLHF, aunque la documentación pública disponible es escasa.

El modelo declara soporte multilingüe (inglés, coreano, japonés, chino y multilingüe general) y compatibilidad con endpoints, además de despliegue en Azure. Con apenas 2 descargas y 51 likes en el momento de la consulta, se trata de un lanzamiento reciente con muy poca validación comunitaria independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen 3.5 (tag `qwen3_5`), con fusión evolutiva de pesos (DARE-TIES, guiada por MRI); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en, ko, ja, zh, multilingual (la model card también menciona ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 55,6 GB |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Libreria / pipeline | transformers, text-generation (entrada imagen-texto) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la base Qwen 3.5 y del pipeline de fusión. Los tags indican `evolutionary-merge`, `mri-guided`, `dare-ties` y `darwin-v6`: se trata, por tanto, de un modelo derivado por combinación de pesos de otros modelos, con una estrategia de fusión evolutiva guiada por métricas de representación (MRI) y la técnica DARE-TIES para el merge de tensores. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

El modelo referencia cinco artículos en arXiv (2501.00823, 2311.03099, 2403.06412, 2311.12022 y 2605.14386), presumiblemente relacionados con las técnicas de merge, DARE, TIES y evaluación. No hay información pública sobre innovaciones propias de decodificación (decodificación especulativa, atención lineal, etc.) más allá de las etiquetas de razonamiento con etiquetas think.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking (etiquetas think).
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Soporte multilingüe: inglés, coreano, japonés, chino y multilingüe general; la model card menciona también árabe.
- Capacidades de razonamiento orientadas a preguntas de conocimiento avanzado (resultados declarados en GPQA Diamond).
- Compatibilidad con endpoints y despliegue en Azure (tags `endpoints_compatible`, `deploy:azure`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explícitamente).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de razonamiento técnico: usar el modo thinking para resolver preguntas de dominio científico o de ingeniería donde se requiere justificar el razonamiento paso a paso, aprovechando los resultados declarados en GPQA Diamond.
- Análisis de documentación con imágenes: al aceptar entrada imagen-texto, puede emplearse para extraer y razonar sobre diagramas, capturas o figuras junto a texto en flujos de soporte técnico.
- Atención al cliente multilingüe: con soporte declarado de inglés, coreano, japonés y chino, es adecuado para bases de usuarios de Asia Oriental y mercados internacionales.
- Generación de documentación técnica: redacción y resumen de textos largos en varios idiomas, integrable vía transformers en pipelines internos.
- Prototipado de investigación en model merging: sirve como referencia para estudiar el efecto de fusiones evolutivas DARE-TIES guiadas por MRI frente a checkpoints base.
- Despliegue en Azure: al declarar compatibilidad con endpoints y despliegue en Azure, puede integrarse en arquitecturas empresariales que ya operan en esa nube.
- Evaluación comparativa de razonamiento: útil como baseline en suites internas de QA de conocimiento, dado su resultado declarado en GPQA Diamond.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Tarea | Métrica | Valor |
|---|---|---|---|
| GPQA Diamond | Question answering | Accuracy | 86,9 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 55-56 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB de VRAM para contexto amplio.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o GPUs con ≥80 GB para FP16. Para cuantizaciones de 8 bits o 4 bits (si el usuario las genera por su cuenta, ya que no se distribuyen oficialmente) podría caber en 2×RTX 4090 (48 GB) o en una RTX 6000 Ada (48 GB) con cuantización agresiva.
- ¿Cabe en GPU de consumo? En FP16 no cabe en una sola GPU de consumo; en cuantización 4 bits generada localmente podría ajustarse en una RTX 4090 de 24 GB, con margen limitado para contexto.
- Opciones de despliegue: transformers (soporte nativo declarado), endpoints compatibles y Azure. vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible; la ausencia de GGUF oficial limita el uso directo en llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Darwin-27B-Opus | 27,78 B | no disponible | Apache 2.0 | Gated | Fusión evolutiva sobre Qwen 3.5; GPQA Diamond 86,9 declarado |
| Qwen 2.5 32B (referencia de la familia) | 32,5 B | 128K (según versión) | Apache 2.0 (mayoría de variantes) | Abierto | Base ampliamente validada; sin datos de GPQA comparables en esta ficha |
| Gemma 2 27B | 27 B | 8K | Gemma license | Abierto con condiciones | Tamaño comparable; sin multimodalidad nativa |
| Mistral Small 3 (24B) | 24 B | 32K | Apache 2.0 | Abierto | Tamaño similar; sin datos comparables de GPQA en esta ficha |

La comparativa se limita a parámetros, contexto y licencia: no hay datos públicos suficientes para comparar rendimiento de forma rigurosa con Darwin-27B-Opus.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados; no deben tomarse como referencia independiente.
- Documentación técnica muy escasa: no se especifican datos de entrenamiento, contexto máximo, ni detalles del pipeline de merge más allá de los tags.
- Modelo gated: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización en CI/CD.
- Al ser una fusión de pesos, puede heredar sesgos y comportamientos de los modelos base, no documentados en la información disponible.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de robustez ni de tasa de alucinación publicadas.
- Idiomas declarados limitados (en, ko, ja, zh, multilingüe, ar mencionado); el rendimiento en castellano no está documentado.
- Sin cuantizaciones oficiales (GGUF, AWQ, GPTQ) publicadas, lo que dificulta el despliegue en hardware de consumo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base fusionados, no detalladas en la información disponible.
- Advertencia sobre etiquetas think: si se integra en producción, hay que gestionar el parseo de las etiquetas think en las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-27B-Opus
- arXiv 2501.00823: https://arxiv.org/abs/2501.00823
- arXiv 2311.03099: https://arxiv.org/abs/2311.03099
- arXiv 2403.06412: https://arxiv.org/abs/2403.06412
- arXiv 2311.12022: https://arxiv.org/abs/2311.12022
- arXiv 2605.14386: https://arxiv.org/abs/2605.14386
