# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit

## Resumen
Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Tenet-24B-Mistral3.1-Unslop-v2, un fine-tune del Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI orientado a eliminar rechazos innecesarios ("de-refusal") y reducir el estilo redundante o "slop" en las respuestas. Lo publica el usuario mr-andrey-isachenko bajo licencia Apache-2.0, y está pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerías `mlx`, `mlx-lm` y `mlx-vlm`, así como en LM Studio.

El modelo conserva la naturaleza multimodal del base (pipeline `image-text-to-text`) y está etiquetado para inglés, chino y ruso. La cuantización emplea una receta de precisión mixta denominada Strata-MLX en lugar de una conversión uniforme a 4 bits con `mlx_lm.convert`. El repositorio ocupa 16,0 GB y acumula 1.111 descargas, aunque no tiene likes ni verificación externa de resultados.

Su relevancia radica en que ofrece un ajuste de comportamiento (menos negativas y respuestas más directas) manteniendo las capacidades del base de 24B en un formato optimizado para hardware Apple, algo poco frecuente frente a las conversiones GGUF dominantes para CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Mistral 3 / Mistral Small 3.1), según modelo base |
| Parametros totales | 24B (según el nombre y el modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4 bits (receta Strata-MLX de precisión mixta) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Mistral-Small-3.1-24B-Instruct-2503: un transformer denso de aproximadamente 24.000 millones de parámetros con capacidad de visión (entrada de imagen y texto). Sobre esa base, el autor aplica un procedimiento propio denominado "Lancet engine", descrito como un fine-tune quirúrgico de de-refusal y de-slop, es decir, orientado a reducir rechazos y a eliminar muletillas o relleno en las respuestas.

Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento con datos de contraste, evaluación de estilo y refuerzo con verificador (RLVR) sobre tareas SQL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon RLHF o DPO convencionales. La conversión a MLX 4 bits se realizó con la receta Strata-MLX de precisión mixta, distinta de una cuantización uniforme.

## Capacidades
- Generación de texto conversacional en inglés, chino y ruso.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), heredada del modelo base.
- Razonamiento aritmético y matemático de nivel medio, con resultados medidos en GSM8K y MATH-500.
- Seguimiento de instrucciones complejas, evaluado con IFEval.
- Conocimiento general y razonamiento científico, evaluado con MMLU-Pro y GPQA Diamond.
- Comportamiento ajustado para reducir rechazos innecesarios y respuestas excesivamente verbosas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explícita en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- Asistente conversacional local en Mac: el modelo se ejecuta nativamente con `mlx-lm` y `mlx-vlm` en Apple Silicon, lo que permite desplegar un asistente de 24B en un MacBook o Mac Studio sin depender de la nube.
- Atención al cliente con respuestas directas: el ajuste de de-slop reduce muletillas y evasivas, adecuado para respuestas concisas en conversaciones multi-turno.
- Análisis de documentos con imágenes: gracias a la capacidad `image-text-to-text` heredada, puede extraer información de capturas, formularios o diagramas en flujos de trabajo locales.
- Evaluación de instrucciones estrictas: su buen resultado en IFEval (82,7 % a nivel de instrucción) lo hace útil para tareas donde se exige cumplir formatos o restricciones concretas.
- Tutoría matemática básica: con un 89,8 % de precisión en GSM8K puede resolver problemas de aritmética escolar y explicar los pasos.
- Prototipado en LM Studio: el tag `lmstudio` indica compatibilidad directa, útil para pruebas rápidas de prompts y comparativas de estilo frente al modelo base.
- Tareas de SQL con verificación: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste orientado a consultas SQL, aprovechable en asistentes de bases de datos internos.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados externamente), evaluados con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy | 0,393939 |
| GPQA Diamond | Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

No se han publicado en la información disponible resultados comparativos frente al modelo base ni frente a otros modelos de la misma categoría.

## Requisitos de hardware
- El repositorio ocupa 16,0 GB, por lo que la inferencia en 4 bits requiere del orden de 16 GB de memoria unificada o VRAM, más margen para el contexto y la caché KV (estimación orientativa; el autor no publica cifras exactas).
- Diseñado para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; encaja en equipos con 24 GB o más de memoria unificada.
- No está pensado para GPU NVIDIA: el formato MLX no es compatible con CUDA de forma directa. El autor remite a variantes GGUF para `llama.cpp` u Ollama en CUDA, Linux o Windows.
- Opciones de despliegue: `mlx-lm`, `mlx-vlm`, LM Studio y la CLI `tenet-lab` (`tenet fit`, `tenet inspect`, `tenet compact`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit | 24B | No disponible | Apache-2.0 | MLX 4 bits | Fine-tune de de-refusal/de-slop para Apple Silicon |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24B | No disponible en la información | Apache-2.0 | Safetensors | Modelo base oficial, sin ajuste de comportamiento |
| Tenet-24B-Mistral3.1-Unslop-v2 | 24B | No disponible | Apache-2.0 | Safetensors | Versión sin cuantizar del mismo fine-tune |

No se dispone de datos de benchmarks del modelo base ni de la versión sin cuantizar en la información proporcionada, por lo que no es posible comparar rendimiento numéricamente.

## Limitaciones y advertencias
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- El ajuste de de-refusal puede aumentar la probabilidad de respuestas a solicitudes sensibles que el modelo base rechazaría; conviene aplicar filtros y políticas propias en producción.
- Riesgo de alucinación inherente a los modelos de 24B, especialmente en GPQA Diamond (39,4 %) y MATH-500 (51,2 %), donde el rendimiento es moderado.
- Idiomas limitados a inglés, chino y ruso; el español no está declarado como soportado.
- La cuantización a 4 bits introduce pérdida de precisión frente a la versión sin cuantizar, no medida en la información disponible.
- El formato MLX restringe el despliegue a hardware Apple; para CUDA se requiere una conversión GGUF aparte.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets derivados pueden tener condiciones adicionales no detalladas aquí.
- No hay información sobre soporte de tool calling ni de modo de razonamiento, lo que limita su uso en pipelines de agentes sin validación previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- Versión sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook en Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
