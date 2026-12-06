# madebywest/HorizonAI-230M-GGUF

## Resumen

HorizonAI-230M-GGUF es un ajuste fino (fine-tuning) del modelo LFM2.5-230M de Liquid AI, publicado por el desarrollador independiente Dylan Succi (madebywest). Se distribuye exclusivamente en formato GGUF cuantizado a Q4_0 y está diseñado para su uso en dispositivos locales mediante llama.cpp. El modelo está orientado a asistentes conversacionales de viajes con generación aumentada por recuperación (RAG), con la particularidad de que respeta estrictamente el prompt de sistema: solo enlaza recursos proporcionados, no realiza reservas y basa sus respuestas en el bloque de conocimiento inyectado.

El modelo base, LFM2.5-230M, es un transformer de 229,7 millones de parámetros con una ventana de contexto no especificada en la información disponible. Este ajuste añade un comportamiento específico de aplicación (app-tuned) que prioriza la fidelidad al contexto inyectado y la coherencia multilingüe en diez idiomas, aunque la model card solo lista seis idiomas en el campo `language` (italiano, inglés, español, francés, alemán y portugués) mientras que los tags incluyen además japonés, chino, coreano y árabe.

Su relevancia radica en que demuestra la viabilidad de adaptar modelos de menos de 250 millones de parámetros a tareas concretas de producción con RAG en entornos con recursos limitados, manteniendo un tamaño de repositorio de solo 0,8 GB. Es un caso práctico de especialización de un modelo pequeño para un dominio vertical (asistente de viajes) con despliegue en dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM2.5-230M de Liquid AI) |
| Parámetros totales | 229.693.184 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_0 (único publicado) |
| Idiomas soportados | it, en, es, fr, de, pt (campo `language`); tags añaden ja, zh, ko, ar |
| Licencia | LFM Open License v1.0 (`lfm-open-1.0`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM2.5-230M de Liquid AI, un transformer de 229,7 millones de parámetros. El checkpoint publicado parte de los pesos QAD (quantization-aware distillation) en FP32 del modelo base y se ha cuantizado a Q4_0 para su distribución en GGUF. No se dispone de información sobre el número de tokens de entrenamiento del ajuste fino, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El ajuste fino se ha orientado a un comportamiento de aplicación concreto: seguir el prompt de sistema, limitar los enlaces a los proporcionados, evitar acciones de reserva y fundamentar las respuestas en un bloque de conocimiento inyectado de aproximadamente 2000 caracteres que se intercambia según el tema. La model card recomienda parámetros de muestreo conservadores (`--temp 0.1`, `--top-k 50`, `--repeat-penalty 1.05`) y el uso del modo conversación de llama.cpp. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en modo multi-turno mediante llama.cpp con `--conversation`.
- Seguimiento estricto del prompt de sistema: restricción a enlaces proporcionados y ausencia de acciones transaccionales (no reservas).
- Respuestas fundamentadas en conocimiento inyectado (RAG) con bloques de contexto de unos 2000 caracteres.
- Soporte multilingüe declarado en diez idiomas (seis en el campo `language`, cuatro adicionales en tags).
- Orientación específica a dominio de viajes (travel-assistant).
- Compatibilidad con endpoints (`endpoints_compatible` según tags).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de viajes en dispositivo: el modelo gestiona conversaciones multi-turno sobre destinos, transporte y alojamiento, restringiendo los enlaces a los proporcionados en el prompt de sistema, lo que encaja en aplicaciones móviles o de escritorio sin conexión.
- RAG de guías turísticas: inyectando un bloque de conocimiento de unos 2000 caracteres por tema en el mensaje de sistema, el modelo responde fundamentado en esa información, adecuado para bases de conocimiento cambiantes sin reentrenamiento.
- Chatbot de atención al cliente para agencias: el modelo evita realizar reservas o compromisos transaccionales, lo que reduce el riesgo operativo en un primer nivel de atención.
- Asistente multilingüe de bajo coste: con soporte declarado para diez idiomas, puede atender usuarios en italiano, inglés, español, francés, alemán, portugués y, según tags, japonés, chino, coreano y árabe en un único despliegue de 0,8 GB.
- Prototipado rápido de asistentes verticales: al ser un GGUF de 230M parámetros, permite iterar sobre prompts de sistema y bloques RAG en portátiles sin GPU dedicada mediante llama.cpp.
- Despliegue en entornos con recursos limitados: su tamaño lo hace apto para dispositivos de borde, Raspberry Pi o contenedores pequeños donde no caben modelos de mayor escala.
- Evaluación de fidelidad a instrucciones: útil como referencia para comparar el comportamiento de modelos pequeños en tareas de grounding y restricción de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en Q4_0 para los pesos, más overhead de contexto y KV cache; el repositorio completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-cli`), y por compatibilidad de formato GGUF también otros runners basados en llama.cpp como Ollama o servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| HorizonAI-230M-GGUF | 229,7M | No disponible | GGUF Q4_0 | LFM Open v1.0 | Asistente de viajes con RAG |
| LiquidAI/LFM2.5-230M-GGUF (base) | 229,7M | No disponible | GGUF | LFM Open v1.0 | Modelo generalista |
| Otros modelos de ~200-300M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio concreto (asistente de viajes con RAG); su comportamiento fuera de ese contexto puede degradarse.
- No se documentan evaluaciones de sesgo, toxicidad o alucinación; al ser un modelo de 230M parámetros, el riesgo de alucinación en conocimiento no inyectado es elevado.
- La longitud de contexto no está especificada, lo que limita la planificación de despliegues con bloques RAG grandes o conversaciones largas.
- Discrepancia entre los idiomas del campo `language` (seis) y los tags (diez): el soporte real de japonés, chino, coreano y árabe no está verificado.
- La licencia LFM Open v1.0 es de tipo "other"; deben revisarse sus términos antes de uso comercial, ya que puede imponer restricciones adicionales.
- Solo se publica cuantización Q4_0, lo que introduce pérdida de precisión respecto a los pesos FP32 originales del modelo base.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines automatizados complejos.
- El modelo está diseñado para no realizar reservas ni acciones transaccionales; no debe usarse como sistema de reserva autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madebywest/HorizonAI-230M-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Sitio del autor: https://madebywest.com
- Licencia LFM Open v1.0: incluida en el repositorio (archivo LICENSE)
