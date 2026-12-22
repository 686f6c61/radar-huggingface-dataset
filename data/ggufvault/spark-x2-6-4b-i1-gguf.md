# ggufvault/Spark-X2.6-4B-i1-GGUF

## Resumen

Spark-X2.6-4B-i1-GGUF es la edición cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, un modelo de lenguaje causal de 4,11 mil millones de parámetros desarrollado por XHToken y cuantizado por ggufvault mediante la técnica iMatrix. Emplea la arquitectura Spark2_5ForCausalLM y está diseñado para generación de texto conversacional con soporte de razonamiento explícito (modo thinking) y ventana de contexto de hasta 1.048.576 tokens.

El modelo está pensado para despliegue local en entornos con recursos limitados: al ser una cuantización no lineal del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) con protección de tensores de salida y embeddings en Q8_0, permite ejecutar un modelo de 4B en GPU de consumo o incluso en CPU con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su licencia Apache 2.0 facilita el uso comercial y la integración en productos.

La relevancia de esta ficha radica en que el repositorio cuantizado se publica bajo una licencia permisiva y con un conjunto de cuantizaciones calibradas sobre un corpus híbrido (chat, tool calling, código y cadena de pensamiento), lo que lo convierte en una opción práctica para prototipado rápido y despliegue en producción de asistentes conversacionales bilingües inglés-chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM (transformer causal, según metadatos del modelo base) |
| Parámetros totales | 4.112.079.360 (4,11B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base XHToken/Spark-X2.6-4B emplea la arquitectura Spark2_5ForCausalLM, un transformer causal de 4,11B parámetros con una ventana de contexto máxima de 1.048.576 tokens. La model card del repositorio cuantizado no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base, por lo que esos datos deben consultarse en la ficha del modelo original. El modelo incluye un modo de razonamiento configurable mediante `thinking_effort` (valores `low` y `high`), gestionado a través de la plantilla de chat Jinja2 embebida en los archivos GGUF.

La cuantización i1-GGUF de ggufvault utiliza cuantizaciones no lineales IQ con protección de tensores de salida y embeddings en Q8_0 (`sota_protect`). La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + código + cadena de pensamiento), compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). Los parámetros de muestreo por defecto del modelo base son `temperature=1.0`, `top_p=0.95`, `top_k=-1` y `repetition_penalty=1.0`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 1.048.576 tokens).
- Modo de razonamiento explícito (etiquetas think) con esfuerzo configurable `low` o `high` mediante `thinking_effort`.
- Soporte de tool calling / function calling: la plantilla de chat incluye una sección de herramientas (`## Tools`, bloque `<tools>`) y renderizado de mensajes con roles.
- Compatibilidad con agentes y razonamiento multi-paso, reforzada por la calibración sobre datos de cadena de pensamiento y tool calling.
- Capacidades multilingües limitadas a inglés y chino.
- Generación de código, apoyada por la inclusión de `python_code_instructions_18k_alpaca` en el corpus de calibración.
- Razonamiento matemático, apoyado por la inclusión de `openai/gsm8k` en el corpus de calibración.
- Compatibilidad con endpoints y clientes estándar (`endpoints_compatible`), plantilla `--jinja` lista para usar.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1.048.576 tokens) en aplicaciones de escritorio mediante Ollama o LM Studio, sin depender de la nube.
- Atención al cliente automatizada: con soporte de tool calling y plantilla de chat con bloque de herramientas, puede integrarse en flujos que consulten APIs de pedidos, facturación o CRM.
- Generación de código en pipelines de desarrollo: la calibración sobre instrucciones de Python y su soporte de razonamiento lo hacen adecuado para autocompletado y explicación de código en asistentes de IDE locales.
- Agentes de razonamiento multi-paso: el modo thinking con `thinking_effort=high` permite resolver tareas que requieren descomposición (planificación, resolución de problemas matemáticos) en entornos con presupuesto de cómputo limitado.
- Prototipado en CPU o GPU de consumo: las cuantizaciones IQ3_M e IQ4_XS reducen el tamaño a un rango manejable para portátiles, permitiendo experimentar con un modelo de 4B sin infraestructura dedicada.
- Procesamiento de documentos largos en inglés o chino: la ventana de 1024K tokens permite resumir, extraer información o responder preguntas sobre documentos extensos sin técnicas de chunking agresivas.
- Despliegue en servidores de bajo coste: la licencia Apache 2.0 y la compatibilidad con llama.cpp/Ollama permiten servir el modelo en instancias modestas para aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización; para un modelo de 4,11B parámetros, IQ3_M ocupa aproximadamente 2 GB, IQ4_XS alrededor de 2,5-3 GB e IQ4_NL en torno a 3 GB, más la memoria del contexto KV (que crece con la longitud de contexto; con 1024K tokens el coste del KV cache es significativo y requiere planificación).
- GPU recomendadas: RTX 3060/4060 (12 GB) o superiores para cuantizaciones IQ4; RTX 4090, A100 o H100 para contextos largos o mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB para cuantizaciones IQ3/IQ4 con contextos moderados; con contextos de 1024K tokens se necesita más memoria o técnicas de offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.6-4B-i1-GGUF (este) | 4,11B | 1.048.576 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| XHToken/Spark-X2.6-4B (base) | 4,11B | 1.048.576 | Apache 2.0 | transformers/safetensors |
| ggufvault/Spark-X2.6-4B-GGUF | 4,11B | 1.048.576 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Otros modelos de 4B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos de referencia de otros autores en la información proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de conocimiento factual y contextos muy largos.
- La cuantización IQ3_M introduce pérdida de precisión adicional; para tareas sensibles se recomienda IQ4_XS o IQ4_NL, o las cuantizaciones K-quant del repositorio separado.
- El contexto de 1.048.576 tokens exige una gestión cuidadosa de la memoria KV; en hardware de consumo puede no ser viable alcanzar la ventana completa.
- La model card del repositorio cuantizado no documenta sesgos específicos del modelo base; deben revisarse las limitaciones del modelo original XHToken/Spark-X2.6-4B.
- Aunque la licencia es Apache 2.0, el modelo base incluye `custom_code` en sus tags; conviene verificar la compatibilidad de la plantilla Jinja2 y el código personalizado en el entorno de despliegue.
- El modo thinking requiere gestionar correctamente la plantilla de chat (`--jinja`) y los parámetros `thinking_effort`; un uso incorrecto puede degradar la calidad de las respuestas.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base upstream: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Repositorio de cuantizaciones K-quant: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
