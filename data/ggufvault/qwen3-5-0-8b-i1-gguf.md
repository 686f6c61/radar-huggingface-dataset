# ggufvault/Qwen3.5-0.8B-i1-GGUF

## Resumen

Qwen3.5-0.8B-i1-GGUF es una colección de pesos cuantizados en formato GGUF del modelo multimodal Qwen/Qwen3.5-0.8B, publicada por el usuario ggufvault el 15 de diciembre de 2026 y actualizada el 29 de diciembre de 2026. El modelo base, de aproximadamente 873 millones de parámetros (772.845.888 en los metadatos del Hub), es un modelo de generación de texto e imagen («image-text-to-text») de la familia Qwen 3.5, con arquitectura declarada `Qwen3_5ForConditionalGeneration` y licencia Apache 2.0.

Este repositorio no contiene el modelo original, sino versiones cuantizadas mediante llama.cpp con el perfil de cuantización iMatrix (i1-GGUF), que combina cuantizaciones de tipo `IQ4_NL`, `IQ4_XS` e `IQ3_M` y un proyector multimodal (`mmproj`) para el procesamiento de visión. Su relevancia práctica reside en que permite ejecutar un modelo multimodal de menos de mil millones de parámetros en equipos modestos, con soporte directo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El repo ocupa 1,8 GB en el Hub y acumula 4.469 descargas. El template de chat es ChatML con soporte de razonamiento («Thinking-Ready») y de llamada a funciones, lo que lo hace apto para asistentes conversacionales locales, prototipos de agentes y análisis de imágenes ligeros sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 873 M (772.845.888 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector mmproj para vision) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un modelo de generación condicional que admite entradas de texto e imagen. El template Jinja2 embebido confirma el soporte de `image` y `video` en las entradas (con tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`), aunque no se dispone de detalles del codificador visual ni de la dimensión de las ventanas de contexto.

Respecto al entrenamiento del modelo original, la información proporcionada no detalla el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se documenta el proceso de cuantización: el corpus de calibración es «bartowski_v6» (GGUFVault v6 Hybrid, que mezcla chat, herramientas, código y razonamiento) y combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se ejecutó con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración) y con el perfil de protección de tensores `sota_protect` sobre la referencia `bartowski_v6`. El template de chat ChatML se copió íntegro de `Qwen/Qwen3.5-0.8B` (`7.755` caracteres, compatible con `--jinja`).

## Capacidades

- Generación de texto conversacional multirrondo con template ChatML.
- Razonamiento en modo «thinking» (el template está marcado como Thinking-Ready), mediante etiquetas think.
- Procesamiento de imágenes y vídeo (pipeline `image-text-to-text`, con proyector `mmproj` y tokens de visión y de vídeo).
- Soporte de llamada a funciones y herramientas (bloque `<tool_call>` con nombre y argumentos JSON).
- Ejecución de agentes y razonamiento en varios pasos, habilitada por el formato de herramientas del template.
- Generación de código y resolución de problemas matemáticos (presente en el corpus de calibración, aunque no se asegura una capacitación específica).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multiturno en equipos de consumo gracias a su tamaño de 873 M y su cuantización hasta IQ3_M, con un formato de chat estándar (ChatML) compatible con Ollama y LM Studio.
- Análisis de imágenes en el borde (edge): al tratarse de un modelo multimodal con proyector mmproj, se puede usar para clasificar o describir imágenes de bajo coste en dispositivos sin GPU dedicada de gran VRAM.
- Prototipado de agentes con herramientas: el soporte de tool calling y el bloque `<tool_call>` permiten integrarlo en flujos que consultan APIs externas o bases de datos en entornos de desarrollo.
- Evaluación de «thinking» de bajo coste: útil para experimentar con cadenas de razonamiento y comparar el comportamiento de modelos pequeños en tareas de matemáticas y lógica.
- Generación asistida de código en entornos locales: el corpus de calibración incluye instrucciones de código Python, lo que apunta a un uso práctico en autocompletado o resúmenes de código ligeros.
- Sistemas embebidos y prototipos offline: al no requerir servicios en la nube y caber en menos de 2 GB de almacenamiento, sirve para demos y pruebas de concepto en hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 873 M en cuantización IQ4 (aproximadamente 4 bits), el peso ocupa del orden de 0,5 a 0,9 GB; con el proyector multimodal y la caché de contexto, se recomienda al menos 2 GB de VRAM o memoria unificada.
- GPU recomendadas: modelos de consumo como RTX 3060, RTX 4060 o superiores; es perfectamente ejecutable en CPU, y en GPU de datacenter (A100, H100) resulta sobredimensionado.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en GPUs integradas, portátiles y tarjetas con más de 2-4 GB de VRAM.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; transformadores a través de `transformers` con los pesos originales del modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-i1-GGUF (esta ficha) | 873 M (772.845.888) | No disponible | Sí (imagen y vídeo) | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| Qwen/Qwen3.5-0.8B | ~873 M | No disponible | Sí | Apache 2.0 | Pesos originales en HF |
| ggufvault/Qwen3.5-0.8B-GGUF | ~873 M | No disponible | Sí | Apache 2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Otros modelos sub-1B multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada, aunque al ser un modelo pequeño entrenado con corpus amplios, es esperable un sesgo considerable; no se dispone de evaluaciones.
- Riesgo de alucinación: alto en modelos de menos de mil millones de parámetros, especialmente en tareas de razonamiento prolongado y matemáticas complejas.
- Limitaciones de contexto e idioma: no se informa de la longitud de contexto ni de los idiomas soportados; conviene validar la calidad en castellano antes de usarlo en producción.
- Cuantización agresiva: las variantes IQ3_M e IQ4_XS degradan más la fidelidad de los pesos que los K-quants estándar (Q5_K_M, Q4_K_M); se recomienda probar múltiples perfiles.
- Licencia: Apache 2.0 permite uso comercial con atribución; se debe conservar el aviso de licencia y citar el modelo base `Qwen/Qwen3.5-0.8B`.
- Compatibilidad del proyector multimodal: el renderizador de imágenes requiere el archivo `mmproj` y una versión de llama.cpp que soporte el formato del modelo; revisar la versión mínima antes de desplegar.
- Soporte de herramientas: el formato `<tool_call>` depende de que el servidor (Ollama, LM Studio) aplique correctamente el template; verificar el comportamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3.5-0.8B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
