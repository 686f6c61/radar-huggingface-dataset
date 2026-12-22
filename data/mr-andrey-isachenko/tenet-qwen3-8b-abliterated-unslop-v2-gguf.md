# mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF es una cuantización en formato GGUF del modelo Tenet-8B-Qwen3-Unslop-v2, un fine-tune del Qwen3-8B de Alibaba publicado por el desarrollador independiente mr-andrey-isachenko. El modelo aplica un proceso propietario denominado "Lancet" que combina de-refusal quirúrgico ("abliterated") y eliminación de muletillas y verbosidad ("unslop"), orientado a conversación, programación, uso de herramientas y flujos agénticos. La cuantización emplea una receta mixta protegida con CKA en lugar de un pase uniforme de `llama-quantize`.

El modelo base tiene 8.190.735.360 parámetros en precisión completa y se distribuye en múltiples niveles de cuantización GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y declara soporte para inglés, chino y ruso.

Su relevancia radica en ofrecer una alternativa afinada de 8B parámetros ejecutable en GPU de consumo, con resultados declarados notables en instrucciones (IFEval) y matemáticas (GSM8K), además de una línea de investigación documentada con papers en Zenodo y benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; detalles de capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en múltiples niveles (receta mixta CKA; niveles concretos no detallados en la información) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-8B, un transformer decoder-only denso de 8.190.735.360 parámetros. Sobre este checkpoint base, el autor aplica el pipeline "Lancet", un fine-tune de de-refusal quirúrgico y de-slop (reducción de verbosidad y muletillas) que da lugar al modelo Tenet-8B-Qwen3-Unslop-v2, del cual esta ficha es la cuantización GGUF oficial.

El entrenamiento utiliza tres conjuntos de datos propios declarados en la model card: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. Este último sugiere un componente de aprendizaje por refuerzo con verificación (RLVR) orientado a tareas SQL e incidentes. No se dispone de información detallada sobre número de tokens, composición exacta del dataset, uso de RLHF o DPO, ni innovaciones técnicas específicas más allá de la cuantización mixta protegida con CKA ("CKA-gguf"), que busca preservar la fidelidad del comportamiento del modelo original frente a la cuantización uniforme.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento matemático (resultados declarados en GSM8K y MATH-500).
- Generación y asistencia de código, incluyendo tareas SQL (dataset RLVR específico).
- Soporte de tool calling / function calling.
- Capacidades agénticas y de razonamiento multi-paso.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- Modo de razonamiento con etiquetas think (heredado de Qwen3).
- De-refusal: el pipeline "abliterated" reduce los rechazos ante solicitudes legítimas, aunque no se detallan garantías de seguridad.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno en inglés, chino o ruso, ejecutándose en GPU de consumo mediante Ollama, lo que lo hace adecuado para aplicaciones de escritorio o prototipos sin dependencia de la nube.
- Automatización de agentes con tool calling: gracias a su soporte declarado de function calling y razonamiento multi-paso, puede integrarse en pipelines agénticos que invocan APIs, bases de datos o herramientas internas.
- Asistencia en SQL e investigación de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere afinado específico para generar consultas SQL y diagnosticar incidentes, útil en herramientas de operaciones o análisis de datos.
- Generación de código en entornos locales: con 8.190 millones de parámetros y cuantización GGUF, puede desplegarse en estaciones de trabajo para autocompletado y revisión de código sin enviar datos a servicios externos.
- Razonamiento matemático asistido: los resultados declarados en GSM8K (90,9 % de precisión) y MATH-500 (72,2 %) lo hacen viable para tutores o asistentes de resolución de problemas paso a paso.
- Evaluación y benchmarking de modelos: el autor publica benchmarks y papers asociados, por lo que el modelo puede servir como referencia en estudios comparativos de técnicas de cuantización o de-refusal.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, medidos sobre el checkpoint BF16 padre `mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2`, 0-shot chat salvo indicación; `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval (n=541) | Prompt-level Strict Accuracy | 0,807763 |
| IFEval (n=541) | Instruction-level Strict Accuracy | 0,868106 |
| MATH-500 (n=500) | Accuracy | 0,722 |
| GSM8K (n=1.319, 5-shot) | Strict Match | 0,893101 |
| GSM8K (n=1.319, 5-shot) | Accuracy | 0,909022 |
| GSM8K (n=1.319, 5-shot) | Flexible Extract | 0,909022 |
| GPQA Diamond (n=198) | Accuracy / Zero-shot Accuracy | 0,40404 |
| MMLU-Pro (n=1.008, 5-shot) | Accuracy | 0,597222 |

No se han publicado resultados de benchmarks adicionales en la información disponible. Los valores no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona tabla de tamaños por cuantización en la información disponible; el repositorio completo ocupa 31,6 GB, por lo que las cuantizaciones individuales serán sustancialmente menores (los tags mencionan variantes para GPUs de 4 a 16 GB en modelos relacionados de la misma familia).
- GPU recomendadas: no especificadas por el autor; por tamaño (8B parámetros), son adecuadas GPUs como RTX 4090, RTX 3090, A100 o H100 en configuraciones de precisión superior, y GPUs de consumo de 8-16 GB en cuantizaciones Q4-Q8.
- Compatibilidad con GPU de consumo: sí, mediante cuantizaciones GGUF de baja precisión (el README muestra ejecución directa con Ollama Q4_K_M).
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan; los benchmarks se midieron con vLLM sobre el checkpoint BF16 padre.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales del autor frente a alternativas. Comparación estructural con modelos de la misma categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF | 8,19B | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8,19B | No disponible en esta ficha | Apache-2.0 | Safetensors y GGUF en Hugging Face |
| Llama 3.1 8B | 8,03B | 128K (según documentación pública del modelo) | Llama 3.1 Community License | Pesos en Hugging Face |
| Mistral 7B v0.3 | 7,24B | 32K (según documentación pública del modelo) | Apache-2.0 | Pesos en Hugging Face |

Los datos de contexto y licencia de los modelos alternativos provienen de conocimiento general; no se han verificado específicamente en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- El proceso "abliterated" reduce los rechazos del modelo, lo que puede incrementar el riesgo de generar contenido inapropiado o peligroso; no se detallan salvaguardas de seguridad.
- Los benchmarks declarados no están verificados (`verified: false`) y corresponden al checkpoint BF16 padre, no directamente a las cuantizaciones GGUF, por lo que puede haber degradación con la cuantización.
- Soporte multilingüe limitado a inglés, chino y ruso; otros idiomas, incluido el español, no están declarados.
- Longitud de contexto no especificada en la información disponible; debe consultarse la model card del modelo base Qwen3-8B antes de usarlo en tareas de contexto largo.
- Riesgo de alucinación inherente a modelos de 8B parámetros; los resultados en GPQA Diamond (40,4 %) y MMLU-Pro (59,7 %) indican un rendimiento moderado en conocimiento experto.
- Licencia Apache-2.0: sin restricciones para uso comercial, pero el autor no ofrece garantías ni soporte.
- Modelo mantenido por un desarrollador individual; la cadencia de actualizaciones y la continuidad del proyecto no están garantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Modelo padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección Hugging Face Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
