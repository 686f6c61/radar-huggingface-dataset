# mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un ajuste fino (fine-tune) del modelo MoE `zai-org/GLM-4.5-Air` desarrollado por un laboratorio de investigación independiente de una sola persona (mr-andrey-isachenko) bajo el paraguas del proyecto Tenet/Lancet. El modelo parte de la arquitectura GLM-4.5-Air, un transformer disperso con 110.468.824.832 parámetros totales (unos 110B) y aproximadamente 12B parámetros activos por token, y aplica sobre él una cirugía de subespacio ("Lancet") orientada a eliminar comportamientos de rechazo y "slop" (verbosidad y relleno), seguida de un pase de GRPO con puertas de recompensa ("gated unslop GRPO").

El resultado se exporta como checkpoint FP8 (E4M3) listo para proveedores, sin código personalizado ni `trust_remote_code`, de modo que se puede cargar directamente en vLLM, OpenRouter, llama.cpp/Ollama o MLX. La relevancia actual reside en que ofrece una variante "desbloqueada" y más concisa de un MoE de ~110B con licencia Apache 2.0, pensada para despliegues agénticos, tool use y coding, y con cuantizaciones GGUF oficiales publicadas en un repositorio complementario.

El modelo se distribuye en safetensors (repo de 286,5 GB) y cubre inglés, chino y ruso. Su enfoque es claramente de ingeniería de despliegue: reducir fricción de integración, preservar el razonamiento y el JSON estructurado, y ahorrar VRAM mediante cuantización protegida (CKA) del subespacio del router MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-4.5-Air, tipo `glm4_moe`) con MTP y decodificación especulativa |
| Parametros totales | 110.468.824.832 (~110B) |
| Parametros activos | ~12B (A12B, según nomenclatura del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; GGUF oficial: IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo complementario |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `glm4_moe` de GLM-4.5-Air: un transformer con mezcla de expertos, atención estándar y soporte de Multi-Token Prediction (MTP) para decodificación especulativa. Sobre esa base, el autor aplica el motor "Lancet", descrito como una cirugía de subespacio bi-proyectada que preserva la norma: identifica la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), elimina el componente en ambas direcciones y restaura exactamente la norma residual, de modo que las magnitudes de activación y las distribuciones de tokens aguas abajo permanecen en la variedad original. El autor insiste en que no es una "abliteración ingenua".

