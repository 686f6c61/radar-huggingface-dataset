# Moussa-Mohammed/qwen2.5-1.5b-customer-support-lora-gguf

## Resumen

`Moussa-Mohammed/qwen2.5-1.5b-customer-support-lora-gguf` es un modelo derivado de Qwen2.5-1.5B-Instruct, publicado por el usuario Moussa-Mohammed y distribuido en formato GGUF para su uso con llama.cpp. Se trata de un ajuste fino con LoRA orientado a atención al cliente, convertido posteriormente a GGUF mediante las herramientas de Unsloth. El modelo base Qwen2.5-1.5B-Instruct lo desarrolla el equipo Qwen de Alibaba, y esta variante añade una capa de especialización en conversaciones de soporte.

El interés de esta ficha es acotado: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas, y la model card es mínima (solo indica el proceso de conversión y el comando de uso). Es, por tanto, un experimento de ajuste fino personal más que un modelo de referencia para producción. Aun así, resulta útil como ejemplo de flujo Unsloth → GGUF y como caso de estudio de especialización con LoRA sobre un modelo pequeño de 1.540 millones de parámetros.

El modelo hereda del base una arquitectura transformer densa con 1,5B parámetros, contexto de 32.768 tokens y soporte multilingüe (incluido el castellano). El ajuste LoRA introduce un sesgo hacia el dominio de atención al cliente, pero no cambia la arquitectura ni el tamaño. El repositorio ocupa 1,0 GB e incluye una única cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible (el base Qwen2.5 es multilingue, incluido castellano) |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención por cabezas agrupadas (GQA), normalización RMSNorm y activación SwiGLU. Sobre ese base, el autor aplica un ajuste fino con LoRA (Low-Rank Adaptation) especializado en atención al cliente, presumiblemente con un dataset conversacional propio, y después fusiona y convierte los pesos a GGUF con Unsloth. La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO adicional.

No hay innovaciones técnicas propias destacables: el valor del repositorio está en el pipeline de conversión (Unsloth → GGUF) y en la especialización de dominio, no en cambios arquitectónicos. El fichero GGUF incluye el chat template de Qwen2.5, de ahí la recomendación de usar `--jinja` al invocarlo con `llama-cli`.

## Capacidades

- Generación de texto conversacional en el dominio de atención al cliente (consultas, respuestas, seguimiento de hilos).
- Herencia de las capacidades del base Qwen2.5-1.5B-Instruct: razonamiento básico, matemáticas elementales y generación de código simple.
- Soporte de tool calling y function calling heredado del base, aunque no verificado en esta variante.
- Capacidad multilingüe heredada del base (castellano, inglés, chino, entre otros), sin garantía tras el ajuste LoRA.
- Modo conversacional multi-turno mediante el chat template de Qwen2.5.
- No incluye visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Prototipado de chatbots de soporte: el modelo puede gestionar conversaciones multi-turno de baja complejidad en local con llama.cpp, útil para validar flujos antes de invertir en un modelo mayor.
- Clasificación y enrutado de tickets: con un prompt adecuado, el ajuste de dominio puede etiquetar consultas de clientes por categoría y derivarlas al equipo correspondiente.
- Generación de respuestas plantilla: borradores de respuestas a preguntas frecuentes que un agente humano revisa y envía.
- Asistente interno para agentes de soporte: sugerencias en tiempo real sobre cómo responder a una incidencia concreta, ejecutado en una estación de trabajo con GPU consumer.
- Extracción de datos de conversaciones: resumen de hilos de soporte y extracción de entidades (pedido, producto, incidencia) para alimentar un CRM.
- Pruebas de concepto de ajuste fino: sirve como referencia para equipos que quieran replicar el pipeline Unsloth → GGUF con su propio dataset de dominio.
- Despliegue en entornos con recursos limitados: al ocupar 1,0 GB en Q4_K_M, cabe en portátiles y en servidores sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 1,0–1,5 GB, más overhead de contexto (unos 2–3 GB en total con contexto moderado).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (importando el GGUF), LM Studio y servidores compatibles con la API de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles; en un 1,5B Q4_K_M sobre GPU consumer se esperan decenas de tokens por segundo, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-1.5B + LoRA soporte, GGUF) | 1,54B | no disponible | no disponible | GGUF Q4_K_M | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (base) | 1,54B | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct | 1,24B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, ampliamente usado |
| Gemma 2 2B Instruct | 2,6B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Hugging Face, ampliamente usado |

La comparación directa es desfavorable en trazabilidad: frente a los modelos base, esta variante no declara licencia, idiomas ni evaluación. Su única ventaja es la especialización de dominio, no verificada con métricas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el base Qwen2.5 es Apache 2.0, pero el ajuste LoRA puede introducir restricciones adicionales.
- Sin benchmarks ni evaluación publicada: no hay evidencia de que el ajuste mejore al base en atención al cliente.
- Riesgo de alucinación alto por el tamaño (1,5B) y por la especialización estrecha del ajuste.
- Sesgos heredados del dataset de ajuste, no documentado; posible sobreajuste a un estilo de respuesta concreto.
- Idiomas soportados no declarados; el multilingüismo puede haberse degradado tras el LoRA.
- Contexto efectivo no documentado; conviene no superar los 8.000–16.000 tokens sin validar.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Model card mínima: no hay información sobre datos de entrenamiento, hiperparámetros ni limitaciones declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Moussa-Mohammed/qwen2.5-1.5b-customer-support-lora-gguf
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
