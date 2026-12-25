# lmms-lab-encoder/LLaVA-OneVision-2.5-9B-Instruct

## Resumen

LLaVA-OneVision-2.5-9B-Instruct (OV2.5-9B) es un modelo vision-language de 9B parámetros desarrollado por el equipo LMMs-Lab (EvolvingLMMs-Lab) que unifica la comprensión de vídeo offline y en streaming con los mismos pesos. Acepta entradas de imagen única, múltiples imágenes y vídeo, y está entrenado específicamente para streaming de vídeo a plena tasa de fotogramas (hasta 30 FPS) mediante tokenización basada en códec.

Su principal innovación es que, en modo streaming, los fotogramas llegan de uno en uno y el modelo decide en cada paso si permanece en silencio o responde, usando ocho tokens de protocolo en la plantilla de chat. Además, incorpora un modo códec que utiliza el coste en bits del codificador de vídeo para empaquetar las regiones informativas en unos pocos lienzos, y una torre de visión patch-16 con fusión 3×3 que logra una compresión espacial de 9× (un token visual por cada 48×48 píxeles), permitiendo manejar vídeos largos dentro de una ventana de contexto de 262k tokens.

Es relevante ahora porque cubre con un único modelo tanto tareas offline clásicas de imagen/vídeo como casos de streaming en tiempo real, algo que habitualmente requiere arquitecturas o checkpoints separados. Su licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal (familia LLaVA-OneVision 2.5), torre de visión patch-16 con fusión 3×3 |
| Parametros totales | 9.379.599.872 (~9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la familia LLaVA-OneVision 2.5, con un pipeline `image-text-to-text` y código personalizado (`custom_code`) en transformers. La torre de visión usa parches de 16 píxeles con fusión 3×3, lo que produce un token visual por cada 48×48 píxeles (compresión espacial 9×), reduciendo el coste de secuencia en vídeos largos. El modelo comparte pesos y plantilla de chat entre el modo offline y el modo streaming: `apply_chat_template(..., streaming=True)` activa el modo streaming, y ocho tokens de protocolo codifican la decisión por fotograma (callar, responder o describir).

En cuanto a datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF/DPO, no se ha proporcionado información en la model card disponible. El modo códec utiliza el coste en bits del codificador de vídeo para seleccionar y empaquetar regiones informativas en lienzos, como alternativa al muestreo uniforme de fotogramas.

## Capacidades

- Generación de texto condicionada a imagen única, múltiples imágenes y vídeo.
- Comprensión de vídeo offline (tareas generales, movimiento, razonamiento temporal).
- Comprensión de vídeo en streaming a hasta 30 FPS con decisión por fotograma de permanecer en silencio o responder.
- Tokenización de vídeo alineada con códec (modo códec) además del muestreo uniforme de fotogramas.
- Conversación multimodal multi-turno.
- Contexto largo de 262k tokens para vídeos extensos.
- No se indica soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Vigilancia y análisis de vídeo en tiempo real: el modo streaming permite procesar fotogramas a hasta 30 FPS y emitir alertas solo cuando el modelo decide responder, evitando generar texto en cada fotograma.
- Asistentes para vídeo largo: con 262k tokens de contexto y compresión 9×, se pueden analizar grabaciones extensas (reuniones, clases, partidos) para resúmenes y búsqueda de eventos.
- Moderación de contenido multimedia: clasificación de imágenes y vídeos con razonamiento temporal (MVBench, TempCompass) para detectar secuencias inapropiadas.
- Descripción automática de vídeo y generación de subtítulos/captions: el protocolo de streaming incluye la acción de describir por fotograma.
- Análisis de movimiento y acciones: útil en deporte, robótica o conducción, donde benchmarks como MotionBench y NextQA evalúan comprensión de movimiento.
- Indexación y recuperación sobre archivos de vídeo: el modo códec empaqueta regiones informativas en pocos lienzos, reduciendo el coste de procesar horas de material.
- Aplicaciones de accesibilidad: descripción en directo de escenas para personas con discapacidad visual mediante el modo streaming.

## Benchmarks y rendimiento

Resultados publicados en la model card (vídeo). Se comparan OV2.5-9B en modo códec y modo fotogramas frente a Qwen3.5-9B, y OV2.5-4B frente a Qwen3.5-4B.

| Benchmark | OV2.5-9B (codec) | OV2.5-9B (frames) | Qwen3.5-9B | OV2.5-4B (codec) | OV2.5-4B (frames) | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| VideoMME (sin subtítulos) | 74,3 | 73,8 | 73,0 | 71,9 | 69,7 | 71,7 |
| VideoMME (con subtítulos) | 79,1 | 78,8 | 79,0 | 74,7 | 75,2 | 75,9 |
| MotionBench | 66,2 | 63,3 | 60,4 | 64,2 | 62,4 | 60,1 |
| TOMATO | 42,7 | 39,3 | 36,5 | 38,6 | 39,2 | 32,4 |
| MVBench | 77,2 | 73,3 | 67,1 | 75,5 | 72,0 | 64,0 |
| NextQA MC test | 88,4 | 87,3 | 80,6 | 86,4 | 86,1 | 80,7 |
| TempCompass MC | 81,7 | 78,9 | 71,9 | 79,7 | 75,8 | 73,4 |
| Video-MME-v2 | 25,6 | (dato truncado en la fuente) | (dato truncado) | (dato truncado) | (dato truncado) | (dato truncado) |

No se han publicado en la información disponible resultados de benchmarks de imagen o texto (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo de 9,4B en bf16 requiere aproximadamente 18-20 GB solo para pesos; el repo ocupa 18,8 GB.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10) en bf16 con margen limitado, o en A100/H100 para mayor holgura y contexto largo.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, aunque no se confirma; en cuantización menor cabría en GPUs de 16 GB, pero no se detallan tipos de cuantización.
- Opciones de despliegue: transformers (librería indicada, con `custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El modelo está diseñado para streaming a hasta 30 FPS, pero no se publican cifras de latencia por fotograma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento vídeo |
|---|---|---|---|---|---|
| LLaVA-OneVision-2.5-9B-Instruct | ~9,4B | 262k | Apache-2.0 | Hugging Face | VideoMME 74,3 (sin subs) |
| Qwen3.5-9B | no disponible | no disponible | no disponible | no disponible | VideoMME 73,0 (sin subs) |
| LLaVA-OneVision-2.5-4B-Instruct | no disponible | no disponible | Apache-2.0 (familia) | Hugging Face | VideoMME 71,9 (sin subs) |
| Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | VideoMME 71,7 (sin subs) |

OV2.5-9B supera a Qwen3.5-9B en la mayoría de benchmarks de vídeo presentados (MotionBench 66,2 frente a 60,4; MVBench 77,2 frente a 67,1; NextQA 88,4 frente a 80,6), con paridad en VideoMME con subtítulos (79,1 frente a 79,0). No se dispone de datos de contexto, licencia ni disponibilidad de los modelos Qwen comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo multimodal entrenado con datos web, es esperable sesgo de dominio y cultural, pero no se cuantifica.
- Riesgo de alucinación: no se reporta tasa de alucinación; en tareas de descripción de vídeo existe riesgo de inventar detalles no presentes en los fotogramas.
- Limitaciones de contexto o idioma: el contexto es de 262k tokens, pero el soporte multilingüe no está documentado (solo se menciona inglés y chino en la documentación del repo).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin restricciones copyleft; debe conservarse el aviso de licencia.
- Caveats para producción: requiere `custom_code` y una versión de transformers compatible; el modo streaming exige gestionar los tokens de protocolo y la plantilla de chat con `streaming=True`; no se han publicado requisitos de hardware ni latencias, por lo que el despliegue en producción debe validarse empíricamente.
- El modo códec depende del codificador de vídeo; la calidad puede variar según el códec y la tasa de bits.

## Enlaces

- Hugging Face: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-9B-Instruct
- GitHub: https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2.5
- Project Page: https://evolvinglmms-lab.github.io/LLaVA-OneVision-2.5/
- Technical Report (arXiv): https://arxiv.org/abs/2612.38897
- HF Papers: https://huggingface.co/papers/2612.38897
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
