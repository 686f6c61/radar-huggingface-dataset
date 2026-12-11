# Iannstha/sobat-perpus-qwen2.5-7b-tapja

## Resumen

Sobat Perpus Qwen2.5-7B Tapja es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario Iannstha en Hugging Face. El modelo está orientado a tareas de atención al cliente y asistencia bibliotecaria, según indican sus etiquetas (`library`, `chatbot`, `rag`, `nemo-guardrails`), y se ha entrenado mediante QLoRA con la librería Unsloth sobre el modelo base. Su nombre sugiere un asistente ("sobat" significa amigo en indonesio) para bibliotecas, con soporte principal para indonesio e inglés.

El modelo conserva la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros totales, y se distribuye tanto en formato safetensors como en GGUF, lo que facilita su despliegue en entornos con recursos limitados. La licencia Apache 2.0 permite uso comercial, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia radica en ser un ejemplo de especialización de un modelo generalista de 7B para un dominio concreto (gestión bibliotecaria y atención al usuario) mediante técnicas de bajo coste computacional como QLoRA, con integración declarada de Nemo Guardrails para control de respuestas y RAG para recuperación de información documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF (disponible en el repo); QLoRA fue usado en el entrenamiento |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con 7.615.616.512 parámetros. El ajuste fino se realizó con QLoRA (cuantización de bajo rango) utilizando la librería Unsloth, una técnica que reduce el coste de memoria durante el entrenamiento al congelar los pesos del modelo base y entrenar adaptadores de bajo rango sobre representaciones cuantizadas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO adicionales más allá del alineamiento heredado del modelo base.

Las etiquetas del repositorio indican integración con Nemo Guardrails (para filtrado y control de respuestas en producción) y con RAG (retrieval-augmented generation), lo que sugiere que el ajuste está pensado para un pipeline de atención al usuario con recuperación documental. No se han publicado detalles técnicos adicionales sobre innovaciones arquitectónicas propias, ya que el modelo hereda la arquitectura estándar de Qwen2.5.

## Capacidades

- Generación de texto conversacional multi-turno en indonesio e inglés.
- Respuesta a preguntas sobre documentación y catálogos bibliotecarios (orientado por las etiquetas `library` y `rag`).
- Integración con pipelines RAG para responder con base en documentos recuperados.
- Soporte de control de respuestas mediante Nemo Guardrails (filtrado de contenido y restricción de dominio).
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct: razonamiento, matemáticas y generación de código (no verificadas específicamente tras el ajuste).
- Soporte de tool calling y function calling heredado del modelo base (no confirmado explícitamente en esta ficha).
- Capacidades multilingües limitadas a indonesio e inglés según los metadatos declarados.

## Casos de uso

- Asistente bibliotecario virtual: el modelo puede gestionar consultas de usuarios sobre disponibilidad de libros, horarios y normas de la biblioteca, aprovechando su especialización declarada en el dominio y su soporte para RAG sobre el catálogo documental.
- Atención al cliente en bibliotecas universitarias: conversaciones multi-turno con estudiantes para resolver dudas sobre préstamos, reservas y servicios, con Nemo Guardrails limitando las respuestas al ámbito permitido.
- Sistema de preguntas y respuestas sobre documentación interna: integrado en un pipeline RAG, el modelo recupera fragmentos de manuales y políticas para responder con citas y contexto.
- Chatbot de orientación en indonesio: para organizaciones que atienden a usuarios indonesios, el modelo ofrece respuestas nativas en ese idioma, algo poco común en modelos de 7B.
- Despliegue en entornos con recursos limitados: la disponibilidad de pesos GGUF permite ejecutar el modelo en CPU o GPU de consumo mediante llama.cpp u Ollama, adecuado para prototipos y pequeñas bibliotecas.
- Filtrado y moderación de respuestas: el uso declarado de Nemo Guardrails permite construir un asistente con restricciones de dominio y plantillas de respuesta controladas, útil en entornos institucionales.
- Base para nuevos ajustes de dominio: al ser un fine-tuning QLoRA sobre Qwen2.5-7B-Instruct con licencia Apache 2.0, puede servir como punto de partida para especializaciones adicionales en otros sectores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB (7.615 millones de parámetros × 2 bytes).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 4-5 GB.
- GPU recomendadas: A100 o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090/4080 (16-24 GB) para FP16 o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB) con cuantización de 8 bits o 4 bits, y en GPUs con 8 GB usando GGUF Q4.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en FP16; también es compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sobat Perpus Qwen2.5-7B Tapja | 7,6B | No disponible | Apache 2.0 | Gated en HF | Fine-tuning QLoRA para bibliotecas, idiomas id/en |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 131.072 tokens | Apache 2.0 | Público en HF | Modelo base generalista, multilingüe amplio |
| Mistral-7B-Instruct | 7,2B | 32.768 tokens | Apache 2.0 | Público en HF | Generalista, sin especialización de dominio |
| Llama-3.1-8B-Instruct | 8,0B | 131.072 tokens | Llama 3.1 Community | Público en HF | Generalista, licencia con restricciones de uso |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Idiomas limitados: solo se declaran indonesio e inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior al del modelo base.
- Especialización estrecha: el ajuste está orientado a bibliotecas y atención al cliente; fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar información sobre catálogos, normativas o disponibilidad de recursos; el uso de RAG y Nemo Guardrails mitiga pero no elimina este riesgo.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento tras el ajuste, por lo que la calidad debe validarse empíricamente antes de producción.
- Sesgos heredados: al derivar de Qwen2.5-7B-Instruct, puede arrastrar sesgos presentes en los datos de entrenamiento del modelo base.
- Contexto no confirmado: aunque el modelo base soporta 131.072 tokens, no se especifica si el fine-tuning conserva esa ventana; conviene verificar la configuración antes de desplegar con contextos largos.
- Fecha de creación futura: los metadatos indican fechas de 2026, lo que puede reflejar un error de registro o una publicación programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Iannstha/sobat-perpus-qwen2.5-7b-tapja
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth (librería de entrenamiento): https://github.com/unslothai/unsloth
- Nemo Guardrails: https://github.com/NVIDIA/NeMo-Guardrails
