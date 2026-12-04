# dcaver1980/gemma-4-12B-it-GGUF

## Resumen

Gemma 4 12B IT es un modelo multimodal de tipo image-text-to-text desarrollado por Google, distribuido originalmente en formato safetensors y aquí disponible como cuantizaciones GGUF creadas por dcaver1980 (con la model card heredada del trabajo de bartowski). El modelo resuelve tareas de conversación multimodal: recibe pares de imagen y texto y genera respuestas textuales, además de cubrir generación de texto, razonamiento y código. Con 11.907.350.576 parámetros totales, se sitúa en la gama media de la familia Gemma 4 y está pensado para despliegue local en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta ficha concreta está en el formato: al tratarse de cuantizaciones GGUF con imatrix, permite ejecutar un modelo de casi 12B parámetros y capacidades de visión en equipos con GPU de consumo o incluso CPU, algo imposible con los pesos BF16 originales (23,83 GB). El repo ocupa 198,3 GB porque incluye la matriz completa de cuantizaciones, desde bf16 hasta IQ2, lo que facilita elegir el equilibrio entre calidad y memoria.

La licencia declarada en el repo es Apache 2.0, aunque la model card enlaza a la licencia específica de Gemma 4 de Google; conviene revisar ese enlace antes de un uso comercial. No se dispone de información sobre idiomas soportados ni de benchmarks publicados en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 11.907.350.576 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, Q3_K_XL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q3_K_S, IQ3_XS, Q2_K_L, IQ2 (parcial) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (la model card enlaza además a la licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un transformer multimodal con pipeline image-text-to-text y que el modelo base es google/gemma-4-12B-it, pero no se detallan en la información proporcionada aspectos como el número de capas, la dimensión oculta, el mecanismo de atención, el número de tokens de entrenamiento ni la composición del dataset. Tampoco se especifica si hubo fases de RLHF o DPO.

El único detalle técnico relevante documentado es el proceso de cuantización: las versiones GGUF se generaron con llama.cpp release b9496 usando la opción imatrix con un dataset específico de calibración, lo que mejora la calidad de las cuantizaciones de baja precisión respecto a una cuantización estándar. Las variantes con sufijo _L (Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_XL, Q2_K_L) usan Q8_0 para los pesos de embedding y de salida, lo que preserva mejor la calidad en esas capas. El formato de prompt documentado emplea etiquetas de turno (`<|turn>system`, `<|turn>user`, `<|turn>model`) y un canal de pensamiento (`<|channel>thought`), lo que sugiere soporte de modo de razonamiento explícito.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Procesamiento de imágenes junto con texto (image-text-to-text): descripción, respuesta a preguntas sobre imágenes y conversación multimodal.
- Razonamiento con canal de pensamiento explícito, según el formato de prompt documentado (etiquetas think).
- Generación de código y tareas de programación (capacidad esperable en la familia Gemma, aunque no se detalla en la información disponible).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp, LM Studio u Ollama, el modelo gestiona conversaciones multi-turno en el propio equipo del usuario sin depender de APIs externas, gracias a las cuantizaciones Q4_K_M (7,66 GB) que caben en GPU de consumo.
- Análisis de imágenes en local: al ser image-text-to-text, permite describir capturas, extraer información de documentos escaneados o responder preguntas sobre fotografías sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones multimodales: los distintos tamaños de cuantización permiten iterar en portátiles con poca VRAM usando IQ3_XS o Q3_K_M y subir a Q6_K en servidores cuando el prototipo se valida.
- Educación e investigación: investigadores pueden estudiar el comportamiento de un modelo de ~12B con visión en hardware asequible, comparando la degradación de calidad entre cuantizaciones (bf16 frente a Q8_0, Q5_K_M, Q4_K_M, etc.).
- Generación de código en estaciones de trabajo: con 12B parámetros y cuantización Q5_K_M (8,77 GB) puede integrarse en editores y asistentes locales para autocompletado y explicación de código, siempre que el contexto disponible sea suficiente para el repositorio.
- Despliegue en edge o Apple Silicon: las variantes Q4_0 e IQ4_NL ofrecen repacking online para inferencia en CPU ARM, lo que permite ejecutar el modelo en Macs y dispositivos ARM sin GPU dedicada.
- Chatbot de atención al cliente autoalojado: combinado con llama.cpp o un servidor compatible con endpoints, puede servir respuestas en una intranet; la licencia Apache 2.0 declarada facilita la integración, aunque debe verificarse la licencia Gemma 4 enlazada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de archivo como referencia mínima, más overhead de contexto y KV cache):
  - bf16: 23,83 GB.
  - Q8_0: 12,67 GB.
  - Q6_K / Q6_K_L: 10,24-10,48 GB.
  - Q5_K_M / Q5_K_L: 8,77-9,02 GB.
  - Q4_K_M: 7,66 GB; Q4_K_S: 7,17 GB; IQ4_XS: 6,78 GB.
  - Q3_K_M: 6,30 GB; IQ3_M: 5,97 GB.
  - Q2_K_L: 5,32 GB.
