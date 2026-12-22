# ggufvault/GameScaling-2B-S3-GGUF

## Resumen

GameScaling-2B-S3 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por THUSI-Lab, derivado de Qwen/Qwen3.5-2B mediante entrenamiento continuado (continued pretraining) y especializado en agentes de juego y agentes encarnados (embodied agents) que interactuan con entornos mediante teclado y raton. Esta ficha corresponde a la version cuantizada en GGUF publicada por ggufvault, que convierte los pesos originales a formatos K-Quant (Q5_K_M y Q4_K_M) para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo cuenta con 2.390.384.448 parametros segun los metadatos del Hub (la model card indica 2,72B), una arquitectura Qwen3_5ForConditionalGeneration y una plantilla de chat ChatML compatible con modo thinking y con llamadas a herramientas. Su relevancia actual radica en que ofrece un modelo de vision-lenguaje de tamano compacto (2-3B) orientado a tareas de control de entornos interactivos, cuantizado para ejecutarse en hardware de consumo.

La publicacion se realizo el 22 de diciembre de 2026 y, en el momento de redactar esta ficha, el repositorio registra 0 descargas y 0 likes, con un tamano de 4,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 2.390.384.448 (metadatos Hub) / 2,72B (model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M (edicion estatica K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base THUSI-Lab/GameScaling-2B-S3 parte de Qwen/Qwen3.5-2B y emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal con codificador de vision y proyector (mmproj) que acepta imagenes y video como entrada junto con texto. La plantilla Jinja2 embebida en el GGUF gestiona tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) y una plantilla ChatML de Qwen con soporte de modo thinking y de llamadas a herramientas mediante bloques `<tool_call>`.

Segun las etiquetas y la model card, el entrenamiento incluyo continued pretraining orientado a agentes de juego y agentes encarnados con control por teclado y raton, sobre el linaje Qwen3.5-2B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) usando el corpus de calibracion bartowski_v6 Hybrid (chat multi-turno, tool calling, CoT matematico y codigo, combinando Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Comprension de imagenes y video (pipeline image-text-to-text, con fichero mmproj para el proyector de vision).
- Razonamiento en modo thinking (la plantilla original inyecta etiquetas think; la plantilla CPT permissiva las elimina).
- Llamadas a herramientas y funciones mediante bloques `<tool_call>` con JSON de argumentos.
- Control de entornos interactivos: agentes de juego y agentes encarnados con acciones de teclado y raton.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues limitadas al ingles.
- No se documentan capacidades de audio.

## Casos de uso

- Agentes de juego automatizados: el modelo puede recibir capturas de pantalla del juego como imagen y emitir acciones de teclado y raton, adecuado por su entrenamiento especifico en entornos como OmniGameArena.
- Investigacion en agentes encarnados: permite prototipar politicas de control visual en simuladores sin depender de APIs externas, gracias a su tamano compacto y a la cuantizacion Q4_K_M.
- Asistentes locales de vision: con mmproj y llama.cpp u Ollama, se puede desplegar en un portatil para describir imagenes o responder preguntas sobre capturas de pantalla.
- Automatizacion de tareas de escritorio con tool calling: el modelo puede invocar funciones JSON para ejecutar acciones sobre una interfaz, integrándose en pipelines de agentes.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q5_K_M y Q4_K_M (y variantes i1-GGUF), sirve para medir la perdida de calidad frente al modelo base en tareas de vision y control.
- Chat multi-turno con contexto de imagenes: util para analisis de sesiones de juego o registros visuales donde se alternan imagenes y texto.
- Prototipado en entornos sin GPU dedicada: el formato GGUF permite ejecutar el modelo en CPU o en GPU de consumo con Ollama o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una imagen de demostracion del modelo combatiendo enemigos en OmniGameArena, pero no incluye tablas numericas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en Q4_K_M y 3-4 GB en Q5_K_M para los pesos de texto; hay que sumar el proyector de vision (mmproj) y la cache KV, cuyo tamano depende de la longitud de contexto no documentada.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM o mas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes, aunque para un modelo de 2-3B las GPU de consumo son el objetivo principal.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en Q4_K_M; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja2 compatible con `--jinja` y etiqueta endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-2B-S3 (GGUF) | 2,39B (2,72B segun card) | no disponible | si (imagen y video) | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B | ~2B | no disponible | no disponible | no disponible | Hugging Face |
| THUSI-Lab/GameScaling-2B-S3 | 2,39B | no disponible | si | apache-2.0 | safetensors en Hugging Face |

La comparativa con otros modelos de agentes de juego o VLM de 2-3B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar tareas de contexto largo.
- Riesgo de alucinacion inherente a modelos de 2-3B, especialmente en descripciones de imagenes y en la generacion de acciones de juego.
- La plantilla CPT permissiva elimina la inyeccion de etiquetas think y la asercion de "user query" de la plantilla original de Qwen3.5, lo que puede alterar el comportamiento en modo thinking respecto al modelo base.
- La cuantizacion introduce perdida de precision; no hay benchmarks que cuantifiquen esa perdida en tareas de vision o control.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del linaje Qwen3.5.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- El control por teclado y raton esta entrenado para entornos concretos (OmniGameArena); su generalizacion a otros juegos no esta documentada.
- No se documentan sesgos conocidos ni datos de composicion del dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Linaje Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio GameScaling (THUSI-Lab): https://github.com/THUSI-Lab/GameScaling
- Demo OmniGameArena: https://raw.githubusercontent.com/THUSI-Lab/GameScaling/d7b8c8299dc6af0af53ea51f525173f1c8265734/assets/demos/omnigamearena-monster-shoot.webp
