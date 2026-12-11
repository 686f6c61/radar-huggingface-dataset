# ego-ai/Gemma-4-31B-Persona-Voice

## Resumen

Gemma-4-31B-Persona-Voice es un ajuste fino (finetune) del modelo google/gemma-4-31B-it, desarrollado por ego-ai, orientado a conversación de voz humana en tiempo real (speech-to-speech) y a agentes telefónicos. El modelo hereda la arquitectura multimodal image-text-to-text de la familia Gemma 4 y se distribuye con 31.273.088.876 parámetros en pesos BF16 safetensors (62,6 GB en disco), pensado para servirse con vLLM en FP8 y para integrarse en la pila open-cascade del mismo autor.

El problema que aborda es la sustitución local de soluciones propietarias de voz conversacional tipo GPT-Live: el autor reporta una comparación ciega de 31 llamadas en la que el modelo gana 17 a 9 frente a GPT-Live, con una tasa de victoria del 72 % según un juez automático y del 68 % frente al Gemma 4 31B base. El modelo está afinado con el modo de razonamiento desactivado (thinking off) y una temperatura recomendada de 0,9, lo que lo orienta a respuestas habladas naturales y de baja latencia más que a tareas de razonamiento profundo.

Es relevante porque combina un modelo base multimodal de 31B con una licencia Apache-2.0 y un stack de despliegue reproducible (vLLM, GGUF, MLX, W4A16) que cubre desde GPUs de 80 GB hasta Macs con Apple Silicon, algo poco habitual en el segmento de agentes de voz. La información disponible está en inglés y el modelo declara soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Gemma 4), ajuste fino para voz conversacional |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en la configuración vLLM recomendada (max-model-len 16384); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 (referencia), FP8 en carga vLLM, W4A16 (repo aparte), GGUF Q4_K_M e IQ4_XS, MLX 4-bit y 6-bit |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF, MLX y W4A16 en repos separados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer multimodal de tipo image-text-to-text de 31,27 mil millones de parámetros. El ajuste fino de ego-ai está especializado en conversación de voz: la model card lo describe como un modelo speech-to-speech humanlike, integrado en la pila open-cascade, que combina el modelo de lenguaje con voz local (TTS) para completar llamadas telefónicas de extremo a extremo. El pipeline declarado en Hugging Face es text-generation, con etiquetas de voice-agent, phone-call y livekit, lo que sugiere que el modelo actúa como cerebro de diálogo dentro de un agente de voz orquestado.

No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; la información proporcionada no los incluye. Sí se indica que el modelo fue afinado con el modo de razonamiento desactivado (enable_thinking: false) y que la temperatura de referencia es 0,9. Los pesos BF16 publicados se presentan como build de referencia para el resto de cuantizaciones: el GGUF BF16 en llama.cpp coincide con BF16 en vLLM en el 98,9 % de los siguientes tokens top-1 sobre 32 prompts de llamada y 90 posiciones, lo que da una medida concreta de la fidelidad de la conversión.

## Capacidades

