# cipherxsnier/ocean-blue-mini-wave1

## Resumen

Ocean Blue Mini Wave 1 es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) desarrollado por el usuario cipherxsnier dentro del proyecto Ocean Blue. Se trata de un ajuste fino por destilación sobre Qwen2.5-3B-Instruct, orientado a razonamiento y generación de código, y pensado para ejecutarse en CPU sin coste de infraestructura. El modelo se publica con pesos completos en safetensors y una cuantización de 4 bits en formato GGUF (Q4_K_M) para llama.cpp.

La relevancia del modelo reside en su propuesta de destilación a partir de profesores abiertos de mayor tamaño (gpt-oss-120b y Qwen2.5-Coder-32B) junto con generaciones anteriores del propio pipeline que superaron pruebas de ejecución. Según la model card, el modelo mejora sustancialmente sobre su base en un banco de razonamiento propio de 300 problemas verificados por código, aunque mantiene el mismo resultado en su arnés de evaluación de código.

Es importante señalar que la licencia heredada de Qwen2.5-3B-Instruct es la Qwen Research License, que restringe el uso a fines no comerciales. La información pública disponible es limitada: no hay datos sobre composición detallada del dataset, número de tokens de entrenamiento ni resultados en benchmarks estándar de la industria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct, no confirmada en la model card) |
| Tipos de cuantización | safetensors (completos) y GGUF 4 bits Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención causal estándar y aproximadamente 3B parámetros. No se documentan modificaciones arquitectónicas respecto al modelo base; el trabajo se centra en el ajuste fino por destilación.

El entrenamiento se realizó sobre 7.376 filas de datos verificados del propio proyecto Ocean Blue. La composición incluye respuestas de modelos profesores abiertos de mayor tamaño (gpt-oss-120b y Qwen2.5-Coder-32B), respuestas de generaciones anteriores del pipeline que superaron pruebas de ejecución, respuestas científicas verificadas por código y respuestas de persona fundamentadas en una constitución escrita. El autor declara explícitamente que no se utilizan salidas de modelos cerrados. No se especifica el número total de tokens de entrenamiento, la composición exacta por categoría ni si se aplicaron etapas de RLHF o DPO. Wave 1 es una destilación nueva desde el modelo base, no un ajuste fino incremental sobre Mini v1 (que usó 4.878 lecciones).

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos, con mejora declarada sobre el modelo base en el banco de razonamiento propio.
- Generación y verificación de código, con datos de entrenamiento filtrados por ejecución.
- Respuestas de ciencia verificadas por código en el conjunto de entrenamiento.
- Comportamiento de persona alineado con una constitución escrita.
- Ejecución en CPU mediante la cuantización GGUF Q4_K_M.
- Compatibilidad con text-generation-inference y endpoints compatibles (según tags del repo).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso

- Asistente de código en local: el modelo puede generar y explicar fragmentos de código en inglés y ejecutarse en CPU con el GGUF Q4_K_M, lo que permite integrarlo en entornos de desarrollo sin GPU dedicada. Adecuado por su entrenamiento con datos filtrados por ejecución.
- Revisión de código en pipelines de CI: dado su enfoque en código verificado, puede usarse como primer filtro para detectar errores evidentes en diffs antes de la revisión humana, con la advertencia de comprobar siempre sus salidas.
- Tutor de razonamiento y ciencia: sus datos de entrenamiento incluyen respuestas científicas verificadas por código, lo que lo hace útil para explicaciones paso a paso en entornos educativos de habla inglesa.
- Prototipado rápido de chatbots conversacionales: al ser un modelo de 3B en GGUF, permite desplegar un asistente conversacional en hardware modesto para demos y pruebas internas.
- Generación de documentación técnica en inglés: puede redactar explicaciones de APIs y fragmentos de documentación a partir de código fuente, aprovechando su base instruct y su ajuste en código.
- Experimentación en destilación e investigación: sirve como caso de estudio reproducible de destilación desde profesores abiertos con verificación por ejecución, útil para investigadores que estudien pipelines de datos sintéticos.
- Filtrado y clasificación de respuestas: puede emplearse como modelo auxiliar para puntuar o reescribir respuestas generadas por modelos mayores en un pipeline de destilación propio.

## Benchmarks y rendimiento

Los únicos datos disponibles son los del arnés propio del autor, no de leaderboards públicos.

| Modelo | Razonamiento (300 problemas verificados por código) | Código (arnés propio) |
|---|---|---|
| Qwen2.5-3B-Instruct (base) | 14,7% | 44,0% |
| Ocean Blue Mini v1 (30 nov 2026) | 23,3% | 52,5% |
| Ocean Blue Mini Wave 1 (2 dic 2026) | 31,3% | 52,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-7 GB en fp16 para los pesos completos (3B parámetros); en torno a 2 GB con la cuantización GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más; con Q4_K_M puede ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp (GGUF Q4_K_M), transformers con safetensors, text-generation-inference (según tags del repo), vLLM y Ollama (no confirmados explícitamente en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ocean Blue Mini Wave 1 | 3,09B | no disponible | qwen-research (no comercial) | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (según documentación pública de Qwen) | qwen-research (no comercial) | Hugging Face |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens (según documentación pública de Meta) | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | 3,82B | 128.000 tokens (según documentación pública de Microsoft) | MIT | Hugging Face |

La comparación de rendimiento no está disponible: Ocean Blue Mini Wave 1 solo publica resultados en su propio arnés, por lo que no es posible contrastarlo con benchmarks públicos de los modelos alternativos.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial. Cualquier despliegue en producción con fines comerciales requiere autorización de Qwen.
- Modelo pequeño (3B): el propio autor advierte que puede equivocarse, a veces con confianza. Es imprescindible verificar el código generado antes de ejecutarlo.
- Idiomas: solo inglés según la model card; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Contexto: no se documenta la longitud de contexto efectiva; no debe asumirse la del modelo base sin confirmación.
- Datos de evaluación limitados: los benchmarks son internos, con 300 problemas y un arnés propio no auditado externamente.
- Riesgo de alucinación: inherente a los modelos de este tamaño y agravado por la destilación de datos sintéticos; no hay evaluación independiente de sesgos.
- Sesgos: no se documentan análisis de sesgo ni mitigaciones.
- Dataset de entrenamiento reducido (7.376 filas): puede provocar sobreajuste al estilo y formato de los datos del proyecto.
- Fecha de creación futura (2026-12-02) en los metadatos: conviene verificar la procedencia y autenticidad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-mini-wave1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Resultados y linaje del proyecto Ocean Blue: https://aioceanblue.com/weights/
