# ggufvault/Qwen3.5-4B-Base-i1-GGUF

## Resumen

Qwen3.5-4B-Base-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicado por el usuario ggufvault. No se trata de un modelo nuevo, sino de una conversión a formatos cuantizados `IQ4_XS` mediante la librería llama.cpp con calibración iMatrix, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente tiene unos 4.326.350.848 parámetros según los metadatos del Hub (la model card indica 4,66B) y una arquitectura denominada `Qwen3_5ForConditionalGeneration`, con pipeline de generación de texto y soporte declarado para entradas de imagen y texto (`image-text-to-text`). Su relevancia ahora radica en ofrecer una opción compacta de ~4B accesible en GPU de consumo, con cuantización de 4 bits y plantilla de chat ChatML compatible con tool calling.

El repositorio ocupa 2,8 GB y se publica bajo licencia Apache 2.0. La información disponible sobre el entrenamiento, idiomas, contexto y benchmarks del modelo base no está detallada en la model card del repositorio cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen segun la plantilla) |
| Parametros totales | 4.326.350.848 segun metadatos del Hub (4,66B en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); el autor referencia tambien Q8_0, Q6_K, Q5_K_M, Q4_K_M en otro repositorio |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen3.5-4B-Base) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Qwen3_5ForConditionalGeneration`, correspondiente al modelo base Qwen/Qwen3.5-4B-Base. La plantilla Jinja2 embebida incluye macros para procesar contenido con imágenes y vídeos (`<|vision_start|><|image_pad|><|vision_end|>`, `<|video_pad|>`), lo que confirma que el modelo base maneja entradas multimodales de imagen y texto, además de texto plano. No se detallan en la información proporcionada la configuración interna (capas, cabezas de atención, uso de atención lineal o híbrida) ni el número de tokens de entrenamiento.

En cuanto a la cuantización, este repositorio aplica cuantizaciones no lineales `IQ*` de llama.cpp con protección de tensores de salida y embeddings en `Q8_0`, perfil `kaggle_27b_q8` y corpus de referencia de calibración `bartowski_v6`. Ese corpus híbrido combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, matemáticas razonadas y código Python. No se informa de técnicas de RLHF o DPO empleadas en el modelo base.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (etiquetas de inicio y fin de turno `<|im_start|>` y `<|im_end|>`).
- Tool calling / function calling mediante el formato `<tool_call>` con definiciones de herramientas en XML dentro del mensaje de sistema.
- Compatibilidad declarada con contenido multimodal: imágenes y vídeos según los tokens especiales vision de la plantilla.
- Modo "thinking" preparado en la plantilla de chat (etiquetas think heredadas del modelo base Qwen3.5).
- Compatible con motores de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en portátil o estación de trabajo con GPU de consumo: el GGUF IQ4_XS ocupa alrededor de 2-3 GB en disco y permite ejecutar un modelo de ~4,3B en memoria de 6-8 GB mediante llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Chat local con privacidad de datos: al ejecutarse con Ollama o LM Studio sobre hardware propio, el modelo mantiene las conversaciones fuera de servidores externos, algo útil en entornos sanitarios, legales o de desarrollo con datos sensibles.
- Asistencia de código en editor: con el formato ChatML y soporte de tool calling, puede integrarse en extensiones tipo Continue o similares para autocompletar y contestar consultas de programación, ya que el calibrado incluye ejemplos de código Python.
- Prototipado de agentes con function calling: el formato `<tool_call>` permite conectar el modelo a herramientas locales (lectura de archivos, consultas a bases de datos) en pipelines de prueba dentro de un entorno de desarrollo.
- Evaluación de cuantizaciones: el repositorio es útil para comparar la calidad de IQ4_XS frente a Q4_K_M o Q5_K_M sobre el mismo modelo base, empleando conjuntos de prueba propios de chat, matemáticas y código.
- Educación y pruebas de conceptos: un modelo de 4B cuantizado a 4 bits permite demostraciones en aula o talleres sobre LLMs locales sin depender de APIs externas.
- Manejo de entradas imagen-texto (si el soporte multimodal funciona en el runtime): análisis de capturas y documentos escaneados mediante prompts con imagen, siempre que el backend llama.cpp empleado implemente los tokens vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB para el archivo IQ4_XS en disco; en inferencia con contexto moderado se recomienda reservar 4-6 GB de memoria (VRAM o RAM si se usa CPU).
- GPU de gama alta recomendadas (H100, A100, RTX 4090): holgadas para este modelo, ejecutarán inferencia con contextos largos sin problemas.
- GPU de consumo: sí cabe en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y GPUs con 6 GB o más; en GPU con 4 GB puede requerir descargar capas a RAM.
- CPU-only: viable con llama.cpp (AVX2), con velocidad reducida; Ollama y LM Studio ofrecen gestión automática de capas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. No se lista vLLM ni TGI en la información del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-i1-GGUF (este) | 4,33B (4,66B en card) | No disponible | Apache 2.0 | GGUF cuantizado IQ4_XS | Cuantizacion iMatrix con Q8_0 en salida y embeddings |
| Qwen3.5-4B-Base-GGUF (mismo autor) | 4,33B | No disponible | Apache 2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Cuantizacion estandar estatica K-quants |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4,33B | No disponible | Apache 2.0 | Pesos originales safetensors | Modelo sin cuantizar, mayor consumo de VRAM |
| Otros GGUF de ~4B | No disponible | No disponible | Variable | Variable | No se han identificado comparables concretos en la informacion |

## Limitaciones y advertencias

- Es una cuantizacion a 4 bits (IQ4_XS): introduce perdida de precision frente al modelo base, perceptible en tareas matemáticas y código complejo.
- Riesgo de alucinación inherente a modelos de 4B; sin benchmarks publicados no hay evidencia cuantitativa de su calidad.
- La model card no describe el entrenamiento, el dataset del base ni los idiomas soportados; cualquier uso multilingüe requiere validación empírica.
- Longitud de contexto no documentada en el repositorio; debe consultarse la ficha del modelo base antes de asumir ventanas largas.
- El soporte multimodal (imágenes y vídeos) depende de que el runtime empleado en llama.cpp implemente los tokens vision; puede no estar disponible en todas las versiones.
- La plantilla de chat incluye etiquetas think heredadas del base; en runtimes que no manejen ese formato puede aparecer texto de razonamiento en la respuesta si no se configura un stop adecuado.
- Licencia Apache 2.0: uso comercial permitido con atribución; revisar además la licencia del modelo base Qwen3.5-4B-Base por si añade condiciones.
- Repositorio cuantizado por un tercero (ggufvault), sin likes y con 1.936 descargas en la fecha de actualización; conviene verificar integridad de los archivos antes de producción.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Repositorio de cuantizaciones estándar del autor: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
