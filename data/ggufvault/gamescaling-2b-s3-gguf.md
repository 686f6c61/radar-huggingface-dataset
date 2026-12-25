# ggufvault/GameScaling-2B-S3-GGUF

## Resumen

GameScaling-2B-S3-GGUF es la versión cuantizada en formato GGUF del modelo multimodal THUSI-Lab/GameScaling-2B-S3, publicada por el usuario ggufvault. Se trata de un modelo de 2,72 mil millones de parámetros (2.390.384.448 según los metadatos del Hub), construido sobre la arquitectura Qwen3_5ForConditionalGeneration, que procesa entradas de texto e imagen (pipeline image-text-to-text) y está orientado a tareas de agente en videojuegos y agentes encarnados, con soporte para control mediante teclado y ratón.

El modelo nace de un proceso de continued pretraining sobre Qwen/Qwen3.5-2B y se distribuye en cuantizaciones K-quant estáticas (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de gama alta. La versión i-quant (IQ4_NL, IQ4_XS, IQ3_M, entre otras) se publica en un repositorio separado.

Su relevancia radica en que combina un tamaño reducido (apto para equipos de consumo), capacidades de visión y un entrenamiento específico para agentes que interactúan con entornos de juego, un nicho donde la mayoría de los modelos multimodales disponibles superan ampliamente los 7B. La licencia Apache 2.0 y el formato GGUF facilitan su integración en pipelines de inferencia locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, base Qwen3.5-2B) |
| Parámetros totales | 2,72B (2.390.384.448 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M (estáticas); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1 separado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector mmproj para visión) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, una arquitectura transformer multimodal que acepta texto, imágenes y vídeo como entrada, con marcadores especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) gestionados en la plantilla de chat. El modelo base THUSI-Lab/GameScaling-2B-S3 procede de un continued pretraining sobre Qwen/Qwen3.5-2B, orientado a tareas de agente en juegos (game-agent, embodied-agent, keyboard-mouse).

La cuantización se ha realizado mediante conversión K-quant estática con llama.cpp, calibrada sobre el corpus bartowski_v6 (GGUFVault v6 Hybrid), que combina datos de chat multiturno, llamada a herramientas, razonamiento matemático de cadena de pensamiento y código (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). La plantilla de chat es ChatML con capacidad de razonamiento y está embebida en los metadatos del GGUF (tokenizer.chat_template). No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multiturno con plantilla ChatML (Qwen, thinking-ready).
- Comprensión de imágenes y vídeo (image-text-to-text), con proyector mmproj incluido en el repositorio.
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Razonamiento en cadena de pensamiento (modo thinking) y matemáticas (datos de calibración incluyen gsm8k).
- Generación de código (datos de calibración incluyen instrucciones de Python).
- Orientación específica a agentes de juego y agentes encarnados: control mediante teclado y ratón.
- Capacidades de agente multiturno en entornos interactivos (OmniGameArena, según la demo del modelo base).
- Idioma: inglés únicamente.

## Casos de uso

- Agente de juego automatizado: el modelo puede actuar como controlador de un personaje en entornos de videojuego, interpretando capturas de pantalla (entrada de imagen) y emitiendo acciones de teclado y ratón, gracias a su entrenamiento específico en keyboard-mouse y game-agent.
- Investigación en agentes encarnados: sirve como base ligera para experimentos de embodied-agent en simuladores, donde su tamaño de 2,72B permite iterar rápido en GPU de consumo.
- Asistente de juego con visión: puede analizar capturas del estado del juego y responder preguntas del usuario sobre estrategia, gracias a su pipeline image-text-to-text y la ventana de visión con mmproj.
- Integración en pipelines de agentes con herramientas: su soporte de tool calling permite conectarlo a APIs externas (por ejemplo, control de emuladores o scripts) mediante herramientas declaradas en el prompt.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse en Ollama o LM Studio para prototipos de agentes que necesiten privacidad y baja latencia sin depender de la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece Q6_K, Q5_K_M y Q4_K_M, útil para estudiar el compromiso entre calidad y tamaño en tareas de visión y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita cifras y una demo del modelo base THUSI-Lab/GameScaling-2B-S3 (imagen de OmniGameArena), pero sin tabla numérica de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M, aproximadamente 1,5-2 GB para los pesos más el proyector mmproj y la caché KV (el repositorio completo pesa 6,6 GB con varias cuantizaciones). Con Q6_K, en torno a 2,5-3 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); en profesionales, A100, H100 o L40S son sobradas para este tamaño.
- Cabe en GPU consumer: sí, en modelos con 4-8 GB de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (la model card indica endpoints_compatible y librería transformers).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-2B-S3-GGUF | 2,72B | no disponible | sí (mmproj) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible en la información | Apache 2.0 | HF |
| THUSI-Lab/GameScaling-2B-S3 (original) | 2,72B | no disponible | sí | Apache 2.0 | HF (safetensors) |

La comparativa se limita al linaje directo porque no se dispone de datos de rendimiento ni especificaciones de contexto para modelos alternativos de la misma categoría (agentes de juego multimodales de ~2B).

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se han publicado benchmarks numéricos, por lo que el rendimiento real en tareas de agente o visión no está cuantificado en esta ficha.
- Al ser una cuantización K-quant, puede haber degradación de calidad respecto al modelo base, especialmente en Q4_K_M; conviene validar en la tarea concreta.
- El modelo está especializado en agentes de juego y agentes encarnados; su comportamiento fuera de ese dominio no está documentado.
- Riesgo de alucinación inherente a modelos de 2B; no se han publicado evaluaciones de seguridad o sesgos.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base THUSI-Lab.
- La plantilla de chat incluye mecanismos de razonamiento; debe respetarse el formato ChatML y los tokens de parada (`<|im_end|>`, `<|im_start|>`) para evitar salidas mal formadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Repositorio i-quant: https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-2B
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Demo OmniGameArena (imagen en GitHub de THUSI-Lab): https://raw.githubusercontent.com/THUSI-Lab/GameScaling/d7b8c8299dc6af0af53ea51f525173f1c8265734/assets/demos/omnigamearena-monster-shoot.webp
