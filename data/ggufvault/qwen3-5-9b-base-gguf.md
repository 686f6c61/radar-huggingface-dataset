# ggufvault/Qwen3.5-9B-Base-GGUF

## Resumen
Qwen3.5-9B-Base-GGUF es una colección de pesos cuantizados en formato GGUF del modelo base Qwen3.5-9B-Base, publicada por el usuario ggufvault. No es un modelo entrenado desde cero, sino una conversión a GGUF mediante llama.cpp pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Incluye archivos de proyección multimodal (mmproj), lo que permite el pipeline image-text-to-text con entrada de imágenes y vídeo.

El modelo subyacente tiene 9.650 millones de parámetros y pertenece a la familia Qwen3.5, con arquitectura Qwen3_5ForConditionalGeneration y plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think). El repositorio ofrece cuantizaciones estáticas Q8_0, Q6_K, Q5_K_M y Q4_K_M, con un tamaño total de 32,3 GB. Se distribuye bajo licencia Apache 2.0, lo que facilita el uso comercial y la integración en producción.

Su relevancia radica en ofrecer una alternativa multilingüe y multimodal de tamaño medio (9,6B) que cabe en GPUs de consumo o de gama profesional para desarrolladores que necesitan desplegar modelos en local sin depender de servicios en la nube. No obstante, la información disponible es escasa en benchmarks y datos de entrenamiento, por lo que evaluaciones de calidad deben realizarse empíricamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (pipeline image-text-to-text, con mmproj para visión) |
| Parametros totales | 9.650 millones (metadatos Hub: 9.197.093.888) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (static K-quants); también hay i-Quants (IQ) en otro repo |
| Idiomas soportados | No disponible (la model card no especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión) |

## Arquitectura y entrenamiento
La arquitectura es Qwen3_5ForConditionalGeneration, un transformer multimodal con entrenamiento base de Qwen3.5 y capacidad image-text-to-text. La plantilla de chat ChatML está lista para tool calling y modo de pensamiento (etiquetas think), lo que permite razonamiento de cadena larga y ejecución de funciones. La cuantización estática utiliza K-quants de llama.cpp con calibración compuesta por bartowski_v6 (chat, tool, código y CoT), combinando OpenHermes-2.5, gsm8k y Python code instructions.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset base, ni si se aplicó RLHF, DPO o SFT. La model card únicamente describe los datos de calibración para cuantización, no el entrenamiento original del modelo base.

## Capacidades
- Generación de texto, razonamiento y conversación multi-turno con plantilla ChatML
- Modo de razonamiento step-by-step mediante etiquetas think (thinking mode)
- Procesamiento de entradas multimodales: imágenes y vídeo (pipeline image-text-to-text, con mmproj)
- Tool calling / function calling mediante formato estructurado (tool_call)
- Soporte para agentes multi-paso y uso de herramientas
- Generación de código y matemáticas (según calibración con gsm8k y Python)
- Capacidad multilingüe (idiomas exactos no disponibles)
- Compatible con --jinja y plantillas dinámicas para conversación, visión y herramientas

## Casos de uso
- Atención al cliente multimodal: gestión de conversaciones multi-turno con imágenes y vídeo (por ejemplo, envío de capturas de producto o documentos), aprovechando el pipeline image-text-to-text y el formato ChatML.
- Automatización de soporte técnico con razonamiento paso a paso: el modo thinking permite descomponer problemas complejos y verificar hipótesis antes de responder.
- Generación de código en producción: integración de tool calling en pipelines CI/CD para autocompletar, revisar código o generar pruebas unitarias a partir de descripciones.
- Agentes autónomos locales: uso de function calling y pensamiento multi-paso para ejecutar tareas en entornos privados sin enviar datos a servicios en la nube.
- Análisis de documentos escaneados o imágenes: extracción de información, resumen y respuesta a preguntas sobre contenido visual, con cuantizaciones Q4_K_M y Q5_K_M en GPUs de consumo.
- Asistentes de investigación offline: despliegue con llama.cpp u Ollama para razonamiento sobre textos largos, matemáticas y código en estaciones de trabajo sin conexión.
- Evaluación comparativa temprana: uso de las cuantizaciones Q8_0/Q6_K para pruebas de calidad de razonamiento con cobertura de código y GSM8K.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial, pero para 9,65B parámetros en cuantización estática: Q8_0 ~10-11 GB, Q6_K ~8-9 GB, Q5_K_M ~7-8 GB, Q4_K_M ~6-7 GB (estimación orientativa según tamaños típicos de GGUF).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con margen; RTX 3090/4080 para Q6_K o Q5_K_M; GPUs con 12-16 GB para Q4_K_M. Para serving profesional, A100 40/80 GB o H100 para batch y contexto largo.
- Cabe en consumer GPU: sí, en tarjetas con 8 GB o más usando Q4_K_M; Q5_K_M requiere 10-12 GB; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con transformers (library_name: transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Vision | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Base-GGUF (este) | 9,65B | no disponible | Apache 2.0 | Sí (mmproj) | Hugging Face / GGUF |
| Qwen2.5-VL-7B (referencia) | 7B | 32K+ | Apache 2.0 | Sí | Hugging Face / GGUF |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 | No | Hugging Face / GGUF |
| MiniCPM-V 2.6 | 8B | 32K | Apache 2.0 | Sí | Hugging Face |

Comparativa orientativa; no hay datos de benchmarks del modelo base disponibles para comparar de forma cuantitativa.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos; al ser un modelo base cuantizado, hereda los sesgos del Qwen3.5-9B-Base no especificado en la model card.
- Riesgo de alucinación: inherente a modelos de 9B sin datos de benchmarks publicados que lo cuantifiquen.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; no debe asumirse cobertura multilingüe sin verificación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con obligación de incluir aviso de licencia y cambios realizados.
- Caveats de producción: la model card advierte de que es una cuantización estática (no i-quant) y recomienda verificar la integración multimodal con mmproj en llama.cpp/Ollama; el tamaño máximo del repo (32,3 GB) implica descargas largas y consumo de disco.
- No se publican evaluaciones de calidad, por lo que la fiabilidad para tareas críticas debe validarse con tests propios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio i-Quants: https://huggingface.co/ggufvault/Qwen3.5-9B-Base-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Logo/brand assets: https://huggingface.co/datasets/ggufvault/brand-assets
