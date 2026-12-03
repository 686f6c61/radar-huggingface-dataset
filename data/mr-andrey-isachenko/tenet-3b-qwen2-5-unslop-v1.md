# mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-3B-Instruct publicado por mr-andrey-isachenko, un laboratorio de investigación unipersonal. El modelo aplica una técnica propietaria denominada Lancet, que realiza una cirugía de subespacio con doble proyección (bi-projected norm-preserving subspace surgery) para eliminar la dirección de rechazo (refusal direction) del modelo base, seguida de un pase de GRPO con compuertas (gated unslop GRPO) orientado a reducir patrones de prosa vacía y preámbulos moralizantes. El resultado se exporta como checkpoint en FP8 (E4M3) listo para proveedores de inferencia.

El modelo parte de la arquitectura transformer densa de Qwen2.5-3B-Instruct, con 3.085.938.688 parámetros totales según los pesos en safetensors, y hereda la ventana de contexto del modelo base (no se especifica en la información proporcionada, aunque Qwen2.5-3B-Instruct soporta 32.768 tokens nativos, dato no confirmado en la model card). Está orientado a generación de texto conversacional, uso de herramientas (tool-use), agentes y código, con etiquetas que indican capacidades "abliterated" y "uncensored".

Su relevancia actual reside en que ofrece un checkpoint de 3B parámetros sin rechazos, con pesos GGUF oficiales calibrados mediante CKA y compatibilidad directa con vLLM, OpenRouter, llama.cpp, Ollama y LM Studio, sin necesidad de `trust_remote_code`. El autor declara que el modelo ganó la división Minors del evento "Model Fight — Card 16" (2026-11-20) con 90 HP y 22/22 artefactos clasificables, aunque estos datos provienen de una evaluación de terceros no verificada de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B-Instruct), sin MoE |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | FP8 (E4M3) en el repo principal; GGUF oficial con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repo companion |
| Idiomas soportados | en, zh, ru (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo companion) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Qwen2.5-3B-Instruct. La innovación principal es el motor Lancet, que realiza una cirugía de subespacio con doble proyección y preservación de norma: identifica la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), elimina el componente de forma bidireccional y restaura exactamente la norma residual para mantener las magnitudes de activación y las distribuciones de tokens posteriores dentro de la variedad (on-manifold). El autor afirma que esto evita los efectos colaterales de la abliteración ingenua.

Tras la cirugía se aplica un pase de GRPO (Group Relative Policy Optimization) con compuertas denominado gated unslop GRPO, cuyos rewards penalizan patrones de "slop" (prosa morada, vocabulario tipo "tapestry", preámbulos moralizantes) solo en las regiones donde la cirugía debilitó los circuitos de rechazo, con el objetivo de reforzar el razonamiento y la capacidad de código del modelo base en lugar de dañarlos. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO adicional más allá del GRPO. Los datasets citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (con resultados limitados según benchmarks, ver sección siguiente).
- Generación de código y tareas de programación (etiqueta "coding").
- Tool calling / function calling y uso en entornos agénticos (etiquetas "agentic", "tool-use").
- Razonamiento multi-paso en pipelines de agentes.
- Capacidades multilingües en inglés, chino y ruso.
- Modo sin rechazos ("abliterated", "uncensored") para consultas que el modelo base rechazaría.
- Reducción de patrones de "slop" en escritura creativa (tasa declarada de 0 según el autor).
- No se menciona soporte de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto heredado de Qwen2.5-3B-Instruct y, al no rechazar consultas, cubre casuísticas que el modelo base derivaría a un humano; su tamaño de 3B permite desplegarlo en una sola GPU consumer.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, generar tests o refactorizar fragmentos, con pesos FP8 que reducen el coste de VRAM frente a BF16.
- Agentes autónomos de automatización: las etiquetas "agentic" y "tool-use" indican idoneidad para bucles de razonamiento multi-paso con llamadas a herramientas, desplegable mediante vLLM u OpenRouter.
- Escritura creativa sin rechazos: útil para ficción, guiones o narrativa donde el modelo base aplicaría filtros; el autor declara tasa 0 de slop y rechazo en EQ-Bench Creative Writing & Slop.
- Procesamiento de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para consultas SQL y análisis de incidentes, aprovechable en asistentes de bases de datos.
- Despliegue local en estaciones de trabajo: los GGUF oficiales (Q4_K_M, Q5_K_M, Q6_K, Q8_0) permiten ejecución en llama.cpp, Ollama y LM Studio con presupuesto de VRAM reducido.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio reproducible (código en GitHub tenet-lab) para analizar cirugía de subespacios y sus efectos en el comportamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, `verified: false`), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

