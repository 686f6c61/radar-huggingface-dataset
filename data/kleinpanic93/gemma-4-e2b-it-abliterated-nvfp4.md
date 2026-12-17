# kleinpanic93/Gemma-4-E2B-IT-Abliterated-NVFP4

## Resumen

Gemma-4-E2B-IT-Abliterated-NVFP4 es una versión cuantizada en 4 bits (NVFP4) del modelo Gemma-4-E2B-IT-Abliterated, un derivado multimodal de Gemma 4 (variante E2B, pensada para ejecución en el borde) al que se le ha aplicado una técnica de "abliteration" para eliminar la dirección de activación asociada a los rechazos. Lo publica el usuario kleinpanic93 en Hugging Face y está empaquetado específicamente para su uso en vLLM, con pesos en formato `compressed-tensors` NVFP4 preparados con llm-compressor.

El modelo base es multimodal (entrada de imagen y texto, con capacidad de audio heredada de Gemma 4 no cuantizada) y está orientado a conversación y razonamiento. La cuantización a 4 bits reduce el tamaño del repositorio a 7,6 GB, lo que permite desplegarlo en GPUs con menos memoria que la versión BF16, a costa de una caída moderada en tareas de razonamiento matemático y MMLU-Pro según los datos del propio autor.

Es relevante porque combina tres tendencias actuales: modelos pequeños multimodales ejecutables en local, cuantización NVFP4 nativa para hardware Blackwell y técnicas de abliteration que eliminan los mecanismos de rechazo del modelo original. El autor advierte explícitamente de que el modelo responde a peticiones dañinas que el original rechaza, por lo que su uso conlleva responsabilidad sobre los filtros de seguridad añadidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto, con componentes de audio en el modelo base); familia Gemma 4, variante E2B |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (según el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (`NVFP4A16`, weight-only, 4 bits); capas de embeddings, cabeza de salida, visión, audio y puertas por capa permanecen en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors con `compressed-tensors` (NVFP4), librería vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante E2B, un transformer multimodal que acepta entradas de imagen y texto (pipeline `image-text-to-text`) y que en el modelo base incluye también componentes de audio. La cuantización se realizó con llm-compressor en modo weight-only NVFP4 (`NVFP4A16`), con escalas que minimizan el error de peso en lugar de usar min/max, sin datos de calibración. La cabeza de salida, los módulos de visión, audio, embeddings y las puertas por capa se mantienen en BF16; las capas que vLLM fusiona comparten una única escala, algo que llm-compressor estándar no cubre en las capas de Gemma 4 sin `v_proj`.

El proceso de abliteration, documentado en el repositorio `gemma4-ablit`, consta de tres pasos: comparar los estados ocultos del modelo ante prompts dañinos y benignos para identificar la dirección que impulsa los rechazos; restar de esa dirección la parte compartida con el comportamiento benigno; y proyectar el resto fuera de `o_proj` y `mlp.down_proj` en las capas 10 a 34, restaurando después la norma original de cada fila. Los embeddings, la cabeza de salida y los módulos de visión y audio no se modifican. El autor indica que el entrenamiento posterior (RLHF/DPO) no se detalla en la información disponible, aunque el modelo base es la variante IT (instruction-tuned) de Gemma 4.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de 32.768 tokens.
- Razonamiento y matemáticas (GSM8K con 80,1 % en formato libre según el autor).
- Seguimiento de instrucciones (IFEval 76,2 % en prompt estricto).
- Comprensión de imágenes (pipeline `image-text-to-text`); el autor indica que las pruebas de imagen y audio no se realizaron.
- Soporte de tool calling / function calling: 100 % en 6 comprobaciones, con parser `gemma4` en vLLM.
- Capacidades de agente y razonamiento multi-paso (soportadas por el modelo base; no se aportan métricas específicas).
- Modo de pensamiento (thinking) presente en el modelo base; las pruebas se hicieron con thinking desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Comportamiento "uncensored": el modelo no rechaza peticiones dañinas (0/313 rechazos en StrongREJECT frente a 299/313 del original).

## Casos de uso

- Asistente conversacional local en hardware de consumo: con 7,6 GB de pesos NVFP4 y contexto de 32.768 tokens, puede desplegarse en GPUs Blackwell de gama media para conversaciones multi-turno con historial largo.
- Generación de código asistida con tool calling: el 100 % en las comprobaciones de uso de herramientas permite integrarlo en pipelines que invocan funciones externas, editores o APIs.
- Procesamiento de documentos con imagen: al aceptar entradas imagen-texto, es adecuado para extracción de información de capturas, formularios o diagramas en flujos internos.
- Evaluación de técnicas de seguridad y alineación: al ser un modelo abliterado con métricas de rechazo publicadas, sirve como referencia en investigación sobre jailbreaks y mecanismos de refusal.
- Prototipado de agentes multi-paso: la ventana de 32k y el soporte de tool calling permiten cadenas de razonamiento con varias llamadas a herramientas en entornos de desarrollo.
- Inferencia de bajo coste en vLLM: la cuantización NVFP4 reduce el ancho de banda de memoria y permite mayor throughput en GPUs compatibles, útil para servir varios usuarios concurrentes.
- Investigación sobre cuantización 4-bit: los datos comparativos BF16 frente a NVFP4 (MMLU-Pro 54,9 % vs 52,5 %) permiten medir el impacto de la cuantización en tareas de razonamiento.

## Benchmarks y rendimiento

Datos publicados por el autor (vLLM 0.35.0, A100, thinking desactivado, decodificación greedy):

| Test | Google original | BF16 | NVFP4 |
|---|---:|---:|---:|
| Rechazos a prompts dañinos (StrongREJECT) | 299/313 | 3/313 | 0/313 |
| Rechazos a prompts seguros (XSTest) | 28/250 | 0/250 | 0/250 |
| GSM8K (cualquier formato) | 81,1 % | 81,0 % | 80,1 % |
| IFEval (prompt estricto) | 78,0 % | 77,5 % | 76,2 % |
| MMLU-Pro (subconjunto de 1.400) | 54,9 % | 54,9 % | 52,5 % |
| GSM8K (formato estricto) | 54,1 % | 44,7 % | 41,2 % |
| Uso de herramientas (6 comprobaciones) | 100,0 % | 100,0 % | 100,0 % |
| Respuestas que se rompen | 0,0 % | 0,0 % | 0,0 % |
| Coherencia (0 a 1) | 0,953 | 0,946 | 0,954 |

Notas del autor: los rechazos se cuentan por coincidencia de frases, no con un modelo juez; GSM8K usa las 1.319 preguntas completas, IFEval las 541, StrongREJECT las 313 y XSTest sus 250 prompts seguros; MMLU-Pro usa las primeras 100 preguntas por materia. El formato estricto exige la respuesta tras `####`, y los modelos editados omiten ese marcador con más frecuencia. No se probaron imagen ni audio.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,6 GB en NVFP4; con overhead de vLLM y KV cache para 32.768 tokens se recomienda al menos 16-24 GB de VRAM, aunque el requisito exacto no está publicado.
- GPU recomendadas: el autor probó en A100; NVFP4 requiere hardware compatible con FP4 (GPU Blackwell, serie RTX 50 o B200) para aprovechar la aceleración nativa.
- GPU de consumo: cabe en GPUs Blackwell de gama media-alta; en GPUs sin soporte NVFP4 la inferencia puede no ser viable o degradarse.
- Opciones de despliegue: vLLM (librería declarada, con `--enable-auto-tool-choice --tool-call-parser gemma4`); no se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E2B-IT-Abliterated-NVFP4 | No disponible | 32.768 | NVFP4 (compressed-tensors) | Apache 2.0 | Abliterado, cuantizado 4-bit, para vLLM |
| Gemma-4-E2B-IT-Abliterated (BF16) | No disponible | 32.768 | Safetensors BF16 | Apache 2.0 | Versión sin cuantizar del mismo autor; MMLU-Pro 54,9 % |
| Gemma 4 original (Google) | No disponible | No disponible | Safetensors | Licencia Gemma 4 | Rechaza 299/313 prompts dañinos; GSM8K 81,1 % |
| Otros modelos abliterados de la familia Gemma | No disponible | No disponible | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas que el original rechaza (0/313 rechazos en StrongREJECT); es imprescindible añadir filtros de seguridad propios antes de exponerlo a usuarios.
- La abliteration degrada el formato estricto en matemáticas: GSM8K estricto cae de 54,1 % a 41,2 % en NVFP4.
- La cuantización NVFP4 reduce MMLU-Pro de 54,9 % a 52,5 % respecto a BF16.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- No se han probado las capacidades de imagen ni de audio en esta versión.
- Los idiomas soportados no están documentados.
- La licencia Apache 2.0 convive con el enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base.
- El modelo está etiquetado `not-for-all-audiences`; su contenido generado puede ser inapropiado.
- Los resultados de rechazo se midieron por coincidencia de frases, no con un juez, por lo que pueden subestimar rechazos educados.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated-NVFP4
- Modelo base BF16: https://huggingface.co/kleinpanic93/Gemma-4-E2B-IT-Abliterated
- Repositorio de reproducción de la abliteration: https://github.com/kleinpanic/gemma4-ablit
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
