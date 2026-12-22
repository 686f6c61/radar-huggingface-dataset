# ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF

## Resumen

Qwen3.5-4B-SOMPOA-heresy-v2-GGUF es una cuantización en formato GGUF de un modelo multimodal de 4B parámetros derivado de la familia Qwen3.5, publicada por el usuario ggufvault. El modelo base, MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2, es a su vez un ajuste de Qwen/Qwen3.5-4B con etiquetas que lo describen como "heretic", "uncensored", "decensored" y "abliterated", es decir, una variante con las capas de rechazo atenuadas o eliminadas mediante técnicas de abliteration. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con pipeline image-text-to-text, lo que indica soporte de visión además de texto.

El repositorio ofrece cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El interés práctico reside en que permite ejecutar un modelo multimodal de ~4,5B parámetros en hardware de consumo, con plantilla de chat ChatML compatible con modo thinking y function calling, y con una licencia Apache 2.0 heredada del modelo original.

El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 10,1 GB, lo que incluye los distintos archivos de cuantización y el proyector multimodal (mmproj). No se dispone de información sobre idiomas soportados ni de resultados de benchmarks propios de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + visión) |
| Parametros totales | 4,54B segun model card; 4.205.751.296 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); variantes IQ4_NL, IQ4_XS, IQ3_M en repo separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente a la familia Qwen3.5 de Alibaba. Se trata de un modelo multimodal de tipo image-text-to-text: la plantilla Jinja2 embebida en el GGUF gestiona mensajes con contenido de tipo imagen y vídeo mediante los tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, además de texto plano. El repositorio incluye un proyector multimodal (mmproj) necesario para la inferencia con imágenes en llama.cpp.

El modelo base es un ajuste de MuXodious sobre Qwen/Qwen3.5-4B con etiquetas de "abliterated", "uncensored" y "decensored", lo que implica que se han modificado los pesos para reducir la tendencia al rechazo de peticiones. No se dispone de información sobre el dataset de ajuste, el número de tokens de entrenamiento ni si se empleó RLHF o DPO en el modelo base. La cuantización se realizó con llama.cpp mediante conversión estática K-Quant, calibrada con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, matemáticas de gsm8k y código Python de alpaca), orientada a preservar calidad en conversación, llamadas a herramientas y generación de código.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y modo thinking (etiquetas think).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text, tokens de visión en la plantilla).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Razonamiento multi-paso y chain-of-thought, con la calibración incluyendo ejemplos de CoT matemático.
- Generación de código, con calibración específica sobre instrucciones de Python.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Asistente local con visión en escritorio: el modelo puede describir capturas de pantalla, diagramas o fotos desde LM Studio u Ollama, aprovechando el proyector mmproj y el formato GGUF para ejecutarse sin GPU de datacenter.
- Automatización de atención al cliente con imágenes: un bot que recibe capturas de error o fotos de producto y responde con contexto conversacional multi-turno, usando la plantilla ChatML y el soporte de imágenes.
- Agente con tool calling en local: integración con function calling mediante `<tool_call>` para consultar APIs o bases de datos desde un pipeline controlado, sin depender de servicios en la nube.
- Generación de código asistida en IDE: el modelo, calibrado con instrucciones de Python, puede completar y explicar fragmentos de código en herramientas como Jan o extensiones compatibles con llama.cpp.
- Análisis de documentos con imágenes: extracción de información de facturas, tickets o formularios escaneados combinando entrada visual y salida estructurada.
- Prototipado de investigación sobre modelos sin censura: útil para estudiar el comportamiento de variantes abliterated en tareas de red teaming o evaluación de sesgos, con la advertencia de que la ausencia de filtros implica riesgos.
- Despliegue en entornos sin conexión: al ser GGUF cuantizado, puede ejecutarse en portátiles o equipos de oficina sin acceso a internet, útil en contextos con requisitos de privacidad.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks de la familia Qwen3.5 en tamaño pequeño, copiada del modelo base, pero no presenta cifras numéricas en texto. No se han publicado resultados de benchmarks propios de esta cuantización en la información disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Otros | no disponible (solo imagen de referencia del modelo base) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB para Q4_K_M, 4-4,5 GB para Q5_K_M y 4,5-5 GB para Q6_K, más el proyector multimodal (mmproj) que añade unos cientos de MB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM usando Q4_K_M; con 8 GB se puede usar Q6_K con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja2 lista para `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SOMPOA-heresy-v2-GGUF (este) | 4,54B | no disponible | Sí (imagen/vídeo) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B | 4B | no disponible | Sí | Apache 2.0 | HF oficial |
| Qwen3.5-4B-SOMPOA-heresy-v2 (base) | 4,54B | no disponible | Sí | Apache 2.0 | HF (safetensors) |
| Variantes GGUF de Qwen3.5-4B de otros cuantizadores | 4B | no disponible | Sí | Apache 2.0 | HF |

La diferencia principal frente al modelo oficial Qwen3.5-4B es la modificación abliterated del ajuste SOMPOA-heresy-v2, que elimina o atenúa los mecanismos de rechazo. Frente al modelo base sin cuantizar, esta versión ofrece pesos GGUF listos para llama.cpp y Ollama con menor huella de memoria. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- El modelo es una variante "abliterated"/"uncensored": puede generar contenido que el modelo original rechazaría, con riesgos legales y de seguridad en producción.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de razonamiento complejo y contextos largos.
- No se dispone de información sobre idiomas soportados; el rendimiento multilingüe no está verificado.
- La longitud de contexto no está documentada en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la modificación abliterated puede afectar a la responsabilidad del despliegue; conviene revisar los términos del modelo base.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; la calidad de la cuantización no está contrastada.
- La model card no documenta el dataset de ajuste ni el proceso de abliteration, lo que dificulta auditar sesgos introducidos.
- El tamaño del repo (10,1 GB) incluye varios archivos; verificar qué archivo y mmproj se descargan para evitar configuraciones incorrectas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Modelo base: https://huggingface.co/MuXodious/Qwen3.5-4B-SOMPOA-heresy-v2
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante i1-GGUF (iQuants): https://huggingface.co/ggufvault/Qwen3.5-4B-SOMPOA-heresy-v2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
