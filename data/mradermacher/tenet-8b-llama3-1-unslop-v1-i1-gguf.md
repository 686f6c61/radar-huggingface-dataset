# mradermacher/Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1 es un ajuste fino de tipo instructivo sobre Llama 3.1 de 8B, desarrollado por mr-andrey-isachenko y distribuido en formato GGUF por mradermacher. El modelo se orienta a tareas agénticas, uso de herramientas (tool calling) y generación de código, y se ha entrenado con técnicas de refuerzo (GRPO) sobre datasets propios orientados a contraste, evaluación de estilo y razonamiento SQL. La versión aquí documentada es una cuantización con imatrix (i1) publicada por mradermacher, que ofrece múltiples niveles de compresión para despliegue local.

El modelo mantiene la arquitectura transformer decoder-only de Llama 3.1, con 8.030.261.312 parámetros totales y una ventana de contexto que hereda del modelo base (128.000 tokens en Llama 3.1, aunque no se confirma explícitamente en la información disponible). Su licencia Apache 2.0 facilita el uso comercial y la integración en productos.

La relevancia actual radica en su enfoque hacia flujos agénticos y tool-use con un tamaño manejable en hardware de consumo, junto con la disponibilidad de cuantizaciones GGUF con imatrix que permiten ejecutarlo en GPUs de gama media y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama 3.1, sin confirmar) |
| Tipos de cuantizacion | GGUF i1: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; ademas de cuantizaciones estaticas en el repo hermano |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Llama 3.1 de 8B, con atención multi-cabeza estándar y sin mecanismos MoE ni SSM. El ajuste fino parte del checkpoint mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1, que a su vez se entrena sobre Llama 3.1. Según las etiquetas de la model card, el entrenamiento incorpora GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo, junto con datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO adicional. La model card menciona las etiquetas "unslop" y "lancet", que sugieren un enfoque en la reducción de respuestas redundantes o de baja calidad y en la evaluación contrastiva, pero no se aportan detalles técnicos sobre estas técnicas. La cuantización i1 con imatrix de mradermacher utiliza un fichero de importancia para preservar la calidad en compresiones agresivas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento agéntico y multi-step reasoning, según las etiquetas "agentic" y "tool-use".
- Soporte de tool calling / function calling, orientado a integración con APIs y pipelines.
- Generación de código y tareas de programación, según la etiqueta "coding".
- Razonamiento sobre SQL y resolución de incidentes, según el dataset Tenet-Incident-SQL-RLVR.
- Capacidades de evaluación contrastiva y reducción de respuestas redundantes ("unslop").
- Compatibilidad con vLLM y OpenRouter, según las etiquetas.
- No se mencionan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente de atención al cliente multi-turno: el modelo puede gestionar conversaciones con contexto amplio (heredado de Llama 3.1) y mantener coherencia en inglés, chino y ruso, adecuado para soporte internacional.
- Generación de código en producción: su soporte de tool calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, con la ventaja de ejecutarse en hardware de consumo mediante GGUF.
- Agentes autónomos con uso de herramientas: la orientación agéntica y el entrenamiento con GRPO lo hacen adecuado para orquestar llamadas a APIs y resolver tareas multi-paso.
- Análisis y generación de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un uso en asistentes de bases de datos, generación de consultas y diagnóstico de incidentes.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1 desde IQ1_S (2,1 GB) hasta Q6_K (6,7 GB) permiten ejecutarlo en GPUs de gama media o en CPU con llama.cpp.
- Evaluación y moderación de respuestas: el enfoque "unslop" y los datasets de contraste pueden emplearse para filtrar respuestas redundantes o de baja calidad en pipelines de datos.
- Prototipado rápido con vLLM u OpenRouter: la compatibilidad declarada facilita pruebas en entornos cloud sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2,1 GB (IQ1_S) hasta ~6,7 GB (Q6_K); para Q4_K_M se requieren ~5,0 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100/H100 para el modelo base en safetensors o FP8.
- Cabe en GPU de consumo: sí, desde GPUs con 8 GB de VRAM en cuantizaciones IQ3/IQ4, y en 4-6 GB con cuantizaciones IQ2.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base o FP8), TGI, y endpoints compatibles con OpenRouter.
- Latencia y throughput estimados: no disponibles; dependen de la cuantización y del hardware. Las cuantizaciones Q4_0 y Q4_K_M se marcan como rápidas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1 (i1 GGUF) | 8,03B | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque agéntico y tool-use, GRPO |
| Llama 3.1 8B Instruct | 8,03B | 128.000 | Llama 3.1 Community License | Safetensors, GGUF | Base del modelo, licencia más restrictiva |
| Qwen2.5 7B Instruct | 7,6B | 128.000 | Apache 2.0 | Safetensors, GGUF | Multilingüe amplio, sin enfoque agéntico específico |
| Mistral 7B Instruct | 7,2B | 32.000 | Apache 2.0 | Safetensors, GGUF | Contexto menor, sin tool calling nativo |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Llama 3.1, puede heredar sesgos del corpus original.
- Riesgo de alucinación: inherente a los modelos de 8B; no se han publicado evaluaciones específicas de fiabilidad.
- Limitaciones de contexto o idioma: solo se declaran en, zh y ru; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria que puede imponer condiciones adicionales; conviene revisar la cadena de licencias.
- Caveats para producción: no hay benchmarks publicados; la calidad de las cuantizaciones IQ1/IQ2 es baja según la propia model card ("for the desperate", "very low quality"); se recomienda Q4_K_M o superior para uso real.
- El modelo es un ajuste fino de un tercero (mr-andrey-isachenko) y la cuantización la realiza mradermacher; no hay garantías de soporte o mantenimiento.

## Enlaces

- Hugging Face (GGUF i1): https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Tenet-8B-Llama3.1-Unslop-v1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tenet-8B-Llama3.1-Unslop-v1-i1-GGUF
- DOI: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
