# ggufvault/Groot-19B-A3B-261023-GGUF

## Resumen

Groot-19B-A3B-261023-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Groot-19B-A3B-261023, publicado por el usuario ggufvault a partir del modelo base de GrootTeam. Se trata de un modelo de arquitectura MoE (mezcla de expertos) basada en `Qwen3_5MoeForConditionalGeneration`, con 18.985.723.008 parámetros totales según los metadatos del Hub (la model card indica 19,43B) y capacidad de procesamiento image-text-to-text, es decir, entrada de imágenes y texto con salida de texto.

El modelo resuelve el problema de desplegar localmente un modelo multimodal de casi 19B de parámetros en entornos con recursos limitados, gracias a su naturaleza MoE (solo se activa una fracción de parámetros por token) y a la cuantización estática K-Quant en Q8_0, Q6_K, Q5_K_M y Q4_K_M generada con llama.cpp. Es relevante ahora porque permite ejecutar un modelo de visión y lenguaje conversacional en Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de infraestructura de servidor dedicada.

La ficha se centra en la versión GGUF; los datos de entrenamiento, benchmarks y detalles arquitectónicos del modelo base no están disponibles en la información proporcionada más allá de lo que aparece en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (MoE, `qwen3_5_moe`) |
| Parámetros totales | 18.985.723.008 (metadatos Hub) / 19,43B (model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos vía llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5MoeForConditionalGeneration`, una variante MoE de la familia Qwen 3.5 orientada a tareas multimodales image-text-to-text. El modelo incorpora un proyector multimodal (`mmproj`) y tokens especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), según la plantilla Jinja2 embebida en el GGUF. La naturaleza MoE implica que, aunque el total de parámetros ronda los 19B, solo una parte se activa por token; no obstante, el número exacto de parámetros activos no está disponible en la información proporcionada.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles. La model card de la versión GGUF solo documenta el proceso de cuantización: calibración con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, mezcla de chat, tool calling, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Los parámetros de muestreo por defecto del modelo base son temperature=1.0, top_p=0.95 y top_k=20.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML (formato Qwen, compatible con modo thinking).
- Procesamiento multimodal image-text-to-text: acepta imágenes (y vídeo, según la plantilla) junto con texto.
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidad de razonamiento con modo thinking (la plantilla se describe como "Thinking-Ready").
- Generación de código, matemáticas y chain-of-thought, inferida del corpus de calibración utilizado (OpenHermes-2.5, GSM8K, Python code instructions).
- Compatible con agentes y razonamiento multi-paso a través del formato de tool calling.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Tokens EOS/stop: `<|im_end|>`, `<|im_start|>`.

## Casos de uso

- Atención al cliente automatizada con imágenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla, facturas o fotos de productos, y responder con texto; es adecuado por su pipeline image-text-to-text y su plantilla ChatML conversacional.
- Asistente de soporte técnico con tool calling: integrado en un agente que consulta APIs internas (estado de pedidos, tickets) mediante el formato `<tool_call>` con argumentos JSON, devolviendo respuestas al usuario en el mismo turno.
- Análisis de documentos escaneados y formularios: extracción de información de imágenes de documentos y resumen en texto, desplegable localmente con Ollama o llama.cpp sin enviar datos sensibles a la nube.
- Generación de código asistida en IDE local: el modelo se puede servir con llama.cpp o LM Studio y conectarse a extensiones de editor para autocompletado y explicación de código, aprovechando el corpus de calibración orientado a código Python.
- Razonamiento matemático y resolución de problemas paso a paso: el modo thinking y el entrenamiento con GSM8K en la calibración lo hacen adecuado para tutoría o verificación de cálculos en entornos educativos.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser GGUF cuantizado (hasta Q4_K_M), puede ejecutarse en portátiles o equipos con GPU consumer para prototipado de aplicaciones multimodales.
- Chat multimodal en Open WebUI o Jan: integración directa como backend conversacional con soporte de imágenes para equipos pequeños que quieren una interfaz tipo ChatGPT local.

## Benchmarks y rendimiento

La model card incluye dos imágenes de referencia del modelo base (gráficas `scatter_19b.png` y `bars_19b.png`) copiadas de GrootTeam/Groot-19B-A3B-261023, pero no se proporcionan valores numéricos de benchmarks en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q8_0, aproximadamente 20-22 GB (el repo pesa 20,8 GB); con Q4_K_M, aproximadamente 11-13 GB; con Q5_K_M, aproximadamente 13-15 GB; con Q6_K, aproximadamente 16-18 GB. Estimaciones basadas en el tamaño del repo y la cuantización, no en mediciones publicadas.
- GPU recomendadas: A100 40GB, H100, RTX 4090 (24 GB, suficiente para Q8_0 ajustado) o RTX 3090 (24 GB).
- GPU consumer: sí, cabe en RTX 4090/3090 con Q8_0 y en GPUs de 12-16 GB (RTX 4070 Ti, 4080) con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card). No se menciona soporte explícito de vLLM o TGI para esta versión GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Groot-19B-A3B-261023-GGUF (este) | ~19B (MoE) | no disponible | Sí (imagen/vídeo) | apache-2.0 | GGUF |
| GrootTeam/Groot-19B-A3B-261023 (base) | ~19B (MoE) | no disponible | Sí | apache-2.0 | safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos alternativos concretos de la misma categoría (mismo tamaño o misma tarea multimodal MoE).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo multimodal, puede producir descripciones inexactas de imágenes o contenido inventado, especialmente en tareas de OCR o razonamiento visual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar comportamiento en idiomas distintos del inglés o en contextos largos.
- Restricciones de licencia: apache-2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, conviene verificar la licencia del modelo base GrootTeam/Groot-19B-A3B-261023, que también figura como apache-2.0 en los metadatos.
- Caveat de cuantización: los archivos GGUF son cuantizaciones estáticas K-Quant; pueden presentar degradación de calidad frente al modelo base en tareas sensibles (matemáticas, código, visión fina). La calibración se hizo con un corpus mixto de 20.480 tokens, lo que puede no representar todos los dominios de uso.
- El modelo se describe como "Thinking-Ready" con etiquetas think; en producción conviene configurar el muestreo (temperature=1.0, top_p=0.95, top_k=20) y gestionar los tokens EOS `<|im_end|>` y `<|im_start|>` para evitar truncamientos.
- No se documenta el número de parámetros activos ni el contexto máximo, datos críticos para dimensionar el despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantización reciente sin validación comunitaria publicada.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/ggufvault/Groot-19B-A3B-261023-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Gráfica de benchmarks del modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/bars_19b.png
- Gráfica de tamaño vs. capacidad del modelo base: https://huggingface.co/GrootTeam/Groot-19B-A3B-261023/resolve/main/assets/scatter_19b.png
