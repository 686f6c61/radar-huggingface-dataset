# 169Pi/Alpie_Seed_GGUF

## Resumen

Alpie Seed 9B GGUF es un conjunto de cuantizaciones en formato GGUF del modelo multimodal Alpie Seed 9B, desarrollado por 169Pi AI sobre la base de Qwen3.5-9B del equipo Qwen. El proyecto ofrece cuatro builds (Q4_K_M, Q3_K_M, IQ2_M e IQ1_M) pensados para inferencia local en portátiles, estaciones de trabajo y teléfonos mediante llama.cpp y Ollama, con tamaños de archivo entre 3,02 y 5,63 GB.

El modelo combina entrada de texto e imagen con salida de texto, admite modos de razonamiento (etiquetas think) y no-thinking, y cubre tareas de razonamiento, código, matemáticas y visión. Su ventana de contexto nativa es de 262.144 tokens, aunque los builds GGUF se han probado hasta 32K. Su relevancia actual radica en que permite ejecutar un modelo multimodal de 9B parámetros completamente offline en hardware de consumo, con una pérdida de fidelidad medida y documentada respecto al modelo BF16 original.

El repositorio registra 15.881 descargas y 46 likes, con licencia Apache 2.0, lo que facilita su integración en productos y pipelines comerciales sin restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (serie Qwen3.5) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) nativos; builds GGUF probados hasta 32K; recomendado empezar con 8K |
| Tipos de cuantizacion | Q4_K_M (5,63 GB), Q3_K_M (4,62 GB), IQ2_M (3,7 GB), IQ1_M (3,02 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); proyector de visión en F16 de 0,92 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Alpie Seed 9B, construido sobre el checkpoint Qwen3.5-9B del equipo Qwen, con arquitectura identificada en la model card como `qwen35` y aproximadamente 9B parámetros. Es un modelo multimodal de entrada imagen-texto y salida texto: el procesamiento de imágenes requiere un proyector F16 adicional de 0,92 GB o la variante `:vision` en Ollama (6,6 GB). Los builds GGUF se cuantizan a partir del checkpoint BF16 de Alpie Seed 9B; la model card advierte que la procedencia del antiguo origen Q2_K no está verificada.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la arquitectura base del Qwen3.5-9B. Sí se documenta la fidelidad de la cuantización: el build Q4_K_M coincide con el modelo BF16 en el 94,1 % de los siguientes tokens, con una KL media de 0,029.

## Capacidades

- Generación de texto y razonamiento en dos modos: thinking (etiquetas think) y non-thinking.
- Programación y tareas de ingeniería de software (se cita SWE-Bench Verified en los benchmarks del modelo base).
- Matemáticas y razonamiento formal (GPQA Diamond en los benchmarks del modelo base).
- Comprensión de imágenes y OCR (entrada de imagen con proyector F16; OCRBench en los benchmarks del modelo base).
- Capacidades agénticas y de flujo multi-paso, según las categorías evaluadas por el autor.
- Ejecución offline en dispositivos locales a través de llama.cpp y Ollama.
- Integración con runtimes GGUF y compatibilidad con endpoints de inferencia estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local: con el build Q4_K_M y modo thinking, el modelo puede completar y revisar código en un portátil sin conexión, ya que el autor lo marca como el nivel preferido para programación y tareas exigentes.
- Análisis de documentos escaneados con OCR: el proyector F16 de 0,92 GB permite extraer texto e interpretar imágenes en procesos documentales, con el rendimiento de OCR documentado en OCRBench (90,30 en el modelo de 16 bits).
- Atención al cliente offline en móvil: el build IQ1_M o IQ2_M cabe en unos 7 GB de pico de memoria en iPhone 17 Pro y Galaxy Z Flip8, lo que permite conversaciones cortas en el dispositivo sin conexión a la nube.
- Razonamiento matemático en modo thinking: el build Q3_K_M (4,62 GB) soporta modo thinking y se recomienda para matemáticas y código en equipos con menos de 6 GB de VRAM.
- Procesamiento de contexto largo en estación de trabajo: la ventana nativa de 262.144 tokens, probada hasta 32K en GGUF, permite resumir o consultar documentos extensos en una máquina con GPU dedicada (por ejemplo, RTX PRO 4500 a 110,7 tokens/s).
- Pipelines de CI/CD sin acceso a servicios externos: al ejecutarse con llama.cpp u Ollama y licencia Apache 2.0, puede integrarse en entornos aislados para revisión automática de código o generación de documentación.
- Clasificación y etiquetado de imágenes en lote: con el runtime multimodal y el proyector F16, el modelo puede describir o etiquetar imágenes en local en una CPU o GPU de consumo.

## Benchmarks y rendimiento

Todos los resultados de benchmarks de la model card se midieron sobre el modelo de 16 bits, no sobre los archivos GGUF; el autor advierte explícitamente de que no deben interpretarse como puntuaciones de las cuantizaciones.

| Benchmark | Alpie Seed 9B (16 bits) |
|---|---|
| GPQA Diamond | 84,32 |
| SWE-Bench Verified | 61,20 |
| OCRBench | 90,30 |

