# EvansDeveloper/evaryx-7b

## Resumen

Evaryx-7b es un modelo de lenguaje causal de tipo conversacional y de razonamiento publicado por EvansDeveloper en Hugging Face. Se presenta en la model card como Evaryx-Core (8B), desarrollado por EVARYX TECHNOLOGIES, y está construido sobre la arquitectura Qwen2 mediante fine-tuning. Los metadatos del Hub registran 7.615.616.512 parámetros de pesos, lo que sitúa al modelo en la categoría de 7-8B, y un tamaño de repositorio de 15,2 GB coherente con pesos en precisión FP16/BF16 en formato safetensors.

El modelo se orienta a dos usos declarados: conversación natural y resolución estructurada de problemas, incluyendo lógica, rompecabezas y tareas de varios pasos. Es relevante para desarrolladores que buscan un modelo pequeño de la familia Qwen2, con compatibilidad con el ecosistema transformers y text-generation-inference (TGI), y que pueda desplegarse en una única GPU consumer con cuantización a 4 bits. La model card incluye ejemplos de carga estándar (16 GB o más de VRAM) y en 4 bits (8 GB de VRAM).

La información pública disponible es escasa: no se detallan la longitud de contexto, los datos de entrenamiento, los idiomas (los metadatos indican únicamente inglés) ni resultados de benchmarks. El modelo registra 57 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer causal, fine-tuned) |
| Parametros totales | 7.615.616.512 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No se listan pesos cuantizados en el repositorio; la model card documenta carga en 4 bits mediante bitsandbytes (load_in_4bit) y carga estándar en FP16 |
| Idiomas soportados | Inglés (tag `en`; los metadatos de idiomas en el Hub figuran como no disponibles) |
| Licencia | evaryx-community-license-1.0 (licencia propia, en archivo LICENSE.md) |
| Formato de pesos | Safetensors (F16) |

## Arquitectura y entrenamiento

Evaryx-7b parte de la arquitectura Qwen2, un transformer causal decoder-only con atención por grupos (GQA) y embeddings posicionales rotatorios (RoPE), según corresponde a la familia Qwen2. El autor indica que el modelo es un fine-tuning y no un entrenamiento desde cero, pero no especifica el checkpoint base concreto ni la variante de contexto (Qwen2 tiene variantes con distintas ventanas según el tamaño).

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, si se usó RLHF, DPO o SFT, ni hiperparámetros del ajuste. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal u otras. La model card menciona únicamente capacidades de "deep thinking" y razonamiento estructurado, sin especificar mecanismos asociados ni etiquetas de razonamiento.

## Capacidades

