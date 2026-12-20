# LokeshUE/knov-1b

## Resumen

knov-1b (también referido como Documind-1B en la model card) es un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct realizado por Lokesh Chamakuri (usuario LokeshUE) mediante QLoRA en 4 bits. El objetivo declarado es servir como motor de un asistente documental llamado DocuMind AI, que responde con citas y se abstiene cuando no encuentra evidencia en los documentos recuperados.

El modelo no se entrena desde cero: parte del checkpoint Qwen2.5-1.5B-Instruct de 1,5 mil millones de parámetros y añade adaptadores LoRA que luego se fusionan en un único `model.safetensors` de 1,61 GB. Se entrenó con 28.150 ejemplos (SQuAD v2, Dolly y 150 plantillas de currículum) durante 2 épocas con longitud máxima de 1.024 tokens en Kaggle T4 x2.

Es relevante como ejemplo de ajuste fino de bajo coste orientado a RAG con abstención, publicado bajo licencia Apache 2.0 y compatible con endpoints OpenAI. Su alcance es limitado: 1,5B parámetros, cobertura idiomática declarada en inglés y alemán (aunque el alemán quedó parcialmente sin entrenar), y sin benchmarks formales publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado con QLoRA y fusionado |
| Parametros totales | 1,5B (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens máximo arquitectónico; 1.024 tokens en entrenamiento; uso práctico 4k-8k según el autor |
| Tipos de cuantizacion | 4-bit (bitsandbytes) durante el entrenamiento; pesos fusionados en safetensors (cuantización posterior no especificada) |
| Idiomas soportados | Inglés y alemán (declarados); cobertura alemana limitada en v1 |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,61 GB) + tokenizer |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5 con 1,5B parámetros. El ajuste se realizó con QLoRA: base cuantizada a 4 bits mediante bitsandbytes más adaptadores LoRA, que se fusionaron tras el entrenamiento en un checkpoint único. No se introducen innovaciones arquitectónicas propias; las capacidades de atención, RoPE y tokenización son las del Qwen2.5 original.

El conjunto de entrenamiento consta de 28.150 ejemplos: 20.000 de SQuAD v2, 8.000 de Dolly y 150 plantillas de currículum. Se entrenó durante 2 épocas con longitud máxima de 1.024 tokens, 3.520 pasos y batch efectivo de 16, en Kaggle GPU T4 x2 durante aproximadamente 4 horas y 5 minutos. La pérdida pasó de 2,77 en el paso 20 a 0,9998 en el paso 3.520, con una pérdida media de 1,2487. El conjunto GermanQuAD se descartó porque los scripts del dataset ya no eran compatibles con Kaggle, lo que explica la cobertura alemana limitada. No se documenta RLHF, DPO ni otra fase de alineamiento posterior.

## Capacidades

