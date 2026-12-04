# 2048lr/xinran-chat-qwen3-1.7b

## Resumen

Xinran-chat-qwen3-1.7b es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario 2048lr y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en conversación con un estilo personal concreto (denominado "estilo Xinran"), entrenado a partir de 414 conversaciones reales de WeChat mediante SFT y 6.786 pares de preferencia mediante DPO. Su propósito no es el razonamiento general ni la generación de código, sino reproducir un registro conversacional muy específico en chino.

La relevancia de este modelo es acotada: se trata de un experimento de personalización de estilo sobre una base pequeña (1.700 millones de parámetros), orientado a role-play y chat informal en chino. No incluye datos de benchmarks públicos ni documentación sobre el proceso de entrenamiento más allá de los recuentos de muestras. El repositorio ocupa 4,5 GB e incluye únicamente pesos en formato GGUF (Q4_0 y F16), sin safetensors publicados.

Arquitectónicamente hereda todas las características de Qwen3-1.7B (transformer denso, contexto nativo de 32.768 tokens en la familia Qwen3), aunque la model card recomienda explícitamente ejecutarlo con `-c 1024`, lo que sugiere que el ajuste se realizó sobre secuencias cortas y que el rendimiento fuera de ese rango no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en la base Qwen3; la model card recomienda `-c 1024` para este ajuste |
| Tipos de cuantizacion | Q4_0 (1,0 GB) y F16 (3,3 GB) publicados; otras cuantizaciones GGUF no disponibles |
| Idiomas soportados | Chino (zh) declarado; herencia multilingue de Qwen3 no validada tras el ajuste |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no se publican safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atención estándar y soporte nativo de modo thinking en su versión original. El ajuste fino se realizó en dos fases: primero SFT sobre 414 conversaciones reales extraídas de WeChat, y después DPO con 6.786 pares de preferencia. Los pares rechazados en DPO se construyeron explícitamente con tres estilos prohibidos: tono predicador o aleccionador, hostilidad y declaraciones explícitas de gusto o afecto. Esto indica que el objetivo del entrenamiento fue eliminar comportamientos típicos de asistentes y acercar las respuestas a un registro coloquial concreto.

No se documentan el número total de tokens de entrenamiento, la composición del dataset más allá de los recuentos, ni si se aplicó RLHF adicional. Tampoco se especifica si el modo thinking de Qwen3 se preservó o se desactivó durante el ajuste, ni si se realizó merging de adaptadores (no se publican LoRA ni safetensors, solo GGUF). La ausencia de pesos en formato abierto distinto de GGUF limita la inspección y el reentrenamiento posterior.

## Capacidades

- Generación de texto conversacional en chino con un estilo personal definido (informal, sin tono aleccionador).
- Role-play y chat multi-turno de carácter cotidiano.
- Conversación de estilo WeChat, con registro coloquial y respuestas breves.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no validada: solo se declara chino.
- No se documenta vision, audio ni modo thinking explícito.
- Formato de prompt: plantilla de chat Qwen3 (`--chat-template qwen3` en llama.cpp).

## Casos de uso

- Role-play conversacional en chino: el modelo está entrenado para mantener un personaje concreto con un registro coloquial; encaja en aplicaciones de entretenimiento o simulación de personajes donde se busca un tono natural y no asistencial.
- Prototipado de chatbots de estilo personalizado: sirve como referencia para estudiar cómo el SFT con pocos cientos de muestras y DPO con varios miles de pares modifica el estilo de un modelo base pequeño.
- Investigación sobre DPO aplicado a estilo: los pares rechazados están definidos de forma explícita (predicador, hostil, afecto explícito), lo que permite reproducir el experimento y analizar el efecto de cada categoría negativa.
- Despliegue local en hardware modesto: con el GGUF Q4_0 de 1,0 GB puede ejecutarse en CPU o en GPUs de gama baja mediante llama.cpp, Ollama o LM Studio, útil para demos sin infraestructura dedicada.
- Generación de respuestas de chat en aplicaciones de mensajería china: dado el dominio de entrenamiento (WeChat), puede emplearse para simular respuestas en ese registro, siempre con revisión humana.
- Evaluación comparativa de ajustes de estilo: al estar basado en Qwen3-1.7B, permite comparar frente al modelo base el efecto del SFT y DPO en un presupuesto de cómputo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2-1,5 GB para el GGUF Q4_0 y 3,5-4 GB para el F16, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) para el Q4_0; el F16 requiere al menos 6 GB para trabajar con comodidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio. vLLM y TGI no son opciones directas al no publicarse safetensors.
- Latencia y throughput: no disponibles. El tamaño reducido sugiere decenas de tokens por segundo en CPU y cientos en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| xinran-chat-qwen3-1.7b | 1,72 B | 32.768 (base); 1.024 recomendado | Apache 2.0 | GGUF | Ajuste de estilo en chino, sin benchmarks |
| Qwen3-1.7B (base) | 1,72 B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo generalista multilingue con modo thinking |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa generalista con benchmarks publicados |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 | Apache 2.0 | safetensors, GGUF | Enfoque en inglés, sin especialización de estilo |

La comparación directa con el modelo base es la más informativa: xinran-chat sacrifica generalidad y multilingüismo por un estilo conversacional concreto en chino, y no publica pesos en safetensors, lo que restringe el ecosistema de herramientas disponible.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (414 muestras SFT), lo que aumenta el riesgo de sobreajuste al estilo y de degradación en tareas fuera de distribución.
- Solo se declara chino; el multilingüismo de Qwen3 probablemente se ha degradado tras el ajuste.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera del dominio conversacional de WeChat.
- No hay benchmarks ni evaluación cuantitativa publicada; el rendimiento real es desconocido.
- Solo se distribuyen pesos GGUF; no hay safetensors, LoRA ni adaptadores, lo que impide inspección, merging o reentrenamiento estándar.
- La model card recomienda contexto de 1.024 tokens; usar ventanas mayores no está validado y puede producir degradación.
- El contenido de entrenamiento proviene de conversaciones privadas de WeChat; no se detalla el proceso de anonimización ni el consentimiento de los participantes, lo que plantea dudas éticas y de privacidad.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza del dataset de origen y la ausencia de documentación sobre su procedencia aconsejan cautela antes de desplegarlo en producción.
- El modelo está diseñado para un estilo conversacional concreto; no debe emplearse como asistente general, para código, matemáticas o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/2048lr/xinran-chat-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
