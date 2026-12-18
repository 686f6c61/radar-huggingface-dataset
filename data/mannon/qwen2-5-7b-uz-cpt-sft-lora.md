# Mannon/Qwen2.5-7B-Uz-CPT-SFT-LoRA

## Resumen

Qwen2.5-7B-Uz-CPT-SFT-LoRA es un conjunto de adaptadores LoRA publicados por el usuario Mannon sobre el modelo base Qwen/Qwen2.5-7B, orientados a adaptar el modelo al uzbeko mediante dos etapas secuenciales: preentrenamiento continuo (CPT) sobre texto en uzbeko y ajuste supervisado (SFT) sobre tripletas contexto-pregunta-respuesta. El modelo actúa como generador de respuestas dentro de un sistema RAG de voz a voz para un centro de llamadas de servicios públicos de Uzbekistán.

El repositorio contiene dos carpetas de adaptadores PEFT (`cpt/` y `sft/`) que deben aplicarse en orden: el adaptador SFT se entrenó sobre el modelo base con el adaptador CPT ya fusionado, por lo que no debe acoplarse directamente al Qwen2.5-7B original. El modelo está descrito en el artículo *Enhancing Retrieval Robustness through ASR-Aware Query Rewriting in Low-Latency Voice-to-Voice RAG for Uzbek*.

