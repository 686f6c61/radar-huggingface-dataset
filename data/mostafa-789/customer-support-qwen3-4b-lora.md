# Mostafa-789/customer-support-qwen3-4b-lora

## Resumen

El modelo `Mostafa-789/customer-support-qwen3-4b-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen3-4B de Alibaba Cloud, especializado en la generacion de respuestas de atencion al cliente en ingles. Lo desarrolla el usuario Mostafa-789 como proyecto de demostracion y aprendizaje, y su proposito es responder a consultas habituales de soporte (pedidos, cancelaciones, reembolsos, pagos, cuentas, envios y opiniones) con un estilo breve, educado y propio de un agente de soporte.

El adaptador se entreno con QLoRA (cuantizacion 4-bit NF4 del modelo base) mediante el `SFTTrainer` de TRL sobre el dataset Bitext Customer Support LLM Chatbot Training Dataset. El repositorio contiene unicamente el adaptador (unos 130 MB), no los pesos completos, que deben cargarse por separado desde Qwen/Qwen3-4B. El entrenamiento se realizo en una GPU T4 de 16 GB de Google Colab en aproximadamente 36 minutos, lo que lo convierte en un ejemplo reproducible de ajuste fino de un modelo de 4B en hardware de consumo.

La relevancia de esta ficha es acotada: se trata de un adaptador de demostracion, no de un modelo listo para produccion. El propio autor advierte que no debe usarse en produccion sin recuperacion sobre datos reales de la empresa y sin supervision humana. Es util como referencia tecnica para entender el flujo QLoRA + TRL sobre Qwen3 y para evaluar el comportamiento de un modelo de 4B ajustado a un dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-4B) |
| Parametros totales | 33.030.144 parametros entrenables en el adaptador (0,81 % del modelo base); el modelo base Qwen3-4B tiene 4.000 millones de parametros aproximadamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de longitud maxima de secuencia durante el entrenamiento; la ventana nativa del modelo base Qwen3-4B no se especifica en la informacion disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion y computo en fp16 para el entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B, un transformer decoder-only de la familia Qwen3. El ajuste fino utiliza QLoRA: el modelo base se carga en 4 bits con cuantizacion NF4 y doble cuantizacion, con computo en fp16, y se entrenan modulos LoRA de rango 16 y alpha 32 con dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Esto da un total de 33.030.144 parametros entrenables, un 0,81 % del modelo.

El entrenamiento se realizo con el `SFTTrainer` de TRL sobre el dataset Bitext Customer Support LLM Chatbot Training Dataset, limpiado y dividido en 80/10/10. Se usaron 8.000 muestras de las 19.276 disponibles, con 1 epoca y 500 pasos, tamano de lote efectivo 16, tasa de aprendizaje 2e-4 con schedule coseno y optimizador `paged_adamw_8bit`. La longitud maxima de secuencia fue de 512 tokens y el entrenamiento completo se ejecuto en una T4 de 16 GB en unos 36 minutos. La perdida de validacion final fue de 0,4488 y la precision de token en validacion del 86,76 %. No se menciona el uso de RLHF ni DPO; el ajuste es exclusivamente supervisado (SFT).

## Capacidades

- Generacion de texto conversacional en ingles orientada a atencion al cliente.
- Respuestas breves y educadas con estilo de agente de soporte, con una unica pregunta de seguimiento enfocada.
- Cobertura de intenciones habituales: pedidos, cancelaciones, reembolsos, pagos, cuentas, envios y opiniones.
- Soporte del template de chat de Qwen3 con `enable_thinking=False`, es decir, modo sin etiquetas think.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documenta vision, audio ni otras modalidades.

## Casos de uso

- Prototipo de chatbot de soporte para intenciones comunes: el adaptador responde a consultas de pedidos, cancelaciones y reembolsos con un tono adecuado, lo que permite validar el flujo de extremo a extremo antes de invertir en datos propios.
- Demostracion de ajuste fino QLoRA en hardware de consumo: sirve como referencia reproducible para entrenar un adaptador sobre un modelo de 4B en una T4 de 16 GB en menos de una hora.
- Base para un sistema con recuperacion (RAG): el adaptador puede combinarse con una capa de recuperacion sobre documentacion real de la empresa para mitigar la invencion de politicas, horas de atencion o plazos de reembolso.
- Generacion de respuestas plantilla para revision humana: dado que reproduce plantillas del dataset, puede usarse para proponer borradores que un agente humano revise y complete.
- Clasificacion y enrutado de consultas de soporte: las respuestas cortas y enfocadas permiten usar el modelo como primer paso para identificar la intencion del usuario antes de derivar a un flujo especifico.
- Evaluacion comparativa de estrategias de ajuste: el adaptador y sus metricas ROUGE permiten estudiar como el ajuste SFT cambia el estilo de respuesta frente al modelo base, aunque el propio autor advierte que ROUGE no mide calidad.
- Educacion y experimentacion: util en cursos o talleres sobre PEFT, TRL y cuantizacion 4-bit con modelos Qwen.

## Benchmarks y rendimiento

El autor publica una evaluacion ROUGE sobre 32 preguntas de test reservadas con decodificacion greedy:

| Metrica | Modelo base | Modelo ajustado |
|---|---:|---:|
| ROUGE-1 | 0,3730 | 0,2214 |
| ROUGE-2 | 0,1187 | 0,0727 |
| ROUGE-L | 0,2269 | 0,1710 |

El propio autor advierte que estas puntuaciones no miden la calidad de la respuesta: el modelo ajustado genera respuestas mucho mas cortas (unas 105 palabras de media) que las referencias del dataset, mientras que el modelo base produce respuestas largas en formato de lista, y ROUGE premia la coincidencia de palabras con referencias largas. El conjunto de evaluacion es pequeno y no se realizo valoracion humana ni por LLM. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base en 4-bit NF4 y el adaptador cargado, el conjunto cabe en una GPU de 16 GB; el entrenamiento se realizo en una T4 de 16 GB.
- GPU recomendadas: T4 (16 GB) es suficiente para el flujo QLoRA documentado; para inferencia en fp16 del modelo base de 4B se recomienda al menos 16 GB de VRAM, y para mayor comodidad A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo, RTX 4080 o RTX 4090) usando cuantizacion 4-bit; en tarjetas de 8 GB no se documenta.
- Opciones de despliegue: la model card muestra el uso con `transformers` + `peft` + `bitsandbytes`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| customer-support-qwen3-4b-lora (este) | 33 M entrenables sobre Qwen3-4B | 512 tokens de entrenamiento | Adaptador LoRA de soporte al cliente en ingles | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | ~4.000 M | No disponible en la informacion | Modelo generalista multilingue | No disponible en la informacion | Hugging Face |
| Adaptadores de soporte al cliente sobre otros modelos base | No disponible | No disponible | Ajuste SFT de dominio | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: las respuestas en otros idiomas no son fiables.
- Entrenado con ejemplos de un solo turno, por lo que la calidad puede degradarse en conversaciones largas; se recomienda limitar el historial a los ultimos mensajes.
- Entrenado solo con datos de estilo soporte, por lo que puede responder a preguntas no relacionadas en lugar de rechazarlas.
- No conoce las politicas de ninguna empresa y puede inventar detalles como horarios de atencion o plazos de reembolso.
- Puede solicitar informacion sensible como PINs de cuenta; no debe usarse en flujos de seguridad.
- Las respuestas del dataset son plantillas genericas y el modelo las reproduce, incluyendo marcadores como `{{Order Number}}` que la aplicacion debe rellenar.
- No apto para produccion sin recuperacion sobre datos reales de la empresa y sin supervision humana, segun el propio autor.
- Las metricas ROUGE publicadas favorecen al modelo base y no miden calidad; no hay evaluacion humana ni por LLM.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Mostafa-789/customer-support-qwen3-4b-lora
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset Bitext Customer Support LLM Chatbot Training Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
