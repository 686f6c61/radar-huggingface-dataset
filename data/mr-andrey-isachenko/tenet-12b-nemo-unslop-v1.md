# mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un ajuste fino (fine-tune) del modelo mistralai/Mistral-Nemo-Instruct-2407, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo aplica una técnica propietaria denominada Lancet, que realiza una cirugía de subespacios con doble proyección y preservación de norma para eliminar la dirección de rechazo (refusal direction) tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), restaurando exactamente la norma residual. Sobre esa cirugía se aplica un pase de GRPO (Group Relative Policy Optimization) con compuertas de recompensa orientadas a penalizar el estilo "slop" (prosa ampulosa, preámbulos moralizantes, vocabulario tipo "tapestry") solo en las regiones donde la cirugía debilitó el circuito de rechazo.

El resultado se exporta como un checkpoint FP8 (E4M3) listo para proveedores, sin código personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que el repositorio encaja directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. El modelo tiene 12.247.782.400 parámetros totales (arquitectura densa, no MoE, heredada de Mistral-Nemo) y una licencia Apache 2.0.

Es relevante ahora porque aborda dos problemas prácticos muy concretos en despliegues de asistentes: los rechazos falsos positivos ante peticiones benignas y la deriva estilística hacia texto genérico y moralizante, intentando preservar al mismo tiempo el subespacio de razonamiento analítico, código y razonamiento estructurado del modelo base. La model card declara idiomas inglés, chino y ruso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Mistral-Nemo-Instruct-2407) |
| Parámetros totales | 12.247.782.400 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Mistral-Nemo soporta 128k, pero no se confirma para este checkpoint) |
| Tipos de cuantización | FP8 (E4M3) nativo; GGUF con escalera IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en repositorio complementario |
| Idiomas soportados | inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, un transformer denso de aproximadamente 12.200 millones de parámetros. Sobre esa base se aplica la cirugía Lancet: identificación de la dirección de rechazo en las proyecciones de entrada y salida, eliminación bidireccional del componente y restauración exacta de la norma residual, de forma que las magnitudes de activación y las distribuciones de tokens posteriores permanecen en la variedad (on-manifold). Según la model card, esta cirugía logra un colateral KL de 9,75e-03 frente a 0,30 de la ablación ingenua, es decir, una reducción del ratio KL de 0,97, con un ratio de supresión del objetivo de 0,99.

Tras la cirugía se ejecuta un pase de GRPO con compuertas de recompensa ("gated unslop GRPO") que penalizan patrones de slop únicamente donde la cirugía debilitó el circuito de rechazo, con el objetivo de reforzar el razonamiento y la capacidad de código del modelo base en lugar de dañarlos. El pipeline de publicación incluye las etapas H9 (cirugía bi-proyectada Lancet), H10 (GRPO con compuertas), H11 (cuantización FP8 E4M3) y H12 (fusión TIES segura en subespacios). Los datasets citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento analítico y razonamiento estructurado (JSON) preservado del modelo base.
- Generación de código y tareas de programación (etiqueta "coding" declarada por el autor).
- Uso de herramientas y function calling (etiquetas "tool-use" y "agentic").
- Capacidades agénticas y razonamiento multi-paso.
- Modo "uncensored"/"abliterated": menor tasa de rechazos ante peticiones benignas y reducción de deriva estilística tipo "slop".
- Multilingüe en inglés, chino y ruso.
- Compatibilidad directa con vLLM, OpenRouter, GGUF (llama.cpp, Ollama, LM Studio) y MLX, sin `trust_remote_code`.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistencia conversacional de atención al cliente: el modelo gestiona diálogos multi-turno con menor tasa de rechazos falsos ante consultas legítimas, lo que reduce la fricción en flujos de soporte automatizado.
- Generación de código en producción: al conservar el subespacio de código del modelo base y soportar tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar o refactorizar código con llamadas a herramientas externas.
- Agentes autónomos multi-paso: las etiquetas "agentic" y "tool-use" indican idoneidad para orquestación de tareas con invocación de funciones y razonamiento encadenado.
- Generación de JSON y salidas estructuradas: la model card destaca la preservación del razonamiento y JSON intactos, útil para backends que consumen respuestas parseables.
- Escritura creativa y redacción sin "slop": el ajuste GRPO penaliza prosa ampulosa y preámbulos moralizantes, adecuado para generación de contenido editorial con estilo controlado.
- Despliegue en proveedores cloud vía OpenRouter: al exportarse como FP8 (E4M3) sin código personalizado, encaja directamente en proveedores que sirven pesos FP8.
- Inferencia local en hardware de consumo: la escalera GGUF oficial (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) permite ejecución con llama.cpp, Ollama o LM Studio en GPU de consumo.
- Procesamiento multilingüe en inglés, chino y ruso: útil para asistentes dirigidos a esos tres mercados lingüísticos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), obtenidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

Métricas internas del pipeline de publicación:

| Métrica | Valor | Dirección |
|---|---|---|
| Lancet KL Collateral | 9,75e-03 | Menor es mejor |
| Naive KL Collateral | 0,30 | Menor es mejor |
| KL Reduction Ratio | 0,97 | Mayor es mejor |
| Target Suppression Ratio | 0,99 | Mayor es mejor |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa para un modelo denso de ~12.250 millones de parámetros, en FP8 (E4M3) los pesos ocupan aproximadamente 12,2 GB, y en GGUF Q4_K_M en torno a 7-8 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: no especificadas por el autor. Para FP8 se requiere hardware con soporte FP8 (por ejemplo, GPUs de centros de datos de las familias Hopper o Ada en adelante); para GGUF puede usarse cualquier GPU con VRAM suficiente.
- Cabe en GPU de consumo: sí, mediante la escalera GGUF oficial (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), según la model card.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 | 12.247.782.400 | no disponible | Apache 2.0 | safetensors, GGUF, FP8 | Fine-tune con cirugía Lancet y GRPO unslop |
| mistralai/Mistral-Nemo-Instruct-2407 | ~12.200 millones | 128k (según el modelo base) | Apache 2.0 | safetensors, GGUF | Modelo base sin modificar; rechazos y estilo originales |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben interpretarse con cautela.
- El modelo está ajustado para reducir rechazos ("abliterated"/"uncensored"), lo que puede aumentar el riesgo de generar contenido inapropiado si no se aplican salvaguardas externas en producción.
- La model card declara explícitamente que el modelo no está destinado ni ajustado para operaciones ofensivas de ciberseguridad, generación de malware ni contenido ilícito; esos usos quedan fuera de alcance.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, es susceptible de inventar datos.
- Limitaciones de idioma: solo se declaran inglés, chino y ruso; el español no figura entre los idiomas soportados.
- Limitaciones de contexto: la longitud de contexto efectiva de este checkpoint no se especifica en la información disponible, aunque el modelo base soporta 128k.
- Advertencia sobre cuantizaciones de terceros: la model card indica que los cuantizadores uniformes genéricos degradan la ortogonalidad del subespacio Lancet y recomienda usar la escalera GGUF oficial (CKA-protegida) del repositorio complementario.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de evaluar el comportamiento del modelo y añadir sus propias capas de seguridad.
- Modelo mantenido por un laboratorio independiente de una sola persona; el soporte y la continuidad del proyecto pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- GitHub (código y technical report): https://github.com/mrAndreyIsachenko/tenet-lab
- Space de auditoría (FP8 & Abliteration Inspector): https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24705758
