# axom-ai/Axom-AI-Lachit

## Resumen

Axom-AI-Lachit es un modelo de lenguaje de 7.615.616.512 parametros derivado de Qwen/Qwen2.5-7B-Instruct mediante ajuste fino supervisado (SFT) con Unsloth y optimizacion por preferencias DPO, orientado a generacion de texto conversacional en el dominio medico y sanitario (clinical NLP). Lo desarrolla el usuario axom-ai y esta publicado en Hugging Face con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargar los pesos.

El modelo hereda la arquitectura Qwen2 de su base, con un contexto nativo de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5), y anade capacidades multilingues centradas en ingles, hindi y assamese (asames), lo que lo hace relevante para despliegues sanitarios en el noreste de la India y para investigacion en NLP clinico de bajos recursos. Su publicacion en formatos safetensors y GGUF, junto con etiquetas para llama.cpp y Ollama, apunta a un uso tanto en servidores de inferencia como en entornos locales.

La relevancia actual radica en la escasez de modelos abiertos afinados especificamente para dominios clinicos con cobertura de lenguas indicas minoritarias y en la disponibilidad de pesos cuantizables para despliegue en hardware modesto. No obstante, la ficha publica no documenta datos de entrenamiento, benchmarks ni terminos concretos de la licencia "other", lo que limita la evaluacion rigurosa de su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (hasta 131.072 con RoPE scaling) |
| Tipos de cuantizacion | GGUF (etiqueta gguf); cuantizaciones concretas no disponibles |
| Idiomas soportados | en (ingles), hi (hindi), as (assamese) |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only con atencion de escala completa, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). La familia Qwen2.5-7B-Instruct emplea 28 capas, 28 cabezas de atencion con 4 cabezas KV (GQA) y una dimension de oculto de 3.584, con un vocabulario de 151.936 tokens. El proceso de ajuste indicado en las etiquetas combina SFT con Unsloth (optimizacion de memoria para entrenamiento) y posteriormente DPO (Direct Preference Optimization) para alinear las respuestas con preferencias humanas en el dominio clinico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset clinico, la procedencia de los datos de preferencias para DPO ni si se aplico RLHF adicional. Tampoco se documentan innovaciones tecnicas propias del modelo mas alla del pipeline de ajuste. La etiqueta "medical, healthcare, clinical-nlp" sugiere que el corpus de ajuste esta orientado a consultas y conversaciones sanitarias, pero no se aportan detalles verificables.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y assamese, con enfasis en terminologia clinica y sanitaria.
- Razonamiento y respuesta a preguntas de dominio medico (sintomas, educacion sanitaria, triaje informativo), segun la orientacion declarada del ajuste.
- Soporte de conversaciones multi-turno gracias a la ventana de contexto heredada de Qwen2.5 (32.768 tokens nativos).
- Capacidad de codigo y matematicas heredada de la base Qwen2.5-7B-Instruct, aunque no se documenta su preservacion tras el ajuste DPO.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; la base Qwen2.5-7B-Instruct lo soporta, pero no se confirma su mantenimiento.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Triaje informativo en atencion primaria: el modelo puede gestionar conversaciones multi-turno con pacientes para recoger sintomas y orientar hacia el nivel asistencial adecuado, aprovechando su ventana de contexto de 32.768 tokens para mantener el historial de la consulta.
- Educacion sanitaria multilingue: generacion de explicaciones sobre enfermedades, tratamientos y prevencion en hindi y assamese, cubriendo comunidades del noreste de la India donde faltan recursos clinicos en lengua local.
- Asistente de documentacion clinica: redaccion y resumen de notas de consulta en ingles para profesionales sanitarios, integrado en flujos de historia clinica electronica mediante la API de transformers o text-generation-inference.
- Chatbot de soporte para farmacias y centros de salud: respuestas a preguntas frecuentes sobre medicacion, posologia y efectos secundarios, con despliegue local via GGUF en llama.cpp u Ollama para entornos con conectividad limitada.
- Investigacion en NLP clinico de bajos recursos: uso como modelo base afinado para experimentos de evaluacion en assamese e hindi, comparando su comportamiento frente a Qwen2.5-7B-Instruct sin ajustar.
- Generacion de material formativo para personal sanitario: creacion de guiones, casos clinicos simulados y cuestionarios en los tres idiomas soportados, con control de estilo mediante prompting.
- Filtrado y clasificacion de consultas: preprocesado de mensajes de pacientes para derivar a especialidades o detectar urgencias, aprovechando la capacidad conversacional y el contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB para los 7.615.616.512 parametros mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits (Q4_K_M GGUF): aproximadamente 4,5-5,5 GB.
- GPU recomendadas para FP16: NVIDIA A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia holgada con contexto largo.
- GPU consumer: cabe en RTX 4090 y RTX 3090 en FP16 con contexto moderado; en cuantizacion 4 bits cabe en GPUs de 8 GB como RTX 3060 Ti, RTX 4060 o incluso en Apple Silicon con 8-16 GB de memoria unificada.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference), llama.cpp y Ollama (etiquetas gguf, llama.cpp, ollama), vLLM compatible al ser arquitectura Qwen2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axom-AI-Lachit | 7,6B | 32.768 (heredado de Qwen2.5) | Clinico, en/hi/as | other (gated) | Hugging Face, acceso restringido |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 (hasta 131.072) | General, multilingue | Apache 2.0 (segun la base) | Hugging Face, abierto |
| BioMistral-7B | 7,2B | 4.096 (aprox.) | Biomedico, principalmente ingles | Apache 2.0 | Hugging Face, abierto |
| Meditron-7B | 7B | 4.096 (aprox.) | Biomedico, ingles | Llama 2 (uso restringido) | Hugging Face, abierto con condiciones |

La principal diferencia de Axom-AI-Lachit frente a BioMistral y Meditron es la cobertura de hindi y assamese, ausente en los modelos biomedicos occidentales, y el uso de DPO tras SFT. Frente a su base Qwen2.5-7B-Instruct, pierde la licencia Apache 2.0 abierta y el acceso sin restricciones, a cambio de especializacion clinica declarada pero no cuantificada con benchmarks publicos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora frente a la base Qwen2.5-7B-Instruct en tareas clinicas.
- Riesgo de alucinacion elevado en dominio medico: el modelo puede generar informacion sanitaria incorrecta o inventada, con consecuencias potencialmente graves si se usa sin supervision profesional.
- Sesgos conocidos: no documentados; al entrenarse sobre datos clinicos de procedencia desconocida, puede heredar sesgos de los corpus sanitarios y de la base Qwen2.5.
- Limitaciones de idioma: solo se declaran en, hi y as; el rendimiento en castellano u otras lenguas no esta garantizado ni evaluado.
- Licencia "other": los terminos concretos no estan disponibles en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin revisar el archivo de licencia en el repositorio.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para despliegues automatizados y pipelines de CI/CD.
- Tamano del repositorio de 52,9 GB: incluye multiples formatos y cuantizaciones, lo que exige planificar el almacenamiento antes de la descarga.
- No se documenta si el ajuste DPO degrada capacidades generales (codigo, matematicas, tool calling) de la base; debe validarse antes de uso en produccion.
- Uso clinico real: no debe emplearse como sustituto de diagnostico o prescripcion profesional; cualquier despliegue debe incorporar revision humana y avisos legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axom-ai/Axom-AI-Lachit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth (framework de ajuste): https://github.com/unslothai/unsloth
- llama.cpp (inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Paper de Qwen2.5 (referencia de la base): https://arxiv.org/abs/2412.15115
- Paper de DPO: https://arxiv.org/abs/2305.18290