- GPU recomendadas: para bf16 o Q8_0, GPU de 24 GB o más (RTX 4090, A100 40 GB, H100). Para Q5_K_M o Q4_K_M, GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB).
- Cabe en GPU de consumo: sí, desde Q4_K_M hacia abajo en tarjetas de 8 GB o más; las variantes Q3 e IQ3 permiten incluso 6 GB de VRAM.
- Opciones de despliegue: llama.cpp (release b9496 o superior), LM Studio, koboldcpp, Jan AI, Text Generation Web UI, LoLLMs, ramalama. Para el modelo original en safetensors, vLLM o TGI si la arquitectura está soportada.
- Latencia y throughput: no disponibles en la información proporcionada. Las variantes Q4_0 e IQ4_NL incluyen repacking online para ARM y AVX, lo que mejora el rendimiento en CPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables (contexto, rendimiento) que permitan una comparación rigurosa. Como referencia estructural, el propio modelo base google/gemma-4-12B-it en safetensors es la alternativa directa para quienes necesiten precisión completa, y otras cuantizaciones GGUF del mismo modelo base (por ejemplo, las de bartowski, referenciadas en la model card) ofrecen el mismo conjunto de archivos. No se dispone de datos para comparar con otras familias de modelos de tamaño similar.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks ni evaluaciones de sesgo en la información disponible; no hay garantías documentadas sobre robustez en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; en cuantizaciones bajas (Q3, IQ3, Q2) la degradación de calidad puede aumentar errores factuales y de razonamiento.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas sin evaluación previa.
- Longitud de contexto no disponible: planificar los casos de uso con contexto largo requiere verificar la configuración del modelo base.
- Licencia: el repo declara Apache 2.0, pero la model card enlaza a la licencia Gemma 4 de Google; verificar los términos de uso comercial en ese enlace antes de desplegar en producción.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-03): no hay evidencia de uso comunitario ni de validación independiente de las cuantizaciones.
- El tamaño del repo (198,3 GB) obliga a descargar archivos individuales, no la rama completa.
- Las cuantizaciones requieren versiones recientes de llama.cpp (b9496 o superior); herramientas desactualizadas pueden no cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dcaver1980/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Cuantizaciones de referencia de bartowski: https://huggingface.co/bartowski/gemma-4-12B-it-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b9496: https://github.com/ggml-org/llama.cpp/releases/tag/b9496
- Dataset de calibración imatrix: https://gist.github.com/bartowski1182/82ae9b520227f57d79ba04add13d0d0d
- LM Studio: https://lmstudio.ai/
- koboldcpp: https://github.com/LostRuins/koboldcpp
- Jan AI: https://www.jan.ai/
- Text Generation Web UI: https://github.com/oobabooga/text-generation-webui
- LoLLMs: https://github.com/ParisNeo/lollms
- ramalama: https://github.com/containers/ramalama