- Generación de texto conversacional orientada a diálogo hablado multi-turno, con respuestas naturales y de baja latencia.
- Conversación de voz speech-to-speech cuando se integra con la pila open-cascade y un motor TTS local.
- Gestión de llamadas telefónicas como agente de voz (etiquetas phone-call, livekit), con integración en LiveKit.
- Capacidad multimodal heredada del modelo base image-text-to-text (procesamiento de imagen y texto), aunque el ajuste está centrado en voz.
- Servido compatible con la API OpenAI de vLLM (nombre de modelo `call`), lo que facilita el tool calling y la integración en pipelines existentes.
- Soporte de prefix caching en vLLM para acelerar conversaciones con contexto repetido.
- Modo de razonamiento desactivable mediante chat template (enable_thinking), aunque el ajuste se realizó con thinking off.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Agentes telefónicos de atención al cliente: el modelo puede mantener conversaciones multi-turno por voz con una ventana de 16.384 tokens y responder con una mediana de 1,83 s entre turnos en una GPU de 80 GB, suficiente para diálogos fluidos en un centro de contacto.
- Recepcionista virtual para reservas y citas: integrado con LiveKit y open-cascade, gestiona llamadas entrantes, identifica la intención del interlocutor y agenda o deriva la llamada, con un stack completamente local que evita enviar audio a terceros.
- Sustitución de soluciones propietarias de voz en tiempo real: el autor reporta una comparación ciega favorable frente a GPT-Live (17 a 9 en 31 llamadas), por lo que encaja en empresas que quieren una alternativa Apache-2.0 sin dependencia de API externa.
- Pruebas de concepto y demos de voz en navegador: la página de prueba del autor permite interactuar con el modelo directamente, útil para evaluar la calidad conversacional antes de desplegar infraestructura propia.
- Investigación en interacción humano-máquina: al publicarse los pesos BF16 de referencia y las variantes GGUF, MLX y W4A16, sirve para estudiar el efecto de la cuantización en la calidad del diálogo hablado con métricas reproducibles (coincidencia top-1 del 98,9 %).
- Despliegue en hardware de consumo: con la variante W4A16 o los GGUF Q4_K_M/IQ4_XS, o las versiones MLX 4-bit/6-bit, se puede ejecutar en GPUs de 24 GB o en Macs con Apple Silicon para prototipos y uso personal.
- Evaluación comparativa de modelos de voz: la metodología de llamadas ciegas con juez automático descrita en la model card puede replicarse para comparar este modelo con alternativas en un dominio concreto.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Comparación ciega frente a GPT-Live | 17 victorias frente a 9 (31 llamadas) | Estudio del autor |
| Tasa de victoria con juez automático frente a GPT-Live | 72 % | Estudio del autor |
| Tasa de victoria con juez automático frente a Gemma 4 31B base | 68 % | Estudio del autor |
| Mediana de hueco de respuesta en GPU de 80 GB | 1,83 s | Llamada de 13 minutos, 82 de 82 turnos respondidos |
| Mediana de hueco de respuesta en GPU de 48 GB | 2,17 s | Llamada de 3 minutos, 15 de 15 turnos respondidos |
| Coincidencia top-1 GGUF BF16 vs vLLM BF16 | 98,9 % | 32 prompts de llamada, 90 posiciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden del estudio del propio autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- Pesos BF16 completos: 62,6 GB en disco; cuantizados a FP8 en carga con vLLM ocupan 30,6 GiB.
- GPU de 80 GB (A100, H100): stack completo de llamada local (modelo más voz local) con pico de 71,2 GiB y mediana de respuesta de 1,83 s; se puede servir BF16 sin cuantizar en tarjetas de 80 GB o más.
- GPU de 48 GB (A40, A6000, L40S): stack completo con pico de 44,3 GiB y mediana de respuesta de 2,17 s; en tarjetas Ampere conviene fijar MAX_LEN=2000.
- GPU de 24 GB: usar la variante W4A16 para vLLM o los GGUF Q4_K_M/IQ4_XS del repo principal.
- Apple Silicon: usar las variantes MLX 4-bit o 6-bit.
- Opciones de despliegue: vLLM 0.31.0 (API compatible con OpenAI, nombre `call`, temperatura 0,9, thinking off, max-model-len 16384, prefix caching), open-cascade (un solo comando con FP8 automático), llama.cpp para GGUF y MLX en Mac.
- Ajuste de KV cache: añadir --kv-cache-dtype fp8 en tarjetas Ada, Hopper o Blackwell (RTX 4090, L40S, H100, RTX PRO 6000); omitirlo en Ampere (A100, A40, A6000).
- Throughput: no disponible; solo se publican latencias medianas de respuesta por turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice | 31,27B | 16.384 tokens (config. vLLM) | Voz conversacional speech-to-speech | Apache-2.0 | Pesos en HF (BF16, GGUF, MLX, W4A16) |
| google/gemma-4-31B-it (base) | 31B | no disponible | Multimodal image-text-to-text general | Apache-2.0 | Pesos en HF |
| GPT-Live | no disponible | no disponible | Voz conversacional propietaria | Propietaria | Solo API |
| Gemma-4-31B-Persona-Voice-W4A16 | 31B (cuantizado 4-bit) | no disponible | Misma especialización, para 24 GB | Apache-2.0 | Pesos en HF |

La comparación con GPT-Live se basa en el estudio ciego del autor (17 a 9), no en benchmarks públicos. Para el resto de alternativas de voz open source de tamaño comparable no hay datos en la información disponible.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Está afinado con el modo de razonamiento desactivado; activar thinking puede degradar la calidad del diálogo para el que fue entrenado.
- Riesgo de alucinación inherente a un modelo generativo de 31B, especialmente crítico en un agente telefónico que pueda dar información factual a un interlocutor.
- Las cifras de comparación con GPT-Live y con el modelo base proceden del autor y no han sido verificadas de forma independiente; deben tratarse como indicativas.
- La voz TTS por defecto de open-cascade (Breeze) es de investigación y no comercial; para uso comercial hay que seleccionar una voz Apache-2.0 como `aiden`.
- La página de prueba del autor registra y conserva las llamadas (audio, palabras y tiempos); conviene revisar las condiciones antes de usarla con datos sensibles.
- El despliegue en GPUs Ampere requiere limitar la longitud de contexto (MAX_LEN=2000) para ajustarse a 48 GB, lo que reduce la ventana útil en conversaciones largas.
- No se dispone de información sobre sesgos específicos del ajuste fino; los sesgos del modelo base Gemma 4 no se detallan en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Model card principal (GGUF): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Variante W4A16: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-W4A16
- Variante MLX 4-bit: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-4bit
- Variante MLX 6-bit: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-mlx-6bit
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
