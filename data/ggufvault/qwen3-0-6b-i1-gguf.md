# ggufvault/Qwen3-0.6B-i1-GGUF

## Resumen

Qwen3-0.6B-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo Qwen/Qwen3-0.6B, una variante compacta de la familia Qwen3 con 752 millones de parámetros y una ventana de contexto máxima de 40.960 tokens. Los archivos han sido generados por el usuario ggufvault mediante llama.cpp aplicando cuantización no lineal de la familia IQ (perfil IQ4_XS) con protección de tensores de salida y embeddings en Q8_0, usando una matriz de importancia (imatrix) calculada sobre el corpus de calibración bartowski_v6.

El modelo base es un transformers de tipo Qwen3ForCausalLM, ajustado para conversación (ChatML con etiquetas think), con soporte de plantilla de chat compatible con tool calling. La contribución práctica de este repositorio es ofrecer una alternativa cuantizada de baja huella de memoria (repositorio de 0,6 GB) para ejecutar el modelo localmente en Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de gran capacidad.

Es relevante ahora porque permite desplegar un modelo conversacional de ~750 M de parámetros con contexto de 40K en hardware de consumo y en entornos con memoria limitada, manteniendo la plantilla y los defaults de generación del modelo original (temperature 0.6, top_p 0.95, top_k 20). Los cuantizados estándar K-quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio hermano, ggufvault/Qwen3-0.6B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM) |
| Parametros totales | 751.632.384 (752 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | GGUF IQ4_XS con protección Q8_0 en tensores de salida/embedding; K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3ForCausalLM, un transformer causal denso de 752 M de parámetros que hereda el linaje Qwen/Qwen3-0.6B-Base y el ajuste conversacional de Qwen/Qwen3-0.6B. El repositorio no documenta innovaciones de arquitectura adicionales más allá de las del modelo base; su valor está en la cuantización.

La cuantización se realizó con llama.cpp aplicando un esquema IQ4_XS (cuantización no lineal de 4 bits con matriz de importancia) y protección de los tensores de output/embedding en Q8_0. La calibración utilizó el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + código + chain-of-thought), compuesto a partir de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil de cuantización es tensor-protected (kaggle_27b_q8) con corpus de referencia bartowski_v6. No se documentan datos de entrenamiento, RLHF ni DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto conversacional con plantilla ChatML de Qwen (thinking-ready, con etiquetas think gestionadas por la plantilla).
- Razonamiento en cadena de pensamiento gracias al formato thinking de Qwen3.
- Tool calling / function calling mediante etiquetas tool_call y soporte multi-paso en la plantilla Jinja2.
- Conversación multiturno con historial completo y gestión de respuestas de herramientas.
- Ejecución local en runtimes basados en GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Asistente conversacional local en portátil o mini-PC: con 752 M de parámetros cuantizados a IQ4_XS el modelo cabe en pocos cientos de MB de memoria y permite chatbots de escritorio vía Ollama o LM Studio sin GPU dedicada.
- Agente de laboratorio con tool calling: la plantilla Jinja2 incluye parsing de bloques tool_call y tool_response, lo que permite construir agentes multi-paso que invocan funciones JSON en entornos locales.
- Generación de código en editor: el corpus de calibración incluye python_code_instructions, y el modelo puede integrarse como asistente offline en extensiones o pipelines de CI sin enviar código a servicios externos.
- Razonamiento matemático de baja latencia: los datos de gms8k en la calibración y el modo thinking permiten resolver problemas aritméticos cortos en entornos con recursos limitados.
- Prototipado de pipelines de chat con contexto largo: la ventana de 40.960 tokens permite pruebas de resumen de documentos o análisis de conversaciones extensas en máquinas modestas antes de escalar a modelos mayores.
- Despliegue en entornos aislados o con requisitos de privacidad: al ser pesos GGUF y licencia Apache 2.0, se puede empaquetar el modelo en contenedores sin red y distribuir sin restricciones comerciales.
- Evaluación comparativa de cuantizaciones: el repositorio está pensado para medir el impacto de IQ4_XS con imatrix frente a los K-quants estándar del repositorio hermano en tareas de chat, tool y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,6 GB; con IQ4_XS de 4 bits y protección Q8_0 en embeddings/salida, la inferencia cabe holgadamente en menos de 1 GB de memoria, aunque la KV-cache crece con el contexto hasta 40.960 tokens.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, etc.), así como en CPU con AVX2. También es viable en Apple Silicon vía llama.cpp/Metal.
- GPU recomendadas para entornos de servidor: no se requieren A100/H100; el modelo está orientado a hardware de consumo y edge.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime GGUF con soporte de plantilla Jinja2 (--jinja).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-0.6B-i1-GGUF | 752 M | 40.960 | GGUF IQ4_XS | Apache 2.0 | Cuantización con imatrix y protección Q8_0 |
| ggufvault/Qwen3-0.6B-GGUF | 752 M | 40.960 | GGUF K-quant estándar | Apache 2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3-0.6B | 752 M | 40.960 | Safetensors | Apache 2.0 | Modelo conversacional original |
| Qwen/Qwen3-0.6B-Base | 752 M | 40.960 | Safetensors | Apache 2.0 | Modelo base sin ajuste conversacional |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de 752 M de parámetros: su capacidad de razonamiento, conocimiento factual y cobertura multilingüe es muy inferior a la de modelos de 7B o superiores; el riesgo de alucinación es alto en preguntas fuera de dominio.
- Los idiomas soportados no están documentados en el repositorio; no asuma cobertura más allá del inglés y el chino sin validación empírica.
- La cuantización a IQ4_XS introduce pérdida de precisión respecto al modelo original en safetensors; conviene validar tareas sensibles con los K-quants o el modelo base.
- La ventana de 40.960 tokens requiere memoria KV-cache proporcional al contexto; con contextos muy largos el consumo crece aunque los pesos ocupen poco.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el usuario debe cumplir también la licencia del modelo base Qwen3-0.6B.
- El repositorio tiene 700 descargas y 0 likes: es una cuantización de terceros sin validación comunitaria amplia; se recomienda evaluar la fidelidad frente a los pesos originales antes de producción.
- El soporte de tool calling depende de que el runtime respete la plantilla Jinja2 incrustada (--jinja en llama.cpp); sin ella, el formato de llamadas puede fallar.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/ggufvault/Qwen3-0.6B-i1-GGUF
- Repositorio de cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/Qwen3-0.6B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base conversacional: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base pre-entrenado: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
