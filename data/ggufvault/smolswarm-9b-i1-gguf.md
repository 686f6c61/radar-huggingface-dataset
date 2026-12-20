# ggufvault/SmolSwarm-9B-i1-GGUF

## Resumen

SmolSwarm-9B-i1-GGUF es la versión cuantizada en formato GGUF (perfil `IQ4_XS` con protección de tensores `Q8_0` en embeddings y salidas) del modelo SmolSwarm-9B, publicado por el usuario ggufvault. El modelo original lo desarrolla HuggingFaceSwarms y está afinado mediante SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math, partiendo de la línea base Qwen/Qwen3.5-9B. Su propósito es el razonamiento matemático y la cooperación multiagente: el modelo está entrenado para participar en "enjambres" de agentes que comparten un tablero de comunicación y resuelven problemas de forma colectiva.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 9.410 millones de parámetros con capacidades de razonamiento matemático y orquestación multiagente en hardware de consumo, gracias a la cuantización IQ4_XS (tamaño de repositorio de 6,1 GB). La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML compatible con etiquetas think y con soporte de tool calling mediante bloques `<tool_call>`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, multimodal image-text-to-text segun tags) |
| Parametros totales | 9.410 millones (8.953.803.264 segun metadatos del Hub; la model card indica 9.41B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (i1-GGUF con iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano ggufvault/SmolSwarm-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base SmolSwarm-9B deriva de Qwen/Qwen3.5-9B y se ha afinado con SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math, orientado a razonamiento matemático y a comportamiento cooperativo en equipos de agentes. La cuantización IQ4_XS se ha generado con llama.cpp usando una matriz de importancia (iMatrix) y el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid), que mezcla conversación multiturno, tool calling, razonamiento matemático de cadena de pensamiento y fragmentos de código (Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). Se protegen con Q8_0 los tensores de embedding y de salida para limitar la degradación de calidad.

La plantilla de chat es ChatML con etiquetas think (formato Qwen), con tokens de parada `<|im_end|>` y `<|im_start|>`, y admite invocación de herramientas mediante bloques `<tool_call>` con argumentos JSON. Los valores por defecto de muestreo del `generation_config.json` son `temperature=1.0`, `top_p=1.0` y `top_k=40`. No se dispone de datos sobre el número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Razonamiento matemático reforzado mediante SFT sobre FineSwarms-Math, con soporte de etiquetas think para cadenas de pensamiento.
- Cooperación multiagente: el modelo está entrenado para publicar mensajes en un tablero compartido, responder a menciones @ y seguir protocolos de equipo (Team@4).
- Soporte de tool calling y function calling con bloques `<tool_call>` en JSON.
- Capacidad multimodal declarada en los tags (image-text-to-text) y en la plantilla Jinja, que contempla mensajes con imágenes; no hay más detalle disponible.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Resolución colaborativa de problemas matemáticos: desplegar 4 instancias del modelo como equipo Team@4 con un tablero compartido para abordar problemas de competición; los benchmarks del modelo base muestran mejoras de 58,0 a 76,0 en AoPS-400 frente a la ejecución en solitario.
- Tutoría matemática local: usar el modelo en Ollama o LM Studio para explicar paso a paso problemas de álgebra y cálculo, aprovechando las etiquetas think para mostrar el razonamiento.
- Asistente de programación con herramientas: integrar el modelo en un pipeline que invoque funciones mediante `<tool_call>` para ejecutar código Python, consultar APIs o validar resultados numéricos.
- Orquestación de agentes en flujos de trabajo: emplear el modelo como agente participante en un sistema multiagente que reparte subtareas y consolida respuestas en un tablero común.
- Análisis de documentos con imágenes: aprovechar la capacidad image-text-to-text declarada para extraer información de figuras o gráficos en entornos sin conexión.
- Prototipado de investigación en IA: evaluar estrategias de enjambre (número de agentes, protocolos de comunicación) en hardware de consumo gracias al tamaño reducido del GGUF.
- Chatbot técnico en inglés para soporte interno: conversaciones multiturno con tool calling para consultar bases de conocimiento locales.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base antes de la cuantización, copiados de la model card de HuggingFaceSwarms/SmolSwarm-9B:

| Benchmark | Metodo | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50,5 | 58,0 |
| AoPS-400 | Serial solo (token-matched) | 65,5 | 65,0 |
| AoPS-400 | Team@4 | 67,7 | 76,0 |
| SmallMath-600 (no visto) | Solo | 69,9 | 73,8 |
| SmallMath-600 (no visto) | Serial solo (token-matched) | 78,8 | 80,3 |
| SmallMath-600 (no visto) | Team@4 | 80,5 | 85,2 |

Comportamiento del tablero en Team@4 (base → SmolSwarm): agentes que publican al menos una vez 62,2% → 88,1% en AoPS-400 y 33,8% → 82,0% en SmallMath-600; respuesta final publicada 38,8% → 62,1% y 28,3% → 72,6%; menciones @ respondidas 55,2% → 62,8% y 51,7% → 59,1%; publicaciones por problema 6,1 → 9,1 y 2,5 → 7,1.

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 5,5-6,5 GB para el archivo IQ4_XS (repositorio de 6,1 GB) más overhead de contexto KV; con contexto largo puede requerir 8-10 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM; en 6 GB puede funcionar con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-i1-GGUF (este) | 9,41B | No disponible | Razonamiento matematico y multiagente, GGUF IQ4_XS | Apache 2.0 | Hugging Face (ggufvault) |
| Qwen/Qwen3.5-9B | 9B (aprox.) | No disponible | Modelo base generalista | No disponible en la informacion | Hugging Face |
| ggufvault/SmolSwarm-9B-GGUF | 9,41B | No disponible | Mismo modelo en K-quants estaticos (Q8_0 a Q4_K_M) | Apache 2.0 | Hugging Face (ggufvault) |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La cuantización IQ4_XS introduce pérdida de precisión frente al modelo en BF16/FP16; los benchmarks mostrados son del modelo base, no de la versión cuantizada.
- Riesgo de alucinación en razonamiento matemático y tool calling, especialmente en problemas fuera del dominio de entrenamiento.
- El entrenamiento SFT sobre un dataset matemático puede reducir el rendimiento en tareas generales de conversación o código frente al Qwen3.5-9B original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del dataset FineSwarms-Math.
- El comportamiento multiagente depende de una infraestructura externa (tablero compartido, protocolo de mensajes) que no viene incluida en el GGUF.
- No se dispone de información sobre la longitud de contexto máxima ni sobre el rendimiento en tareas multimodales tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Repositorio de K-quants: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Línea base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
