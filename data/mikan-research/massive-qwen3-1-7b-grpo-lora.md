# mikan-research/massive-qwen3-1.7b-grpo-lora

## Resumen

massive-qwen3-1.7b-grpo-lora es un adaptador LoRA de 70 MB que se acopla al modelo base abierto Qwen/Qwen3-1.7B para convertirlo en un parser semantico de comandos de voz. Desarrollado por mikan-research dentro del proyecto Mikan, el adaptador transforma una peticion hablada (del tipo que se dirigiria a un altavoz inteligente) en un objeto JSON estructurado con la intencion (una de 60 posibles) y los slots con sus valores (fecha, hora, lugar, nombre de evento, etc.). El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros con licencia Apache 2.0; el adaptador anade capacidades de parsing semantico sin reentrenar los pesos completos.

La relevancia del modelo radica en su proceso de destilacion y refinamiento: se generaron 11.255 ejemplos anotados por Qwen3-30B-A3B (un MoE de 30.000 millones de parametros totales), se entreno el adaptador por imitacion y despues se aplico GRPO (Group Relative Policy Optimization) para acercar las respuestas del modelo pequeno a las del grande. El resultado es un modelo aproximadamente 18 veces menor que el profesor que iguala o supera ligeramente su precision en la tarea: 65,7 % de exact frame match frente al 64,4 % del modelo grande sobre el test de MASSIVE en-US (2.974 ejemplos).

El modelo esta pensado para despliegues economicos en hardware propio, evitando enviar texto de usuarios a servidores de terceros. La version LoRA es la mas precisa de la familia (65,7 %) y la mas flexible para reentrenamiento o integracion en Python con transformers y peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) + adaptador LoRA de 70 MB |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para esta version LoRA (existen variantes w4a16 y GGUF 4-bit de la familia) |
| Idiomas soportados | no disponible (el dataset MASSIVE cubre 51 idiomas, pero la evaluacion publicada es solo en-US) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-1.7B, un transformer decoder-only denso de 1.700 millones de parametros. El entrenamiento se realizo exclusivamente sobre el adaptador LoRA (no sobre los pesos del modelo base), lo que permite entrenar en una unica GPU gratuita y mantener el repositorio en 0,1 GB. El pipeline de entrenamiento consta de tres fases: (1) destilacion desde Qwen3-30B-A3B, que genero 11.255 ejemplos etiquetados de peticiones de voz con sus respuestas JSON, sin anotacion humana; (2) entrenamiento supervisado del adaptador para imitar esas respuestas; (3) refinamiento con GRPO, donde el modelo genera varias respuestas por peticion y se recompensa la cercania a la respuesta del modelo profesor.

La evaluacion sigue un protocolo pre-registrado: antes del entrenamiento se fijo la regla de que el modelo pequeno aprueba si, con un 95 % de confianza, queda como maximo 3 puntos por debajo del grande. Ambos se evaluaron una sola vez sobre 2.974 peticiones de test con anotaciones humanas (MASSIVE en-US). La metrica es exact frame match estricto: un solo slot incorrecto o ausente invalida la respuesta completa. El prompt de inferencia es un mensaje de sistema corto, sin listas de intenciones ni slots, y con el modo thinking desactivado.

## Capacidades

- Parsing semantico de comandos de voz: extrae intencion (60 clases) y slots con tipo y valor en formato JSON.
- Generacion de texto conversacional (heredada del modelo base Qwen3-1.7B).
- Salida estructurada JSON directamente consumible por aplicaciones.
- Capacidad multilingue potencial por el dataset MASSIVE (51 idiomas), aunque solo hay evaluacion publicada en ingles (en-US).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo thinking activo (el autor indica thinking off).

## Casos de uso

