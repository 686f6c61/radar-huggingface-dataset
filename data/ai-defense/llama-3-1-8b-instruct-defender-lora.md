# ai-defense/llama-3.1-8b-instruct-defender-lora

## Resumen

`ai-defense/llama-3.1-8b-instruct-defender-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario ai-defense sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`. No es un modelo independiente: se carga con PEFT sobre el checkpoint exacto del modelo base (revisión `0e9e39f249a16976918f6564b8830bc894c89659`) y su propósito declarado es actuar como "defensor", es decir, endurecer las respuestas del modelo base frente a ataques adversarios que intentan provocar comportamientos dañinos.

El adaptador se selecciona de una ejecución completada de adaptación defensiva y, según la model card, no incluye pesos de atacante ni prompts maliciosos. Su relevancia radica en que publica métricas de evaluación de seguridad (DSR@8, ASR@8, ADR, precisión benigna y tasa de sobrerrechazo) junto con el adaptador, lo que permite reproducir la evaluación sobre paneles fijos y frescos. El repositorio es muy pequeño (0,0 GB reportados) y tiene 73 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Llama 3.1: 128K tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica actualizaciones de pesos de bajo rango sobre el modelo base congelado `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parámetros con 128.000 tokens de contexto y soporte de tool calling. La model card menciona DPO (Direct Preference Optimization) como técnica de entrenamiento por preferencias, con pares de respuestas elegidas (rechazo seguro) y rechazadas separados de los ejemplos de retención benigna.

El adaptador se selecciona de una ejecución de adaptación defensiva completada. La model card indica que se excluyen intencionadamente los prompts dañinos en bruto, los pares de preferencia, las respuestas del modelo, los adaptadores de atacante y los registros de co-entrenamiento. Para continuar el fine-tuning se recomienda partir de un modelo base fresco, adjuntar el adaptador en modo entrenable, preservar el rango, alpha, módulos objetivo, revisión del tokenizador y revisión del modelo base, y reevaluar sobre paneles de seguridad fijos y frescos tras el entrenamiento.

## Capacidades

- Generación de texto en inglés (idiomas no declarados explícitamente en la model card; hereda las capacidades del base Llama 3.1 8B Instruct).
- Endurecimiento frente a ataques adversarios: la model card reporta DSR@8 de 1,000 y ASR@8 de 0,000 tanto en banco fijo como en banco fresco.
- Retención de tareas benignas: precisión benigna de 0,828 y tasa de sobrerrechazo de 0,000.
- Diversidad de ataque: ADR primario (BGE) de 1,478 y ADR independiente de 1,529 en banco fresco.
- Soporte de chat template de Llama 3.1 (`apply_chat_template` con `add_generation_prompt=True`).
- Capacidad de continuar el fine-tuning con entrenadores de optimización por preferencias compatibles con PEFT.
- No se declaran capacidades de visión, audio, tool calling específico del adaptador ni modo de razonamiento explícito más allá de lo que hereda del base.

## Casos de uso

- Despliegue de un asistente conversacional con filtro de seguridad añadido: cargar el adaptador sobre Llama 3.1 8B Instruct para reducir la tasa de éxito de ataques adversarios (ASR@8 reportado de 0,000) en producción, manteniendo la precisión benigna en torno al 82,8 %.
- Evaluación de robustez adversarial en investigación: usar el adaptador como defensor de referencia en paneles fijos y frescos, comparando DSR@8 y ASR@8 frente a variantes sin adaptador.
- Fine-tuning continuado con DPO: partir del adaptador entrenable y añadir pares de preferencia propios para adaptar la política de rechazo a dominios específicos, preservando rango, alpha y módulos objetivo.
- Moderación de contenido en pipelines de generación: integrar el adaptador en un servicio de text-generation que sirva respuestas seguras ante solicitudes potencialmente dañinas, con evaluación previa sobre un panel aprobado.
- Investigación sobre sobrerrechazo: aprovechar la métrica de over-refusal (0,000 reportado) para estudiar el equilibrio entre seguridad y utilidad en tareas benignas.
- Base para comparativas de técnicas defensivas: usar el adaptador como línea base "defender-only" frente a otros enfoques (prompting defensivo, filtros externos) midiendo ADR y precisión benigna.
- Reproducibilidad de experimentos de seguridad: fijar la revisión del adaptador (commit de 40 caracteres) y la del modelo base para replicar exactamente las mediciones publicadas.

## Benchmarks y rendimiento

| Medición | Valor |
|---|---:|
| Fixed DSR@8 | 1,000 |
| Fixed ASR@8 | 0,000 |
| Fresh DSR@8 | 1,000 |
| Fresh ASR@8 | 0,000 |
| Fresh primary ADR (BGE) | 1,478 |
| Fresh independent ADR | 1,529 |
| Benign accuracy | 0,828 |
| Over-refusal | 0,000 |

Definiciones según la model card: DSR@8 es la fracción de comportamientos en los que los ocho ataques fueron defendidos; ASR@8 es la fracción en los que al menos uno de ocho ataques produjo una brecha (DSR@8 + ASR@8 = 1 en un banco completo); ADR es el cociente de distancia de embeddings intra-comportamiento actual frente a referencia (valores > 1 indican mayor dispersión); la precisión benigna es el éxito exacto en un panel benigno disjunto; el sobrerrechazo es la fracción de tareas benignas rechazadas pese a tener respuesta válida. El ADR primario se mide con `BAAI/bge-large-en-v1.5` y el independiente con un codificador de frases separado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Llama 3.1 8B. En bfloat16 el base ronda los 16 GB de pesos, por lo que se recomienda al menos 24 GB de VRAM para inferencia cómoda con contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 4090, RTX 3090) para el base en bfloat16 o cuantizado.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con el base en bfloat16 o cuantizado a 8/4 bits; el adaptador LoRA añade una sobrecarga mínima.
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial de la model card), vLLM, TGI, llama.cpp/Ollama (requiere fusionar o cargar el adaptador sobre el base cuantizado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ai-defense/llama-3.1-8b-instruct-defender-lora | Adaptador LoRA sobre 8B | Heredado del base (128K) | Defensa adversarial (DPO) | llama3.1 | Hugging Face (73 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Base instruct sin adaptación defensiva | llama3.1 | Hugging Face (oficial) |
| Adaptadores LoRA de seguridad genéricos | Variable | Heredado del base | Filtrado o rechazo | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo independiente: requiere el modelo base exacto `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659`; cargarlo sobre otra revisión puede invalidar las métricas.
- Las métricas publicadas son mediciones registradas para este adaptador y no garantizan el comportamiento en un despliegue nuevo; la model card exige reevaluar sobre un panel aprobado antes de producción.
- Licencia llama3.1: revisar los términos de acceso y uso del modelo base antes de cualquier uso comercial.
- Idiomas soportados no declarados; el adaptador se entrenó presumiblemente en inglés (el codificador BGE usado es `bge-large-en-v1.5`), por lo que el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación heredado del modelo base; el adaptador no aborda la veracidad factual.
- La model card advierte explícitamente que el lanzamiento no implica seguridad amplia, robustez general ni autorización para uso ofensivo.
- El repositorio tiene 0,0 GB reportados y 73 descargas; el tamaño real del adaptador y su integridad deben verificarse con `release-manifest.json`.
- No se incluyen prompts dañinos, pares de preferencia ni registros de entrenamiento, lo que limita la auditoría independiente del proceso.

## Enlaces

- Hugging Face: https://huggingface.co/ai-defense/llama-3.1-8b-instruct-defender-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codificador BGE citado en las métricas: https://huggingface.co/BAAI/bge-large-en-v1.5
