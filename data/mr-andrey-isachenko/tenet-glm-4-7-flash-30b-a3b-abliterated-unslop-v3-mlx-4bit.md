# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión a 4 bits en formato MLX del fine-tune Tenet-30B-A3B-GLM4.7-Unslop-v3, desarrollado por el laboratorio independiente de Andrey Isachenko (mr-andrey-isachenko). Se construye sobre el modelo base zai-org/GLM-4.7-Flash, un transformer de mezcla de expertos (MoE) con 29.943.393.920 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (la nomenclatura A3B del nombre lo indica). El autor aplica su motor Lancet para un ajuste quirúrgico de de-refusal y de-slop, y posteriormente convierte el resultado con la receta de precisión mixta Strata-MLX en lugar de un pase uniforme de `mlx_lm.convert`.

El modelo está pensado para ejecutarse de forma nativa en Apple Silicon mediante `mlx`, `mlx-lm` y `mlx-vlm`, y también es cargable en LM Studio. Incluye soporte de decodificación especulativa con múltiples tokens de predicción (MTP), lo que resulta relevante para reducir latencia en hardware de consumo. Su licencia Apache 2.0 y el hecho de que sea una conversión de un modelo GLM-4.7-Flash lo sitúan como una opción práctica para despliegues locales en Mac con 32-64 GB de memoria unificada.

La relevancia actual reside en dos factores: por un lado, la familia GLM-4.7-Flash ofrece una relación calidad/tamaño competitiva en razonamiento y matemáticas; por otro, las modificaciones abliterated y unslop buscan eliminar rechazos excesivos y respuestas excesivamente prolijas o "slop", orientando el modelo a uso conversacional y generación de tool calls. El repositorio tiene 224 descargas y 1 like en el momento de la consulta, lo que indica una adopción todavía incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo glm4_moe_lite) con soporte MTP y decodificación especulativa |
| Parámetros totales | 29.943.393.920 (~30B) |
| Parámetros activos | ~3B (según nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (MLX, receta Strata-MLX de precisión mixta); existe escalera GGUF CKA en repo separado |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 18,4 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer de mezcla de expertos con routers en las capas FFN (`ffn_gate_inp`) y expertos compartidos (`shared_expert`). La conversión Strata-MLX mantiene los routers MoE en BF16 o 8 bits y los expertos compartidos sin cuantizar, comprimiendo únicamente la capacidad "fría" del checkpoint. Esta estrategia de precisión mixta busca preservar la estabilidad del enrutamiento y la calidad de razonamiento que se degradaría con una cuantización uniforme a 4 bits. El modelo incorpora además predicción multi-token (MTP) para decodificación especulativa.

El fine-tune del autor se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El primero parece orientado a calibración por contraste, el segundo a evaluación de estilo conversacional y el tercero a aprendizaje por refuerzo verificable (RLVR) sobre consultas SQL de incidentes. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO más allá del RLVR mencionado. El proceso Lancet se describe como de-refusal quirúrgico y de-slop, es decir, reducción de rechazos y de respuestas verbosas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas tipo GSM8K y MATH-500.
- Generación de código y de consultas SQL, con énfasis en SQL analítico (DuckDB) según el ejemplo de la model card.
- Tool calling y function calling, con salida estructurada tipo JSON.
- Razonamiento multi-paso y uso de etiquetas think para modo de pensamiento.
- Decodificación especulativa mediante MTP para acelerar la generación.
- Comportamiento de rechazo reducido (abliterated) y estilo más conciso (unslop).
- Ejecución nativa en Apple Silicon vía MLX y en LM Studio.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede gestionar diálogos multi-turno directamente en Apple Silicon con `mlx-lm`, sin depender de la nube, gracias a su cuantización de 4 bits y a su tamaño de repo de 18,4 GB.
- Generación de tool calls en pipelines de datos: el ejemplo de la model card muestra la generación de una llamada SQL a DuckDB para detectar inicios de sesión fallidos, lo que encaja en automatización de analítica de seguridad.
- Análisis de incidentes con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para consultas de diagnóstico sobre logs y tablas de incidentes, útil en equipos SRE.
- Razonamiento matemático asistido: con un 72,2 % en MATH-500 y un 85 % en GSM8K, es adecuado para tutoría o verificación de cálculos en entornos educativos o de análisis financiero.
- Prototipado de agentes multi-paso: el soporte de tool calling y de etiquetas think permite construir agentes que planifican, invocan herramientas y sintetizan resultados en local.
- Evaluación de instrucciones y formato: su 77,6 % en IFEval estricto lo hace utilizable para tareas que exigen cumplimiento de formato, como extracción de campos o generación de JSON en aplicaciones internas.
- Experimentación con técnicas de de-refusal y estilo: investigadores interesados en alineación y edición de comportamiento pueden usar el modelo como referencia de fine-tune quirúrgico sobre un base GLM.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos sobre el checkpoint padre en FP8 y retenidos, según la model card, dentro del ruido de medición tras la conversión a 4 bits:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,77634 |
| IFEval | Instruction-level strict accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 18,4 GB en 4 bits, por lo que se necesita al menos 20-24 GB de memoria disponible para cargar los pesos y algo de margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M1/M2/M3/M4 Pro, Max o Ultra). El modelo está diseñado para MLX, no para CUDA.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada. Para CUDA existe la escalera GGUF del mismo autor, que puede ejecutarse con llama.cpp u Ollama.
- Opciones de despliegue: `mlx-lm`, `mlx-vlm`, LM Studio y, para GGUF, llama.cpp u Ollama. No se menciona soporte de vLLM para esta conversión MLX concreta (las evaluaciones se hicieron en vLLM sobre el checkpoint padre).
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa MTP debería reducirlos frente a una generación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-Unslop-v3-MLX-4bit | ~30B totales, ~3B activos | no disponible | Apache 2.0 | MLX, LM Studio, GGUF vía repo hermano | Fine-tune abliterated/unslop sobre GLM-4.7-Flash |
| zai-org/GLM-4.7-Flash (base) | ~30B totales, ~3B activos | no disponible | no disponible en esta ficha | Pesos originales | Sin modificaciones de rechazo ni estilo |
| Tenet-30B-A3B-GLM4.7-Unslop-v3 (padre FP8) | ~30B totales, ~3B activos | no disponible | Apache 2.0 | Repo del mismo autor | Checkpoint de referencia antes de la cuantización MLX |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El proceso abliterated elimina rechazos de seguridad, lo que puede aumentar el riesgo de generar contenido dañino o inapropiado; no es recomendable en producción sin filtros adicionales.
- El fine-tune unslop busca respuestas más concisas, pero puede reducir la exhaustividad en tareas que requieren explicaciones largas.
- Riesgo de alucinación inherente a los modelos de ~30B, especialmente en GPQA Diamond (31,3 %), donde el rendimiento es bajo.
- Cobertura lingüística limitada a inglés, chino y ruso; el castellano no está declarado como idioma soportado.
- La longitud de contexto no se especifica en la información disponible, lo que dificulta planificar despliegues con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones de comportamiento del autor no vienen con garantías de calidad ni de seguridad.
- El modelo está orientado a MLX y Apple Silicon; en CUDA requiere la escalera GGUF, con posibles diferencias de calidad respecto a la conversión MLX.
- El proyecto es un laboratorio unipersonal, con 224 descargas y 1 like, lo que implica un soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Escalera GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
