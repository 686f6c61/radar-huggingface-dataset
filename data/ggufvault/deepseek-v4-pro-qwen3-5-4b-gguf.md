# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-GGUF es la conversión a formato GGUF del modelo multimodal Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, cuantizado por el usuario ggufvault mediante llama.cpp. El modelo base pertenece a la familia Qwen3.5 de Alibaba (linaje unsloth/Qwen3.5-4B) y ha sido destilado y ajustado mediante SFT con datos asociados a DeepSeek, con soporte de razonamiento (etiquetas think) y visión (imagen-texto-a-texto).

Con aproximadamente 4.660 millones de parámetros según la model card (4.326.350.848 parámetros en los metadatos del Hub, ~4,33B), es un modelo compacto orientado a despliegue local en GPUs de consumo. La cuantización K-Quant estática permite ejecutarlo en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, lo que lo hace relevante para desarrolladores que quieren un modelo multimodal y con capacidad de razonamiento en hardware modesto sin renunciar a formatos ChatML con soporte de tool calling.

La model card no detalla la longitud de contexto, el número de tokens de entrenamiento ni resultados de benchmarks propios; la información técnica disponible se limita a arquitectura, método de cuantización y formato de prompt.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, imagen-texto-a-texto) |
| Parametros totales | 4,66B según model card (4.326.350.848 según metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estática); IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la torre de visión |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta entradas de texto e imagen y produce texto. Incluye componentes de visión con tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y también admite vídeo mediante `<|video_pad|>` según la plantilla Jinja2 incluida en el GGUF. El linaje declarado es unsloth/Qwen3.5-4B, sobre el que Jackrong ha aplicado destilación y SFT (supervised fine-tuning) con datos asociados a DeepSeek, según las etiquetas del repositorio.

La cuantización la ha realizado ggufvault mediante K-Quant estática con llama.cpp, calibrada con el corpus bartowski_v6 (mezcla híbrida de chat, herramientas, código y cadena de pensamiento). La composición del dataset de calibración incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se dispone de datos sobre número de tokens de entrenamiento, composición exacta del dataset de SFT ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML (Qwen / Thinking-Ready).
- Razonamiento con modo think: la plantilla está preparada para etiquetas think (el modelo base se etiqueta como "reasoning").
- Comprensión de imágenes y texto (image-text-to-text) con tokens de visión; la plantilla también contempla vídeo.
- Soporte de function calling / tool calling mediante bloques `<tool_call>` con argumentos JSON.
- Capacidad de agentes multi-paso gracias al formato de herramientas y al modo de razonamiento.
- Capacidades multilingües limitadas a inglés y chino.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp, Ollama y LM Studio.
- No se declaran capacidades de audio ni de generación de código especializada más allá del SFT general.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno en inglés o chino con plantilla ChatML y tool calling para consultar sistemas internos (pedidos, tickets) mediante llamadas a funciones.
- Asistentes locales de escritorio: desplegado en Ollama o LM Studio, ofrece un asistente privado con visión para analizar capturas de pantalla o documentos escaneados sin enviar datos a la nube.
- Análisis de imágenes en flujos de trabajo: la torre de visión con mmproj permite extraer información de fotografías, gráficos o capturas para alimentar pipelines de documentación o clasificación.
- Agentes de automatización con herramientas: el soporte de `<tool_call>` y el modo de razonamiento permiten construir agentes que planifiquen pasos y ejecuten funciones externas en entornos controlados.
- Educación y tutoría: el modo think con cadena de pensamiento es adecuado para explicar paso a paso problemas de matemáticas (el calibrado incluye gsm8k) y razonamiento lógico en inglés y chino.
- Prototipado de investigación en destilación: al ser un modelo destilado de DeepSeek sobre base Qwen3.5, sirve como referencia para estudiar el efecto de la destilación y el SFT en modelos de ~4B con capacidades multimodales.
- Generación de código asistida en local: aunque no es su especialidad declarada, la calibración con instrucciones de Python y su tamaño permiten autocompletado y explicación de código en entornos sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios en la información disponible. La model card incluye una figura de resultados copiada de unsloth/Qwen3.5-4B (puntuaciones de la familia Qwen3.5 de tamaño pequeño), pero sin cifras textuales verificables en el repositorio. No se inventan números.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB en Q8_0, 4,1 GB en Q6_K, 3,4 GB en Q5_K_M y 2,9 GB en Q4_K_M para los pesos de texto; hay que sumar el mmproj de visión (tamaño no disponible).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 para Q6_K/Q8_0 con margen; RTX 3060 12 GB, RTX 4060 Ti 16 GB y GPUs de 8 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q4_K_M; en 6 GB con cuantizaciones menores (IQ3_M del repo i1-GGUF).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-GGUF | ~4,66B | No disponible | Texto + imagen (vídeo en plantilla) | Apache 2.0 | GGUF en Ollama/llama.cpp |
| unsloth/Qwen3.5-4B (base) | ~4B | No disponible | Texto + imagen | Apache 2.0 (según linaje) | Pesos originales en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (base sin cuantizar) | ~4B | No disponible | Texto + imagen | Apache 2.0 | Safetensors en HF |
| Qwen2.5-VL-3B / Qwen2.5-VL-7B | 3B / 7B | No disponible | Texto + imagen | Apache 2.0 | Amplia disponibilidad GGUF |

La comparativa se limita a los modelos del mismo linaje y a la familia Qwen-VL; no hay datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación propio de modelos de ~4B destilados; no se han publicado evaluaciones de fiabilidad.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones de ventana larga con seguridad.
- La cuantización K-Quant puede degradar capacidades de razonamiento y visión frente al modelo original; se recomienda validar en la tarea concreta.
- La model card del cuantizador no documenta sesgos conocidos ni evaluaciones de seguridad.
- El modelo base se describe como destilación/SFT asociada a DeepSeek, pero sin detalle del proceso; la trazabilidad de los datos de entrenamiento es limitada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Jackrong y del linaje Qwen3.5.
- Para visión es necesario cargar el archivo mmproj junto al GGUF; no todos los runtimes lo soportan de forma equivalente.
- El repositorio tiene 0 likes y ~1.236 descargas en el momento de la consulta; es un cuantizador de terceros, no oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Cuantizaciones iQuant separadas: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Linaje upstream: https://huggingface.co/unsloth/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks de Qwen3.5 (referencia): https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