La model card incluye además gráficas comparativas frente a Qwen3.5, Gemma 4, GPT-OSS, Sarvam, GPT-5-Nano, Gemini 2.5 Flash-Lite y Qwen3-VL, pero los valores numéricos de esas gráficas no están disponibles en el texto proporcionado.

Rendimiento medido en dispositivos reales con builds de 4 bits (5,2 a 5,6 GB):

| Dispositivo | Tamano del build | Procesamiento de prompt | Generacion | Memoria pico |
|---|---:|---:|---:|---:|
| NVIDIA RTX PRO 4500 | 5,24 GB | 3.057 tok/s | 110,7 tok/s | no disponible |
| MacBook M2, 16 GB | 5,23 GiB | aprox. 130 tok/s | aprox. 14,1 tok/s | aprox. 5,5 GB |
| iPhone 17 Pro | 5,62 GB | 231 tok/s | 9,6 tok/s | aprox. 7 GB |
| Samsung Galaxy Z Flip8 | 5,62 GB | 24,3 tok/s | 5,9 tok/s | aprox. 7 GB |
| PC Windows, solo CPU | 5,24 GB | 16,7 tok/s | 1,95 tok/s | 5,96 GB |

Fidelidad de cuantización: Q4_K_M coincide con el modelo BF16 en el 94,1 % de los siguientes tokens, con KL media de 0,029.

## Requisitos de hardware

- VRAM estimada para inferencia (texto): entre 3,0 GB (IQ1_M) y 5,6 GB (Q4_K_M); añadir 0,92 GB si se usa el proyector de visión F16.
- Builds recomendados por el autor: Q4_K_M para programación y tareas exigentes; Q3_K_M para uso general con matemáticas y código; IQ2_M solo para preguntas y respuestas cortas en modo non-thinking; IQ1_M experimental para contextos de memoria severa.
- GPU recomendadas: NVIDIA RTX PRO 4500 (110,7 tok/s con build de 4 bits); cualquier GPU con 6-8 GB de VRAM puede ejecutar los builds de 3-4 bits.
- Cabe en GPU de consumo y en hardware móvil: MacBook M2 de 16 GB (unos 14,1 tok/s), iPhone 17 Pro (9,6 tok/s) y Samsung Galaxy Z Flip8 (5,9 tok/s), con picos de memoria de unos 5,5-7 GB.
- Solo CPU: un PC Windows alcanza 1,95 tok/s de generación y 16,7 tok/s de procesamiento de prompt con el build de 5,24 GB.
- Opciones de despliegue: llama.cpp y Ollama; el autor indica que se puede usar la etiqueta `:vision` en Ollama para imagen (6,6 GB). No se mencionan vLLM ni TGI.
- Latencia y throughput: ver tabla de rendimiento en dispositivos; los contextos largos y cargas de trabajo más exigentes reducen estas cifras.

## Comparativa con modelos similares

Los comparables citados por el autor aparecen en las gráficas de benchmarks, pero no se dispone de sus especificaciones detalladas en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alpie Seed 9B GGUF | 8.953.803.264 | 262.144 nativos; 32K probado en GGUF | Apache 2.0 | Hugging Face, Ollama, Kaggle |
| Qwen3.5-9B (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 4 | no disponible | no disponible | no disponible | no disponible |
| GPT-OSS | no disponible | no disponible | no disponible | no disponible |
| Qwen3-VL | no disponible | no disponible | no disponible | no disponible |

El autor compara Alpie Seed 9B con Qwen3.5, Gemma 4, GPT-OSS y Sarvam en razonamiento, código y tareas agénticas, y con GPT-5-Nano, Gemini 2.5 Flash-Lite, Qwen3-VL, Qwen3.5 y Gemma 4 en visión, aunque los valores concretos de esas comparaciones no están disponibles en el texto.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo de 16 bits, no a los archivos GGUF; las puntuaciones de las cuantizaciones no están medidas en las tareas.
- El build IQ1_M es experimental: el autor advierte de respuestas inconsistentes y repeticiones; el IQ2_M no tiene precisión formal establecida.
- La procedencia del antiguo origen Q2_K no está verificada.
- Los contextos largos pueden degradar el rendimiento y la calidad; se recomienda empezar con 8K y aumentar solo si la memoria y la carga lo permiten.
- La entrada de imagen requiere un proyector adicional y un runtime multimodal compatible.
- El uso en modo thinking está desaconsejado en los builds IQ2_M e IQ1_M.
- Los idiomas soportados no están documentados.
- Los sesgos conocidos y el riesgo de alucinación no están documentados en la model card.
- La licencia Apache 2.0 permite uso comercial sin restricciones conocidas, pero conviene verificar los términos del modelo base Qwen3.5-9B.
- Las cifras de velocidad son ejemplos medidos en hardware concreto, no garantías.

## Enlaces

- Repositorio GGUF: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Modelo base BF16: https://huggingface.co/169Pi/Alpie_seed
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Ollama: https://ollama.com/169pi/alpie-seed
- Kaggle: https://www.kaggle.com/models/alpie/alpie-seed-9b
- Detalles de benchmarks y evaluación: https://huggingface.co/169Pi/Alpie_seed#benchmarks
