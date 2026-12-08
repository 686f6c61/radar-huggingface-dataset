# fajriag/fajri-ai-4b

## Resumen

Fajri-AI-4B es un ajuste fino del modelo Qwen3-4B desarrollado por fajriag (Fajri Abdurahman Ghurri), un ingeniero full-stack, de sistemas de IA y de infraestructura DevOps. El modelo está entrenado específicamente para actuar como asistente interactivo de su portfolio profesional, respondiendo preguntas técnicas sobre su trayectoria, proyectos y competencias en indonesio e inglés, con rechazo explícito de información sujeta a NDA o no pública.

Se trata de un fine-tuning mediante QLoRA de 4 bits (r=16, lora_alpha=32) realizado con Unsloth sobre el modelo base Qwen3-4B, con 33 millones de parámetros entrenables (0,81% del total). El entrenamiento se ejecutó en una única GPU NVIDIA Tesla T4 de 16 GB de VRAM, lo que demuestra que el proceso es reproducible en hardware de gama media.

El modelo hereda la arquitectura transformer densa de Qwen3-4B con 4.022.468.096 parámetros totales y una ventana de contexto nativa de 32.768 tokens (ampliable según la configuración de Qwen3). Su relevancia es acotada: no es un modelo de propósito general, sino un asistente vertical de dominio restringido, útil como ejemplo de fine-tuning QLoRA ligero y como componente de un portfolio web con capacidades de generación de texto bilingüe.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning QLoRA de 4 bits |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen3-4B) |
| Tipos de cuantizacion | 4 bits (QLoRA en entrenamiento); el repo publica safetensors en precisión completa, cuantizable a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | Indonesio (id) e inglés (en); la model card lista solo en en los metadatos de HF |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Parametros entrenables | 33 millones (0,81% del total) |
| Metodo de ajuste | QLoRA, r=16, lora_alpha=32, enable_thinking=False |
| Hardware de entrenamiento | NVIDIA Tesla T4 (16 GB VRAM) |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso con atención por grupos (GQA) y RoPE, preentrenado por Alibaba con datos multilingües y posteriormente alineado. Sobre esa base, fajriag aplicó un ajuste fino supervisado mediante QLoRA de 4 bits con Unsloth, con rango r=16 y lora_alpha=32, congelando el grueso de los pesos y entrenando únicamente 33 millones de parámetros (0,81%). El entrenamiento se realizó en una Tesla T4 de 16 GB, lo que confirma que el pipeline es accesible sin clústeres dedicados.

