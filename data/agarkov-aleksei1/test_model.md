# agarkov-aleksei1/TEST_MODEL

## Resumen

TEST_MODEL es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario agarkov-aleksei1 y publicado en Hugging Face bajo licencia Apache-2.0. El modelo está entrenado especificamente para la inferencia de intenciones en conversaciones de soporte tecnico de telecomunicaciones, y fue preparado como submission para el hackathon "Telecom Data & AI" de diciembre de 2026 organizado en MEPhI. Se distribuye en formato safetensors de 4 bits (bitsandbytes) y cuenta con 4.205.751.296 parametros totales, lo que lo situa en la categoria de modelos pequenos y desplegables en hardware de consumo.

El modelo hereda la arquitectura del transformer causal Qwen3.5-4B y se especializa en una unica tarea: clasificar o inferir la intencion del cliente a partir de entradas del dataset `talkmap/telecom-conversation-corpus`. No es un modelo de proposito general; su alcance declarado es exclusivamente la inferencia y validacion dentro del contexto del hackathon. La model card esta mayoritariamente sin completar (placeholders como `[NUMBER]`, `[VALUE]`, `[METRIC]`), por lo que la mayoria de los hiperparametros y resultados de evaluacion no estan disponibles.

Su relevancia actual es limitada: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados, y cuyo uso fuera del ambito del hackathon esta explicitamente desaconsejado por el autor. Resulta util como ejemplo de fine-tune de Qwen3.5-4B para una tarea vertical concreta, pero no como componente de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (hereda de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3.5-4B, no especificada) |
| Tipos de cuantizacion | 4 bits (bitsandbytes); safetensors originales |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-4B, un transformer causal de 4,2 mil millones de parametros. La model card no detalla innovaciones arquitectonicas propias; se asume que conserva la arquitectura del modelo base, incluyendo el tokenizador y la plantilla de chat de Qwen3.5. El tag `qwen3_5_text` sugiere que se emplea la variante textual del modelo base, no la multimodal.

En cuanto al entrenamiento, la unica informacion disponible es que el dataset deriva de `talkmap/telecom-conversation-corpus` y que el objetivo es la inferencia de intenciones en conversaciones de soporte de telecomunicaciones. La model card incluye una tabla de hiperparametros con placeholders sin rellenar (learning rate, batch size, optimizer, epochs, warmup), por lo que no se conocen ni el numero de ejemplos, ni la composicion del split, ni si se aplico RLHF o DPO. No hay informacion sobre el numero de tokens de entrenamiento ni sobre tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto e inferencia de intenciones en conversaciones de soporte de telecomunicaciones (uso principal declarado).
- Clasificacion o etiquetado de intenciones a partir de entradas del corpus `talkmap/telecom-conversation-corpus`.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades heredadas de Qwen3.5-4B en generacion de texto general (no verificadas ni garantizadas tras el fine-tune).
- Soporte de tool calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el tag `qwen3_5_text` indica variante textual.

## Casos de uso

- Inferencia de intenciones en atencion al cliente de telecomunicaciones: el modelo recibe el texto de una conversacion y devuelve la intencion del cliente, permitiendo enrutar tickets al departamento adecuado. Es el caso de uso para el que fue entrenado y el unico recomendado por el autor.
- Etiquetado automatico de corpus de soporte: procesar lotes del dataset `talkmap/telecom-conversation-corpus` para anadir etiquetas de intencion y construir datasets de entrenamiento para otros modelos.
- Validacion de pipelines de clasificacion: usar el modelo como referencia en pruebas A/B frente a clasificadores tradicionales (TF-IDF + regresion logistica, por ejemplo) en el dominio de telecomunicaciones.
- Prototipado rapido en el contexto del hackathon: generar respuestas de intencion para demos y presentaciones dentro del evento MEPhI.
- Analisis de conversaciones historicas: extraer patrones de intencion en transcripciones de soporte para informes de calidad.
- Base para fine-tunes adicionales: al ser Apache-2.0 y de 4,2 B, puede servir como punto de partida para otras tareas verticales de clasificacion conversacional, siempre que se reentrene y valide adecuadamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tabla de evaluacion de la model card contiene unicamente placeholders (`[DATASET]`, `[METRIC]`, `[VALUE]`) sin rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits (bitsandbytes): aproximadamente 2,5-3,5 GB para los pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no confirmada por el autor).
- VRAM estimada en FP16: en torno a 8,5-9 GB para los pesos, mas overhead.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o 4-6 GB para 4 bits (RTX 3050, RTX 4060). Para despliegue en servidor, A100, H100 o L40S son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6-8 GB o mas.
- Opciones de despliegue: transformers (metodo indicado en la model card), vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF), endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TEST_MODEL (este) | 4,2 B | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Fine-tune para intenciones de telecom |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | Apache-2.0 (segun base) | Hugging Face | Modelo generalista del que deriva |
| Qwen2.5-3B / 7B | 3 B / 7 B | 32 K (tipico) | Apache-2.0 | Hugging Face | Alternativa generalista de tamano similar |
| Llama 3.2 3B | 3 B | 128 K | Llama 3.2 Community License | Hugging Face | Restricciones de licencia para uso comercial |

La comparativa con alternativas de la misma tarea (clasificacion de intenciones en telecomunicaciones) no esta disponible, ya que no se han publicado modelos comparables especificos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes; no ha sido validado por la comunidad.
- La model card contiene placeholders sin rellenar en hiperparametros y evaluacion, lo que impide reproducir el entrenamiento o verificar su calidad.
- Uso fuera del ambito del hackathon explicitamente desaconsejado por el autor ("Do not use this model outside of inference or validation of Telecom Data & AI Hackathon").
- No apto para dominios de alto riesgo segun el propio autor.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Puede heredar sesgos y limitaciones de Qwen3.5-4B, incluyendo riesgo de alucinacion.
- Puede producir salidas incorrectas o sesgadas, especialmente fuera del dominio de telecomunicaciones.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe el uso al contexto del hackathon; conviene revisar la compatibilidad de ambas declaraciones antes de un uso productivo.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agarkov-aleksei1/TEST_MODEL
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/talkmap/telecom-conversation-corpus
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
