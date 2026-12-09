# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un ajuste fino del modelo meta-llama/Llama-3.1-8B-Instruct desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko (tenet-lab). Su objetivo es corregir dos problemas concretos de los asistentes alineados: los rechazos falsos positivos ante peticiones benignas y el llamado "slop" estilístico (prosa recargada, preámbulos moralizantes, vocabulario de relleno). Para ello aplica una técnica propia denominada Lancet, que elimina de forma bidireccional la dirección de rechazo en el flujo residual y en el unembedding preservando la norma, seguida de un pase de GRPO con recompensas condicionadas.

El modelo mantiene la arquitectura transformer densa de Llama 3.1 con 8.030.261.248 parámetros y se distribuye como checkpoint FP8 (E4M3) listo para proveedores, además de en safetensors y GGUF. No requiere código personalizado ni `trust_remote_code`, por lo que se integra directamente en vLLM, OpenRouter, llama.cpp y MLX. La licencia es Apache 2.0.

Es relevante para quienes necesitan un asistente de 8B con menor tasa de rechazos injustificados y un estilo más directo, manteniendo razonamiento, matemáticas y uso de herramientas a un nivel razonable para su tamaño. El autor declara resultados propios en IFEval, GSM8K y una prueba de slop y rechazo de EQ-Bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.1, 128K segun el modelo base, no confirmada por el autor) |
| Tipos de cuantizacion | FP8 (E4M3), GGUF, safetensors; MLX mencionado |
| Idiomas soportados | Ingles, chino, ruso (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer denso con atención estándar y RoPE. Sobre esa base, el motor Lancet realiza una cirugía de subespacio con preservación de norma y proyección bidireccional: identifica la dirección de rechazo tanto en la proyección de entrada (flujo residual) como en la de salida (unembedding), elimina el componente en ambas direcciones y restaura exactamente la norma residual, de modo que las magnitudes de activación y las distribuciones de tokens posteriores permanecen en la variedad original. El autor lo presenta explícitamente como distinto de la abliteración ingenua.

Tras la cirugía se aplica un pase de GRPO ("gated unslop GRPO") con recompensas que penalizan patrones de slop (prosa morada, vocabulario tipo "tapestry", preámbulos moralizantes) solo en las regiones donde la cirugía debilitó el circuito de rechazo, con el fin de reforzar razonamiento y código en lugar de degradarlos. Los datasets citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas de nivel medio (GSM8K con cadena de pensamiento).
- Generación de código y tareas de tipo agentic.
- Soporte de tool calling y function calling (etiquetas de la model card: tool-use, agentic).
- Capacidad de seguir instrucciones con formato estricto (IFEval).
- Estilo directo con menor tasa de rechazos injustificados y de slop.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistencia conversacional con contexto largo: puede gestionar diálogos multi-turno apoyándose en la ventana heredada de Llama 3.1, útil para soporte técnico donde los rechazos injustificados rompen la experiencia.
- Generación de código en pipelines: su soporte de tool calling permite integrarlo en flujos de CI/CD para autocompletar, revisar o transformar código dentro de herramientas de desarrollo.
- Agentes multi-paso: la combinación de tool-use y estilo directo lo hace adecuado para orquestadores que encadenan llamadas a funciones sin preámbulos innecesarios.
- Redacción técnica y documentación: el ajuste anti-slop reduce prosa recargada, lo que encaja en documentación de producto y notas de ingeniería.
- Atención al cliente automatizada: conversaciones multi-turno con menor tasa de negativas ante peticiones legítimas.
- Análisis de datos con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico para consultas SQL en escenarios de incidentes, útil en herramientas de observabilidad.
- Despliegue en proveedores: al ser FP8 E4M3 y no requerir código personalizado, se puede servir en vLLM u OpenRouter con coste reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM), no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,600 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,700 |
| GSM8K | Accuracy | 0,700 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,000 |

El autor también cita un "Model Fight Card 16" con 24/24 artefactos clasificables y 7/7 evaluaciones entre pares limpias, pero se trata de una evaluación propia sin verificación externa.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8-9 GB en FP8 (E4M3) para los pesos; en BF16 unos 16 GB; en cuantizaciones GGUF de 4 bits, alrededor de 5-6 GB.
- GPU recomendadas: A100 o H100 para servir en FP8 con vLLM a través de proveedores; RTX 4090 (24 GB) para FP8 o BF16 local.
- Cabe en GPU de consumo: sí, en RTX 4090 y en tarjetas de 16 GB con cuantización; el autor menciona alternativas de menor tamaño para GPUs de 6-16 GB y Mac.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, MLX, OpenRouter y text-generation-inference (etiqueta del repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 | 8,03B | No confirmado (base 128K) | Apache 2.0 | Ajuste anti-rechazo y anti-slop, FP8 listo |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128K | Llama 3.1 Community License | Base original, más rechazos y estilo más verboso |
| Mistral-7B-Instruct | 7,2B | 32K | Apache 2.0 | Alternativa densa de tamaño similar |
| Qwen3-14B | 14B | No disponible | Apache 2.0 | Mayor tamaño, usado como referencia en la evaluación del autor |

No hay datos de benchmarks independientes que permitan comparar rendimiento de forma fiable entre estos modelos.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse con cautela.
- La cirugía de rechazo puede reducir la capacidad de negarse ante peticiones legítimamente dañinas; el autor la presenta como mitigación de falsos positivos, pero conviene auditar el comportamiento en producción.
- El ajuste anti-slop puede producir respuestas demasiado escuetas o con pérdida de matices en contextos donde se espera un tono formal.
- Idiomas declarados limitados a inglés, chino y ruso; el castellano no figura como soportado explícitamente.
- Riesgo de alucinación inherente a un modelo de 8B, especialmente en tareas de razonamiento largo o datos factuales recientes.
- La fecha de creación del repo (2026-11-17) y las referencias a modelos como Qwen3.6 o Gemma-4 no coinciden con el estado público conocido; conviene verificar la procedencia antes de usar en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 arrastra sus propias condiciones de la Llama 3.1 Community License, que deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Space de auditoría FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Discusión con evaluación entre pares: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1/discussions/1
- Fight Card 16: https://onlymodels.gg/cards/2026-11-20.html
- DOI: https://doi.org/10.5281/zenodo.24845085