Tras la cirugía se ejecuta un pase de GRPO ("gated unslop GRPO") con recompensas que penalizan el relleno y la verbosidad, orientado a producir respuestas más concisas sin romper el razonamiento ni el formato JSON. Los datasets citados son `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. El checkpoint final se exporta en FP8 E4M3 y se calibra y evalúa con el arnés propio "Tenet OpenEvals" sobre vLLM (3.566 prompts). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (resultados declarados en MATH-500, GSM8K y GPQA Diamond).
- Generación de código y SQL (dataset de RLVR específico de incidentes SQL).
- Tool calling / function calling y flujos agénticos (etiquetas `agentic`, `tool-use`).
- Soporte de MTP y decodificación especulativa para acelerar inferencia.
- Multilingüe limitado a inglés, chino y ruso.
- Salida estructurada JSON preservada tras la cirugía (según el autor).
- Modo "unslop" y "terse-think" configurables mediante el kit `tenet-lab`.
- Exportación de LoRA en formato GGUF para personalización.

## Casos de uso

- **Atención al cliente automatizada:** conversaciones multi-turno con tono conciso gracias al entrenamiento "unslop", que reduce respuestas verbosas y facilita respuestas directas.
- **Generación de código en producción:** soporte de tool calling y formato JSON permite integrarlo en pipelines de CI/CD para generar parches, tests o consultas SQL.
- **Agentes multi-paso:** las etiquetas `agentic` y `tool-use` y el soporte MTP lo hacen adecuado para orquestadores que encadenan llamadas a herramientas con decodificación especulativa para reducir latencia.
- **Análisis de incidentes y SQL:** el dataset `Tenet-Incident-SQL-RLVR` sugiere un ajuste específico para diagnosticar y generar consultas SQL en contextos de post-mortem.
- **Asistente de razonamiento matemático:** con ~75,6% en MATH-500 y ~88,8% en GSM8K (exactitud flexible) puede usarse como tutor o verificador de problemas de nivel escolar y competición moderada.
- **Despliegue en infraestructura con VRAM limitada:** las cuantizaciones GGUF oficiales (hasta IQ2_XS) permiten ejecutarlo en GPUs de consumo y en Ollama/LM Studio.
- **Proveedores de inferencia (OpenRouter):** el export FP8 sin `trust_remote_code` facilita su publicación como endpoint compatible.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; `verified: false`):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8244 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,7847 |
| GSM8K | Accuracy / Flexible Extract | 0,8878 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4141 |
| MMLU-Pro | Accuracy | 0,4623 |

No se han publicado en la información disponible resultados de benchmarks adicionales (HumanEval, MMLU estándar, etc.) ni comparaciones oficiales con el modelo base.

## Requisitos de hardware

- **FP8 completo:** ~110 GB de pesos en FP8 E4M3; requiere múltiples GPUs (por ejemplo, 2×H100 80GB o 2×A100 80GB) o una H200/B200.
- **Q8_0 GGUF:** ~110-120 GB; misma clase de hardware que FP8.
- **Q4_K_M GGUF:** ~60-70 GB; cabe en 1×A100 80GB o 2×RTX 4090 24GB.
- **IQ2_XS:** ~30-35 GB; viable en 1×RTX 4090 24GB con offload parcial o en 1×A6000 48GB.
- **GPU recomendadas:** H100, H200, A100 80GB para FP8; RTX 4090, RTX 6000 Ada, A6000 para cuantizaciones bajas.
- **Consumer GPU:** sí, con IQ2_XS/IQ3_M en 24 GB; Q4_K_M requiere 48 GB o más.
- **Despliegue:** vLLM (recomendado por el autor), llama.cpp, Ollama, LM Studio, MLX; export FP8 compatible con OpenRouter.
- **Latencia/throughput:** no disponible; el soporte MTP y decodificación especulativa está orientado a reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 | ~110B | ~12B | no disponible | Apache 2.0 | Fine-tune "unslop" de GLM-4.5-Air, FP8 + GGUF |
| zai-org/GLM-4.5-Air (base) | ~110B | ~12B | no disponible | Apache 2.0 (según repo base) | Modelo original sin cirugía ni GRPO |
| Otros MoE ~100B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de datos verificados de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- **Resultados no verificados:** todos los benchmarks están marcados `verified: false` y provienen del propio autor; no han sido reproducidos de forma independiente.
- **Cirugía de rechazo:** la eliminación del comportamiento de rechazo puede reducir salvaguardas y aumentar la probabilidad de generar contenido sensible; requiere filtros externos en producción.
- **Riesgo de alucinación:** como todo LLM, puede inventar datos; el ajuste "unslop" no elimina este riesgo.
- **Idiomas:** solo en, zh, ru; el rendimiento en castellano no está documentado y probablemente sea inferior.
- **Contexto:** la longitud de contexto no se especifica en la información disponible.
- **Cuantizaciones de terceros:** el autor advierte que los cuantizadores uniformes genéricos degradan la ortogonalidad del subespacio Lancet y el router MoE; recomienda usar solo los GGUF oficiales con protección CKA.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base GLM-4.5-Air y de los datasets de entrenamiento.
- **Madurez:** proyecto de una sola persona, con fecha de creación 2026-11-28; sin garantías de mantenimiento a largo plazo.

## Enlaces

- [Hugging Face: mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3](https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3)
- [Repo GGUF oficial](https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF)
- [Modelo base: zai-org/GLM-4.5-Air](https://huggingface.co/zai-org/GLM-4.5-Air)
- [GitHub: mrAndreyIsachenko/tenet-lab](https://github.com/mrAndreyIsachenko/tenet-lab)
- [PyPI: tenet-lab](https://pypi.org/project/tenet-lab/)
- [tenet-lab.org](https://tenet-lab.org)
- [Tenet Foundry](https://foundry.tenet-lab.org)
- [Space: FP8 & Abliteration Inspector](https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector)
- [Colección Tenet v3](https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1)
- [Notebook Colab](https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb)
- [DOI: 10.5281/zenodo.24705758](https://doi.org/10.5281/zenodo.24705758)