- Asistentes de voz para altavoces inteligentes: el modelo convierte una frase como "recuerdame la fiesta manana" en `{"intent": "calendar_set", "slots": [...]}` que el backend ejecuta directamente, con 65,7 % de exact frame match en test.
- Automatizacion de reservas y transporte: parsea peticiones como "reservame un taxi a Leith en media hora" extrayendo tipo de transporte, destino y hora, integrable en APIs de reserva.
- Procesamiento de lenguaje natural en local para privacidad: al ser un adaptador de 70 MB sobre un modelo de 1,7 B, puede ejecutarse en hardware propio sin enviar transcripciones a servidores externos.
- Prototipado rapido de interfaces conversacionales: la salida JSON estricta permite conectar el modelo a un motor de dialogos sin postprocesado complejo.
- Base para fine-tuning adicional: al ser un adaptador LoRA, un equipo puede seguir entrenandolo con sus propias intenciones y slots sin tocar los pesos del modelo base.
- Investigacion en destilacion y RL: sirve como caso reproducible de destilacion desde un MoE de 30 B a un denso de 1,7 B con GRPO y evaluacion pre-registrada.
- Extraccion de parametros en formularios por voz: identificacion de fecha, hora, lugar y nombre de evento para rellenar campos estructurados en apps de productividad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre MASSIVE en-US, split test, 2.974 ejemplos:

| Modelo | Exact frame match (%) |
|---|---|
| massive-qwen3-1.7b-grpo-lora (este) | 65,7 |
| Qwen3-30B-A3B (profesor) | 64,4 |
| massive-qwen3-1.7b-grpo-w4a16 | 65,4 |
| massive-qwen3-0.6b-grpo-lora | 64,8 |
| massive-qwen3-0.6b-grpo-gguf | 64,1 |
| massive-qwen3-0.6b-grpo-w4a16 | 63,4 |

La metrica es exact match estricto de intencion y todos los slots; un unico error invalida la respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en precision completa (fp16/bf16) requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; el adaptador LoRA anade unos 70 MB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen margen amplio para batching.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; tambien en GPUs de 8 GB con cuantizacion del modelo base.
- Opciones de despliegue: transformers + peft (via oficial de esta version LoRA); para produccion en GPU existen variantes w4a16 compatibles con vLLM y una variante GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (MASSIVE en-US) | Licencia | Formato |
|---|---|---|---|---|---|
| massive-qwen3-1.7b-grpo-lora | 1,7 B + LoRA 70 MB | no disponible | 65,7 % | Apache 2.0 | safetensors (PEFT) |
| massive-qwen3-1.7b-grpo-w4a16 | 1,7 B (4-bit) | no disponible | 65,4 % | Apache 2.0 | w4a16 (vLLM) |
| massive-qwen3-0.6b-grpo-lora | 0,6 B + LoRA 40 MB | no disponible | 64,8 % | Apache 2.0 | safetensors (PEFT) |
| massive-qwen3-0.6b-grpo-gguf | 0,6 B (4-bit) | no disponible | 64,1 % | Apache 2.0 | GGUF (llama.cpp) |
| Qwen3-30B-A3B (profesor) | 30 B (MoE) | no disponible | 64,4 % | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- La evaluacion publicada cubre unicamente MASSIVE en-US; no hay datos de rendimiento en otros idiomas aunque el dataset original sea multilingue.
- El exact frame match estricto implica que errores en un solo slot invalidan la respuesta; en produccion conviene validar y corregir la salida JSON.
- Riesgo de alucinacion inherente al modelo base Qwen3-1.7B, especialmente en peticiones fuera de la distribucion del dataset de destilacion.
- El adaptador esta especializado en 60 intenciones y slots de MASSIVE; peticiones fuera de ese dominio pueden producir salidas invalidas o intenciones incorrectas.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3-1.7B.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modo thinking esta desactivado en el uso previsto; no se documenta su comportamiento con razonamiento extendido.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su uso en pipelines agenticos sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Proyecto Mikan: https://github.com/mikan-research/mikan
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/massive-distill
- Variante w4a16 1.7B: https://huggingface.co/mikan-research/massive-qwen3-1.7b-grpo-w4a16
- Variante LoRA 0.6B: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-lora
- Variante GGUF 0.6B: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-gguf
- Variante w4a16 0.6B: https://huggingface.co/mikan-research/massive-qwen3-0.6b-grpo-w4a16
