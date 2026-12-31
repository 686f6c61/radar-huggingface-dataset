# ggufvault/Ornith-1.0-9B-i1-GGUF

## Resumen

Ornith-1.0-9B-i1-GGUF es la cuantización en formato GGUF del modelo multimodal Ornith-1.0-9B, publicada por el usuario ggufvault. El modelo base, ornith-ai/Ornith-1.0-9B, es un modelo de 8.953.803.264 parámetros (aproximadamente 9.000 millones) orientado a tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto con salida de texto. La cuantización emplea la arquitectura declarada Qwen3_5ForConditionalGeneration, lo que sitúa al modelo en la familia Qwen 3.5 y le permite heredar su plantilla de chat ChatML con soporte de razonamiento.

La relevancia de esta publicación radica en que ofrece pesos cuantizados con el método iMatrix de llama.cpp en perfiles IQ4_NL e IQ4_XS, pensados para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio incluye además el proyector multimodal (mmproj) necesario para el procesamiento de imágenes, y la licencia MIT facilita su uso comercial y su integración en productos propietarios.

El modelo está etiquetado como conversational, con soporte de tool calling mediante el formato de plantilla Jinja2 embebido en el GGUF, y con capacidad de procesar tanto imágenes como vídeo según la plantilla de chat. La información disponible no detalla la longitud de contexto, los idiomas soportados ni los resultados de benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de visión) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (con archivo mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, una variante multimodal de la familia Qwen 3.5 que combina un decodificador de lenguaje con un codificador visual y un proyector que alinea las representaciones de imagen con el espacio de tokens del modelo de lenguaje. La plantilla de chat embebida en el GGUF confirma el soporte de tokens especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de vídeo (`<|video_pad|>`), lo que indica que el modelo puede procesar secuencias de imagen y vídeo además de texto.

La cuantización se realizó con llama.cpp mediante el método iMatrix, que emplea una matriz de importancia ponderada para proteger los tensores más sensibles durante la reducción de precisión. El perfil declarado es `sota_protect` con corpus de referencia `bartowski_v6`. El corpus de calibración es una mezcla híbrida de chat multi-turno, llamadas a funciones, razonamiento matemático de cadena de pensamiento y código, compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, lo que equivale a aproximadamente 20.480 tokens de calibración. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready), lista para razonamiento con etiquetas think.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector multimodal mmproj incluido en el repositorio.
- Procesamiento de vídeo según la plantilla de chat embebida (tokens `<|video_pad|>`).
- Soporte de tool calling y function calling mediante el formato `<tool_call>` con parámetros nombrados, integrado en la plantilla Jinja2.
- Modo de razonamiento (thinking) heredado de la familia Qwen 3.5, con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Compatibilidad con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede recibir capturas de pantalla, fotografías de productos o documentos escaneados junto con la consulta del usuario, y responder en formato conversacional multi-turno. La plantilla ChatML y el soporte de tool calling permiten integrarlo con sistemas de ticketing y bases de conocimiento.
- **Automatización de extracción de información de documentos**: con entrada de imagen y texto, el modelo puede transcribir y estructurar datos de facturas, formularios o recibos, devolviendo JSON mediante llamadas a funciones. El proyector mmproj permite procesar la imagen directamente en local.
- **Asistente de código con contexto visual**: el modelo puede analizar diagramas de arquitectura, capturas de errores o interfaces de usuario y generar código o explicaciones. La calibración incluyó instrucciones de código Python, lo que favorece este tipo de tareas.
- **Generación aumentada por recuperación (RAG) con imágenes**: en pipelines donde los documentos contienen figuras, gráficos o tablas, el modelo puede procesar la imagen junto con el texto recuperado y generar respuestas fundamentadas, ejecutándose en local con llama.cpp u Ollama.
- **Análisis de vídeo para monitorización**: la plantilla de chat admite tokens de vídeo, lo que permite resumir o describir secuencias cortas en aplicaciones de vigilancia, inspección industrial o accesibilidad, siempre que el runtime soporte el procesamiento de vídeo.
- **Agentes locales con tool calling**: el formato `<tool_call>` permite construir agentes que invocan funciones externas (búsqueda, cálculo, acceso a APIs) en entornos sin conexión, con la ventaja de la licencia MIT para distribución comercial.
- **Prototipado y evaluación en estación de trabajo**: los perfiles IQ4_NL e IQ4_XS reducen el peso del modelo lo suficiente para ejecutarlo en GPUs de consumo, lo que facilita experimentar con modelos multimodales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye la etiqueta `eval-results`, pero no se proporcionan tablas numéricas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en la información facilitada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con cuantización IQ4_NL o IQ4_XS, un modelo de aproximadamente 9.000 millones de parámetros ocupa del orden de 5 a 6 GB para los pesos, más la memoria del proyector multimodal (mmproj) y la caché KV. En la práctica se recomienda disponer de 8 a 10 GB de VRAM para contexto moderado.
- **GPU recomendadas**: RTX 4090 (24 GB) para contexto largo y procesamiento de imágenes de alta resolución; RTX 3090 o RTX 4080 (16-24 GB) como alternativas; A100 o H100 para despliegue en servidor con mayor concurrencia.
- **Compatibilidad con GPU de consumo**: sí, cabe en GPUs de consumo con 8 GB o más de VRAM usando IQ4_XS o IQ4_NL, siempre que se ajuste la longitud de contexto y el tamaño de la imagen de entrada.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según indica la model card. El repositorio incluye el archivo mmproj necesario para el procesamiento visual en llama.cpp.
- **Latencia y throughput**: no disponible. No se proporcionan mediciones de tokens por segundo ni de latencia de procesamiento de imagen.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo pertenece a la familia Qwen 3.5 con arquitectura Qwen3_5ForConditionalGeneration y aproximadamente 9.000 millones de parámetros, por lo que sería comparable a otros modelos multimodales de tamaño similar de la misma familia, pero no se han facilitado resultados de rendimiento ni especificaciones de contexto que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-9B-i1-GGUF | ~9B | no disponible | MIT | GGUF en Hugging Face |
| Alternativas de la familia Qwen 3.5 | no disponible | no disponible | no disponible | no disponible |
| Otros modelos multimodales de ~9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado sobre datos web y de código, es previsible que herede sesgos de esas fuentes.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de descripción de imágenes o razonamiento matemático. No se han publicado evaluaciones de fidelidad.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar un rendimiento adecuado en idiomas distintos del inglés o en conversaciones muy largas.
- **Restricciones de licencia**: la licencia MIT permite uso comercial, modificación y redistribución con atribución, pero el modelo base ornith-ai/Ornith-1.0-9B debe verificarse por si impone condiciones adicionales.
- **Caveats para producción**: la cuantización IQ4 reduce la precisión respecto al modelo original en pesos completos; para tareas sensibles se recomienda evaluar los perfiles Q6_K o Q8_0 del repositorio separado. El soporte de vídeo depende del runtime y de la implementación de llama.cpp, por lo que conviene validar el pipeline antes de desplegar.
- **Datos incompletos**: la model card indica "Parameters: 1M" en la insignia, lo que contradice los metadatos del Hub (8.953.803.264 parámetros); se debe tomar como valor fiable el de los metadatos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio de cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
