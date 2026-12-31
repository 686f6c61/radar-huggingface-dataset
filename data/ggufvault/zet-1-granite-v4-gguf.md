# ggufvault/zet-1-granite-v4-GGUF

## Resumen

zet-1-granite-v4-GGUF es un repositorio de cuantizaciones GGUF estáticas (K-Quants) del modelo dryson/zet-1-granite-v4, un modelo de 3,66 mil millones de parámetros derivado de la familia IBM Granite (línea upstream ibm-granite/granite-4.2-3b). Lo publica el usuario ggufvault, especializado en conversiones a GGUF para ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base es un "merged model" afinado para tareas de revisión de código, corrección de errores y conversación.

La arquitectura es GraniteForCausalLM con una ventana de contexto máxima de 131.072 tokens, plantilla de chat tipo ChatML (Qwen / thinking-ready) con etiquetas think y soporte de tool calling mediante bloques `<tool_call>`. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es práctica: ofrece un modelo conversacional y orientado a código de tamaño medio (3,66B) con contexto muy largo (128K) en formato GGUF listo para consumo, lo que permite desplegarlo en hardware de consumo o en un único acelerador sin necesidad de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GraniteForCausalLM, un transformer decoder-only de 3,66B parámetros. La información disponible no detalla el número de tokens de entrenamiento ni la composición del dataset de preentrenamiento del modelo base. El repositorio indica que el modelo base es un merged model (fusión de pesos) afinado para revisión de código, bugfix y conversación, con plantilla ChatML e implementación de etiquetas think para razonamiento explícito.

La cuantización se realizó con llama.cpp mediante K-Quants estáticas. La calibración usa el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, function calling, razonamiento matemático y código. Los valores por defecto de generación son temperature=1.0 y top_p=0.95.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento explícito mediante etiquetas think, con control de esfuerzo (`reasoning_effort`, `low_effort`) y truncado opcional del historial de razonamiento.
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Capacidades orientadas a código: revisión de código y corrección de errores (según los tags del modelo).
- Razonamiento matemático y de cadena de pensamiento (CoT), reforzado por la inclusión de gsm8k en la calibración.
- Ventana de contexto de hasta 131.072 tokens para documentos y conversaciones largas.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y ejecución en runtimes locales.

## Casos de uso

- Revisión de código en pipelines de CI: el modelo puede analizar diffs o ficheros completos y señalar errores, gracias a su orientación a code-review y a los 128K tokens de contexto que permiten incluir varios ficheros en una misma petición.
- Asistente de corrección de errores en el IDE: integrado vía llama.cpp u Ollama, responde con parches o explicaciones sobre el código seleccionado, aprovechando el soporte de ChatML y tool calling.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (hasta 131K tokens) y puede invocar funciones externas mediante `<tool_call>` para consultar pedidos o abrir incidencias.
- Agentes con llamadas a herramientas: el formato de tool calling y el modo thinking permiten construir agentes que razonan paso a paso y ejecutan acciones estructuradas en JSON.
- Asistente de documentación técnica: con 128K de contexto puede resumir o responder preguntas sobre manuales y bases de conocimiento extensas en local.
- Despliegue en estación de trabajo o portátil: al estar en GGUF Q4_K_M/Q5_K_M, puede ejecutarse en GPU de consumo o incluso en CPU, útil para entornos sin conexión o con requisitos de privacidad.
- Prototipado de aplicaciones con LM Studio, Jan u Open WebUI: la plantilla Jinja embebida y los ficheros GGUF permiten cargar el modelo directamente en estas herramientas sin configuración adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en Q4_K_M, 5 GB en Q5_K_M, 6 GB en Q6_K y 7-8 GB en Q8_0 (estimación a partir de los 3,66B parámetros; el repo completo ocupa 12,3 GB con todas las variantes).
- GPU recomendadas: cualquier GPU con 6-8 GB o más de VRAM para cuantizaciones bajas; RTX 3060/4060 (8-12 GB) para Q5_K_M/Q6_K; RTX 4090, A100 o H100 para Q8_0 con contexto largo y mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con Q4_K_M/Q5_K_M; en CPU con llama.cpp también es viable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia compatibles con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zet-1-granite-v4-GGUF (este) | 3,66B | 131.072 | Apache 2.0 | GGUF en Hugging Face |
| ibm-granite/granite-4.2-3b (upstream) | ~3B | no disponible | Apache 2.0 | safetensors en Hugging Face |
| dryson/zet-1-granite-v4 (base) | 3,66B | 131.072 | Apache 2.0 | safetensors en Hugging Face |
| ggufvault/zet-1-granite-v4-i1-GGUF | 3,66B | 131.072 | Apache 2.0 | GGUF iQuants en Hugging Face |

Rendimiento comparado: no disponible (no hay benchmarks publicados en la información proporcionada).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo hereda los sesgos del modelo base y de los datasets de calibración (OpenHermes, gsm8k, código Python), lo que puede sesgar hacia contenido en inglés y código Python.
- Riesgo de alucinación: presente como en cualquier modelo de 3,66B; la ventana de 128K no elimina el riesgo en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados; la calibración y la plantilla están en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Caveats para producción: al ser una cuantización K-Quant estática, puede haber pérdida de calidad frente al modelo base en Q4_K_M; el modelo base es un merged model sin documentación detallada de su proceso de entrenamiento en la información disponible; el repositorio tiene 0 likes y 1.980 descargas, por lo que la validación comunitaria es limitada.
- La plantilla de chat usa etiquetas think y requiere `--jinja` en llama.cpp para funcionar correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/zet-1-granite-v4-GGUF
- Modelo base: https://huggingface.co/dryson/zet-1-granite-v4
- Upstream Granite: https://huggingface.co/ibm-granite/granite-4.2-3b
- Repositorio iQuants: https://huggingface.co/ggufvault/zet-1-granite-v4-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