- Generación de texto conversacional en tono natural, según describe el autor.
- Razonamiento paso a paso y descomposición de problemas complejos, lógicos y multi-paso.
- Ayuda en programación, lluvia de ideas y explicaciones generales.
- Uso de plantillas de chat mediante `apply_chat_template` con el tokenizador de Qwen2.
- Compatibilidad con inferencia mediante transformers y text-generation-inference (tags del Hub: `text-generation-inference`, `endpoints_compatible`).
- Carga con cuantización a 4 bits vía bitsandbytes para entornos con memoria limitada.
- Capacidades especiales (visión, audio, tool calling, modo agente): no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional general: el modelo puede gestionar diálogos con plantilla de chat Qwen2 y responder en inglés para tareas de explicación y consulta cotidiana; es adecuado para prototipos de asistentes con recursos limitados.
- Resolución de problemas matemáticos y de lógica: el autor lo orienta expresamente al razonamiento multi-paso, por lo que sirve para prototipar pipelines de resolución de acertijos, ecuaciones y tareas de deducción.
- Copiloto de programación en entornos de desarrollo: integrable vía transformers o TGI en herramientas tipo autocompletado o explicación de código, aprovechando el menor coste de un modelo de 7-8B frente a modelos de mayor tamaño.
- Despliegue en una sola GPU consumer: con cuantización a 4 bits (8 GB de VRAM según la model card) puede ejecutarse en tarjetas como RTX 3060 de 12 GB o superiores, apto para entornos de desarrollo local y demos.
- Fine-tuning o destilación experimental: al ser un modelo denso de ~7,6B parámetros con pesos safetensors, es manejable para experimentos de ajuste con LoRA/QLoRA en laboratorios académicos o proyectos de investigación.
- Generación de contenido asistida en inglés: resúmenes, borradores y explicaciones para aplicaciones internas donde no se recojan datos sensibles y se valide la salida.
- Base para pipelines de text-generation-inference: el tag `endpoints_compatible` y el soporte de TGI permiten integrarlo como endpoint HTTP compatible con clientes estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,2 GB en FP16 (tamaño del repositorio), correspondiente a 16 GB o más de VRAM según la model card; unos 8 GB en cuantización a 4 bits con bitsandbytes.
- GPU recomendadas: tarjetas con 16-24 GB para FP16 (RTX 4080/4090, A10, L4, A100 40 GB para más margen); tarjetas con 8-12 GB para 4 bits (RTX 3060 12 GB, RTX 3080, RTX 4070).
- Cabe en GPU consumer: sí, en cuantización a 4 bits en GPU de 8-12 GB; en FP16 requiere al menos 16 GB (RTX 4080 o 4090, o GPU de datacenter).
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), bitsandbytes para 4 bits, text-generation-inference (TGI, según tags del Hub). No se indica soporte de GGUF, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Evaryx-7b (EvansDeveloper) | 7.615.616.512 | No disponible | evaryx-community-license-1.0 | Hugging Face, 57 descargas |
| Qwen2 7B (base de la arquitectura) | ~7,6B | No disponible en esta ficha | Apache 2.0 (según el ecosistema Qwen2, dato no verificado en esta información) | Amplia en Hub |
| Llama 3.1 8B | ~8B | No disponible en esta ficha | Licencia comunitaria de Meta (dato no verificado en esta información) | Amplia en Hub |
| Mistral 7B | ~7,2B | No disponible en esta ficha | Apache 2.0 (dato no verificado en esta información) | Amplia en Hub |

*Nota: los datos de los modelos comparables no provienen de la información proporcionada en esta consulta y deben verificarse en sus fichas oficiales. No hay benchmarks publicados de Evaryx-7b para comparar rendimiento.*

## Limitaciones y advertencias

- Ausencia de benchmarks públicos: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento no puede contrastarse de forma objetiva.
- Idioma: la model card y los tags indican únicamente inglés; no hay evidencia de capacidades multilingües.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar usos con ventanas largas.
- Riesgo de alucinación: el propio autor advierte de que las salidas deben verificarse en decisiones críticas (factuales, médicas, legales o financieras).
- Datos de entrenamiento desconocidos: no se documenta la composición del dataset ni si hubo filtrado, lo que dificulta evaluar sesgos y contaminación.
- Licencia propia no estándar: evaryx-community-license-1.0 exige revisar LICENSE.md antes de cualquier uso comercial; no se ha verificado su contenido en esta consulta.
- Dirección del modelo en la model card (`EvaryxTechnologies/Evaryx-Core`) no coincide con el ID real del repositorio (`EvansDeveloper/evaryx-7b`), lo que puede provocar errores al copiar los ejemplos de código.
- Nomenclatura inconsistente: el título de la model card habla de 8B y el ID del repositorio de 7b; los metadatos del Hub confirman 7.615.616.512 parámetros.
- Popularidad mínima (57 descargas, 1 like): no hay comunidad ni validación externa del ajuste.
- No se documenta soporte para tool calling, modo agente, visión ni audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvansDeveloper/evaryx-7b
- Licencia (referenciada en la model card): LICENSE.md en el repositorio
- Repositorio citado en los ejemplos de la model card: https://huggingface.co/EvaryxTechnologies/Evaryx-Core (no verificado)
- Arquitectura base Qwen2: no se proporciona enlace en la información disponible
- Papers, blogs y demos adicionales: no disponibles
