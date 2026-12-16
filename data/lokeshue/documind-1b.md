# LokeshUE/documind-1b

## Resumen

Documind-1B es un ajuste fino del modelo Qwen/Qwen2.5-1.5B-Instruct (1,5B parámetros, licencia Apache 2.0) desarrollado por Lokesh Chamakuri para DocuMind AI, un asistente documental que responde con citas y se abstiene cuando no encuentra evidencia. El autor aclara de forma explícita que "1B" es solo el nombre comercial del producto: el checkpoint base real tiene 1,5B parámetros y no se ha entrenado desde cero.

El ajuste se realizó con QLoRA (base cuantizada a 4 bits más adaptadores LoRA, fusionados al final) sobre 28.150 ejemplos: 20.000 de SQuAD v2, 8.000 de Dolly y 150 plantillas de currículum. La longitud máxima de entrenamiento fue de 1.024 tokens durante 2 épocas (3.520 pasos, batch efectivo 16), con una pérdida final de 0,9998. El resultado es un modelo orientado a generación de texto conversacional con soporte de inglés y alemán, pensado para ser servido detrás de un endpoint compatible con la API de OpenAI.

Su relevancia radica en que ejemplifica un patrón práctico de despliegue de RAG de bajo coste: un modelo pequeño, entrenado en GPU gratuita (T4 x2 de Kaggle, ~4 h), con comportamiento explícito de abstención ante preguntas sin respaldo documental, lo que reduce alucinaciones en entornos donde la trazabilidad de las respuestas es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1,5B (checkpoint base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Máximo arquitectónico 32.768 tokens; uso práctico 4k-8k en hardware gratuito |
| Tipos de cuantizacion | Base entrenada en 4 bits (QLoRA); pesos finales en safetensors (posible cuantización posterior a GGUF/AWQ no documentada) |
| Idiomas soportados | Inglés (en) y alemán (de); cobertura alemana limitada en v1 |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (archivo fusionado de 1,61 GB) + tokenizer |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros con ventana de contexto máxima de 32.768 tokens. El ajuste se llevó a cabo mediante QLoRA: la base se carga cuantizada a 4 bits y se entrenan adaptadores LoRA de bajo rango que posteriormente se fusionan en un único archivo `model.safetensors` de 1,61 GB. El entrenamiento se ejecutó en Kaggle con dos GPU T4 en aproximadamente 4 horas y 5 minutos.

El conjunto de datos consta de 28.150 ejemplos: 20.000 de SQuAD v2 (preguntas-respuestas extractivas con casos de respuesta imposible, lo que explica el comportamiento de abstención), 8.000 de Dolly y 150 plantillas de currículum. Se entrenó durante 2 épocas con longitud máxima de 1.024 tokens, 3.520 pasos y batch efectivo de 16. La pérdida bajó de 2,77 en el paso 20 a 0,9998 en el paso 3.520, con una media de 1,2487. El dataset GermanQuAD se descartó porque sus scripts ya no son compatibles con Kaggle, lo que explica la cobertura limitada del alemán. No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y alemán.
- Respuesta documental con citas (marcadores de cita en las respuestas).
- Abstención explícita cuando la evidencia no está en el texto proporcionado ("I don't know. The given text does not provide information about...").
- Soporte de preguntas y respuestas sobre documentos (QA extractivo y generativo).
- Asistencia en orientación laboral y de currículum (plantillas CV incluidas en el entrenamiento).
- Asistencia ligera de programación dentro de DocuMind AI.
- Compatibilidad con endpoints estilo OpenAI (`DOCUMIND_BASE_URL` / `DOCUMIND_MODEL=documind-1b`).
- Capacidades de razonamiento, matemáticas y contexto largo limitadas por el tamaño de 1,5B.

## Casos de uso

- Asistente de preguntas y respuestas sobre documentación corporativa: el modelo responde citando fragmentos recuperados y se abstiene si la evidencia no aparece, lo que lo hace adecuado para bases de conocimiento internas donde la trazabilidad es obligatoria.
- Atención al cliente con base de conocimiento: integrado en un pipeline RAG, gestiona conversaciones multi-turno sobre políticas, productos o procedimientos, con citas que permiten al usuario verificar la fuente.
- Búsqueda semántica sobre contratos o normativa: al abstenerse ante preguntas sin respaldo, evita respuestas inventadas en dominios sensibles donde una alucinación tiene coste legal.
- Análisis de currículums y orientación laboral: las 150 plantillas de CV del entrenamiento permiten generar y revisar secciones de currículum en inglés y alemán.
- Despliegue en infraestructura de bajo coste: con 1,5B parámetros cabe en una GPU T4 o incluso en CPU con cuantización, lo que permite servir el endpoint en entornos con presupuesto reducido.
- Prototipado rápido de asistentes RAG: el formato compatible con OpenAI facilita integrarlo con frameworks como LangChain o LlamaIndex sin adaptadores personalizados.
- Evaluación de estrategias de abstención: útil como caso de estudio para investigar cómo un modelo pequeño entrenado con SQuAD v2 aprende a rechazar preguntas sin respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye únicamente comprobaciones cualitativas posteriores al entrenamiento:

| Prueba | Entrada | Respuesta observada |
|---|---|---|
| Respuesta con respaldo | "How many hours per week can a Werkstudent work during the semester?" | "20 hours per week." |
| Abstención | "What is the population of Tokyo?" (sin texto de apoyo) | "I don't know. The given text does not provide information about the population of Tokyo." |
| Multilingüe | Prompt en alemán | Respuesta en alemán con marcador de cita |

El autor indica explícitamente que estas pruebas no constituyen una suite de benchmarks y que la evaluación con conjunto reservado está planificada en `docs/EVALUATION_PLAN.md`.

## Requisitos de hardware

- VRAM estimada: ~3-4 GB en FP16 para los pesos de 1,5B; ~1,5-2 GB con cuantización de 4 bits.
- GPU recomendadas: T4, RTX 3060/4060 o superiores para inferencia cómoda; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (RTX 3050, 3060, 4060, etc.) y en CPU con llama.cpp y cuantización.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF; el autor menciona un endpoint compatible con OpenAI en la carpeta `space/` del repositorio.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en T4 x2, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Documind-1B | 1,5B | 32.768 máx. (4k-8k práctico) | Ajuste QLoRA para RAG con abstención | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Modelo base generalista | Apache 2.0 | Ampliamente disponible |
| Llama 3.2 1B Instruct | 1,2B | 128k | Generalista multilingüe | Llama 3.2 Community | Ampliamente disponible |
| Phi-3.5-mini-instruct | 3,8B | 128k | Generalista con foco en razonamiento | MIT | Ampliamente disponible |

Documind-1B se diferencia del base Qwen2.5-1.5B-Instruct por el comportamiento de abstención y las citas, pero carece de benchmarks públicos que permitan comparar su rendimiento cuantitativamente. Frente a Llama 3.2 1B y Phi-3.5-mini, su ventaja es la especialización en RAG documental; su desventaja es un contexto práctico menor y una cobertura de idiomas más reducida.

## Limitaciones y advertencias

- Modelo de clase 1,5B: razonamiento, matemáticas y manejo de contexto largo son más débiles que en modelos grandes alojados.
- Contexto práctico de 4k-8k tokens en hardware gratuito, pese al máximo arquitectónico de 32.768.
- Puede alucinar; el sistema DocuMind AI lo mitiga con grounding documental, citas y abstención, pero el modelo por sí solo no garantiza respuestas veraces.
- Cobertura del alemán limitada en v1 porque GermanQuAD se descartó durante el entrenamiento; el entrenamiento en idiomas indios está planificado para v3.
- No apto para consejo médico, legal o financiero sin revisión humana.
- Licencia Apache 2.0 heredada del base, pero los datos de entrenamiento tienen licencias propias (SQuAD v2 CC BY-SA 4.0, Dolly CC BY-SA 3.0); conviene revisarlas antes de redistribución comercial.
- El nombre "1B" no refleja el tamaño real (1,5B), lo que puede inducir a error en estimaciones de recursos.
- Sin benchmarks públicos ni evaluación con conjunto reservado publicada; el rendimiento cuantitativo es desconocido.
- Cero descargas y cero likes en Hugging Face en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LokeshUE/documind-1b
- Repositorio DocuMind AI: https://github.com/chamakurilokesh866/documind-ai
- Aplicación DocuMind AI: https://documind-ai-h4cm.onrender.com
- Notebook de entrenamiento: `training/kaggle_finetune_documind_1b.ipynb` en el repositorio de GitHub
- Plan de evaluación: `docs/EVALUATION_PLAN.md` en el repositorio de GitHub
