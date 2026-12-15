# ggufvault/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Qwen3.5-9B, publicado por el usuario ggufvault a partir del modelo base de Qwen (Alibaba). El repositorio ofrece conversiones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp, pensadas para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura `Qwen3_5ForConditionalGeneration`, 9.650 millones de parámetros (9.197.093.888 pesos según los metadatos del Hub) y licencia Apache 2.0. Incorpora plantilla de chat ChatML compatible con modo de razonamiento y con llamadas a herramientas (`tool_call`), además de soporte de visión mediante proyección multimodal (mmproj).

Su relevancia radica en que permite desplegar un modelo multimodal de ~9,65B en hardware de consumo con cuantizaciones de 4 a 8 bits, manteniendo el soporte de visión, function calling y conversaciones multi-turno, algo poco habitual en modelos de este tamaño con licencia permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal image-text-to-text) |
| Parámetros totales | 9,65B (9.197.093.888 pesos según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para visión |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura transformer multimodal (`Qwen3_5ForConditionalGeneration`) que combina un backbone de lenguaje con un codificador visual y un proyector multimodal (mmproj), lo que habilita entradas de imagen y vídeo junto a texto. La plantilla Jinja2 embebida en el GGUF gestiona marcadores especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), así como el formateo de herramientas en el bloque `<tools>` y las respuestas en `<tool_call>`.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La cuantización se realizó con llama.cpp mediante K-Quants estáticos, calibrados con el corpus `bartowski_v6` de GGUFVault (mezcla de chat multi-turno, tool calling, chain-of-thought matemático y código, combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`). El repositorio incluye además una variante con iMatrix/iQuants ponderados en un repo separado.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text, con mmproj).
- Modo de razonamiento (thinking-ready) mediante etiquetas think en la plantilla de chat.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>`.
- Capacidades de código y matemáticas (el corpus de calibración incluye GSM8K y código Python, aunque no se detallan métricas).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Asistente local con visión: el modelo puede analizar capturas de pantalla, documentos escaneados o fotografías y responder preguntas sobre ellas, ejecutándose en local gracias a las cuantizaciones Q4_K_M/Q5_K_M que reducen el peso a un rango manejable en GPUs de consumo.
- Atención al cliente automatizada: la plantilla ChatML y el soporte de tool calling permiten integrar el modelo en flujos de soporte con consulta a APIs internas (pedidos, tickets) mediante function calling.
- Generación y revisión de código en local: el modelo puede usarse en editores o pipelines CI/CD con LM Studio u Ollama para autocompletado, revisión de diffs o generación de tests, sin enviar código a servicios externos.
- Agentes multi-paso: el formato `<tool_call>` y el modo thinking permiten construir agentes que planifican, invocan herramientas y razonan sobre resultados intermedios en entornos con privacidad de datos.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos combinando entrada visual y texto, con el proyector mmproj cargado junto al GGUF.
- Asistente de razonamiento matemático: el modo thinking y el entrenamiento sobre GSM8K (según el corpus de calibración) lo hacen adecuado para resolución de problemas paso a paso en entornos educativos o de análisis.
- Despliegue en estaciones de trabajo sin GPU dedicada: las variantes Q4_K_M permiten inferencia en CPU con llama.cpp para prototipado y desarrollo.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks copiada del modelo base Qwen/Qwen3.5-9B (figura `qwen3.5_small_size_score.png`), pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks en texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): Q8_0 ≈ 10,3 GB; Q6_K ≈ 7,9 GB; Q5_K_M ≈ 6,9 GB; Q4_K_M ≈ 5,8 GB (estimaciones a partir de 9,65B parámetros).
- El repositorio completo ocupa 18,6 GB, por lo que conviene descargar solo el archivo de cuantización deseado.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q6_K o Q5_K_M; GPUs de 8 GB para Q4_K_M con contexto reducido.
- Cabe en GPUs de consumo: sí, desde 8 GB de VRAM con Q4_K_M; en CPU con llama.cpp también es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GGUF (este) | 9,65B | No disponible | Sí (imagen/vídeo) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | 9,65B | No disponible | Sí | Apache 2.0 | Pesos originales en HF |
| ggufvault/Qwen3.5-9B-i1-GGUF | 9,65B | No disponible | Sí | Apache 2.0 | GGUF con iQuants en HF |

No se dispone de datos de contexto ni de benchmarks numéricos para establecer comparativas de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo entrenado con datos web, es esperable que herede sesgos del corpus, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas factuales o con imágenes ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la ficha; conviene verificar la model card del modelo base antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, el modelo base y los datos de entrenamiento pueden tener términos adicionales no detallados aquí.
- Caveats para producción: las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión frente al modelo original; para tareas sensibles conviene usar Q8_0 o el modelo base. El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria de las cuantizaciones. La calibración se realizó con un corpus genérico (bartowski_v6), no específico del modelo, lo que puede afectar ligeramente la calidad en dominios muy especializados.
- El soporte de visión requiere cargar el archivo mmproj junto al GGUF; no todas las interfaces lo gestionan automáticamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Linaje base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
