# ggufvault/Arete-27B-GGUF

## Resumen

Arete-27B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal NousResearch/Arete-27B, publicada por el usuario ggufvault. Se trata de un modelo de 27,36 mil millones de parámetros con arquitectura `Qwen3_5ForConditionalGeneration`, que procesa entradas de texto e imagen (pipeline `image-text-to-text`) y está afinado mediante supervisión (SFT) con alineación de valores sobre el dataset NousResearch/arete-data-pairs. Su linaje se remonta a Qwen/Qwen3.8-27B.

El modelo resuelve el problema de desplegar localmente un modelo multimodal grande en entornos con recursos limitados: los ficheros GGUF (Q4_K_M, Q6_K y Q8_0) generados con llama.cpp permiten ejecutarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de centro de datos. Incluye un proyector multimodal (`mmproj`) para el procesamiento de imágenes y vídeo, plantilla de chat ChatML con soporte de razonamiento configurable (`reasoning_effort` en tres niveles) y soporte de tool calling.

Su relevancia actual radica en que combina capacidades multimodales, razonamiento y ejecución local con licencia Apache 2.0, un perfil poco común en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector vision) |
| Parametros totales | 27,36B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF estatico) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para vision) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que acepta texto, imágenes y vídeo como entrada. La plantilla Jinja2 embebida en el GGUF define tokens especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), lo que confirma el soporte de entradas visuales mediante un proyector multimodal separado (`mmproj`). El modelo base fue afinado mediante supervisión (SFT) con alineación de valores sobre el dataset NousResearch/arete-data-pairs según las etiquetas de la model card; no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable es el modo de razonamiento configurable: la plantilla admite el parámetro `reasoning_effort` con tres niveles (`xhigh`, `medium`, `low`), que inyecta instrucciones de razonamiento en el mensaje de sistema. El nivel por defecto es `xhigh`. La plantilla de chat es ChatML (Qwen / Thinking-Ready) con tokens de parada `<|im_end|>` y `<|im_start|>`, y los valores de muestreo por defecto son `temperature=1.0`, `top_p=0.95` y `top_k=20`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imágenes y vídeo (pipeline `image-text-to-text`, proyector `mmproj`).
- Razonamiento con esfuerzo configurable (`reasoning_effort`: `xhigh`, `medium`, `low`).
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Modo de pensamiento (thinking) integrado en la plantilla de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Generación de código y matemáticas: no confirmadas explícitamente en la model card.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos de productos junto con texto y gestionar conversaciones multi-turno con plantilla ChatML, integrándose en un backend con llama.cpp u Ollama.
- Análisis de documentos con imágenes: extracción de información de facturas, tickets o formularios escaneados combinando el proyector de visión con generación de texto estructurado.
- Asistentes locales con tool calling: integración en agentes que invocan funciones externas mediante el formato `<tool_call>` con argumentos JSON, ejecutables en LM Studio o Open WebUI.
- Razonamiento con coste ajustable: uso del nivel `low` para respuestas rápidas en producción y `xhigh` para tareas de análisis complejo, ajustando latencia y calidad según el caso.
- Procesamiento de vídeo para resumen automático: la plantilla soporta tokens de vídeo (`<|video_pad|>`), lo que permite resumir o describir clips en pipelines locales.
- Despliegue en estaciones de trabajo sin GPU de centro de datos: las cuantizaciones Q4_K_M y Q6_K permiten ejecutar el modelo en equipos con GPU de consumo mediante llama.cpp u Ollama.
- Clasificación y moderación de contenido visual: análisis de imágenes con instrucciones de sistema para etiquetado o filtrado en flujos de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repo (0,6 GB) no es representativo del peso completo del modelo y la model card advierte que el recuento de parámetros no debe usarse para inferir VRAM.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; las cuantizaciones Q4_K_M y Q6_K están pensadas para despliegue local según la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-GGUF (este) | 27,36B | no disponible | Si (imagen y video) | apache-2.0 | GGUF en Hugging Face |
| NousResearch/Arete-27B | 27,36B | no disponible | Si | apache-2.0 | Pesos originales en Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Hugging Face (linaje upstream) |

No se dispone de datos de rendimiento comparativo ni de especificaciones completas de los modelos del linaje en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo es susceptible de alucinar, especialmente en tareas visuales o de razonamiento prolongado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base NousResearch/Arete-27B y del linaje Qwen.
- La model card advierte explícitamente de que el recuento de parámetros no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria.
- El tamaño del repo (0,6 GB) es inferior al esperado para un modelo de 27B en GGUF; conviene verificar que los ficheros de pesos estén completos antes de usarlo en producción.
- El modo de razonamiento por defecto es `xhigh`, lo que puede aumentar la latencia y el consumo de tokens si no se ajusta explícitamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Arete-27B-GGUF
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: NousResearch/arete-data-pairs (referenciado en la model card, sin URL directa)
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