La innovación principal no es arquitectónica sino de dominio: el dataset de ajuste está anclado a hechos verificados del portfolio profesional del autor (trayectoria, proyectos, stack técnico) y el modelo fue instruido para rechazar preguntas sobre información bajo NDA o no pública. El parámetro `enable_thinking=False` desactiva el modo de razonamiento extendido de Qwen3, priorizando respuestas directas y concisas propias de un asistente conversacional de portfolio. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional bilingüe (indonesio e inglés) orientada a preguntas y respuestas técnicas.
- Respuesta fundamentada en hechos verificados del portfolio del autor: proyectos, stack, experiencia y competencias.
- Rechazo explícito de preguntas sobre información sujeta a NDA o no pública (comportamiento entrenado).
- Razonamiento técnico básico sobre ingeniería full-stack, sistemas de IA e infraestructura DevOps.
- Modo thinking desactivado durante el entrenamiento, lo que favorece respuestas directas sin cadenas de razonamiento largas.
- Herencia de las capacidades lingüísticas de Qwen3-4B, aunque el ajuste está especializado en un dominio estrecho.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de portfolio profesional: el modelo responde en la web personal del autor a preguntas de reclutadores y visitantes sobre su experiencia, proyectos y stack, con contexto suficiente (32.768 tokens) para mantener conversaciones multi-turno con historial extenso.
- Demostración de fine-tuning QLoRA reproducible: sirve como plantilla para que otros desarrolladores repliquen un ajuste de 4 bits en una T4 de 16 GB con Unsloth, documentando rangos, alpha y hardware.
- Filtrado de información sensible: el comportamiento de rechazo ante NDA y datos no públicos lo hace adecuado como ejemplo de asistente con límites de divulgación definidos por entrenamiento.
- Atención bilingüe indonesio-inglés: útil para portfolios o webs corporativas dirigidas a audiencias de Indonesia y del mercado internacional angloparlante.
- Generación de respuestas técnicas sobre DevOps e infraestructura: puede integrarse en un chatbot de soporte interno que explique conceptos de despliegue, CI/CD o arquitecturas de sistemas.
- Base para un asistente vertical de dominio restringido: el patrón (QLoRA sobre Qwen3-4B anclado a un corpus verificado) es reutilizable para asistentes de documentación técnica, FAQs corporativas o soporte de producto.
- Evaluación de alineación y rechazo: útil en investigación para estudiar cómo un fine-tuning ligero modifica el comportamiento de rechazo de un modelo base sin degradar sus capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB para los 4.022 millones de parámetros más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 4-5 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 2,5-3 GB.
- GPU recomendadas: NVIDIA A100 o H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o L4 para producción de baja latencia; Tesla T4 (16 GB) es suficiente para inferencia en FP16 y fue la GPU usada en entrenamiento.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada en el repo), vLLM, TGI, llama.cpp y Ollama tras conversión a GGUF, y SGLang para servir con throughput alto.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo denso de 4B en una RTX 4090 se espera un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este ajuste concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Fajri-AI-4B | 4.022 M | 32.768 | Apache 2.0 | Asistente de portfolio bilingüe (id/en) | Hugging Face (78 descargas) |
| Qwen/Qwen3-4B | 4.022 M | 32.768 | Apache 2.0 | Modelo base generalista multilingüe | Hugging Face, ampliamente adoptado |
| Qwen3-4B-Instruct | 4.022 M | 32.768 | Apache 2.0 | Asistente generalista alineado | Hugging Face |
| Llama 3.2 3B Instruct | 3.210 M | 131.072 | Llama 3.2 Community | Asistente generalista multilingüe | Hugging Face |

La comparación relevante es contra el propio Qwen3-4B base: Fajri-AI-4B sacrifica generalidad por especialización en un dominio estrecho y un comportamiento de rechazo entrenado, por lo que no es un sustituto del modelo base para tareas generales. Frente a Llama 3.2 3B, el contexto nativo es menor (32.768 frente a 131.072 tokens), pero la licencia Apache 2.0 es más permisiva que la Llama Community License. No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo entre estos modelos para este ajuste concreto.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado para hablar del portfolio de una persona concreta; fuera de ese ámbito su utilidad es limitada y puede responder de forma genérica o incorrecta.
- Riesgo de alucinación sobre hechos del portfolio: aunque se entrenó con hechos verificados, un fine-tuning QLoRA ligero (0,81% de parámetros) no garantiza fidelidad absoluta y puede inventar detalles sobre proyectos o experiencia.
- Cobertura idiomática declarada inconsistente: los metadatos de Hugging Face listan solo inglés, mientras que la model card indica indonesio e inglés; conviene validar el comportamiento real en ambos idiomas antes de producción.
- Modo thinking desactivado: no se beneficia del razonamiento extendido de Qwen3, lo que puede reducir su precisión en preguntas técnicas complejas.
- Sin soporte documentado de tool calling, agentes, visión ni audio; no debe asumirse ninguna de estas capacidades.
- Licencia Apache 2.0 permisiva para uso comercial, pero el contenido factual del portfolio y las marcas asociadas pueden estar sujetos a otras restricciones; el usuario debe verificar el uso de datos personales.
- Tracción mínima: 78 descargas y 1 like en el momento de la consulta, sin evidencia de validación externa ni auditoría de sesgos.
- No se han publicado evaluaciones de sesgo, seguridad ni robustez frente a prompts adversarios.
- El rechazo ante NDA es un comportamiento entrenado, no un mecanismo de seguridad determinista; no debe usarse como única barrera para protección de información confidencial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fajriag/fajri-ai-4b
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/fajriag/fajri-ai-4b-demo
- Portfolio del autor: https://fajriag.ai.id
- GitHub del autor: https://github.com/FAJRIAG
- LinkedIn del autor: https://www.linkedin.com/in/fajri-abdurahman-ghurri/
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base usado en entrenamiento (Unsloth): https://huggingface.co/unsloth/Qwen3-4B
