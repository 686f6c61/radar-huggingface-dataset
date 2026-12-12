# doughmi-ilyas/qwen2.5-1.5b-customer-support-qlora

## Resumen

El modelo `qwen2.5-1.5b-customer-support-qlora` es un adaptador LoRA entrenado con QLoRA sobre el modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario doughmi-ilyas en Hugging Face. Su proposito es actuar como asistente de atencion al cliente para una tienda de comercio electronico, respondiendo consultas sobre pedidos, pagos, reembolsos, entregas y gestion de cuentas en ingles. No es un modelo completo, sino un conjunto de pesos de adaptador (18,5 millones de parametros entrenables, un 1,18 % del total del modelo base) que debe cargarse junto con Qwen2.5-1.5B-Instruct.

El modelo base Qwen2.5-1.5B-Instruct es un transformer decoder-only denso de 1,56 mil millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (hasta 131.072 con configuracion adecuada). Este adaptador se entrena con el dataset Bitext Customer Support, que contiene 26.872 filas originales reducidas a 24.274 tras limpieza y deduplicacion, distribuidas en 11 categorias y 27 intenciones.

La relevancia de esta ficha es doble: por un lado, demuestra un flujo de trabajo de fine-tuning eficiente (QLoRA 4-bit sobre una sola RTX 4090 en 2 horas y 28 minutos); por otro, sirve como ejemplo de los riesgos de sobreajuste en datasets altamente plantillados, ya que la perdida de validacion minima se alcanza en la epoca 3 y el checkpoint publicado corresponde a ese punto, no al final del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre base cuantizada en 4 bits |
| Parametros totales | 1,56 mil millones (modelo base); 18,5 millones entrenables en el adaptador (1,18 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens durante entrenamiento; el modelo base soporta hasta 32.768 tokens nativos |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes) durante entrenamiento; el adaptador puede aplicarse sobre base bf16/fp16 |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El adaptador LoRA tiene rango 16, alpha 32, dropout 0,05 y se aplica a las proyecciones q, k, v, o, gate, up y down. Durante el entrenamiento, la base se mantiene congelada en 4 bits NF4 con doble cuantizacion y calculo en bf16, mientras que los adaptadores se entrenan en bf16 con checkpointing de gradientes. El optimizador es paged AdamW de 8 bits.

El entrenamiento consistio en SFT (supervised fine-tuning) sobre el dataset Bitext Customer Support, con la perdida calculada unicamente sobre los tokens del asistente (system prompt y mensaje de usuario enmascarados). Se usaron 10 epocas con batch efectivo de 16 (8 x 2 de acumulacion), tasa de aprendizaje 2e-4 con schedule cosine y 3 % de warmup, longitud maxima de secuencia de 512 tokens y 12.140 pasos totales. Todo el entrenamiento se ejecuto en una unica NVIDIA RTX 4090 de 24 GB, con un pico de memoria de 9,6 GB y un tiempo total de 2 horas y 28 minutos. El checkpoint publicado corresponde al paso 3.600 (epoca 3), donde la perdida de validacion alcanzo su minimo de 0,603.

## Capacidades

- Generacion de texto conversacional en ingles orientada a atencion al cliente de comercio electronico.
- Responde sobre pedidos, pagos, reembolsos, entregas y gestion de cuentas siguiendo un estilo educado y paso a paso.
- Soporta el formato de chat de Qwen (system + user + assistant) mediante `apply_chat_template`.
- Genera respuestas con marcadores de posicion (`{{Order Number}}`, `{{Customer Support Phone Number}}`, etc.) que un sistema en produccion debe rellenar con datos reales.
- Hereda las capacidades generales del modelo base Qwen2.5-1.5B-Instruct (generacion de texto, razonamiento basico, codigo y matematicas elementales), aunque el adaptador las especializa hacia el dominio de soporte.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la model card del adaptador.

## Casos de uso

