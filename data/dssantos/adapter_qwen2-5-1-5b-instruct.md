# dssantos/adapter_Qwen2.5-1.5B-Instruct

## Resumen

El modelo `dssantos/adapter_Qwen2.5-1.5B-Instruct` es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante QLoRA sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario dssantos junto con el Grupo 17 de la turma 11IADT del programa de posgrado FIAP IA para Devs. El adaptador especializa el modelo base en preguntas y respuestas de dominio médico a partir del dataset MedQuAD (NIH), como parte de un asistente virtual de apoyo a personal clínico orquestado con LangChain y LangGraph.

El adaptador no modifica la arquitectura subyacente de Qwen2.5-1.5B-Instruct (transformer decoder-only de 1.540 millones de parámetros), sino que añade matrices de bajo rango en todas las capas lineales (r=16, alpha=32). El entrenamiento se realizó en inglés, con 2.000 ejemplos de entrenamiento y 200 de test, sobre una GPU NVIDIA T4 en Google Colab, y se plantea como validación de pipeline antes de un segundo entrenamiento en portugués con datos sintéticos hospitalarios.

La relevancia de esta ficha reside en que documenta un caso de ajuste fino eficiente (QLoRA 4-bit NF4) sobre un modelo pequeño, con métricas de evaluación publicadas (ROUGE-L, perplejidad) y un contexto de uso claramente académico y no clínico. El adaptador no está pensado para producción sanitaria real, pero sirve como referencia metodológica para desarrolladores que quieran replicar el pipeline de especialización en dominios verticales con recursos limitados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.540 millones (modelo base Qwen2.5-1.5B-Instruct); parámetros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens durante entrenamiento; contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits NF4 con double quantization (entrenamiento); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | inglés (entrenamiento principal); portugués declarado en metadatos pero no entrenado en esta versión |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar. El ajuste fino emplea QLoRA: el modelo base se cuantiza a 4 bits en formato NF4 con double quantization y los cálculos se realizan en float16, mientras que las matrices LoRA se insertan en todas las capas lineales con rango r=16, alpha=32 y dropout 0,05. El entrenamiento se ejecutó durante 2 épocas (250 pasos) con batch efectivo de 16 (4 × 4 de acumulación de gradiente), tasa de aprendizaje 2e-4 con scheduler coseno y 20 pasos de warmup, optimizador paged AdamW de 8 bits, longitud máxima de 1.024 tokens y semilla 42.

Los datos provienen del dataset keivalya/MedQuad-MedicalQnADataset, versión tabular de MedQuAD (NIH) bajo licencia CC BY 4.0. El preprocesamiento incluyó normalización de espacios, filtrado de respuestas entre 80 y 2.500 caracteres, eliminación de preguntas duplicadas, anonimización mediante máscaras de correo, CPF, teléfono, fechas y nombres, y una curaduría equilibrada por tipo de pregunta (`qtype`). La partición fue de 2.000 ejemplos de entrenamiento y 200 de test, separados antes del muestreo para evitar filtración. El formato es prompt-completion de chat (system + user → assistant), con la pérdida calculada únicamente sobre la respuesta del asistente. El entrenamiento se realizó en una GPU NVIDIA T4 en Google Colab con transformers 5.27, TRL 1.19, PEFT 0.22 y bitsandbytes.

## Capacidades

- Generación de texto conversacional en inglés en formato chat multi-turno.
- Respuesta a preguntas médicas generales basadas en el corpus MedQuAD (síntomas, enfermedades, tratamientos a nivel divulgativo).
- Especialización de estilo: el adaptador aproxima el formato y contenido de las respuestas de referencia del dataset, según las métricas ROUGE-L y perplejidad.
- Soporte de plantilla de chat (`apply_chat_template`) con roles system, user y assistant.
- Capacidad de razonamiento y código heredada del modelo base Qwen2.5-1.5B-Instruct, aunque no evaluada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el adaptador (el modelo base Qwen2.5-Instruct lo soporta, pero el adaptador no fue entrenado para ello).
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no disponible.
- Capacidades multilingües: limitadas al inglés en esta versión; el portugués se anuncia para el entrenamiento 2.

## Casos de uso

