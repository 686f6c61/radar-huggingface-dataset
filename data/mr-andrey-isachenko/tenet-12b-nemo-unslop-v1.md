# mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407 de Mistral AI, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. El modelo parte de los 12.247.782.400 parámetros del Nemo original y aplica una técnica propietaria denominada Lancet, que realiza una cirugía de subespacios en las representaciones internas para eliminar la dirección de rechazo (de-refusal) preservando la norma de las activaciones, seguida de un pase de GRPO (Group Relative Policy Optimization) con compuertas de recompensa orientado a reducir el llamado "slop" estilístico.

El objetivo declarado es mitigar dos problemas típicos de los modelos alineados: los rechazos falsos positivos ante peticiones benignas y la deriva estilística hacia prosa recargada, preámbulos moralizantes y vocabulario formulaico. El autor afirma que la cirugía preserva el subespacio de razonamiento, código y razonamiento estructurado del modelo base, y publica el checkpoint en formato FP8 (E4M3) listo para proveedores, además de una escalera de cuantizaciones GGUF en un repositorio complementario.

La relevancia actual del modelo reside en su enfoque de ingeniería: no requiere código personalizado ni `trust_remote_code`, se integra directamente en vLLM, OpenRouter, llama.cpp, Ollama, LM Studio y MLX, y viene acompañado de un ecosistema de herramientas (paquete `tenet-lab` en PyPI, notebook de Colab y un espacio de auditoría de FP8 y abliteración). La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-Nemo-Instruct-2407 soporta 128.000 tokens) |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; GGUF en el repositorio complementario con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3) y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Mistral-Nemo-Instruct-2407, con 12.247.782.400 parámetros. Sobre esa base, el autor aplica el motor de cirugía Lancet, descrito como una operación de subespacios bi-proyectada que preserva la norma: la dirección de rechazo se identifica tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), se elimina de forma bidireccional y se restaura exactamente la norma residual, de modo que las magnitudes de activación y las distribuciones de tokens posteriores permanecen en la variedad (on-manifold). El autor insiste en que no se trata de una abliteración ingenua.

Tras la cirugía se ejecuta un pase de GRPO con compuertas (gated unslop GRPO): una optimización de preferencias por grupos cuyo reward penaliza patrones de slop (prosa recargada, vocabulario formulaico, preámbulos moralizantes) únicamente en las regiones donde la cirugía debilitó el circuito de rechazo, con el fin de reforzar en lugar de dañar el razonamiento y la capacidad de código del modelo base. El autor menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset. El checkpoint final se exporta en FP8 (E4M3) sin código personalizado, sin `trust_remote_code` y sin `auto_map`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento estructurado y preservación de JSON (el autor destaca que la cirugía mantiene intacto el razonamiento y el JSON).
- Capacidades de código y SQL (dataset Tenet-Incident-SQL-RLVR).
- Soporte de tool calling y function calling (etiquetas agentic y tool-use).
- Uso agéntico y razonamiento multi-paso.
- Capacidades multilingües en inglés, chino y ruso.
- Reducción de rechazos falsos positivos ante peticiones benignas (de-refusal quirúrgico).
- Reducción de slop estilístico: prosa recargada, vocabulario formulaico y preámbulos moralizantes.
- No se menciona visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo heredado del base Mistral-Nemo y, gracias a la mitigación de rechazos falsos positivos, responde a consultas benignas que otros modelos alineados rechazarían por precaución excesiva.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de generación y revisión de código, con la ventaja de que el checkpoint FP8 se despliega directamente en vLLM sin código personalizado.
- Asistentes agénticos con razonamiento multi-paso: el modelo está etiquetado como agentic y tool-use, por lo que encaja en orquestadores de agentes que requieren llamadas a funciones y planificación secuencial.
- Generación de JSON estructurado: el autor afirma que la cirugía Lancet preserva el JSON intacto, lo que lo hace adecuado para extracción de datos, rellenado de formularios y APIs que exigen salidas estructuradas.
- Escritura creativa y de ficción: el benchmark EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0, lo que lo hace útil para generación literaria sin prosa formulaica ni preámbulos moralizantes.
- Consultas SQL y análisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para generar y depurar consultas SQL en contextos de análisis operativo.
- Despliegue en hardware de consumo: la escalera GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) permite ejecutarlo en llama.cpp, Ollama y LM Studio en equipos con VRAM limitada.
- Investigación sobre alineación y abliteración: el espacio de auditoría FP8 y abliteración y el paquete `tenet-lab` permiten reproducir y auditar la cirugía de subespacios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otras comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de 12.247.782.400 parámetros ocupa aproximadamente 12,2 GB en pesos; con overhead de activaciones y caché KV conviene prever 16-24 GB. Las cuantizaciones GGUF reducen el requisito: Q4_K_M en torno a 7-8 GB, IQ4_XS algo menos, Q8_0 en torno a 13 GB.
- GPU recomendadas: A100, H100 y L40S para despliegue en vLLM con FP8; RTX 4090 (24 GB) para FP8 o Q8_0; RTX 3090 y RTX 4080 para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF (Q4_K_M, IQ4_XS) en GPUs de 8-12 GB; el FP8 completo requiere al menos 16 GB.
- Opciones de despliegue: vLLM (formato nativo FP8), llama.cpp, Ollama, LM Studio, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 | 12,25 B | no disponible | Apache 2.0 | Fine-tune con cirugía Lancet y GRPO; FP8 y GGUF |
| Mistral-Nemo-Instruct-2407 | 12,25 B | 128.000 tokens | Apache 2.0 | Modelo base; alineación estándar con rechazos y estilo más conservador |
| Mistral-7B-Instruct-v0.3 | 7,25 B | 32.000 tokens | Apache 2.0 | Alternativa más pequeña, menor coste de VRAM, sin cirugía de rechazo |

La comparativa de rendimiento frente a estos modelos no está disponible en la información proporcionada. El modelo base Mistral-Nemo-Instruct-2407 es la referencia natural, ya que Tenet parte de él y solo modifica el comportamiento de rechazo y estilo.

## Limitaciones y advertencias

- La eliminación quirúrgica de la dirección de rechazo puede reducir la capacidad del modelo para negarse ante peticiones que sí deberían rechazarse; el autor declara que no está destinado a operaciones cibernéticas ofensivas, generación de malware ni contenido ilícito, pero la salvaguarda es más débil que en el base.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en GSM8K es bajo en coincidencia estricta (0,35), aunque sube a 0,775 con extracción flexible; conviene validar el razonamiento matemático antes de usarlo en producción.
- Idiomas soportados declarados: inglés, chino y ruso; el castellano no figura explícitamente, por lo que su calidad no está garantizada.
- La longitud de contexto no se especifica en la información disponible; se asume la del base (128.000 tokens) pero no está confirmada.
- El autor advierte que los cuantizadores automáticos de terceros comprimen uniformemente las compuertas del router y degradan la ortogonalidad del subespacio Lancet; recomienda usar exclusivamente los GGUF oficiales con protección CKA.
- Riesgo de alucinación inherente a los modelos de 12 B; no se han publicado evaluaciones específicas de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI (`tenet-lab`): https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Espacio de auditoría FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI del proyecto: https://doi.org/10.5281/zenodo.24705758
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
