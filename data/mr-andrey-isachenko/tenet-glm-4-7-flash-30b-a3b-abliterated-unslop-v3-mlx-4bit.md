# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Tenet-30B-A3B-GLM4.7-Unslop-v3, un fine-tune de tipo "surgical de-refusal / de-slop" (eliminación selectiva de rechazos y de texto de relleno) sobre el modelo base zai-org/GLM-4.7-Flash. El autor es mr-andrey-isachenko, que lo publica dentro de su proyecto Tenet Lab.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 30.000 millones de parámetros totales y 3.000 millones activos por token (de ahí la nomenclatura 30B-A3B), pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerías `mlx`, `mlx-lm` y `mlx-vlm`. La cuantización no es un pase uniforme de `mlx_lm.convert`, sino que emplea la receta mixta Strata-MLX.

Su relevancia radica en combinar un modelo MoE grande con una cuantización de 4 bits optimizada para hardware de Apple y una serie de ajustes orientados a conversación y a eliminar comportamientos de rechazo excesivo, lo que lo hace interesante para despliegues locales en Mac con memoria unificada. El repositorio ocupa 18,4 GB y acumula 626 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm4_moe_lite), transformer con mezcla de expertos y MTP (multi-token prediction) |
| Parametros totales | ~30B (según nomenclatura 30B-A3B; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (receta mixta Strata-MLX) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.7-Flash emplea una arquitectura MoE de tipo `glm4_moe_lite`, con mecanismo de predicción multi-token (MTP) que habilita decodificación especulativa. El fine-tune Tenet aplica lo que el autor denomina motor "Lancet", descrito como un ajuste quirúrgico de de-refusal y de-slop, es decir, orientado a reducir rechazos innecesarios y eliminar respuestas de relleno. Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento con datos de contraste, evaluación de estilo conversacional y refuerzo con verificación (RLVR) sobre tareas de SQL de incidentes.

La conversión a MLX 4-bit se realizó con la receta Strata-MLX de precisión mixta en lugar de una cuantización uniforme, con el objetivo declarado de preservar mejor la calidad en capas sensibles. No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron etapas de RLHF o DPO más allá del RLVR mencionado.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K y MATH-500).
- Seguimiento de instrucciones complejas (evaluado en IFEval).
- Conocimiento general y científico (evaluado en MMLU-Pro y GPQA Diamond).
- Soporte multilingüe en inglés, chino y ruso.
- Decodificación especulativa mediante MTP, orientada a acelerar la inferencia.
- Ajuste orientado a reducir rechazos y respuestas de relleno ("unslop").
- Ejecución nativa en Apple Silicon vía `mlx`, `mlx-lm` y `mlx-vlm`; compatible con LM Studio.
- Soporte de tool calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en Apple Silicon con memoria unificada mediante `mlx-lm`, lo que permite un asistente de texto privado sin depender de la nube, aprovechando la cuantización 4-bit para reducir el consumo de memoria.
- Razonamiento matemático asistido: con un 84,99 % de acierto en GSM8K y un 72,2 % en MATH-500, es adecuado para resolver problemas aritméticos y de competición en un entorno de escritorio, por ejemplo como tutor o validador de ejercicios.
- Generación de SQL para análisis de incidentes: el dataset Tenet-Incident-SQL-RLVR indica especialización en consultas SQL de incidentes, útil para asistentes de operaciones que traducen preguntas en lenguaje natural a consultas sobre registros de incidentes.
- Evaluación de seguimiento de instrucciones: con un 84,29 % de precisión estricta a nivel de instrucción en IFEval, sirve para tareas que exigen cumplir formatos y restricciones concretas, como generación de informes estructurados.
- Prototipado multilingüe en inglés, chino y ruso: útil para aplicaciones que requieren cambiar entre estos tres idiomas en un mismo flujo conversacional.
- Experimentación con decodificación especulativa: al incluir MTP, es un banco de pruebas para medir ganancias de throughput en inferencia local frente a decodificación autoregresiva estándar.
- Integración en LM Studio: al estar etiquetado para LM Studio, permite a desarrolladores probar el modelo mediante interfaz gráfica en Mac sin escribir código de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), evaluados con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| GPQA Diamond | Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- El repositorio ocupa 18,4 GB en disco; el modelo cuantizado a 4 bits requiere aproximadamente esa cantidad de memoria unificada para cargarse, más el margen para la clave-valor y el contexto.
- Diseñado para Apple Silicon (chips M-series) mediante `mlx`, `mlx-lm` y `mlx-vlm`. No está pensado para GPUs CUDA en este formato; para CUDA/Linux/Windows el autor remite a la escalera de cuantizaciones GGUF oficial.
- Compatible con LM Studio en Mac.
- VRAM/ memoria unificada estimada: ~18-20 GB para inferencia a 4 bits, dependiendo de la longitud de contexto.
- No cabe en GPUs de consumo con 8-12 GB de VRAM en este formato; en Apple Silicon requiere equipos con al menos 24-32 GB de memoria unificada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-MLX-4bit (este) | ~30B totales / ~3B activos | no disponible | Apache-2.0 | MLX 4-bit | Fine-tune de-refusal/de-slop sobre GLM-4.7-Flash, solo Apple Silicon |
| zai-org/GLM-4.7-Flash (base) | ~30B / ~3B | no disponible | no disponible en esta ficha | safetensors | Modelo base sin el fine-tune Tenet |
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | ~30B / ~3B | no disponible | Apache-2.0 | safetensors | Versión sin cuantizar de la que deriva esta conversión |
| Tenet-GLM-4.7-Flash-30B-A3B-Unslop-v3-GGUF | ~30B / ~3B | no disponible | Apache-2.0 | GGUF | Escalera GGUF para CUDA/Linux/Windows |

No se dispone de datos de contexto ni de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste "de-refusal" puede incrementar la probabilidad de generar contenido que el modelo base rechazaría; conviene evaluar riesgos de seguridad antes de uso en producción.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela.
- El rendimiento en GPQA Diamond (31,3 %) y MMLU-Pro (58,3 %) es moderado, lo que limita su uso en tareas de razonamiento científico o de conocimiento avanzado.
- Solo soporta inglés, chino y ruso; no hay soporte declarado para español.
- La longitud de contexto no está documentada en la información disponible.
- El formato MLX está restringido a Apple Silicon; para otros entornos hay que recurrir a la versión GGUF.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, puede producir afirmaciones incorrectas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datasets pueden tener condiciones adicionales no detalladas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Versión sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