- Generación de texto conversacional en inglés y alemán.
- Respuestas fundamentadas en documentos recuperados (RAG) con marcadores de cita.
- Abstención explícita cuando el contexto no contiene la información solicitada.
- Asistencia en orientación de CV y búsqueda de empleo (por las plantillas de currículum incluidas en el entrenamiento).
- Asistencia ligera de programación dentro del asistente DocuMind AI.
- Compatibilidad con endpoints OpenAI (`DOCUMIND_BASE_URL` / `DOCUMIND_MODEL=documind-1b`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Preguntas y respuestas sobre documentos con citas: el modelo responde extrayendo evidencia del contexto recuperado e incluye marcadores de cita, lo que permite verificar la fuente en aplicaciones de gestión documental.
- Abstención controlada en asistentes RAG: cuando el texto recuperado no contiene la respuesta, el modelo declara que no lo sabe en lugar de inventar, comportamiento verificado cualitativamente por el autor con la pregunta sobre la población de Tokio.
- Atención al cliente basada en base de conocimiento: integrado tras un recuperador, puede responder consultas frecuentes en inglés o alemán citando el artículo correspondiente.
- Orientación de CV y empleo: las 150 plantillas de currículum del entrenamiento lo hacen adecuado para asistentes que revisan o redactan secciones de CV y responden dudas sobre candidaturas.
- Chat conversacional general de bajo coste: al heredar el ajuste instructivo de Qwen2.5-1.5B, puede servir como chatbot ligero en entornos con recursos limitados.
- Despliegue en hardware gratuito o de gama baja: con 1,5B parámetros y pesos de 1,61 GB, cabe en GPUs consumer y en instancias gratuitas como las usadas para el propio entrenamiento, lo que facilita prototipos de asistentes documentales.
- Asistencia ligera de código dentro de un asistente documental: el autor lo declara para ayuda básica de programación dentro de DocuMind AI, no como modelo especializado en código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta comprobaciones cualitativas tras el entrenamiento: una respuesta correcta sobre horas semanales de un Werkstudent ("20 hours per week"), una abstención correcta ante una pregunta sin texto de soporte y una respuesta en alemán con marcador de cita. El propio autor indica que no son una suite de benchmarks y que la evaluación en held-out está planificada en `docs/EVALUATION_PLAN.md`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3-4 GB para los pesos de 1,5B más overhead de contexto.
- VRAM estimada en cuantización 4-bit: aproximadamente 1-1,5 GB, más caché KV.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o T4 funcionan sin problema. El propio entrenamiento se hizo en Kaggle T4 x2.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más en cuantización 4-bit, y con 6-8 GB en precisión completa.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` en el repo), endpoints compatibles con OpenAI; llama.cpp u Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles. El autor señala que en hardware gratuito el contexto práctico se reduce a 4k-8k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| knov-1b (Documind-1B) | 1,5B | 32.768 máx.; 1.024 en entrenamiento | Ajuste QLoRA para RAG con abstención | Apache 2.0 | Hugging Face (48 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Instruct generalista | Apache 2.0 | Hugging Face (oficial) |
| Llama 3.2 1B Instruct | 1,23B | 128k | Instruct generalista | Llama 3.2 Community | Hugging Face (oficial) |
| SmolLM2-1.7B-Instruct | 1,7B | 8k | Instruct generalista | Apache 2.0 | Hugging Face (oficial) |

Frente al Qwen2.5-1.5B-Instruct original, knov-1b añade comportamiento de abstención y citas a costa de un ajuste con datos limitados y sin evaluación formal. Los modelos generalistas comparables no incorporan de serie la pauta de citación y abstención, pero cuentan con evaluaciones publicadas y mayor adopción. No hay benchmarks que permitan comparar rendimiento numérico entre ellos en esta ficha.

## Limitaciones y advertencias

- Modelo de clase 1,5B: razonamiento, matemáticas y manejo de contexto largo son más débiles que en modelos grandes alojados.
- Contexto práctico reducido a 4k-8k tokens en hardware gratuito, muy por debajo del máximo arquitectónico de 32.768.
- Puede alucinar; el propio autor lo advierte y por eso DocuMind AI fundamenta las respuestas en documentos recuperados y se abstiene sin evidencia.
- Cobertura alemana limitada en v1 porque GermanQuAD se descartó durante el entrenamiento; el entrenamiento en idiomas indios está planificado para una v3.
- No apto para consejo médico, legal o financiero sin revisión humana.
- El nombre "1B" es comercial: el checkpoint real es de 1,5B parámetros.
- Licencias de los datos de entrenamiento a revisar antes de redistribución comercial: SQuAD v2 (CC BY-SA 4.0) y Dolly (CC BY-SA 3.0).
- Sin benchmarks formales ni evaluación en held-out publicada; el rendimiento solo está respaldado por comprobaciones cualitativas del autor.
- Adopción muy baja (48 descargas, 0 likes) y fecha de creación en 2026; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/LokeshUE/knov-1b
- Repositorio DocuMind AI: https://github.com/chamakurilokesh866/documind-ai
- Demo DocuMind AI: https://documind-ai-h4cm.onrender.com
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