- Asistente académico de apoyo a personal clínico: el adaptador puede responder consultas médicas generales en inglés dentro de un flujo orquestado con LangChain y LangGraph, con validación humana obligatoria de cualquier sugerencia, tal como se plantea en el proyecto FIAP.
- Prototipado de pipelines de ajuste fino en dominio sanitario: sirve como referencia reproducible para equipos que quieran aplicar QLoRA sobre modelos pequeños con presupuesto de GPU limitado (T4 en Colab).
- Generación de material divulgativo de salud: el modelo produce explicaciones en inglés sobre enfermedades y síntomas a partir de MedQuAD, adecuadas para FAQ o contenidos educativos no clínicos.
- Evaluación comparativa de técnicas PEFT: útil como caso base para medir el impacto de LoRA frente al modelo sin adaptador usando ROUGE-L y perplejidad como métricas.
- Docencia y formación en IA aplicada: ejemplo completo de pipeline de limpieza, anonimización, curaduría y entrenamiento con TRL y PEFT documentado paso a paso.
- Base para el entrenamiento 2 en portugués: el adaptador actual valida el pipeline y sirve de punto de partida para la versión en portugués con datos sintéticos hospitalarios (protocolos, FAQ, modelos de informe y receta).
- Integración en demos de asistentes conversacionales con contexto corto: al haberse entrenado con 1.024 tokens, encaja en escenarios de consulta puntual más que en conversaciones de contexto largo.

## Benchmarks y rendimiento

Evaluación publicada por el autor comparando el modelo base (adaptador desactivado) frente al ajustado, sobre las mismas preguntas del conjunto de test:

| Modelo | ROUGE-L ↑ | Pérdida en test ↓ | Perplejidad ↓ |
|---|---|---|---|
| Base (Qwen2.5-1.5B-Instruct) | 0,150 | 1,654 | 5,23 |
| Ajustado (LoRA) | 0,266 | 1,183 | 3,26 |

El ajuste incrementó el ROUGE-L un 78 % (0,150 → 0,266) y redujo la perplejidad un 38 % (5,23 → 3,26). El ROUGE-L se calculó sobre 50 respuestas generadas con decodificación greedy y hasta 256 tokens; la pérdida y la perplejidad sobre 100 ejemplos de test. La revisión manual de 20 respuestas queda pendiente según la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en float16 requiere aproximadamente 3 GB; en 4 bits (NF4) en torno a 1 GB; el adaptador LoRA añade una cantidad marginal (parámetros del adaptador no disponibles).
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento), RTX 3060/4060 o superiores para inferencia; A100/H100 no necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM en cuantización 4 bits, y en 8 GB en float16.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor), llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, vLLM y TGI mediante fusión previa del adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dssantos/adapter_Qwen2.5-1.5B-Instruct | 1,5 B (base) + LoRA | 1.024 tokens (entrenamiento) | Médica (MedQuAD, inglés) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en la información | Generalista, multilingüe | Apache 2.0 | Hugging Face |
| MedQuAD fine-tunes comparables | no disponible | no disponible | Médica | variable | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores médicos en la información proporcionada. La comparación principal es contra el propio modelo base, cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- Uso exclusivamente académico: el modelo no sustituye la evaluación médica y no debe prescribir ni definir conductas clínicas; toda sugerencia requiere validación humana.
- Entrenado en inglés: las respuestas en portugués quedan para el entrenamiento 2, aunque el metadato declare portugués.
- MedQuAD contiene información general de salud orientada al público, no protocolos clínicos; el modelo puede reproducir ese nivel divulgativo y no sanitario.
- Riesgo de alucinación: el autor advierte explícitamente de que puede generar información incorrecta y no debe usarse para decisiones clínicas reales.
- Contexto de entrenamiento corto (1.024 tokens): puede degradarse en conversaciones largas o documentos extensos.
- Revisión manual pendiente: la model card deja sin completar la conclusión de la revisión manual de 20 respuestas, por lo que la calidad cualitativa no está validada formalmente.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso clínico real queda fuera del alcance previsto por el autor y requeriría evaluaciones regulatorias adicionales.
- Sesgos conocidos: no documentados en la información proporcionada; al heredar el modelo base Qwen2.5, pueden persistir sesgos de ese modelo no evaluados en este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dssantos/adapter_Qwen2.5-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MedQuAD (versión tabular): https://huggingface.co/datasets/keivalya/MedQuad-MedicalQnADataset
- Repositorio original MedQuAD: https://github.com/abachaa/MedQuAD
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- LangChain: https://github.com/langchain-ai/langchain
- LangGraph: https://github.com/langchain-ai/langgraph
