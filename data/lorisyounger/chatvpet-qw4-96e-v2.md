# LorisYounger/ChatVPet-qw4-96e-v2

## Resumen

ChatVPet-qw4-96e-v2 es un modelo de lenguaje entrenado por LorisYounger como motor de diálogo para la mascota virtual "Loris" del juego *Virtual Pet Simulator* (ChatVPet). Es un fine-tuning del modelo base Qwen/Qwen4-35B-A3B y combina texto e imagen (pipeline image-text-to-text) para interpretar capturas de pantalla del juego y responder con protocolos propietarios del personaje, incluyendo etiquetas de delegación de herramientas, expresiones faciales y referencias de memoria.

El modelo se construye sobre un MoE podado de Qwen4: 40 capas, 96 expertos enrutados por capa con 8 activos por token, contando con aproximadamente 35.820 millones de parámetros totales según los metadatos del Hub. El autor indica un texto troncal de unos 14,9B de parámetros y un perfil de cómputo efectivo comparable a un modelo 3B, además de una tabla de embeddings por capa (`per_layer_token_embd`) de unos 20,5B de parámetros que, tras conversión a GGUF, permanece en RAM y no consume VRAM.

La relevancia radica en que es un caso de estudio de fine-tuning de un MoE para una tarea de diálogo altamente protocolizada con validación formal en C# (`ChatVPet.ChatProcess.ChatProtocol.TryParse`). El autor reporta un 94,8% de aprobación en protocolo sobre un conjunto de 749 pruebas y pérdidas de validación en torno a 1,67. La licencia es Apache 2.0 y solo soporta chino simplificado, chino tradicional característico e inglés parcial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE podada, 40 capas, 96 expertos enrutados por capa (8 activos), con módulo de visión heredado y tabla `per_layer_token_embd` (~20,5B) |
| Parametros totales | 35.818.870.675 (metadatos Hub); texto troncal ~14,9B según el autor |
| Parametros activos | 8 de 96 expertos por capa; el autor describe cómputo efectivo ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales depositados); GGUF Q5_K_M y Q6_K recomendados por el autor; `mmproj` F16 para visión |
| Idiomas soportados | chino simplificado (principal), chino tradicional, inglés parcial |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 fragmentos, ~67 GB; tamaño de repo 71,7 GB) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen4-35B-A3B (variante MoE de la familia Qwen4), al que se aplicó una poda de expertos de baja frecuencia: se conservan 40 capas y 96 expertos enrutados por capa con 8 activos por token. Se mantienen los pesos visuales originales de Qwen4 para procesamiento de imagen, y se añade una tabla de embeddings por capa (`per_layer_token_embd`) de ~20,5B de parámetros. La salida respeta un protocolo propietario del juego con una primera línea etiquetada (por ejemplo `[delegate][expression:cheerful]`) seguida de un cuerpo de diálogo plano.

El entrenamiento combina datos reales autorizados por jugadores y muestras sintéticas construidas según la lógica real de `ChatVPet.ChatProcess`, cubriendo conversaciones multiturno, compresión de historial, recuperación de memoria, cambios de intención, eventos del juego y retornos de herramientas. Todos los ejemplos pasan por un validador C# (`ChatProtocol.TryParse`) antes de entrar en la fase de entrenamiento. El autor no publica el número de tokens de entrenamiento ni los detalles del proceso de RLHF o DPO; los datos no están disponibles para descarga pública.

## Capacidades

- Generación de texto conversacional orientado a una personalidad concreta (mascota virtual "Loris").
- Emisión de etiquetas de protocolo propietario (`[delegate]`, expresiones faciales, referencias tipo `[recall]`).
- Comprensión de imagen (heredada de Qwen4) para interpretar capturas de pantalla del juego.
- Gestión de diálogos multiturno con historial comprimido, resúmenes acumulados y recuperación de memoria.
- Adaptación a eventos del juego (activar, detener y cambiar actividades de estudio, trabajo o juego).
- Detección de interrupciones manuales y reacciones a interacciones del usuario.
- Multilingüe parcial: chino simplificado, chino tradicional e inglés.
- No se documenta soporte de tool calling en sentido convencional; la delegación se hace a través de etiquetas del protocolo. El autor recomienda que las operaciones de compra, consulta de precios y alimentación las gestione un modelo aparte.

## Casos de uso

