# bartowski/srinath-exe_Actuate-LFM3-1.7B-GGUF

## Resumen

Actuate-LFM3-1.7B es un ajuste fino (LoRA) del modelo LFM3-1.7B de LiquidAI, desarrollado por el usuario srinath-exe y cuantizado a GGUF por bartowski. El modelo está especializado en una tarea muy concreta: seleccionar la llamada a herramienta (tool call) adecuada en el contexto de agentes de voz telefónicos y atención al cliente, para después responder con una única frase corta pensada para ser leída en voz alta. Se entrenó sobre el dataset nvidia/When2Call, orientado a decidir cuándo invocar una función.

Con 1.728.801.600 parámetros reales según safetensors (el autor indica 2B en el checkpoint de origen), es un modelo pequeño que cabe holgadamente en hardware de consumo. Su relevancia radica en la especialización: en lugar de competir como modelo generalista, optimiza el enrutamiento de herramientas y la brevedad de respuesta, dos requisitos críticos en pipelines de voz donde la latencia y la concisión importan más que la profundidad de razonamiento.

La ficha describe la versión cuantizada publicada por bartowski, que ofrece un abanico de cuantizaciones GGUF con imatrix desde bf16 (3,47 GB) hasta IQ3_M (0,93 GB), lo que permite desplegarlo en entornos con recursos muy limitados. El modelo solo soporta inglés y su licencia es LFM 1.0 (lfm1.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI LFM3-1.7B); detalles internos no disponibles |
| Parámetros totales | 1.728.801.600 (dato real de safetensors); el autor indica 2B en el checkpoint de origen |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, Q4_K_S, IQ4_XS, IQ3_M |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM 1.0 (lfm1.0) |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp b12951); pesos originales del modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B de LiquidAI y se ajusta mediante LoRA (tag `lora` en la model card) para la tarea de selección de herramientas y generación de respuesta hablada. La model card no detalla la arquitectura interna del LFM3 base (si es transformer denso convencional o una variante híbrida), por lo que ese dato no está disponible. Tampoco se especifican el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la referencia a nvidia/When2Call.

El dataset When2Call está orientado a la decisión de cuándo invocar una función, lo que explica el enfoque del ajuste: el modelo aprende a mapear el turno del usuario a la herramienta correcta y a emitir después una frase breve apta para síntesis de voz. La model card indica que no usa decodificación especulativa. Las cuantizaciones se generaron con imatrix, lo que permite conservar mejor la calidad en los tamaños reducidos.

## Capacidades

- Selección de llamadas a herramientas (tool calling) y function calling en el contexto de agentes de voz y atención al cliente.
- Generación de respuestas de una sola frase corta, pensadas para ser leídas en voz alta por un sintetizador.
- Formato de prompt basado en etiquetas im_start/im_end con soporte para definiciones de herramientas en bloque tools.
- Modo de razonamiento previo mediante etiquetas think antes de la respuesta final.
- Procesamiento exclusivamente de texto (no hay soporte de visión ni audio nativo).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de agentes multi-paso más allá del enrutamiento puntual de herramienta más respuesta.

## Casos de uso

- Agentes de voz telefónicos: el modelo recibe el turno transcrito del usuario y el catálogo de herramientas disponibles, selecciona la función correcta y devuelve una frase breve para el TTS, reduciendo la latencia percibida en la llamada.
- Atención al cliente automatizada: enrutamiento de la petición del cliente a la herramienta adecuada (consulta de pedido, cambio de dirección, etc.) con una confirmación hablada concisa.
- Enrutamiento de intenciones en IVR: sustitución de árboles de decisión rígidos por una selección dinámica de funciones basada en el lenguaje natural del usuario.
- Asistentes de reservas y citas: el modelo decide si debe llamar a una función de consulta de disponibilidad o de creación de cita y responde con una frase de confirmación.
- Integración en pipelines de voz de baja latencia: al ser un modelo de 1,7B cuantizado a Q4_K_M (1,12 GB), puede ejecutarse en el mismo nodo que el motor de reconocimiento y síntesis de voz.
- Prototipado de flujos de function calling: sirve como banco de pruebas para diseñar catálogos de herramientas y prompts de sistema antes de migrar a modelos mayores.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones IQ3_M (0,93 GB) e IQ4_XS (1,00 GB) permiten ejecutarlo en equipos de gama baja o en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB con cuantizaciones Q4 (Q4_K_M 1,12 GB, IQ4_XS 1,00 GB); alrededor de 1,9 GB con Q8_0 (1,85 GB); 3,47 GB con bf16.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre es suficiente; también funciona en CPU. Para mayor throughput, una RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (versión b12951 o posterior), Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Actuate-LFM3-1.7B (esta ficha) | 1,73B | No disponible | Tool calling para voz y atención al cliente | LFM 1.0 | GGUF en Hugging Face |
| LFM3-1.7B (base, LiquidAI) | ~1,7B | No disponible | Modelo generalista | LFM 1.0 | Pesos en Hugging Face |
| Alternativas de tool calling de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un ajuste fino muy especializado: fuera del dominio de tool calling para voz y atención al cliente, su calidad generalista probablemente sea inferior a la del modelo base.
- Riesgo de alucinación en la selección de herramientas: puede invocar funciones inexistentes o con parámetros incorrectos si el catálogo no está bien definido en el prompt.
- La licencia LFM 1.0 impone restricciones que deben revisarse antes de un uso comercial; no es una licencia permisiva tipo Apache o MIT.
- No se documentan la longitud de contexto ni el comportamiento en conversaciones largas, lo que limita su uso en diálogos multi-turno extensos sin validación previa.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- La model card indica "2B" en el checkpoint de origen pero los safetensors reales son 1,73B; conviene verificar el comportamiento con el tokenizador y la configuración exactos del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/srinath-exe_Actuate-LFM3-1.7B-GGUF
- Modelo base del ajuste: https://huggingface.co/srinath-exe/Actuate-LFM3-1.7B
- llama.cpp (release b12951): https://github.com/ggml-org/llama.cpp/releases/tag/b12951
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/When2Call
- Cuantización recomendada Q4_K_M: https://huggingface.co/bartowski/srinath-exe_Actuate-LFM3-1.7B-GGUF/blob/main/srinath-exe_Actuate-LFM3-1.7B-Q4_K_M.gguf
