# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Tenet-30B-A3B-GLM4.7-Unslop-v3, que a su vez es un ajuste fino del GLM-4.7-Flash de Zhipu AI (zai-org). Lo publica el desarrollador independiente mr-andrey-isachenko bajo el paraguas del proyecto Tenet Lab. El modelo está pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerías `mlx`, `mlx-lm` y `mlx-vlm`, y está orientado a generación de texto conversacional.

La propuesta diferencial no es solo la cuantización: el ajuste fino aplica lo que el autor denomina motor *Lancet*, una intervención quirúrgica de "de-refusal" y eliminación de "slop" (respuestas redundantes o evasivas), junto con un recetario de cuantización mixta llamado Strata-MLX en lugar de una conversión uniforme a 4 bits. El modelo base GLM-4.7-Flash es una arquitectura MoE con 30B parámetros totales y aproximadamente 3B activos por token (de ahí el sufijo A3B), lo que lo sitúa en la franja de modelos eficientes en inferencia.

Con casi 30.000 millones de parámetros totales, licencia Apache-2.0 y soporte declarado de inglés, chino y ruso, el modelo es relevante para quienes quieren desplegar un MoE de gran tamaño en un Mac con memoria unificada sin depender de CUDA. El repo ocupa 18,4 GB y acumula 433 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `glm4_moe_lite` (transformer con mezcla de expertos), con soporte de MTP (multi-token prediction) y decodificación especulativa |
| Parametros totales | 29.943.393.920 (~30B) |
| Parametros activos | ~3B por token (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con receta mixta Strata-MLX (no uniforme) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`), cuantización 4-bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del GLM-4.7-Flash de Zhipu AI: un transformer con capas de mezcla de expertos (MoE) de tipo `glm4_moe_lite`, con unos 30B parámetros totales y aproximadamente 3B activos por token. Los tags del repo indican soporte de MTP (multi-token prediction) y decodificación especulativa, técnicas que aceleran la generación prediciendo varios tokens por paso. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base ni sobre la composición exacta de su dataset.

Sobre esa base, el autor aplica un ajuste fino propio (Tenet-30B-A3B-GLM4.7-Unslop-v3) entrenado con tres datasets publicados en su perfil: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El objetivo declarado es eliminar rechazos innecesarios y respuestas evasivas ("slop"). Posteriormente, la conversión a MLX 4-bit se realiza con la receta Strata-MLX, que asigna precisión mixta por capas en lugar de aplicar un 4-bit uniforme mediante `mlx_lm.convert`. No se especifican detalles de RLHF/DPO ni hiperparámetros del ajuste.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y aritmético (resultados declarados en GSM8K y MATH-500).
- Seguimiento de instrucciones formateadas (IFEval).
- Razonamiento de conocimiento general y científico (MMLU-Pro, GPQA Diamond), con rendimiento moderado en este último.
- Soporte de decodificación especulativa y MTP según los tags del repo, orientado a reducir latencia en Apple Silicon.
- Ejecución nativa en Apple Silicon vía `mlx`, `mlx-lm` y `mlx-vlm`, e integración con LM Studio según los tags.
- Capacidad de "de-refusal": el ajuste busca reducir rechazos ante peticiones legítimas, según declara el autor.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: desplegado con `mlx-lm` o LM Studio, el modelo puede gestionar conversaciones multi-turno en un equipo Apple Silicon sin GPU dedicada, aprovechando su naturaleza MoE para mantener un coste de cómputo bajo por token.
- Prototipado rápido en investigación: al ser un MoE de 30B con ~3B activos y licencia Apache-2.0, sirve para experimentar con arquitecturas grandes en hardware de consumo antes de escalar a despliegues mayores.
- Generación de código y SQL en pipelines internos: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento orientado a tareas SQL; puede integrarse en flujos de análisis de incidentes o generación de consultas, aunque conviene validar la salida.
- Razonamiento matemático asistido: con ~85% en GSM8K y ~72% en MATH-500 según el autor, es adecuado para tutoría o resolución de problemas de nivel escolar y competición moderada.
- Evaluación de técnicas de cuantización: el recetario Strata-MLX lo convierte en un caso de estudio para comparar cuantización mixta frente a 4-bit uniforme en términos de calidad y memoria.
- Procesamiento multilingüe en inglés, chino y ruso: útil para tareas de traducción o atención al cliente en esos tres idiomas, siempre que se valide la calidad por idioma.
- Investigación sobre alineación y rechazos: el ajuste "de-refusal" permite estudiar el comportamiento de modelos ante peticiones sensibles en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados por el autor (fuente: Tenet OpenEvals vía vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,7763 |
| IFEval | Instruction-level Strict Accuracy | 0,8429 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,8476 |
| GSM8K | Accuracy | 0,8499 |
| GSM8K | Flexible Extract | 0,8499 |
| GPQA Diamond | Accuracy (zero-shot) | 0,3131 |
| MMLU-Pro | Accuracy | 0,5833 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 18,4 GB en 4-bit, por lo que se necesita al menos ~20 GB de memoria unificada para cargar los pesos, más margen para el contexto y el estado de inferencia.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 en configuraciones con 24 GB o más de memoria unificada). No está diseñado para CUDA de forma nativa según la model card.
- GPU de consumo: en el ecosistema Apple, un Mac con 32 GB o más es la opción recomendada; con 24 GB puede ser ajustado según la longitud de contexto.
- Despliegue: `mlx`, `mlx-lm`, `mlx-vlm` y LM Studio. No se indica soporte de vLLM, llama.cpp, Ollama o TGI para este artefacto MLX concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-MLX-4bit | ~30B (MoE, ~3B activos) | no disponible | Apache-2.0 | MLX 4-bit, Apple Silicon |
| zai-org/GLM-4.7-Flash (base) | ~30B (MoE, ~3B activos) | no disponible | no disponible en esta ficha | safetensors original |
| Tenet-30B-A3B-GLM4.7-Unslop-v3 (padre) | ~30B (MoE, ~3B activos) | no disponible | Apache-2.0 | safetensors (sin cuantizar a MLX) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- GPQA Diamond (~31%) y MMLU-Pro (~58%) indican un rendimiento limitado en razonamiento científico y de conocimiento avanzado; no es adecuado para tareas que exijan alta precisión en dominios especializados sin supervisión.
- El ajuste "de-refusal" puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; requiere políticas de uso y filtros adicionales en producción.
- Riesgo de alucinación inherente a modelos de este tamaño; conviene validar salidas en contextos críticos.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada, lo que dificulta dimensionar memoria para aplicaciones de contexto largo.
- El artefacto está empaquetado para MLX/Apple Silicon; no es directamente portable a CUDA sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base GLM-4.7-Flash deben verificarse por separado.
- El nombre del modelo incluye el término "Abliterated", que hace referencia a la eliminación de rechazos; su uso en entornos regulados debe evaluarse con cuidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo padre (Unslop-v3): https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