- Diálogo de mascota virtual en juegos: integración directa en *Virtual Pet Simulator* mediante el plugin `LorisYounger/ChatVPet`, con gestión de la conversación multiturno y etiquetas de expresión y acción.
- Gestión de actividades dentro del juego: el modelo puede iniciar, detener y cambiar actividades (estudiar, trabajar, jugar) emitiendo las etiquetas de protocolo adecuadas.
- Comprensión de la escena mediante imagen: al conservar los pesos visuales de Qwen4, puede recibir capturas de pantalla para interpretar el estado del juego y ajustar la respuesta.
- Interacción con memoria y diario: soporta historiales comprimidos con resúmenes acumulados, citas y entradas de diario, lo que permite mantener coherencia a lo largo de sesiones largas.
- Asistentes personales con personalidad definida: la combinación de system prompt (`system_prompt.txt`) y protocolo etiquetado permite montar personajes con reglas de comportamiento estables.
- Evaluación de técnica de poda MoE y fine-tuning protocolizado: sirve como caso reproducible para experimentar con poda de expertos y validación estructural en salida.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Pérdida de validación (media por token de respuesta) | 1,66717 | 1.462 conversaciones de validación antiguas (36.710 tokens de respuesta) |
| PPL de validación | 5,29715 | Mismo conjunto que la fila anterior |
| Pérdida media por conversación | 1,48580 (multiturno: 1,69751) | 1.462 conversaciones / 484 multiturno |
| Regresión núcleo del asistente | 443/464 (95,5%) | Chino y inglés, actividades, tienda, capturas, memoria, recibos y clics |
| L0–L6 de diálogo largo | 138/140 (98,6%) | Incluye compresión con resumen y diario (78/80) |
| Contexto largo especializado | 129/145 (89,0%) | Excluidas 10 preguntas sin diario inyectado |
| Total de pruebas | 710/749 (94,8%) | C# `ChatProtocol.TryParse` válido en 746/749 |
| Muestra de estilo antiguo | 80/80 | Protocolo C# aprobado en todas |

No hay resultados MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Pesos BF16 completos: ~67 GB en 33 fragmentos safetensors (repo de 71,7 GB), incompatible con GPU de consumo en BF16; requiere A100 80 GB, H100 u orientado a memoria externa.
- Cuantización GGUF Q5_K_M o Q6_K (variante recomendada por el autor para escritorio): encaja en GPU de consumo de 24 GB como RTX 3090 o RTX 4090, siempre que la tabla `per_layer_token_embd` se mantenga en RAM.
- Opción de menor máquina: cuantizaciones más agresivas no están documentadas por el autor; Q5_K_M/Q6_K son las recomendadas explícitamente.
- El módulo de visión opcional (`mmproj-ChatVPet-qw4-96e-v2-F16.gguf`) añade consumo adicional; si se externaliza a un modelo visual separado, el perfil de memoria se reduce.
- Opciones de despliegue: transformers con soporte `Qwen4MoeForConditionalGeneration`; llama.cpp o cualquier motor GGUF para las variantes cuantizadas. No se documenta compatibilidad específica con vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput no disponibles; el autor solo comenta que el perfil de cómputo efectivo se aproxima a un modelo 3B y supera al modelo denso anterior de 9B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatVPet-qw4-96e-v2 | 35,82B totales, ~14,9B texto troncal, ~3B cómputo efectivo | no disponible | Diálogo de mascota virtual con protocolo propio | Apache 2.0 | Hugging Face + GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Modelo base generalista multimodal | Apache 2.0 (según el repo de origen) | Hugging Face |
| Qwen4 (versión densa 9B, mencionada por el autor) | ~9B | no disponible | Diálogo multimodal general | no disponible | no disponible |
| Otros ChatVPet v1 | no disponible | no disponible | Protocolo del mismo juego | Apache 2.0 (según repo del proyecto) | Hugging Face |

Los datos comparativos concretos de benchmarks frente a los modelos anteriores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El autor reconoce errores ocasionales en tareas numéricas ("算错账") y contaminación de chino en respuestas en inglés (alrededor de 5 respuestas de 48 en pruebas de inglés).
- Repetición en decodificación voraz: con `temperature=0` se observan repeticiones en respuestas largas. Recomendación del autor: `temperature=0.7`, `top_p=0.9`, `repeat_penalty=1.08` o `frequency_penalty=0.2`, `max_tokens=512`.
- Soporte de inglés parcial; en diálogos largos pueden aparecer caracteres chinos.
- Las operaciones del juego (compras, consultas de precios, alimentación) no se recomiendan a este modelo; el autor sugiere delegarlas a un modelo aparte.
- Longitud de contexto no publicada; no apto para tareas genéricas fuera del dominio del asistente.
- Los datos de entrenamiento no son públicos, lo que limita la reproducibilidad del fine-tuning.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen4 y hereda sus condiciones del autor de base.
- Es un fine-tuning sobre un MoE podado; los errores de poda y de protocolo pueden aparecer en casos raros no cubiertos por las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2
- Repositorio GGUF cuantizado: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto y plugin ChatVPet: https://github.com/LorisYounger/ChatVPet
- Protocolo de entrenamiento: https://github.com/LorisYounger/ChatVPet/blob/main/TrainingProtocol.md
- Informe de evaluación: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2/blob/main/evaluation.json
- Informe de pérdidas: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2/blob/main/loss-report.json
- Prompt de sistema: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2/blob/main/system_prompt.txt
- Licencia: https://huggingface.co/LorisYounger/ChatVPet-qw4-96e-v2/blob/main/LICENSE
