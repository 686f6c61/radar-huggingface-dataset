# hasbai/hcf-qwen35-9b-lora

## Resumen

hcf-qwen35-9b-lora es un adaptador LoRA de tipo PEFT para el modelo base unsloth/Qwen3.5-9B, publicado por el usuario hasbai en Hugging Face. Se trata de un ajuste fino supervisado (SFT) orientado a reproducir el estilo conversacional y la personalidad del streamer chino Hu Chenfeng (户晨风), entrenado sobre un corpus de 12.004 diálogos extraídos de 489 emisiones en directo y cuidadosamente depurados. El adaptador se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente para investigación sobre transferencia de estilo oral en chino.

El modelo no introduce arquitectura nueva: es un adaptador de bajo rango (r=32, alpha=64) que se aplica sobre el transformer Qwen3.5-9B, cuyo componente de atención lineal se incluye entre los módulos objetivo del entrenamiento. El adaptador añade unos 80,2 millones de parámetros entrenables, un 0,85 % del total del modelo base (9.490 millones). Se entrenó con QLoRA de 4 bits sobre una GPU NVIDIA L4 de 22 GB en Google Colab, con un pico de memoria de 16,85 GB.

Su relevancia es acotada pero clara para quien investiga ajuste fino eficiente y transferencia de estilo: documenta de forma cuantitativa la reducción de perplejidad sobre un conjunto de test independiente (de 60,56 a 25,65, un 57,6 % menos), separa por emisión para evitar fugas entre train y test, y publica el pipeline completo (Unsloth, TRL, PEFT) junto con scripts de conversión a MLX para ejecución nativa en Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atención lineal; adaptador LoRA (PEFT) sobre el modelo base unsloth/Qwen3.5-9B |
| Parámetros totales | 9.490.029.808 en el modelo base; el adaptador añade 80.216.064 parámetros entrenables (0,85 %) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de uso fija max_seq_length=1024 |
| Tipos de cuantización | Entrenamiento en 4 bits (QLoRA); el adaptador se distribuye en safetensors. Cuantizaciones GGUF no disponibles |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); conversión a MLX disponible mediante script del repositorio del autor |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer de 9.490 millones de parámetros que incorpora módulos de atención lineal (in_proj_qkv, in_proj_z, out_proj), todos incluidos entre los módulos objetivo del LoRA junto con las proyecciones estándar de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). La configuración LoRA usa r=32 y lora_alpha=64, con entrenamiento QLoRA de 4 bits y la estrategia train_on_responses_only, que calcula la pérdida únicamente sobre las respuestas del asistente. El entrenamiento se ejecutó durante 1,0 epoch (751 pasos, batch efectivo de 16, scheduler coseno) en una NVIDIA L4 de 22 GB, con pico de 16,85 GB de VRAM.

El corpus de entrenamiento consta de 12.004 diálogos de alta calidad procedentes de 489 emisiones en directo, con una separación estricta por emisión para evitar fugas: 459 emisiones para entrenamiento (12.004 diálogos), 15 para validación (337 diálogos) y 15 para test (345 diálogos). El autor indica que esta versión v2 corrige problemas de la anterior hcf-gemma-4, como bucles de alucinación en transcripciones, cortes de frases a mitad de palabra, inversiones de rol y ruido de registros de regalos y conexiones. La inferencia se plantea con enable_thinking=False, es decir, sin modo de razonamiento explícito. Las versiones de framework empleadas fueron Unsloth 2026.12.8, Transformers 5.18.0, TRL 1.15.0 y PEFT 0.22.0.

## Capacidades

- Generación de texto conversacional en chino con un estilo oral marcado: frases cortas, coloquialismos, repeticiones retóricas y una actitud directa y polémica.
- Transferencia de estilo y personalidad: reproduce el registro y los tics verbales de una figura pública concreta cuando se le aplica el system prompt adecuado.
- Conversación multi-turno: el formato de chat sigue la plantilla de Qwen3.5, con soporte de roles system, user y assistant.
- Respuestas directas sin modo de razonamiento: se invoca con enable_thinking=False para obtener salida inmediata, sin etiquetas think.
- Razonamiento básico y opinión sobre temas cotidianos (compra de vehículos, elección de teléfono, salud) dentro del registro del personaje.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el adaptador está orientado a diálogo de estilo.
- Capacidades multilingües: limitadas al chino; no se documenta soporte de otros idiomas.
- Capacidades especiales: conversión a formato MLX para ejecución nativa en Apple Silicon mediante scripts del repositorio del autor.

## Casos de uso