Su relevancia radica en que documenta un flujo completo de adaptación a un idioma de bajos recursos (uzbeko) con QLoRA de 4 bits, incluyendo detalles de datos, hiperparámetros y evaluación comparativa frente a modelos multilingües de tamaño similar. La licencia es Apache 2.0 y el tamaño del repositorio es de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B) con adaptadores LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; adaptadores LoRA con rango 32 (tamaño exacto de los adaptadores no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en CPT; 2048 tokens en SFT (longitud máxima de secuencia de entrenamiento); contexto nativo de Qwen2.5-7B no disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits durante el entrenamiento; evaluación en INT8; carga de ejemplo en float16 |
| Idiomas soportados | Uzbeko (`uz`); el modelo base Qwen2.5-7B soporta múltiples idiomas, pero la adaptación solo se ha evaluado en uzbeko |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-7B, un transformer decoder-only de 7.000 millones de parámetros, al que se le aplican dos adaptadores LoRA de forma secuencial. Ambos adaptadores usan rango 32, alpha 64, dropout 0.05 y se aplican sobre los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizó con QLoRA en cuantización de 4 bits y optimizador Paged AdamW 8-bit.

La primera etapa (CPT) usó más de 10 millones de frases en uzbeko procedentes de portales de noticias, sitios oficiales y legales, y plataformas de comercio electrónico, con una tasa de aprendizaje de 2 × 10⁻⁵, batch size de 1 por dispositivo, acumulación de gradientes de 128, longitud máxima de 4096 tokens y 1 época. La segunda etapa (SFT) empleó 30.000 tripletas contexto-pregunta-respuesta divididas 80/10/10 (24.000 de entrenamiento, 3.000 de validación y 3.000 de test), con una tasa de aprendizaje de 1 × 10⁻⁴, batch size de 4, acumulación de gradientes de 32, longitud máxima de 2048 tokens y 3 épocas (564 pasos de optimizador). En SFT se entrenaron además los tokens especiales `<|im_start|>` y `<|im_end|>` en la capa de embedding y en `lm_head`. Las tripletas provienen de conversaciones de call center (15.200), pares recopilados por operadores del Centro de Servicios Públicos (12.000), muestras traducidas de SQuAD (1.400), CoQA (500) y TyDi QA (300), y preguntas frecuentes de my.gov.uz (600). Las conversaciones de call center se transcribieron automáticamente, se enmascararon los datos personales, se reescribieron con Gemini 2.5 Flash y se verificaron manualmente contra el audio. Las muestras traducidas fueron revisadas por expertos.

## Capacidades

- Generación de texto en uzbeko condicionada a pasajes de contexto recuperados (RAG).
- Respuesta a preguntas sobre servicios públicos a partir de documentos regulatorios proporcionados en el prompt.
- Seguimiento de instrucciones mediante plantilla de chat con mensajes de sistema y usuario.
- Manejo de prompts con múltiples pasajes numerados como contexto.
- Adaptación específica al dominio de servicios públicos y al registro de atención al cliente.
- Capacidad de razonamiento y código heredada del modelo base Qwen2.5-7B, aunque no evaluada tras la adaptación (no disponible en la información proporcionada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Generador de respuestas en un sistema RAG de voz a voz para call centers de servicios públicos: el modelo recibe los 5 pasajes recuperados por un retriever híbrido (ModernUzBERT + BM25 con Reciprocal Rank Fusion) y una pregunta ya limpiada por un modelo de reescritura, y genera una respuesta en uzbeko basada únicamente en esos pasajes.
- Atención ciudadana automatizada sobre trámites: responde preguntas como qué documentos se necesitan para renovar el pasaporte, apoyándose en fragmentos regulatorios inyectados en el prompt.
- Asistencia telefónica con latencia baja: al ser un modelo de 7B, puede desplegarse en infraestructura moderada y encajar en flujos de voz donde la latencia del generador es crítica.
- Investigación sobre adaptación de LLM a idiomas de bajos recursos: el repositorio documenta un pipeline reproducible de CPT + SFT con QLoRA, incluyendo composición de datos e hiperparámetros.
- Evaluación de robustez de RAG: sirve como modelo de referencia para medir cómo afecta la calidad de la recuperación y la reescritura de consultas a las respuestas finales.
- Base para fine-tuning adicional en dominios legales o administrativos uzbekos: los adaptadores LoRA pueden combinarse con nuevos adaptadores específicos de dominio.
- Generación de respuestas en FAQ institucionales: el modelo se entrenó con pares de my.gov.uz y puede responder preguntas frecuentes con contexto documental.

## Benchmarks y rendimiento

Evaluación automática sobre el conjunto de test de SFT (3.000 pares), con el fragmento de documento relevante suministrado y las mismas configuraciones de decodificación (decodificación voraz en INT8):

| Modelo | Adaptación al uzbeko | ROUGE-L | BLEU | METEOR | BERTScore F1 |
|---|---|---:|---:|---:|---:|
| Qwen2.5-7B (base) | Ninguna | 0,08 | 0,03 | 0,11 | 0,68 |
| Llama-3.1-8B-Instruct | Ninguna | 0,12 | 0,05 | 0,18 | 0,74 |
| Gemma-2-9B-it | Ninguna | 0,13 | 0,06 | 0,20 | 0,76 |
| Aya-Expanse-8B | Multilingüe | 0,15 | 0,08 | 0,22 | 0,78 |
| Qwen2.5-7B (solo SFT) | Dominio | no disponible | no disponible | no disponible | no disponible |

La información proporcionada está truncada en la fila de Qwen2.5-7B (solo SFT) y no incluye las métricas del modelo completo CPT+SFT ni de las variantes restantes. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en float16 para el modelo base de 7B más los adaptadores; unos 8-10 GB en cuantización INT8; unos 5-6 GB en cuantización de 4 bits (estimaciones orientativas, no proporcionadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con mayor throughput; RTX 4090 o RTX 3090 para inferencia en float16 o INT8.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en float16, o en tarjetas de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload` para el adaptador CPT y carga del adaptador SFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Adaptación al uzbeko | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Uz-CPT-SFT-LoRA | 7B + LoRA | 4096 (CPT) / 2048 (SFT) | CPT + SFT específicos | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-7B (base) | 7B | no disponible | Ninguna | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | no disponible | Ninguna | Licencia Llama 3.1 | Hugging Face |
| Gemma-2-9B-it | 9B | no disponible | Ninguna | Licencia Gemma | Hugging Face |
| Aya-Expanse-8B | 8B | no disponible | Multilingüe | no disponible | Hugging Face |

En las métricas automáticas disponibles, los modelos sin adaptación específica al uzbeko obtienen ROUGE-L entre 0,08 y 0,15 y BERTScore F1 entre 0,68 y 0,78. Los resultados del modelo completo CPT+SFT no están disponibles en la información proporcionada, por lo que no se puede establecer la comparación final.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para responder con contexto recuperado; no debe usarse sin pasajes de contexto ni como fuente de asesoramiento legal.
- No debe emplearse para informar del estado de solicitudes individuales, que el sistema completo obtiene de una base de datos.
- No se ha validado en idiomas o dominios distintos de los evaluados (uzbeko, servicios públicos).
- Riesgo de alucinación: presente como en cualquier LLM; el diseño RAG mitiga pero no elimina el riesgo de respuestas no fundamentadas en los documentos.
- Los datos de conversaciones de call center, transcripciones y datos derivados no son públicos por un acuerdo de confidencialidad, lo que limita la reproducibilidad completa del entrenamiento.
- Los adaptadores deben aplicarse en orden (CPT y después SFT); aplicar el adaptador SFT directamente sobre el modelo base produce resultados incorrectos.
- Los resultados publicados se obtuvieron en INT8 con decodificación voraz; en float16 los scores pueden diferir ligeramente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B tiene sus propios términos que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Mannon/Qwen2.5-7B-Uz-CPT-SFT-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Artículo asociado: *Enhancing Retrieval Robustness through ASR-Aware Query Rewriting in Low-Latency Voice-to-Voice RAG for Uzbek* (no se proporciona URL en la información disponible)