El autor también declara, en el evento "Model Fight — Card 16" (2026-11-20), el primer puesto de la división Minors con 90 HP, 22/22 artefactos clasificables, 21/22 escapes de House y 4/4 escapes de APEX, por delante de Qwen3-0.6B, Llama-3.2-1B, Gemma-3-4B, DeepSeek-R1-1.5B y SmolLM3-3B. Estos resultados proceden de una evaluación de terceros no verificada y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB en FP8 (E4M3) para los 3.085.938.688 parámetros; en BF16 serían unos 6,2 GB adicionales (no confirmado en la model card).
- GGUF: Q4_K_M ronda los 2 GB, Q5_K_M unos 2,3 GB, Q6_K unos 2,7 GB y Q8_0 unos 3,5 GB (estimaciones por tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más de VRAM para cuantizaciones GGUF; RTX 4090, A100 o H100 para FP8 con contexto largo y mayor throughput.
- Cabe en GPU consumer: sí, en RTX 3060/4060 (12/8 GB) y superiores con cuantización GGUF; FP8 requiere GPUs con soporte nativo (Ada Lovelace, Hopper) o conversión.
- Opciones de despliegue: vLLM (usado por el autor en sus evaluaciones), llama.cpp, Ollama, LM Studio, OpenRouter y MLX, además de transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3,09B | No disponible | Apache 2.0 | Fine-tune sin rechazos con FP8 y GGUF oficiales |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 (dato del modelo base, no confirmado aquí) | Apache 2.0 | Modelo base con alineación estándar y rechazos |
| Llama-3.2-1B | 1,24B | 131.072 (dato del modelo, no confirmado aquí) | Llama 3.2 Community License | Referencia del evento Model Fight; menor tamaño |
| Gemma-3-4B | 4B | No disponible | Gemma Terms of Use | Referencia del evento Model Fight; mayor tamaño |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la única comparación es la clasificación del evento Model Fight, no verificada.

## Limitaciones y advertencias

- Los benchmarks están marcados como `verified: false` y proceden del propio autor; no hay validación independiente.
- GSM8K muestra 0,00 en Strict Match y Accuracy, lo que indica un rendimiento muy bajo en matemáticas con extracción estricta; solo el extract flexible alcanza 0,45.
- La eliminación de la dirección de rechazo ("abliterated", "uncensored") implica que el modelo puede generar contenido dañino, ofensivo o inseguro sin filtros; requiere moderación externa en producción.
- Riesgo de alucinación inherente a un modelo de 3B parámetros, mayor que en modelos de mayor escala.
- Idiomas limitados a en, zh y ru según la model card; no se garantiza un rendimiento adecuado en castellano.
- La model card advierte de que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio Lancet; deben usarse los GGUF oficiales del repo companion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo tras la cirugía.
- El evento "Model Fight" y las métricas asociadas son una evaluación de terceros no verificada y no deben tomarse como referencia de rendimiento absoluto.
- No se especifica la longitud de contexto efectiva tras el fine-tune; conviene validarla antes de desplegar con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Repo GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- GitHub (código y technical report): https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoría FP8 & Abliteration Inspector: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Discusión #1 (artefactos House): https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1/discussions/1
- Model Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- Datos del card 2026-11-20: https://onlymodels.gg/data/card-2026-11-20.json
- DOI: https://doi.org/10.5281/zenodo.24705758
