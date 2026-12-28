# Avangertech/ray-spark-v1-1-lora

## Resumen
Ray Spark v1.1 es un adaptador LoRA (entrenado con QLoRA y SFT) desarrollado por Nantheeswaran A (Avangertech) sobre el modelo base `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, una variante cuantizada a 4 bits de Qwen2.5-3B-Instruct. Su propósito es actuar como asistente técnico y de programación en inglés y tamil/tanglish, explicando conceptos de ingeniería de IA, deep learning, visión por computador, RAG y ajuste fino de LLM, además de responder dudas de desarrollo backend con Python, FastAPI, Docker y Git.

El adaptador no es un modelo autónomo: requiere cargarse sobre el modelo base mediante `peft` o `unsloth`. El repositorio ocupa unos 0,1 GB en formato safetensors y declara los idiomas `en` y `ta`. Es relevante como ejemplo de prototipo ligero de ajuste fino de bajo coste (QLoRA con Unsloth) orientado a un nicho lingüístico poco cubierto, el tanglish, y a la asistencia de código, aunque su conjunto de entrenamiento es muy reducido (40 ejemplos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Qwen2.5-3B-Instruct, base cuantizada a 4 bits) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 3B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); cuantización del adaptador no disponible |
| Idiomas soportados | Inglés (`en`), tamil/tanglish (`ta`) |
| Licencia | Apache 2.0 según la model card (hereda los términos del modelo base); el campo de licencia del repositorio figura como no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de tipo PEFT sobre Qwen2.5-3B-Instruct, con el modelo base en versión cuantizada a 4 bits (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`). El ajuste se realizó mediante QLoRA y SFT (supervised fine-tuning) usando las librerías `transformers`, `trl` y `unsloth`, según las etiquetas y la model card.

El conjunto de datos de entrenamiento de la versión v1.1 es un dataset curado de 40 ejemplos de identidad y contenido técnico, concebido como prototipo inicial. No se informa del número de tokens, la composición detallada del dataset ni de si se aplicaron etapas de RLHF o DPO. No se documentan innovaciones técnicas adicionales más allá del propio flujo de ajuste eficiente en memoria que permite QLoRA/Unsloth.

## Capacidades
- Generación de texto conversacional en inglés y tamil/tanglish.
- Explicación de conceptos de ingeniería de IA/ML, deep learning, visión por computador, RAG y ajuste fino de LLM en lenguaje sencillo.
- Respuestas sobre desarrollo backend: Python, FastAPI, Docker y Git.
- Asistente de programación (`coding-assistant`) según las etiquetas del repositorio.
- Uso como LLM ligero de prototipado en APIs FastAPI o Hugging Face Spaces.
- Integración en interfaces de chat y pipelines de contenido educativo mediante `peft` o `unsloth`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento (thinking mode): no disponibles.

## Casos de uso
- Tutor técnico en tanglish: el modelo explica conceptos de ML, RAG o ajuste fino en inglés y tamil mezclados, cubriendo un nicho lingüístico poco atendido por modelos generalistas.
- Asistente de dudas de backend: responde preguntas concretas sobre Python, FastAPI, Docker y Git, integrable en un chat de soporte para desarrolladores.
- Prototipado rápido de APIs: al ser un adaptador ligero sobre un base de 3B, permite desplegar un asistente en FastAPI o Hugging Face Spaces con recursos modestos.
- Generación de material educativo: produce explicaciones introductorias de deep learning y visión por computador para cursos o documentación interna.
- Integración en herramientas de desarrollo: puede cargarse con `peft`/`unsloth` dentro de un IDE o bot de chat para consultas técnicas puntuales.
- Experimentación en ajuste fino: sirve como referencia reproducible de un flujo QLoRA/SFT con Unsloth para quienes quieran replicar un adaptador de dominio específico.
- Chat conversacional bilingüe de baja latencia: adecuado para demostraciones y pruebas de concepto donde no se requiere un modelo frontera.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el adaptador LoRA es pequeño (repo de 0,1 GB); el modelo base de 3B en 4 bits requiere aproximadamente 2-3 GB de VRAM para inferencia, más overhead de contexto y activaciones (estimación orientativa, no confirmada en la información).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base cuantizado; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 (8-12 GB) y superiores; también en GPUs integradas o CPU con cuantización adicional, aunque sin datos confirmados.
- Opciones de despliegue: `peft` + `transformers`, `unsloth`; compatible con `llama.cpp`/`Ollama` solo tras convertir el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ray Spark v1.1 (este) | Adaptador sobre 3B | No disponible | Asistente técnico EN/TA (tanglish) | Apache 2.0 (según model card) | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible aquí | Instrucción general multilingüe | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comunitarios de Qwen2.5-3B | Variable | No disponible | Diversos dominios | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados para este adaptador.

## Limitaciones y advertencias
- Dataset de entrenamiento muy reducido (40 ejemplos): pueden aparecer confusiones de identidad e inexactitudes factuales, especialmente sin system prompt.
- Riesgo de alucinación fuera del dominio cubierto por el pequeño dataset SFT.
- Mezcla de idiomas: la gramática del tanglish varía según la región y el hablante; frases complejas en tamil pueden ser imprecisas.
- Licencia: la model card declara Apache 2.0 heredada del base, pero el campo de licencia del repositorio figura como no disponible; conviene verificar antes de uso comercial.
- No apto para asesoramiento médico, legal o financiero.
- No es un motor de razonamiento de propósito general.
- Recomendaciones del autor: usar un system prompt claro de identidad, `repetition_penalty=1.15`, `eos_token_id` para evitar bucles y decodificación greedy o temperatura baja (0,2-0,4) para precisión técnica.

## Enlaces
- Hugging Face: https://huggingface.co/Avangertech/ray-spark-v1-1-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Portfolio del desarrollador: https://nantheeswaran.vercel.app
- GitHub: https://github.com/Nanthees30
