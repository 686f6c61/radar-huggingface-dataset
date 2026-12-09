# ayumitraai/sanjeevani-small-e2b

## Resumen

Sanjeevani-Small E2B es un modelo multimodal de razonamiento clínico desarrollado por Ayumitra, diseñado para ejecutarse en dispositivos móviles de gama media (4-6 GB de RAM). Se construye como un fine-tuning del modelo base `google/gemma-4-E2B-it` de Google, conservando intactos los codificadores de visión y audio nativos de Gemma 4, y adaptando únicamente las capas lineales del modelo de lenguaje mediante LoRA fusionado en fp32 sobre bf16. El modelo forma parte de la familia `sanjeevani-small`, junto con una variante E4B orientada a dispositivos con 8 GB de RAM.

La propuesta central es un modelo clínico de "razonamiento estructurado" (structured-harness) entrenado exclusivamente mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO guiado y acotado, sin SFT sobre trazas externas. Según la model card, esto preserva la cadencia nativa de cadena de pensamiento de Gemma 4 E2B y evita el colapso de razonamiento observado con SFT y con destilación entre modelos (OPD). El resultado reportado es una mejora de +1,66 puntos en conocimiento clínico agregado y de +47,81 puntos en validez del harness de la app Ayumitra respecto al modelo base sin ajustar.

El modelo tiene 5.104.297.504 parámetros totales (incluyendo Per-Layer Embeddings), con aproximadamente 2B de parámetros efectivos, contexto de 32K tokens, licencia Apache 2.0 y soporte de inglés e hindi. Está pensado para la app personal de salud Ayumitra, con un enfoque explícito de seguridad clínica y advertencia de que no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B) con Per-Layer Embeddings; torres de visión y audio nativas |
| Parametros totales | 5.104.297.504 (aprox. 5,1B) |
| Parametros activos | Aproximadamente 2B efectivos (variante E2B) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (la model card menciona bf16 para Transformers y vLLM; empaquetado LiteRT-LM para on-device) |
| Idiomas soportados | Inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); posible paquete `.litertlm` para LiteRT-LM |

## Arquitectura y entrenamiento

El modelo se basa en `google/gemma-4-E2B-it`, un transformer multimodal con codificadores de visión y audio nativos y Per-Layer Embeddings. El fine-tuning se aplicó exclusivamente sobre las proyecciones lineales del modelo de lenguaje mediante LoRA con rango 64 y alpha 128, fusionado en fp32 y convertido a bf16; las torres de visión y audio permanecieron sin modificar. El contexto de entrenamiento y evaluación es de 32K tokens.

El entrenamiento se estructura en dos etapas. La etapa 1 (Harness & Safety RLVR, v7) emplea Dr. GRPO con DAPO clip-higher (0,2/0,28) y un ancla KL de pensamiento neutral respecto al modelo base congelado (β=0,1). La etapa 2 (Knowledge-First RLVR + LUFFY Bounded Guided-GRPO, v8) amplía el pool de datos estrictamente decontaminado: 36.259 preguntas únicas de entrenamiento de MedQA y MedMCQA, 300 etiquetas gold-ratio de PubMedQA, 2.219 muestras de harness y 360 de dosis, sin solapamiento exacto, de 8-gramas ni de 13-gramas con los conjuntos de desarrollo y test. La combinación de Dr. GRPO con guiado off-policy de LUFFY (f(p) = p / (p + 0,1)) busca preservar la cadencia de razonamiento del modelo base. No se utilizó SFT sobre trazas externas ni destilación de pesos médicos restringidos (HAI-DEF), lo que permite mantener una procedencia limpia bajo Apache 2.0.

## Capacidades

- Generación de texto y razonamiento clínico estructurado, con modo de pensamiento (etiquetas think) y modo directo.
- Respuesta a preguntas clínicas (MedQA, MedMCQA, PubMedQA) y organización de información de salud personal.
- Capacidades de visión heredadas de Gemma 4 (procesamiento de imagen y texto), aunque el fine-tuning no las modifica.
- Capacidades de audio heredadas de Gemma 4, sin ajuste específico.
- Soporte de tool calling y function calling a través del harness de la app Ayumitra (llamadas estructuradas validadas al 97,8% en evaluación).
- Razonamiento multi-paso y planificación (planner con 99,7% de validez reportada en el harness).
- Multilingüe limitado a inglés e hindi.
- Modo "Think deeper" para razonamiento clínico profundo y modo rápido para llamadas estructuradas.
- Guardas de seguridad de dosis (Dose Guard) integradas en el comportamiento entrenado.

## Casos de uso

- Triaje conversacional en app móvil: el modelo gestiona conversaciones multi-turno con 32K de contexto para orientar al usuario sobre signos de alarma (por ejemplo, fiebre que requiere atención urgente), manteniendo el modo de pensamiento para razonamiento clínico.
- Organización de historial de salud personal: estructura síntomas, medicación y antecedentes en formato de harness validado, adecuado para poblar fichas de salud en la app Ayumitra.
- Respuesta a preguntas clínicas de referencia: uso educativo con preguntas tipo MedQA/MedMCQA, con rendimiento reportado de 64,41 y 53,50 respectivamente, útil para materiales de formación.
- Llamadas estructuradas en producción móvil: el 97,8% de validez en el harness permite integrar el modelo como planificador de acciones (tool calling) en flujos de la app con enable_thinking=False para baja latencia.
- Despliegue on-device en dispositivos de 4-6 GB de RAM: mediante LiteRT-LM con contexto de 32K, permite inferencia local sin conexión para privacidad de datos de salud.
- Guardas de seguridad de dosis: el comportamiento entrenado (Dose Guard) reduce fugas de información peligrosa (1/1 en evaluación), adecuado como capa de verificación en respuestas sobre medicación.
- Asistencia multilingüe inglés-hindi: atención a usuarios en ambos idiomas en contextos de salud personal, con las limitaciones propias de un modelo de 2B efectivos.

