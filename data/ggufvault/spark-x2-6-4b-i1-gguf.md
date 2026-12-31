# ggufvault/Spark-X2.6-4B-i1-GGUF

## Resumen

Spark-X2.6-4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo XHToken/Spark-X2.6-4B, un modelo de lenguaje causal de 4.112 millones de parámetros (4,11B) desarrollado por XHToken y cuantizado por ggufvault mediante la metodología i1-GGUF con matrices de importancia (iMatrix). Está pensado para ejecución local en entornos con recursos limitados: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura propietaria Spark2_5ForCausalLM y declara una ventana de contexto de 1.048.576 tokens (1024K), lo que lo sitúa en la categoría de modelos de contexto largo dentro de su rango de tamaño. Incluye soporte para modo de razonamiento configurable (etiquetas think, con esfuerzo `low` o `high`) y plantilla de chat Jinja2 embebida en los ficheros GGUF, con compatibilidad para tool calling y conversación multi-turno.

Su relevancia actual radica en ofrecer una alternativa cuantizada de bajo consumo (repo de 7,2 GB) para desplegar un modelo de 4B con contexto de hasta 1M tokens en hardware de consumo, con licencia Apache 2.0 y soporte declarado de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Spark2_5ForCausalLM |
| Parámetros totales | 4.112.079.360 (4,11B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF, iMatrix) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors disponibles en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es Spark2_5ForCausalLM, una arquitectura causal propia del modelo base XHToken/Spark-X2.6-4B (linaje: XHToken/Spark-X2.6-4B-Base). No se dispone de información detallada sobre el número de capas, dimensiones de atención, mecanismo de atención o si incorpora componentes híbridos o de atención lineal; estos datos figuran como no disponibles en la información proporcionada.

El proceso de cuantización emplea cuantizaciones no lineales compactas IQ* con protección de tensores de salida y embedding en Q8_0. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, combinación de chat, tool y código), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplean `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibración. El perfil de cuantización es `sota_protect` con corpus de referencia `bartowski_v6`. No se han proporcionado detalles sobre datos de entrenamiento del modelo base, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja2 embebida en el GGUF.
- Modo de razonamiento configurable mediante etiquetas think, con niveles de esfuerzo `low` y `high` controlados por `reasoning_effort` / `thinking_effort`.
- Soporte de tool calling / function calling: la plantilla de chat incluye sección `## Tools` y bloque `<tools>` con definiciones de funciones en JSON.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones de gran duración.
- Multilingüe limitado a inglés (en) y chino (zh).
- Compatibilidad con los runtimes llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Parámetros de muestreo por defecto en `generation_config.json`: `temperature=1.0`, `top_p=0.95`, `top_k=-1`, `repetition_penalty=1.0`.
- Token de parada/EOS: `</s>`.

## Casos de uso

- Asistente local en escritorio: desplegado con Ollama o LM Studio sobre una GPU consumer, el modelo atiende conversaciones multi-turno en inglés o chino sin salida a la nube, con un consumo de memoria reducido por las cuantizaciones IQ4/IQ3.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite cargar contratos, informes o bases de código completas y hacer preguntas sobre ellos sin fragmentación agresiva, aunque el rendimiento efectivo en contextos tan largos no está documentado.
- Agente con tool calling: la plantilla Jinja2 con bloque `<tools>` y JSON de funciones permite integrar el modelo en pipelines de agentes que invocan APIs o herramientas externas en varios pasos.
- Generación y asistencia de código en local: el corpus de calibración incluye `python_code_instructions_18k_alpaca`, orientado a tareas de programación; puede usarse como copiloto local en entornos sin conexión.
- Razonamiento matemático con modo think: el ajuste `reasoning_effort=high` activa una cadena de pensamiento más extensa en el canal de razonamiento, útil para problemas de matemáticas o lógica (el corpus incluye `gsm8k`).
- Chatbot multilingüe en inglés y chino: aplicable a atención al cliente o soporte en esos dos idiomas, con integración mediante Open WebUI o Jan.
- Evaluación de cuantizaciones en investigación: el repositorio permite comparar IQ4_NL, IQ4_XS e IQ3_M frente a los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) disponibles en ggufvault/Spark-X2.6-4B-GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe el corpus de calibración y los parámetros de cuantización, sin métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 7,2 GB, pero cada fichero GGUF individual ocupa menos. Para un modelo de 4,11B cuantizado a IQ4_NL o IQ4_XS se estima aproximadamente 2,5–3 GB de pesos; IQ3_M alrededor de 2–2,5 GB. La VRAM total depende también de la longitud de contexto activa (la ventana de 1M tokens requeriría una KV cache muy grande y no es viable en hardware de consumo).
- GPU recomendadas: no disponibles datos oficiales. Por tamaño, cabe en GPUs consumer con 6–8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para contextos moderados; en GPUs de datacenter (A100, H100) se ejecutaría con holgura y permitiría contextos más largos.
- Cabe en GPU consumer: sí, en tarjetas con 6 GB o más para las cuantizaciones IQ4/IQ3 con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-i1-GGUF | 4,11B | 1.048.576 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización iMatrix de ggufvault |
| ggufvault/Spark-X2.6-4B-GGUF | 4,11B | 1.048.576 | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo modelo base |
| XHToken/Spark-X2.6-4B | 4,11B | 1.048.576 | apache-2.0 | safetensors (transformers) | Modelo base sin cuantizar |
| Otros modelos de 4B | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

La comparativa con modelos de otros autores no puede completarse con los datos disponibles; las únicas alternativas documentadas son las otras versiones del mismo modelo base.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado para español ni otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real en razonamiento, código o matemáticas no está verificado de forma independiente.
- La ventana nominal de 1.048.576 tokens es muy superior a lo que la mayoría de hardware puede sostener en la práctica; el rendimiento efectivo en contextos muy largos no está documentado.
- Las cuantizaciones IQ3_M e IQ4_XS introducen pérdida de precisión; para tareas sensibles se recomienda IQ4_NL o los K-quants estándar del repositorio hermano.
- Riesgo de alucinación no cuantificado por el autor; como en cualquier modelo de 4B, conviene validar salidas en producción.
- La arquitectura `Spark2_5ForCausalLM` es de código personalizado (`custom_code`), lo que puede requerir versiones específicas de transformers o el uso de llama.cpp actualizado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- El modelo base no documenta datos de entrenamiento ni posibles sesgos; no hay información sobre filtrado de contenido ni evaluación de seguridad.
- La plantilla de chat Jinja2 requiere `--jinja` en llama.cpp; sin ella, el formato de prompt puede romperse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Spark-X2.6-4B-i1-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base upstream: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- K-quants estándar: https://huggingface.co/ggufvault/Spark-X2.6-4B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
