# elsayedelmandoh/distilgpt2-ubuntu-dialogues

## Resumen

`elsayedelmandoh/distilgpt2-ubuntu-dialogues` es un ajuste fino de 400 pasos sobre el modelo base distilgpt2 (81,9 millones de parámetros, arquitectura transformer causal de tipo GPT-2) entrenado con conversaciones reales de soporte técnico del corpus Ubuntu Dialogue Corpus. Lo desarrolla el usuario de Hugging Face elsayedelmandoh como un experimento de medición: cuantificar cuánto mueve un ajuste fino corto la perplejidad en un conjunto de validación, comparando siempre contra el mismo modelo base evaluado sobre los mismos bloques de tokens.

El resultado principal es una reducción de la perplejidad de retención del 48,1 %, de 155,07 en el modelo base a 80,47 tras 400 pasos. Es relevante ahora no por su calidad como asistente, sino como caso reproducible y bien documentado de ajuste fino de bajo coste (unos tres minutos en una GPU T4) con código, métricas y curva de pérdida publicados. No es un chatbot: no ha recibido instrucción, RLHF ni pares pregunta-respuesta, y solo continúa texto en el registro de un chat de soporte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de tipo GPT-2 (distilgpt2, 6 capas, destilado de GPT-2) |
| Parámetros totales | 81.912.576 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (contexto nativo de distilgpt2); entrenado con bloques de 128 tokens |
| Tipos de cuantización | no disponible en la información (pesos en fp32/fp16; admite cuantización estándar de GPT-2 a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 327 MB) |

## Arquitectura y entrenamiento

El modelo parte de distilgpt2, un transformer causal denso de 6 capas y 81,9 millones de parámetros obtenido por destilación de GPT-2. El ajuste fino se realizó con `max_steps=400`, tamaño de lote 16, tasa de aprendizaje 5e-5, 40 pasos de calentamiento, precisión fp16 y semilla 42, con objetivo de modelado de lenguaje causal (cada bloque es su propia etiqueta). No hubo RLHF, DPO ni ajuste por instrucciones.

Los datos provienen del Ubuntu Dialogue Corpus (filas con `folder, dialogueID, date, author, text`). Se leen dos CSV `dialogueText` de 40.000 filas cada uno, se descartan filas vacías y se concatenan por `dialogueID` en orden para formar un bloque de texto por conversación: 13.812 conversaciones. Se mezclan con semilla 42, se dividen 90/10 en entrenamiento y retención, y cada lado se empaqueta en bloques de 128 tokens: 2.000 bloques de entrenamiento (256.000 tokens) y 200 bloques de retención. La pérdida de entrenamiento bajó de 4,7962 en el paso 50 a 4,1778 en el paso 400, con aplanamiento claro a partir del paso 200. La perplejidad de retención pasó de 155,07 (base) a 80,47 (ajustado), medida sobre los mismos 200 bloques y con el mismo tokenizador.

## Capacidades

- Generación de texto en inglés en registro de chat de soporte técnico (turnos `user:` / `agent:`).
- Continuación de conversaciones con vocabulario y jerga de Ubuntu (comandos, nombres de paquetes, errores de red y controladores).
- Modelado de lenguaje causal puro: predice el siguiente token, no responde preguntas.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin modo de pensamiento, visión, audio ni otras modalidades.
- Multilingüe: no, únicamente inglés.
- Tokenizador distilgpt2 sin cambios (BPE, vocabulario de 50.257 tokens).

## Casos de uso

- Medición reproducible de ajuste fino: sirve como referencia para comparar cuánto reduce la perplejidad un ajuste corto sobre un corpus de dominio, con métricas y código publicados.
- Generación de datos sintéticos de diálogo de soporte: puede producir turnos plausibles en registro técnico para aumentar corpus de entrenamiento, siempre con revisión humana.
- Prototipado de sistemas de autocompletado en chats de soporte: útil para sugerir la continuación de un mensaje del agente en un entorno de pruebas.
- Investigación sobre perplejidad en texto conversacional: el corpus y la partición permiten estudiar por qué los registros de chat tienen perplejidades base altas (turnos, erratas, jerga).
- Docencia y tutoriales de transformers: ejemplo mínimo de ajuste fino con `Trainer` en una GPU consumer, con curva de pérdida y métricas incluidas.
- Clasificación o etiquetado ligero por perplejidad: puntuar conversaciones de soporte según su verosimilitud bajo el modelo para filtrar o priorizar datos.
- Base para ajustes posteriores de dominio: punto de partida de bajo coste antes de aplicar instrucción o RLHF sobre corpus de soporte.

