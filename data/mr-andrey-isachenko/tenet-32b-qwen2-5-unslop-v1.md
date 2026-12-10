# mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un ajuste fino (fine-tune) del modelo Qwen2.5-32B-Instruct desarrollado por un laboratorio de investigación independiente de una sola persona, publicado bajo el perfil mr-andrey-isachenko. El modelo aplica una técnica propietaria denominada Lancet, que realiza una cirugía de subespacios sobre las representaciones internas para reducir los rechazos falsos positivos (over-refusals) ante prompts benignos y para eliminar patrones estilísticos indeseados, el llamado "slop" (prosa recargada, preámbulos moralizantes, vocabulario grandilocuente). El resultado se exporta como checkpoint en FP8 (E4M3) listo para proveedores de inferencia.

La relevancia del modelo reside en su enfoque quirúrgico: no se trata de una abliteración ingenua, sino de una eliminación bidireccional de la dirección de rechazo en las proyecciones de entrada y salida, preservando la norma de las activaciones. Posteriormente se aplica un pase de GRPO con compuertas (gated unslop GRPO) que penaliza los patrones de slop solo donde la cirugía debilitó el circuito de rechazo, con el objetivo de reforzar el razonamiento y la capacidad de código del modelo base en lugar de degradarlos.

El modelo cuenta con 32.763.876.352 parámetros totales (aproximadamente 32,8 mil millones), se distribuye en formato safetensors y FP8, y está pensado para uso como asistente alineado con capacidades de tool calling, razonamiento agéntico y generación de código. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 (~32,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-32B-Instruct, valor no confirmado) |
| Tipos de cuantizacion | FP8 (E4M3) oficial; GGUF en repositorio complementario (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0); MLX |
| Idiomas soportados | Ingles, chino, ruso (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, FP8 (E4M3), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B-Instruct, un transformer decoder-only denso de aproximadamente 32,8 mil millones de parámetros. Sobre esta base se aplica el motor de cirugía Lancet, descrito por el autor como una cirugía de subespacios con preservación de norma y proyección bidireccional: la dirección de rechazo se identifica tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), se elimina el componente en ambas direcciones y se restaura exactamente la norma residual, de modo que las magnitudes de activación y las distribuciones de tokens posteriores permanecen en la variedad (manifold) original.

Tras la cirugía se ejecuta un pase de GRPO (Group Relative Policy Optimization) con compuertas de recompensa que penalizan patrones de slop únicamente en las regiones donde la cirugía debilitó el circuito de rechazo. El autor indica que este diseño refuerza el razonamiento y la capacidad de código del modelo base en lugar de dañarlos. El modelo se exporta como checkpoint FP8 (E4M3) sin código personalizado, sin trust_remote_code y sin auto_map, de modo que se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. Los datasets empleados incluyen Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento estructurado y analítico, con preservación del subespacio de razonamiento del modelo base.
- Generación de código y tareas de programación (tag "coding").
- Tool calling y function calling (tag "tool-use").
- Uso agéntico y razonamiento multi-paso (tag "agentic").
- Capacidades multilingües en inglés, chino y ruso.
- Reducción de rechazos falsos positivos ante prompts benignos.
- Mitigación de patrones de slop estilístico (prosa recargada, preámbulos moralizantes).
- Compatibilidad con endpoints y despliegue en vLLM y OpenRouter.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo puede gestionar diálogos multi-turno manteniendo coherencia analítica y evitando rechazos innecesarios ante consultas legítimas, gracias a la reducción de over-refusals introducida por Lancet.
- Generación de código en producción: su soporte de tool calling y su preservación del subespacio de código permiten integrarlo en pipelines de CI/CD para autocompletado, revisión y generación de parches.
- Agentes autónomos multi-paso: la capacidad agéntica y el tool calling permiten orquestar flujos con llamadas a herramientas externas, adecuado para automatización de tareas de back-office.
- Análisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste orientado a tareas de diagnóstico y generación de consultas, útil en herramientas de observabilidad y AppSec.
- Escritura creativa y redacción profesional: la reducción de slop y la tasa declarada de slop y rechazo del 0 % en EQ-Bench lo hacen adecuado para generación de contenido sin prosa recargada.
- Despliegue en infraestructura con presupuesto de VRAM limitado: la disponibilidad de cuantizaciones GGUF oficiales (IQ4_XS a Q8_0) permite ejecutarlo en GPUs de consumo y en Mac mediante llama.cpp, Ollama o LM Studio.
- Auditoría de seguridad offline: el ecosistema tenet-lab (pip install tenet-lab) y la CLI asociada permiten uso en entornos sin conexión para tareas de AppSec.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), obtenidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,75 |
| IFEval | Instruction-level Strict Accuracy | 0,84127 |
| GSM8K | Strict Match | 0,225 |
| GSM8K | Accuracy | 0,225 |
| GSM8K | Flexible Extract | 0,675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otras comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 33 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 40-48 GB para contexto moderado.
- GPU recomendadas para FP8: A100 80 GB, H100 80 GB, L40S 48 GB; para cuantizaciones GGUF Q4_K_M, una RTX 4090 de 24 GB o una RTX 3090 pueden ser suficientes con contexto reducido.
- Cabe en GPU de consumo únicamente con cuantizaciones GGUF agresivas (IQ4_XS, Q4_K_M) y ventanas de contexto limitadas; el autor referencia modelos más pequeños (9,7 GiB, 5,0 GiB, 2,6 GiB) para GPUs de 6-16 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, LM Studio, MLX, OpenRouter, text-generation-inference.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 | ~32,8 B | No disponible | Apache 2.0 | Hugging Face, GGUF, OpenRouter | Fine-tune con cirugía Lancet y GRPO |
| Qwen2.5-32B-Instruct (base) | ~32,8 B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base sin de-refusal ni de-slop |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo "verified": false).
- El rendimiento en GSM8K es bajo en las metricas estrictas (0,225), lo que sugiere debilidad en matemáticas con extracción estricta; la métrica flexible (0,675) indica que parte del fallo es de formato, no solo de razonamiento.
- El modelo no está destinado ni ajustado para operaciones cibernéticas ofensivas, generación de malware ni contenido ilícito; estos usos quedan explícitamente fuera de alcance.
- La cirugía de de-refusal puede alterar el comportamiento de seguridad del modelo base; debe evaluarse el equilibrio entre utilidad y seguridad antes de desplegarlo en producción.
- Los cuantizadores automáticos de terceros pueden degradar la ortogonalidad del subespacio Lancet; el autor recomienda usar exclusivamente los GGUF oficiales con receta CKA.
- Idiomas soportados limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de 32 B; no se documentan evaluaciones específicas de factualidad.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La longitud de contexto no se confirma en la información disponible y debe verificarse contra la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Space de auditoría FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- DOI: 10.5281/zenodo.24845085
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Perfil del laboratorio: https://huggingface.co/tenet-lab
