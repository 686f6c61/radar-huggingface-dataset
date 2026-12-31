# ggufvault/DeepHat-V1-7B-i1-GGUF

## Resumen
DeepHat-V1-7B-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo DeepHat/DeepHat-V1-7B, un transformer causal de 7,62 B parámetros derivado de Qwen/Qwen2.5-Coder-7B y orientado a tareas de código, ciberseguridad y DevOps. El modelo base fue desarrollado por Kindo y cuantizado al formato GGUF por el usuario ggufvault mediante llama.cpp, con ficheros IQ4_NL e IQ4_XS generados con calibración imatrix.

La publicación resuelve la necesidad de ejecutar un modelo de código y seguridad en hardware local sin GPU de centro de datos: las cuantizaciones IQ de 4 bits reducen el peso a un rango compatible con GPUs de consumo y CPU, manteniendo el contexto máximo de 32.768 tokens y la platilla ChatML con soporte de tool calling del modelo original. Es relevante porque permite desplegarlo en Ollama, LM Studio, llama.cpp o Jan con la misma interfaz de herramientas que el modelo completo.

El repositorio ocupa 9,6 GB en total e incluye todos los ficheros GGUF de la edición, así como la plantilla Jinja2 embebida en el tokenizer para el formato de llamadas a herramientas del ecosistema Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (7,62 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (calibracion imatrix, perfil sota_protect con tensores de salida y embedding en Q8_0) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2ForCausalLM, un transformer decoder-only con atención de contexto completo de hasta 32.768 tokens. Los pesos provienen de DeepHat/DeepHat-V1-7B, que a su vez tiene como linaje ascendente Qwen/Qwen2.5-Coder-7B. No se detalla en la información disponible el proceso de ajuste del modelo base (datos, número de tokens ni si hubo RLHF o DPO); sí se indica que la plantilla de sistema del modelo lo describe como un asistente experto en DevOps y ciberseguridad con entrenamiento hasta febrero de 2025.

La cuantización se realizó con llama.cpp aplicando un corpus de calibración híbrido denominado GGUFVault v6, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratifica chat multi-turno, llamadas a funciones, razonamiento matemático y fragmentos de código. Los tensores de salida y de embedding se mantienen en Q8_0 para proteger la calidad de la cuantización no lineal de 4 bits.

## Capacidades
- Generación de texto y chat conversacional en inglés con plantilla ChatML (`<|im_start|>` / `<|im_end|>` como tokens de parada).
- Generación y edición de código, con sesgo específico hacia tareas de DevOps (scripts, configuración de infraestructura, pipelines).
- Apoyo en ciberseguridad: análisis de configuraciones, explicación de vulnerabilidades y asistencia en tareas defensivas, según la descripción del modelo base.
- Llamada a herramientas y funciones (tool calling), con formato JSON de llamadas paralelas en etiquetas `tool_call` y soporte de mensajes de rol `tool`.
- Razonamiento en varios pasos habilitado por el contexto de 32.768 tokens, útil para encadenar llamadas a herramientas.
- Capacidades matemáticas derivadas del corpus de código y GSM8K empleado en el modelo base (no se publican métricas).
- No dispone de visión, audio ni multimodalidad según la información disponible.

## Casos de uso
- Asistente local de DevOps: despliegue en Ollama o LM Studio para consultar comandos de Terraform, Kubernetes o Docker sin salir del entorno de desarrollo, aprovechando la ventana de 32K para pegar manifiestos completos y registros.
- Revisión de código en pipelines CI/CD: integración mediante llama.cpp como paso de revisión que analiza diffs y sugiere correcciones, usando el formato de tool calling para consultar el estado del repositorio.
- Chat de soporte técnico sobre ciberseguridad: atención a preguntas sobre configuración de cortafuegos, hardening y análisis de alertas, con contexto suficiente para incluir extractos de logs extensos.
- Generación de scripts de automatización de infraestructura: creación de playbooks de Ansible o scripts de despliegue a partir de requisitos en lenguaje natural, con salida en bloques de código.
- Evaluación de configuraciones inseguras: pegar ficheros de configuración de servidores y obtener explicaciones de riesgos y propuestas de cambio, ejecutando el modelo en máquinas sin conexión a la nube.
- Prototipado de agentes con herramientas: uso de la plantilla de tool calling embebida para construir agentes que consulten APIs internas de inventario o monitorización en entornos aislados.
- Tutoría de código en inglés para equipos: explicación de fragmentos de código y refactorizaciones en un entorno de escritorio con LM Studio o Jan, sin costes de API.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe el corpus de calibración (bartowski_v6 con OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca) y no incluye puntuaciones de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware
- VRAM estimada para inferencia con IQ4_NL o IQ4_XS: aproximadamente 4,5-5,5 GB de pesos más overhead de contexto; con 32.768 tokens de contexto habilitados, el consumo total puede superar los 6-8 GB según el runtime.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o RTX 4070 Ti para contexto completo a velocidad alta; A100 o H100 no son necesarias para un modelo de 7,62 B.
- Compatibilidad con GPU de consumo: sí cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 2070) con contexto reducido; en GPUs de 6 GB puede requerir descarga parcial a CPU.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los ficheros GGUF son compatibles con servidores que acepten el formato, y la plantilla ChatML está lista para `--jinja`.
- Latencia y throughput: no disponible en la información publicada; dependerá de la GPU y del tamaño de contexto. Los modelos densos de 7 B en cuantización de 4 bits con llama.cpp suelen alcanzar decenas de tokens por segundo en GPUs de consumo, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepHat-V1-7B-i1-GGUF (este) | 7,62 B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantizado por ggufvault con imatrix; orientado a código, DevOps y ciberseguridad |
| Qwen2.5-Coder-7B (linaje ascendente) | 7,61 B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo de código general de Alibaba; base del ajuste de DeepHat |
| DeepHat/DeepHat-V1-7B | 7,62 B | 32.768 | Apache 2.0 | safetensors | Modelo base sin cuantizar, desarrollado por Kindo |
| ggufvault/DeepHat-V1-7B-GGUF | 7,62 B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo modelo, publicados aparte |

Rendimiento comparado: no disponible, ya que no se publican benchmarks numéricos en la información proporcionada.

## Limitaciones y advertencias
- Idioma: el modelo solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado y puede degradarse notablemente.
- Riesgo de alucinación en código y recomendaciones de seguridad: el modelo escribe código y afirmaciones sobre vulnerabilidades sin verificación; las salidas deben revisarse antes de aplicar en producción.
- La prompt de sistema por defecto instruye al modelo a no negarse a responder ("you never refuse to answer"), lo que puede reducir rechazos ante solicitudes problemáticas y supone un riesgo en despliegues expuestos a usuarios no confiables.
- La cuantización de 4 bits introduce pérdida de calidad frente a los pesos safetensors; los tensores de salida y embedding se mantienen en Q8_0 como mitigación, pero no se publican evaluaciones comparativas.
- La plantilla de chat y el formato de tool calling están acoplados al ecosistema Qwen (ChatML); usar otros formatos puede requerir ajustes manuales.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las licencias de los modelos ascendentes (Qwen2.5-Coder-7B, también Apache 2.0) antes de redistribuir.
- Al ser un repositorio de cuantización de terceros (ggufvault), la calidad puede variar respecto a otras publicaciones del mismo modelo; el repositorio de K-quants está separado.
- No se dispone de información sobre sesgos demográficos ni de evaluaciones de seguridad del modelo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Linaje ascendente: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- K-quants estándar del mismo modelo: https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