- Investigación sobre transferencia de estilo oral: el adaptador sirve como caso de estudio reproducible de cómo un LoRA de bajo rango sobre un modelo de 9B puede capturar el registro coloquial de un hablante concreto, con métricas de perplejidad antes y después del ajuste.
- Comparación de métodos de ajuste fino: al publicar la configuración exacta (r, alpha, módulos objetivo, estrategia response-only, hiperparámetros), permite replicar experimentos y contrastar QLoRA frente a otras técnicas sobre el mismo corpus.
- Generación de diálogos sintéticos con estilo: útil para construir datasets de conversación coloquial en chino para tareas de aumento de datos o evaluación de modelos de diálogo.
- Prototipado de personajes conversacionales: con un system prompt fijo se obtiene un interlocutor con personalidad consistente, útil para demos de chatbots de entretenimiento o divulgación.
- Evaluación de robustez frente a prompts fuera de dominio: el propio autor advierte que, con el system prompt de personaje, el modelo puede rechazar tareas como escribir código con un tono humorístico; esto lo convierte en un banco de pruebas para estudiar el efecto de la persona sobre el rendimiento en tareas generales.
- Ejecución local en Apple Silicon: mediante la conversión a MLX incluida en el repositorio, se puede desplegar el adaptador en un Mac para experimentación sin GPU dedicada, útil en docencia y talleres.
- Estudio de sesgos y seguridad en modelos con persona: permite analizar cómo un ajuste de estilo puede reforzar opiniones categóricas o afirmaciones no verificadas, un caso práctico para investigación en alineación.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de pérdida y perplejidad sobre el conjunto de test independiente de 345 diálogos, calculadas con pérdida restringida a la respuesta (response-only loss):

| Modelo | Test loss | Test PPL |
|---|---:|---:|
| Base unsloth/Qwen3.5-9B | 4,1036 | 60,5552 |
| Checkpoint intermedio (300 pasos, 0,40 epoch) | 3,3016 | 27,1560 |
| Adaptador final (751 pasos, 1,0 epoch) | 3,2444 | 25,6458 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La evaluación cualitativa del autor se limita a 12 preguntas de contraste entre el modelo base y el ajustado, sin puntuaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se entrenó con QLoRA de 4 bits sobre una L4 de 22 GB con pico de 16,85 GB; para inferencia en 4 bits del modelo base de 9B se puede estimar un consumo en torno a 6-8 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: NVIDIA L4 (22 GB) es la plataforma de referencia del entrenamiento; para inferencia son suficientes GPUs consumer de gama alta con 12-16 GB o más.
- GPU consumer: cabe en tarjetas como RTX 4090 (24 GB) o RTX 4080 (16 GB) en cuantización de 4 bits; en 8 bits o 16 bits los requisitos crecen y pueden superar los 16 GB.
- Opciones de despliegue: PEFT/Transformers con Unsloth para inferencia en Python; conversión a MLX para Apple Silicon mediante los scripts convert_peft_to_mlx.py y chat.py del repositorio hasbai/hcf. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de adaptadores comparables publicados en la información proporcionada. La comparación más directa que documenta el autor es con su versión anterior, hcf-gemma-4, sobre el modelo base Gemma, de la que no se ofrecen métricas numéricas en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hcf-qwen35-9b-lora | 9,49B (base) + 80,2M (adaptador) | no disponible | Apache 2.0 | Hugging Face, 0 descargas en el momento de la consulta |
| hcf-gemma-4 (versión previa del autor) | no disponible | no disponible | no disponible | no disponible |
| unsloth/Qwen3.5-9B (base) | 9,49B | no disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Sesgos de persona: el adaptador reproduce opiniones categóricas y juicios de valor del personaje emulado; no deben tomarse como recomendaciones de inversión, salud o consumo.
- Riesgo de alucinación: aunque el autor afirma haber corregido los bucles de alucinación de la versión anterior, un ajuste de estilo sobre transcripciones orales puede generar afirmaciones no verificadas con tono seguro.
- Restricción de idioma: el modelo está entrenado y etiquetado únicamente para chino; su comportamiento en castellano u otros idiomas no está evaluado.
- Efecto del system prompt: con el prompt de personaje fijo, el modelo puede rechazar tareas generales como programación con respuestas humorísticas; para uso general hay que retirar o cambiar el system prompt.
- Repeticiones: el autor recomienda subir repetition_penalty a 1,12-1,15 para suprimir la repetición ocasional de muletillas.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base unsloth/Qwen3.5-9B antes de desplegarlo en producción.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo se declara explícitamente como material de investigación sobre transferencia de estilo, no como modelo de propósito general.
- Longitud de contexto: no documentada; el ejemplo de uso limita max_seq_length a 1024, lo que sugiere que el adaptador no está validado para ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hasbai/hcf-qwen35-9b-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Repositorio del autor con scripts de conversión a MLX: https://github.com/hasbai/hcf
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
