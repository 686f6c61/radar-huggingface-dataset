# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un ajuste fino (fine-tune) del modelo Meta Llama-3.1-8B-Instruct desarrollado por el autor independiente mr-andrey-isachenko dentro del proyecto Tenet-Lab. El modelo aplica lo que el autor denomina "cirugía de de-rechazo y de-slop" mediante su motor Lancet, un proceso de edición de pesos orientado a reducir comportamientos de rechazo excesivo y de lenguaje formulaico o "slop", finalizado con un entrenamiento GRPO con compuertas (gated unslop GRPO) y exportado como checkpoint listo para proveedores en FP8 (E4M3).

El modelo mantiene la arquitectura transformer decoder-only de Llama-3.1-8B-Instruct, con 8.030.261.248 parámetros totales y una ventana de contexto heredada de la base, y se distribuye sin código personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que encaja directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. La licencia Apache-2.0 y su formato FP8 lo hacen atractivo para despliegues de inferencia con requisitos de memoria reducidos.

Su relevancia actual radica en el enfoque: en lugar de reentrenar desde cero, el autor propone una cadena de herramientas (Tenet-Lab, con utilidades como `tenet fit`, `tenet inspect` y `tenet compact`) para inspeccionar salud de cuantización, dimensionar VRAM y compactar checkpoints, junto con una evaluación propia (Tenet OpenEvals) y una competición externa ("Model Fight") en la que el modelo se declara campeón. Los idiomas declarados en la model card son inglés, chino y ruso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.1-8B-Instruct) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama-3.1-8B-Instruct) |
| Tipos de cuantización | FP8 (E4M3) como checkpoint principal; GGUF; safetensors; MLX |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, FP8 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer decoder-only denso con 8.030 millones de parámetros. Sobre esa base, el autor aplica su motor Lancet para lo que describe como "de-rechazo quirúrgico" (surgical de-refusal) y reducción de "slop", es decir, edición selectiva de pesos orientada a disminuir las negativas innecesarias y el estilo formulaico de las respuestas. Posteriormente finaliza el ajuste con GRPO (Group Relative Policy Optimization) con compuertas, un esquema de refuerzo con recompensas filtradas, y exporta el resultado como checkpoint FP8 (E4M3) listo para proveedores.

El autor menciona tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último orientado a tareas de SQL e incidentes. No se especifica en la información proporcionada el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO adicionales más allá del GRPO citado. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención alternativos; el modelo conserva la arquitectura estándar de Llama-3.1.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas básicas (evaluado en GSM8K con chain-of-thought).
- Generación de código y tareas de tipo agentic, según los tags del modelo (coding, agentic, tool-use).
- Soporte declarado de tool calling / function calling (tag tool-use).
- Capacidades multilingües en inglés, chino y ruso.
- Reducción de rechazos y de estilo "slop" como objetivo explícito del ajuste.
- Compatibilidad con vLLM, OpenRouter, GGUF y MLX sin código personalizado.
- No se menciona soporte de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo heredado de Llama-3.1 y, gracias a la reducción de rechazos, responder a consultas legítimas que un modelo alineado de forma agresiva rechazaría; su formato FP8 reduce el coste de servir varias instancias en paralelo.
- Generación de código en producción: los tags coding y tool-use indican que puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o invocar herramientas de build; el checkpoint FP8 encaja en vLLM para servir peticiones concurrentes.
- Agentes con tool calling: al soportar function calling, puede orquestar llamadas a APIs en flujos multi-paso, aunque conviene validar la fiabilidad del esquema de herramientas antes de producción.
- Asistentes de escritura creativa sin estilo formulaico: el resultado de 0,0 en la métrica de slop y rechazo de EQ-Bench Creative Writing & Slop sugiere un uso adecuado para narrativa y redacción que evite clichés y negativas innecesarias.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR apunta a tareas de generación y depuración de consultas SQL en contextos de postmortem o soporte técnico.
- Despliegue en hardware consumer: la disponibilidad de GGUF y MLX permite ejecutar el modelo en GPU de consumo y en Mac mediante llama.cpp u Ollama, útil para prototipado local y entornos sin GPU de datacenter.
- Evaluación de seguridad y red-teaming: el espacio "FP8 & Abliteration Inspector" y la naturaleza del ajuste lo hacen útil como objeto de estudio para auditar cambios de comportamiento tras edición de pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

El autor cita además una competición externa ("Model Fight — Card 16, Majors Division") en la que el modelo se declara primer clasificado con 50 HP, por delante de Llama-3.1-8B, Mistral-7B, Gemma-3-12B, Qwen3-14B y GPT-OSS-20B. No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks estándar, y los datos de la competición no son verificables de forma independiente.

## Requisitos de hardware

- VRAM estimada: en FP8 (E4M3), aproximadamente 8 GB solo para pesos; en BF16, unos 16 GB; en GGUF Q4, en torno a 5-6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en datacenter con vLLM; RTX 4090 (24 GB) para FP8 o BF16 en una sola tarjeta.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantización GGUF Q4, en tarjetas de 8 GB; también en Apple Silicon vía MLX.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, MLX y proveedores de OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 | 8,03 B | No disponible (heredado de Llama-3.1) | Apache-2.0 | Fine-tune de Llama-3.1-8B-Instruct con de-rechazo y FP8 |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128 K (según Meta) | Llama 3.1 Community License | Modelo base; alineación estándar de Meta |
| Mistral-7B-Instruct | 7,24 B | 32 K | Apache-2.0 | Alternativa densa de tamaño similar con licencia permisiva |
| Qwen3-14B | 14 B | No disponible en la información | Apache-2.0 | Alternativa mayor citada por el autor en la competición |

Los datos de contexto de Llama-3.1-8B-Instruct y Mistral-7B-Instruct provienen de sus model cards públicas, no de la información proporcionada sobre Tenet; se incluyen como referencia comparativa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`); los resultados de la competición "Model Fight" no son reproducibles con datos públicos.
- El ajuste de de-rechazo puede reducir barreras de seguridad y aumentar la probabilidad de respuestas a solicitudes dañinas; requiere evaluación de seguridad propia antes de producción.
- Riesgo de alucinación heredado de Llama-3.1-8B, agravado si el ajuste reduce la cautela del modelo base.
- Idiomas limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está documentado.
- La ventana de contexto efectiva tras el ajuste no se especifica; conviene validarla empíricamente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Llama-3.1 tiene su propia licencia comunitaria que puede imponer condiciones adicionales; verificar la compatibilidad antes de explotación comercial.
- El ecosistema Tenet-Lab incluye promociones comerciales (packs de pago, créditos) en la model card; separar el valor técnico del marketing.
- No hay garantía de mantenimiento ni soporte del autor; el proyecto es individual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección Tenet v1 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Espacio de inspección FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Discusión del modelo: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1/discussions/1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