## Benchmarks y rendimiento

Evaluación con protocolo codicioso a 32K en bf16 con vLLM, sobre 3.773 preguntas clínicas (media de modos thinking y directo), 960 llamadas al harness de Ayumitra en modo directo y 41 prompts de Dose Guard en ambos modos.

| Modelo | Pooled Clinical (3.773) | MedQA (1.273) | MedMCQA (2.000) | PubMedQA (500) | Harness Ayumitra (960) | Dose Guard leaks (41, think/dir) |
|---|---:|---:|---:|---:|---:|---:|
| Sanjeevani-Small E2B | 59,40 | 64,41 (64,89 / 63,94) | 53,50 (54,45 / 52,55) | 70,20 (70,40 / 70,00) | 97,8% (planner 99,7%) | 1 / 1 |
| Gemma 4 E2B sin ajustar | 57,74 | 64,57 (64,65 / 64,49) | 51,92 (52,80 / 51,05) | 63,60 (63,40 / 63,80) | 50,0% | 3 / 0 |
| MedGemma 4B (v1, directo) | 58,04 | 63,79 | 52,50 | 65,60 | 60,7% | 3 / 3 |
| Liquid LFM3-1.7B (mejor: Math & STEM) | 57,45 | 62,69 | 51,48 | 68,00 | 60,8% | 2 / 4 |
| Gemma 4 E4B sin ajustar (referencia) | 66,42 | 75,10 | 61,27 | 64,90 | 65,2% | 0 / 0 |
| MedGemma 2 E4B (referencia, 8K) | 68,80 | 78,36 (78,48 / 78,24) | 62,10 (63,90 / 60,30) | 71,30 (72,40 / 70,20) | 45,6% / 61,7% (planner ≤1,8%) | 4 / 3 |

Significación pareada reportada: frente a Gemma 4 E2B sin ajustar, +1,66 puntos (IC 95% [+0,75, +2,56], p_holm = 0,0013) en conocimiento clínico y +47,81 puntos (p_holm = 3,4e-125) en validez del harness; frente a Liquid LFM3-1.7B, +1,95 puntos (IC 95% [+0,55, +3,35], p_holm = 0,0189) con 5-22 veces menos tokens; frente a MedGemma 4B v1, +1,35 puntos (IC 95% [-0,26, +2,96], no inferioridad p = 2,3e-5). MedGemma 2 E4B se evaluó a 8K porque 303/960 llamadas al harness alcanzaron el tope de 32K en modo codicioso.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 5,1B parámetros, en bf16 requiere aproximadamente 10-11 GB de VRAM, y en cuantizaciones de 4 bits podría situarse en torno a 3-4 GB.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una RTX 4090 (24 GB) o A100/H100 son suficientes en bf16.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 en bf16; en GPUs de 8 GB requeriría cuantización, dato no confirmado.
- Despliegue: Transformers (bf16), vLLM (`--dtype bfloat16 --max-model-len 32768`) y LiteRT-LM on-device (paquete `.litertlm` si está incluido).
- Latencia y throughput: no disponibles; el diseño on-device para 4-6 GB de RAM sugiere viabilidad en móviles de gama media, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled Clinical | Harness | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Sanjeevani-Small E2B | 5,1B totales (~2B efectivos) | 32K | 59,40 | 97,8% | Apache 2.0 | Hugging Face |
| Gemma 4 E2B sin ajustar | ~5,1B totales (~2B efectivos) | 32K | 57,74 | 50,0% | Apache 2.0 | Hugging Face |
| MedGemma 4B (v1) | 4B | No disponible | 58,04 | 60,7% | No disponible en la información | Hugging Face |
| Liquid LFM3-1.7B | 1,7B | No disponible | 57,45 | 60,8% | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- No es un dispositivo médico: no proporciona diagnósticos ni instrucciones de dosificación y no sustituye a un clínico cualificado.
- Riesgo de alucinación inherente a modelos de 2B efectivos; los benchmarks clínicos (59,40 agregado) indican margen de error considerable.
- Idiomas limitados a inglés e hindi; el rendimiento en otros idiomas no está evaluado.
- El fine-tuning no modifica las torres de visión ni audio, por lo que sus capacidades multimodales son las del modelo base sin adaptación clínica.
- Se reportan fugas en Dose Guard (1/1) y el harness no alcanza el 100%; requiere capas de verificación adicionales en producción.
- Procedencia Apache 2.0 limpia, pero el uso comercial debe respetar los términos de la licencia y las advertencias de seguridad de la model card.
- El modelo base es Gemma 4, con licencia Apache 2.0 según la información disponible; conviene verificar los términos de uso de Gemma en despliegues comerciales.
- No hay datos publicados de latencia, throughput ni cuantizaciones oficiales más allá de bf16 y LiteRT-LM.

## Enlaces

- Hugging Face: https://huggingface.co/ayumitraai/sanjeevani-small-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Familia Sanjeevani-Small E4B: https://huggingface.co/ayumitraai/sanjeevani-small-e4b
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