## Benchmarks y rendimiento

| Métrica | distilgpt2 base | Ajustado (400 pasos) | Variación |
|---|---|---|---|
| Perplejidad de retención (200 bloques de 128 tokens) | 155,07 | 80,47 | -48,1 % |
| Pérdida de entrenamiento (paso 50) | no disponible | 4,7962 | no aplica |
| Pérdida de entrenamiento (paso 200) | no disponible | 4,2991 | no aplica |
| Pérdida de entrenamiento (paso 400) | no disponible | 4,1778 | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte explícitamente de que la perplejidad mide la predicción del siguiente token en el registro del corpus, no la calidad de las respuestas, y de que una única muestra generada a temperatura 0,8 no constituye una evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 330 MB en fp32 (81,9 M de parámetros) y unos 165 MB en fp16; con cuantización a 8 bits baja de 100 MB y a 4 bits ronda los 50-60 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el ajuste fino de 400 pasos se completó en una NVIDIA T4 en unos tres minutos.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), text-generation-inference (el modelo está marcado como compatible con endpoints), llama.cpp mediante conversión a GGUF, Ollama y vLLM con soporte de GPT-2.
- Latencia y throughput estimados: no disponibles en la información; por el tamaño (81,9 M de parámetros) la generación en GPU consumer es del orden de decenas a cientos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad de retención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilgpt2-ubuntu-dialogues | 81,9 M | 1024 | 80,47 (corpus Ubuntu) | Apache 2.0 | Hugging Face |
| distilgpt2 (base) | 81,9 M | 1024 | 155,07 (mismos bloques) | Apache 2.0 | Hugging Face |
| GPT-2 (124 M) | 124 M | 1024 | no disponible | MIT | Hugging Face |
| DialoGPT-small (117 M) | 117 M | 1024 | no disponible | MIT | Hugging Face |

La comparación directa con DialoGPT-small es la más pertinente por tarea (diálogo), pero no hay métricas comparables publicadas en la información disponible. Frente a distilgpt2 base, la única diferencia medible es la perplejidad sobre el mismo conjunto de retención.

## Limitaciones y advertencias

- No es un chatbot: no tiene ajuste por instrucciones, ni pares pregunta-respuesta, ni RLHF; continúa texto, no responde preguntas.
- La perplejidad premia el registro, no los hechos: el modelo puede puntuar bien aunque sus continuaciones sean incorrectas o inútiles.
- 400 pasos es un entrenamiento corto sobre 2.000 bloques; el corpus es mucho mayor y el modelo no está convergido.
- Solo inglés y solo registro de soporte de Ubuntu; fuera de ese dominio el rendimiento cae.
- Los registros de chat incluyen nombres de usuario y handles tal como aparecen en el corpus público; no deben tratarse las continuaciones como consejo técnico.
- Sin ningún tipo de ajuste de seguridad; puede generar contenido inapropiado o incorrecto.
- Sesgos conocidos: no disponibles en la información; hereda los del corpus Ubuntu y los de distilgpt2.
- Riesgo de alucinación: alto en términos de contenido factual, ya que no hay verificación ni entrenamiento con hechos.
- Licencia Apache 2.0 (la de distilgpt2), no la MIT del repositorio del proyecto; el corpus Ubuntu Dialogue no se redistribuye.
- Para producción real de atención al cliente se requiere un modelo con ajuste por instrucciones y evaluación de calidad, no este.

## Enlaces

- Hugging Face: https://huggingface.co/elsayedelmandoh/distilgpt2-ubuntu-dialogues
- Modelo base: https://huggingface.co/distilgpt2
- Corpus Ubuntu Dialogue: https://www.kaggle.com/datasets/rtatman/ubuntu-dialogue-corpus
- Repositorio GitHub: https://github.com/elsayedelmandoh/ubuntu-automated-customer-service
- Notebook de entrenamiento en Kaggle: https://www.kaggle.com/code/elsayedelmandoh/ubuntu-support-dialogue-gpt2-finetune-perplexity
- Portfolio del autor: https://elsayedelmandoh.github.io/
