# 169Pi/Alpie_Seed_GGUF

## Resumen

Alpie Seed 9B GGUF es la distribución cuantizada en formato GGUF del modelo multimodal Alpie Seed 9B, desarrollado por 169Pi AI sobre la base de Qwen3.5-9B del equipo Qwen. El modelo acepta entrada de texto e imagen y produce salida de texto, con una arquitectura `qwen35` de aproximadamente 8.950 millones de parámetros y una longitud de contexto nativa de 262.144 tokens (256K). Su propósito es llevar inferencia multimodal y razonamiento offline a hardware de consumo, desde portátiles hasta teléfonos móviles.

La relevancia de esta publicación radica en que ofrece cuatro builds cuantizados (Q4_K_M, Q3_K_M, IQ2_M e IQ1_M) con tamaños de archivo entre 3,02 GB y 5,63 GB, compatibles con llama.cpp, Ollama y otros runtimes GGUF. El autor reporta una retención de fidelidad del 94,1% de coincidencia en el siguiente token frente al modelo BF16 para Q4_K_M (KL medio de 0,029), y velocidades de generación de 110,7 tok/s en una NVIDIA RTX PRO 4500, 14,1 tok/s en un MacBook M2 y 9,6 tok/s en un iPhone 17 Pro.

El modelo se publica bajo licencia Apache 2.0 y está orientado a tareas de razonamiento, generación de código, uso de herramientas y comprensión de imágenes, con soporte de modo "thinking" y "non-thinking" en los builds de mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (transformer multimodal texto-imagen, base Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (256K) nativa; builds GGUF probados hasta 32K |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M, IQ2_M, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (proyector de visión F16 de 0,92 GB aparte) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.5-9B del equipo Qwen, con arquitectura identificada como `qwen35` y capacidad de entrada texto-imagen con salida de texto. Los pesos completos suman 8.953.803.264 parámetros. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles en la información proporcionada.

La innovación técnica destacable de esta publicación es el proceso de cuantización a GGUF con cuatro niveles de precisión. El autor indica que la fuente prevista es el checkpoint BF16 de Alpie Seed 9B, aunque señala que la procedencia del antiguo origen Q2_K no está verificada. Para la entrada de imágenes se requiere un proyector F16 de 0,92 GB o, en Ollama, la etiqueta `:vision` (6,6 GB). Los builds Q4_K_M y Q3_K_M admiten modos thinking y non-thinking, mientras que IQ2_M e IQ1_M se recomiendan solo en modo non-thinking.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" y "non-thinking" en los builds Q4_K_M y Q3_K_M.
- Generación de código y tareas de ingeniería de software (el modelo base reporta 61,20 en SWE-Bench Verified).
- Razonamiento matemático y científico (GPQA Diamond de 84,32 en el modelo de 16 bits).
- Comprensión de imágenes (OCRBench de 90,30 en el modelo de 16 bits), con entrada de imagen mediante proyector F16.
- Capacidades agénticas y de razonamiento multi-paso, según los benchmarks de la model card.
- Inferencia local offline en llama.cpp, Ollama y otros runtimes GGUF.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente de código offline en portátil: con el build Q4_K_M (5,63 GB) y un runtime llama.cpp, el modelo puede generar y revisar código sin conexión, aprovechando su rendimiento en SWE-Bench Verified y su modo thinking para tareas de depuración.
- Atención al cliente en dispositivo: el modelo gestiona conversaciones multi-turno con contexto de hasta 32K tokens probados en GGUF, lo que permite mantener historiales largos en un portátil o estación de trabajo sin depender de la nube.
- Análisis de documentos con imágenes en móvil: con el proyector de visión (0,92 GB) y un build IQ2_M o Q3_K_M, se puede extraer texto de capturas o fotos (OCR) en un iPhone o Android con aproximadamente 7 GB de memoria pico.
- Razonamiento científico y matemático asistido: el modo thinking del build Q4_K_M permite resolver problemas de matemáticas y ciencia en local, adecuado para entornos con requisitos de privacidad.
- Automatización agéntica en estación de trabajo: con 110,7 tok/s en una RTX PRO 4500, el modelo puede ejecutar bucles de razonamiento multi-paso y uso de herramientas en pipelines internos.
- Prototipado multimodal en CI/CD: el modelo puede integrarse en pruebas automatizadas que validen descripciones de imágenes o extracción de texto en builds, usando Ollama con la etiqueta `:vision`.
- Evaluación de modelos en hardware de consumo: los cuatro builds permiten comparar fidelidad y velocidad en distintos dispositivos (MacBook M2, Windows CPU-only, móviles) para elegir el compromiso adecuado.

## Benchmarks y rendimiento

Los siguientes resultados fueron medidos sobre el modelo de 16 bits, no sobre los archivos GGUF, según advierte la model card. No deben interpretarse como puntuaciones de tarea de ninguna cuantización GGUF.

| Benchmark | Alpie Seed 9B (16-bit) |
|---|---|
| GPQA Diamond | 84,32 |
| SWE-Bench Verified | 61,20 |
| OCRBench | 90,30 |

Velocidad de generación offline en builds de 4 bits (5,2 a 5,6 GB):

| Dispositivo | Tamano del build | Procesamiento de prompt | Generacion | Memoria pico |
|---|---:|---:|---:|---:|
| NVIDIA RTX PRO 4500 | 5,24 GB | 3.057 tok/s | 110,7 tok/s | no disponible |
| MacBook M2, 16 GB | 5,23 GiB | ~130 tok/s | ~14,1 tok/s | ~5,5 GB |
| iPhone 17 Pro | 5,62 GB | 231 tok/s | 9,6 tok/s | ~7 GB |
| Samsung Galaxy Z Flip8 | 5,62 GB | 24,3 tok/s | 5,9 tok/s | ~7 GB |
| PC Windows, solo CPU | 5,24 GB | 16,7 tok/s | 1,95 tok/s | 5,96 GB |

Fidelidad medida: Q4_K_M coincide con el modelo BF16 en el 94,1% de los siguientes tokens (KL medio de 0,029).

La model card incluye gráficas comparativas frente a Qwen3.5, Gemma 4, GPT-OSS, Sarvam, GPT-5-Nano, Gemini 2.5 Flash-Lite y Qwen3-VL, pero los valores numéricos de esas gráficas no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,02 GB (IQ1_M) y 5,63 GB (Q4_K_M) para texto; añadir 0,92 GB para el proyector de visión (o usar la etiqueta `:vision` de Ollama, 6,6 GB).
- GPU recomendadas: NVIDIA RTX PRO 4500 (110,7 tok/s medidos); cualquier GPU con al menos 6-8 GB de VRAM puede ejecutar los builds de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más; también en MacBook M2 de 16 GB (~5,5 GB de memoria pico) y en móviles como iPhone 17 Pro o Samsung Galaxy Z Flip8 (~7 GB pico).
- Opciones de despliegue: llama.cpp, Ollama, y otros runtimes compatibles con GGUF; también disponible en Kaggle.
- Latencia y throughput estimados: 110,7 tok/s en RTX PRO 4500, ~14,1 tok/s en MacBook M2, 9,6 tok/s en iPhone 17 Pro, 5,9 tok/s en Galaxy Z Flip8 y 1,95 tok/s en PC Windows solo CPU (builds de 4 bits).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie Seed 9B GGUF | ~9B | 256K nativo (32K probado en GGUF) | GPQA Diamond 84,32; SWE-Bench Verified 61,20; OCRBench 90,30 (16-bit) | Apache 2.0 | Hugging Face, Ollama, Kaggle |
| Qwen3.5-9B | ~9B | no disponible | no disponible en la información | no disponible | Hugging Face |
| Gemma 4 | no disponible | no disponible | no disponible en la información | no disponible | no disponible |
| GPT-OSS | no disponible | no disponible | no disponible en la información | no disponible | no disponible |
| Sarvam | no disponible | no disponible | no disponible en la información | no disponible | no disponible |

La model card menciona comparativas gráficas frente a Qwen3.5, Gemma 4, GPT-OSS, Sarvam, GPT-5-Nano, Gemini 2.5 Flash-Lite y Qwen3-VL, pero los datos numéricos de esos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo de 16 bits, no a los archivos GGUF; no deben usarse como puntuaciones de tarea de las cuantizaciones.
- IQ1_M es experimental: el autor advierte respuestas inconsistentes y repetición bajo restricciones severas de memoria.
- IQ2_M no tiene precisión de tarea formal establecida; se recomienda solo para preguntas y respuestas cortas y enfocadas.
- La procedencia del antiguo origen Q2_K no está verificada; la fuente prevista es el checkpoint BF16.
- Los builds GGUF se probaron hasta 32K tokens, muy por debajo del contexto nativo de 256K; se recomienda empezar con 8K y aumentar según memoria y carga.
- La velocidad depende del hardware, runtime, longitud de contexto y carga; las cifras son ejemplos, no garantías.
- Los idiomas soportados no están disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base Qwen3.5-9B.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Modelo base BF16: https://huggingface.co/169Pi/Alpie_seed
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Ollama: https://ollama.com/169pi/alpie-seed
- Kaggle: https://www.kaggle.com/models/alpie/alpie-seed-9b
- Benchmarks del modelo principal: https://huggingface.co/169Pi/Alpie_seed#benchmarks
