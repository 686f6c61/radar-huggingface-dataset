# alonewolf001/prism-roleplay-2-mini

## Resumen

Prism Roleplay 2 Mini es un modelo de rol conversacional derivado de Qwen3-4B mediante ajuste fino con LoRA. Lo publica el autor alonewolf001 bajo el identificador `alonewolf001/prism-roleplay-2-mini`, y forma parte de la familia "Prism" (versión reducida de Prism Roleplay 2 Small, de 8B). Su propósito es ofrecer personajes coherentes en equipos modestos, incluidos portátiles de gama baja, con soporte opcional de pensamientos internos y seguimiento del estado emocional mediante herramientas.

El modelo hereda la arquitectura transformer de Qwen3-4B, con 4.000 millones de parámetros y una ventana de contexto de 3.072 tokens usada durante el entrenamiento (la arquitectura base de Qwen3-4B soporta hasta 32.768 tokens). Se distribuye en varios formatos —MLX en precisión mixta y GGUF en Q4_K_M, Q5_K_M y Q8_0— para facilitar su ejecución con mlx-lm, llama.cpp, Ollama y LM Studio. La licencia es Apache 2.0 y el idioma soportado es únicamente inglés.

Su relevancia radica en que demuestra que un ajuste LoRA de bajo rango (r=16) sobre una base de 4 bits puede mejorar de forma medible el rol de personaje (51 victorias frente a 8 derrotas en juicio ciego contra Qwen3-4B sin ajustar) con un consumo de memoria muy reducido (2,5 GB en Q4_K_M). Es, por tanto, una opción práctica para prototipos de chatbots de personaje en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste LoRA sobre la base |
| Parametros totales | 4B (según la model card; el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 3.072 tokens en entrenamiento; la base Qwen3-4B soporta hasta 32.768 tokens |
| Tipos de cuantizacion | MLX mixta (capas ajustadas 6 bits, resto 4 bits); GGUF Q4_K_M, Q5_K_M y Q8_0 |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-4B-4bit` y se ajusta con LoRA de rango 16, escala 20, aplicado a 16 capas, con tasa de aprendizaje 2e-5, 4.304 pasos a lote 1 y secuencias de hasta 3.072 tokens. La pérdida se calcula únicamente sobre la respuesta final en las filas de chat. El resultado es una build MLX en precisión mixta (capas ajustadas a 6 bits, resto a 4 bits) cuya pérdida en validación (80 filas) es 2,197, frente a 2,195 del adaptador sin fusionar y 4,057 de la base Q4 sin ajustar. Los archivos GGUF se generan a partir del modelo fusionado.

Los datos de entrenamiento son las mismas 4.304 filas que en Prism Roleplay 2 Small, con mezcla de escenas individuales de rol, chats multiturno con historiales acortados, respuestas de memoria basadas en `jihyoung/ConversationChronicles`, anotaciones de estado emocional, pensamientos internos y conversaciones con personajes de dominio público. Las fuentes de generación incluyen modelos docentes como NVIDIA Nemotron 3 Super/Ultra/Nano, MiniMax M3.1 Flash, GLM 5.3, StepFun Step 5 Preview y Kimi K3. No se indica el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con estilo de personaje y coherencia de escena.
- Rol de personaje con historial multiturno y respuestas en primera persona.
- Llamada a herramientas (tool calling) mediante el formato Jinja de llama.cpp y el chat template de Qwen3.
- Herramienta opcional `inner_thoughts` para generar pensamientos internos del personaje.
- Herramienta opcional `track_state` para anotar y seguir el estado emocional a lo largo de la conversación.
- Respuestas de memoria dentro de la escena (resúmenes y recuerdos del personaje).
- Capacidad de razonamiento nativa heredada de Qwen3; el cuadro de pensamiento no debe desactivarse en la plantilla de chat.
- No dispone de visión, audio ni capacidades multimodales.
- No está entrenado para otros idiomas distintos del inglés.

## Casos de uso

- Chatbots de personaje en portátiles modestos: con 2,5 GB en Q4_K_M o 2,67 GB en MLX puede ejecutarse en Apple Silicon y CPU, manteniendo personajes coherentes con 3.072 tokens de contexto.
- Videojuegos narrativos o novelas visuales independientes: se puede integrar un modelo local que responda en rol a entradas de jugador sin depender de APIs externas.
- Entornos de simulación educativa (entrevistas, simulaciones históricas o de atención al público) en inglés, donde el rol del interlocutor importa más que el conocimiento factual.
- Generación de diálogos para escritores y guionistas: el modelo produce respuestas de personaje para escenas y mantiene el tono mediante el historial de la conversación.
- Prototipado de agentes conversacionales con tool calling: usando las variantes MLX o GGUF Q5/Q8, el modelo invoca de forma fiable `inner_thoughts` y `track_state` (12/12 escenas cada una en las builds MLX, Q8_0 y Q5_K_M).
- Evaluación e investigación sobre eficiencia de ajuste LoRA: el repositorio publica las métricas de un juicio ciego y la configuración exacta de entrenamiento, útil como referencia reproducible para investigadores.
- Demo local con llama.cpp u Ollama: `llama-server -hf alonewolf001/prism-roleplay-2-mini:Q5_K_M --jinja` sirve el modelo con las herramientas activas en un solo archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta una evaluación comparativa de rol con juez ciego (`nvidia/nemotron-3.5-super-vl-120b-a12b`, con razonamiento activado), 76 pares a partir de 38 prompts escritos a mano, 2 muestras por prompt y orden invertido:

| Comparación | Estándar (victorias Mini / otras / empates) | Neutral en longitud |
|---|---|---|
| Mini vs Qwen3-4B sin ajustar | 52 / 7 / 17 | 51 / 8 / 17 |
| Mini vs Prism Roleplay 2 Small (8B) | 12 / 41 / 23 | 9 / 39 / 28 |

El modelo gana de forma clara al Qwen3-4B base y pierde con regularidad frente a la versión Small de 8B. En memoria su punto más débil frente a Small es notable: 1 victoria, 13 derrotas y 2 empates en la evaluación neutral en longitud. No se realizó evaluación humana.

## Requisitos de hardware

- Q4_K_M (2,50 GB) y MLX 4/6 bits (2,67 GB): aptos para portátiles con 8 GB de RAM unificada o GPU de 4-6 GB de VRAM; funcionan en Apple Silicon, CPU x86 y GPUs modestas como RTX 3050 o GTX 1650.
- Q5_K_M (2,89 GB): ideal para portátiles con 8-16 GB de RAM; funciona en GPUs de 6-8 GB como RTX 3060 o RTX 4060.
- Q8_0 (4,28 GB): requiere 8 GB de VRAM o RAM libre; encaja en RTX 4060 Ti (8 GB), RTX 4070 o GPUs superiores.
- No necesita GPUs de datacenter (A100, H100); es un modelo de borde y consumo.
- Despliegue: mlx-lm y MLX en macOS; llama.cpp, Ollama y LM Studio con los archivos GGUF; vLLM y TGI no están verificados en el repositorio, pero deberían soportar Qwen3 LoRA fusionado.
- Rendimiento medido: con `llama-bench` en un Apple M4 (solo CPU, 4 hilos) y Q4_K_M, unos 24 tokens por segundo generando y 40 tokens por segundo leyendo el prompt. En un portátil de gama baja se espera rendimiento inferior; no se ha medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism Roleplay 2 Mini | 4B | 3.072 (entrenamiento) | 51-8 sobre Qwen3-4B base; pierde 9-39 frente a Small | Apache 2.0 | HF (MLX + GGUF) |
| Qwen3-4B (base) | 4B | 32.768 | Referencia: 7-52 frente a Mini | Apache 2.0 | HF oficial |
| Prism Roleplay 2 Small | 8B | No disponible | Superior a Mini (39-9) | Apache 2.0 | HF |
| Ling 3.0 tiny (MoE con KDA, probado y no publicado) | No disponible | No disponible | 23-35 frente a Mini en la evaluación interna | No disponible | No publicado |

## Limitaciones y advertencias

- Solo soporta inglés; cualquier conversación en castellano degradará la calidad.
- La evaluación se hizo con un único juez automático y sin participantes humanos; los resultados deben tomarse como orientativos.
- El archivo GGUF Q4_K_M no invoca la herramienta `inner_thoughts` en ninguna de las 12 escenas probadas (0/12) y solo invoca `track_state` en 9/12. Si se necesitan herramientas, usar MLX, Q5_K_M o Q8_0.
- El modelo base Qwen3 tiene sesgos de entrenamiento; el ajuste de rol no corrige esos sesgos y puede reforzar estereotipos si los prompts los introducen.
- Riesgo de alucinación habitual en modelos de 4B, más acusado en conocimiento factual y nombres propios.
- La memoria de largo plazo es el área más débil frente a la versión Small; no conviene usarlo en escenas con muchos turnos previos extensos.
- Los datos provienen parcialmente de modelos docentes con sus propios términos (MiniMax Community License, NVIDIA Nemotron); aunque la licencia del modelo es Apache 2.0, conviene revisar esos términos antes de redistribuir los datos derivados.
- La salida en bruto de MLX puede comenzar con un bloque vacío de etiquetas think que debe eliminarse; no se debe desactivar el razonamiento en la plantilla de chat.
- El repositorio tiene 12,3 GB y no hay descargas ni likes: el soporte de la comunidad es nulo y no existe un mantenimiento garantizado.
- El tamaño del repositorio no debe confundirse con el tamaño del modelo; el conteo de parámetros del repositorio no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/alonewolf001/prism-roleplay-2-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo hermano Prism Roleplay 2 Small: https://huggingface.co/VertexAGI/prism-roleplay-2-small
- Discusión que originó el modelo: https://huggingface.co/VertexAGI/prism-roleplay-2-small/discussions/2
- Dataset ConversationChronicles: https://huggingface.co/datasets/jihyoung/ConversationChronicles
- Licencia MiniMax M3.1-Flash (datos docentes): https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE
- Perfil del usuario señalado en la model card: https://huggingface.co/Ashwin097