- Atencion al cliente automatizada en comercio electronico: el adaptador responde consultas frecuentes sobre pedidos, devoluciones y pagos en ingles, con un tono educado y estructura paso a paso, adecuado para un primer nivel de soporte o un chatbot de FAQ.
- Clasificacion y enrutado de tickets: dado que el dataset de entrenamiento cubre 11 categorias y 27 intenciones, el modelo puede emplearse para identificar la intencion de un mensaje y derivarlo al equipo correspondiente.
- Generacion de borradores de respuesta para agentes humanos: el modelo produce respuestas plantilladas con marcadores que el agente completa con datos del cliente, reduciendo el tiempo de redaccion.
- Prototipado rapido de asistentes verticales: al ser un adaptador LoRA de 18,5 millones de parametros sobre una base de 1,5B, se puede desplegar en una unica GPU consumer para validar un producto de soporte antes de invertir en modelos mayores.
- Educacion y demostracion de QLoRA: el repositorio incluye notebooks, curvas de perdida y comparativa LoRA vs QLoRA, lo que lo convierte en un ejemplo didactico para quienes aprenden fine-tuning eficiente.
- Despliegue con vLLM como API compatible con OpenAI: la model card documenta `vllm serve` con `--enable-lora`, lo que permite servir el adaptador junto al modelo base en un endpoint estandar.
- Experimentacion con datos sinteticos o aumentados: el adaptador sirve como punto de partida para generar respuestas de soporte que luego se revisan y amplian.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son la perdida de validacion sobre el conjunto de validacion limpio de Bitext Customer Support (500 conversaciones):

| Metrica | Valor | Conjunto |
|---|---|---|
| Perdida de validacion (mejor checkpoint, paso 3.600) | 0,603 | Bitext Customer Support (500 conversaciones de validacion) |
| Perdida de entrenamiento en epoca 3 | 0,539 | Conjunto de entrenamiento |
| Perdida de validacion en epoca 1 | 0,670 | Conjunto de validacion |
| Perdida de validacion en epoca 10 | 1,179 | Conjunto de validacion |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card no incluye comparacion numerica con otros modelos en tareas de soporte al cliente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con base en 4 bits NF4 y adaptador en bf16; aproximadamente 3-4 GB con base en bf16/fp16.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4 GB de VRAM para la version 4-bit; una RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: vLLM con `--enable-lora` (documentado en la model card), transformers + PEFT + bitsandbytes, y en general cualquier runtime que soporte adaptadores PEFT sobre Qwen2.5. No se documenta soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento uso 9,6 GB de pico en una RTX 4090, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-customer-support-qlora | 1,56B base + 18,5M adaptador | 512 (entrenamiento); 32.768 nativo del base | Adaptador QLoRA 4-bit para soporte al cliente | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| qwen2.5-1.5b-customer-support-lora | 1,56B base + adaptador | 512 (entrenamiento) | Adaptador LoRA bf16, mismo dataset e hiperparametros | Apache 2.0 | Hugging Face (modelo hermano del autor) |
| Qwen2.5-1.5B-Instruct | 1,56B | 32.768 nativo | Modelo base generalista sin especializar | Apache 2.0 | Hugging Face (oficial de Qwen) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparativa LoRA vs QLoRA del autor se limita a tiempo de entrenamiento (1 h 39 min vs 2 h 28 min) y memoria pico (10,3 GB vs 9,6 GB).

## Limitaciones y advertencias

- Sobreajuste documentado: la perdida de validacion minima se alcanza en la epoca 3 y aumenta hasta 1,179 en la epoca 10, mientras la de entrenamiento baja a 0,137. El checkpoint publicado es el de la epoca 3, pero el modelo sigue mostrando una tendencia clara a memorizar las respuestas plantilladas del dataset Bitext.
- Dominio muy restringido: entrenado exclusivamente para soporte de comercio electronico en ingles; su rendimiento fuera de ese dominio sera el del modelo base, no el del adaptador.
- Idioma: solo se declara ingles; no se garantiza un comportamiento adecuado en castellano ni en otros idiomas.
- Marcadores de posicion: las respuestas contienen literales como `{{Order Number}}` que un sistema en produccion debe sustituir; si no se rellenan, la respuesta queda incompleta.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar politicas, plazos o procedimientos de la empresa que no esten en los datos de entrenamiento.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el dataset Bitext es de dominio publico y puede reflejar sesgos de sus creadores.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar tambien la licencia del modelo base Qwen2.5-1.5B-Instruct (Apache 2.0).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Contexto de entrenamiento limitado a 512 tokens: conversaciones mas largas pueden degradar la calidad de las respuestas aunque el modelo base soporte ventanas mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doughmi-ilyas/qwen2.5-1.5b-customer-support-qlora
- Modelo hermano LoRA: https://huggingface.co/doughmi-ilyas/qwen2.5-1.5b-customer-support-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Repositorio de codigo y notebooks: https://github.com/doughmi-ilyas/llm-customer-support-chatbot
