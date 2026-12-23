# ggufvault/SmolSwarm-9B-i1-GGUF

## Resumen

SmolSwarm-9B-i1-GGUF es una cuantización GGUF en formato IQ4_XS del modelo SmolSwarm-9B, desarrollado por el usuario ggufvault a partir del modelo base HuggingFaceSwarms/SmolSwarm-9B, cuya línea de ascendencia es Qwen/Qwen3.5-9B. Se trata de un modelo de 9.410 millones de parámetros (8.953.803.264 en los metadatos del Hub) con arquitectura Qwen3_5ForConditionalGeneration, orientado a generación de texto y a razonamiento matemático mediante un enfoque de "enjambre de agentes" (multi-agent / agent-swarm) con SFT.

El modelo está pensado para ejecutarse localmente en entornos como llama.cpp, Ollama, LM Studio, Jan u Open WebUI, gracias a su cuantización compacta no lineal con protección de tensores de salida y embeddings en Q8_0. La cuantización se ha calibrado con un corpus híbrido (chat + tool calling + código + chain-of-thought), lo que preserva el comportamiento conversacional y de razonamiento del modelo original.

Su relevancia radica en que permite desplegar un modelo de ~9B con capacidades de razonamiento matemático colaborativo (Team@4) en hardware de consumo, con licencia Apache 2.0 y compatibilidad con el ecosistema GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration |
| Parámetros totales | 9,41B (8.953.803.264 en metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (i1-GGUF, iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, un transformer denso derivado de Qwen3.5-9B. El modelo base SmolSwarm-9B ha sido ajustado mediante SFT sobre el dataset HuggingFaceSwarms/FineSwarms-Math, con un enfoque de entrenamiento orientado a razonamiento matemático y coordinación multi-agente (agent swarm). Las etiquetas del repositorio indican soporte de plantilla ChatML estilo Qwen con modo "thinking-ready" (etiquetas think) y capacidad image-text-to-text heredada de la arquitectura base.

La cuantización IQ4_XS se ha generado con llama.cpp usando el método iMatrix y un perfil de protección de tensores (kaggle_27b_q8, corpus de referencia bartowski_v6). El corpus de calibración es un mix estratificado de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, que combina chat multi-turno, function/tool calling, chain-of-thought matemático y fragmentos de código. La plantilla de chat Jinja2 (7.756 caracteres) está embebida en el GGUF y es compatible con `--jinja`.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Razonamiento matemático, con resultados destacados en benchmarks de matemáticas (AoPS-400, SmallMath-600).
- Razonamiento multi-agente / enjambre: el modelo está entrenado para coordinarse en equipos de agentes (Team@4) con tablero de comunicación, @mentions y publicación de respuestas finales.
- Soporte de tool calling / function calling mediante formato `<tool_call>` en la plantilla de chat.
- Modo "thinking" (etiquetas think) heredado de Qwen3.5.
- Capacidad image-text-to-text (según tags del repositorio), aunque el pipeline declarado es text-generation.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición (estilo AoPS) en modo solo o en equipos de agentes, aprovechando su entrenamiento específico en FineSwarms-Math.
- Sistemas multi-agente locales: desplegar varios agentes SmolSwarm-9B en Ollama o llama.cpp que se coordinen mediante un tablero de mensajes para resolver tareas complejas de razonamiento.
- Asistente de código en local: gracias al corpus de calibración con instrucciones de Python y soporte de tool calling, puede integrarse en flujos de generación de código asistida en IDE con LM Studio o Jan.
- Chat conversacional privado: inferencia local en GPU de consumo con plantilla ChatML, adecuado para entornos con requisitos de privacidad.
- Automatización de razonamiento por pasos: usar el modo thinking para pipelines de chain-of-thought en tareas de análisis y verificación.
- Evaluación e investigación de agent swarms: el modelo sirve como banco de pruebas para estudiar comportamientos emergentes de coordinación entre agentes (publicación en tablero, seguimiento de @mentions).
- Prototipado de function calling: validar herramientas y esquemas JSON en entornos locales antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras pre-cuantización):

| Benchmark | Método | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50,5 | **58,0** |
| | Serial solo (token-matched) | **65,5** | 65,0 |
| | Team@4 | 67,7 | **76,0** |
| SmallMath-600 (unseen) | Solo | 69,9 | **73,8** |
| | Serial solo (token-matched) | 78,8 | **80,3** |
| | Team@4 | 80,5 | **85,2** |

Comportamiento del tablero Team@4 (Base → SmolSwarm):

| Métrica | AoPS-400 | SmallMath-600 |
|---|---:|---:|
| Agentes que publican al menos una vez | 62,2% → **88,1%** | 33,8% → **82,0%** |
| Respuesta final publicada en el tablero | 38,8% → **62,1%** | 28,3% → **72,6%** |
| @mentions con seguimiento | 55,2% → **62,8%** | 51,7% → **59,1%** |
| Publicaciones por problema | 6,1 → **9,1** | 2,5 → **7,1** |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada para IQ4_XS: aproximadamente 5-5,5 GB de pesos, más overhead de contexto KV (variable según longitud de contexto).
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, así como en Apple Silicon con 16 GB o más de memoria unificada.
- GPU de datacenter recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (compatibles con GGUF y plantilla Jinja2 con `--jinja`).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolSwarm-9B-i1-GGUF (IQ4_XS) | 9,41B | no disponible | Apache 2.0 | GGUF (llama.cpp, Ollama, LM Studio) | Cuantización IQ4_XS con iMatrix; enfoque multi-agente |
| Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 | Pesos completos | Modelo base sin ajuste de enjambre; referencia en benchmarks |
| SmolSwarm-9B (base sin cuantizar) | 9,41B | no disponible | Apache 2.0 | Safetensors | Versión completa, mayor VRAM requerida |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado principalmente en inglés; no se garantiza rendimiento en castellano u otros idiomas.
- La cuantización IQ4_XS introduce pérdida de precisión frente a los pesos originales; los benchmarks mostrados corresponden al modelo base pre-cuantización.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en razonamiento matemático fuera de dominio.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usar en tareas de contexto largo.
- El comportamiento multi-agente (Team@4) requiere infraestructura de coordinación (tablero, orquestador) que no viene incluida en el GGUF.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Qwen3.5 puede tener condiciones adicionales; conviene revisar la licencia del modelo original.
- La etiqueta image-text-to-text sugiere capacidades de visión, pero el pipeline declarado es text-generation; no hay documentación de uso multimodal en la información proporcionada.
- El repositorio tiene 0 likes y ~1004 descargas; es una cuantización de terceros, no oficial del autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
