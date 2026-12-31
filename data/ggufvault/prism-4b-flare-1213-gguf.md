# ggufvault/Prism-4B-Flare-1213-GGUF

## Resumen

Prism-4B-Flare-1213-GGUF es la versión cuantizada en formato GGUF del modelo Prism-4B-Flare-1213, un modelo de lenguaje de 4.022 millones de parámetros (~4,02 B) derivado de la línea Qwen3-4B-Instruct-2507 y afinado por el usuario saurabh4269. La cuantización la publica ggufvault mediante conversión estática K-Quant con llama.cpp, ofreciendo los niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto máxima de 262.144 tokens (256K) y una plantilla de chat ChatML, con soporte explícito de tool calling y orientación a extracción de información en JSON. Su relevancia radica en que permite desplegar un modelo de 4B con contexto muy largo en hardware de consumo, manteniendo licencia Apache 2.0 y compatibilidad con los principales runtimes locales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parámetros totales | 4.022.468.096 (~4,02 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (conversión estática K-Quant mediante llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Qwen3 (Qwen3ForCausalLM), con 4,02 B de parámetros y ventana de contexto de 262.144 tokens. La plantilla de chat es ChatML, copiada del modelo base saurabh4269/Prism-4B-Flare-1213, con 33.920 caracteres y compatible con `--jinja`. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`. Los valores por defecto de muestreo en `generation_config.json` son `temperature=0.0`, `top_p=1.0` y `top_k=-1`.

La cuantización se realizó con llama.cpp usando el corpus de calibración `bartowski_v6` (GGUFVault v6 Hybrid, combinación de chat, tool calling, código y CoT). La composición del dataset de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parámetros de paso empleados fueron `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). No se dispone de información sobre el entrenamiento del modelo base original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Extracción de información estructurada en JSON, con orientación explícita a esquemas compactos y normalización de fechas e identificadores.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Razonamiento de cadena de pensamiento (CoT) en tareas matemáticas, según la composición del corpus de calibración.
- Generación de código, apoyada por el dataset `python_code_instructions_18k_alpaca` en la calibración.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos.
- Compatibilidad con endpoints compatibles con la API de OpenAI (`endpoints_compatible`).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Extracción de datos estructurados de facturas y documentos: el modelo está orientado a devolver un único valor JSON compacto con esquema fijo, normalizando fechas a YYYY-MM-DD y números sin separadores, lo que encaja en pipelines de procesamiento documental.
- Atención al cliente automatizada: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historial extenso y contexto de cliente sin truncar.
- Agentes con tool calling: los bloques `<tool_call>` con argumentos JSON permiten integrar el modelo en orquestadores de agentes que invocan APIs externas.
- Procesamiento de contratos o informes largos: el contexto de 256K tokens permite analizar documentos completos en una sola pasada sin fragmentación.
- Generación de código asistida en local: su tamaño de 4B y las cuantizaciones Q4_K_M/Q5_K_M permiten ejecutarlo en portátiles con GPU de consumo para autocompletado y revisión de código.
- Clasificación y enriquecimiento de datos en lote: la temperatura por defecto de 0.0 favorece salidas deterministas, útil para tareas de etiquetado reproducible.
- Despliegue en entornos sin conexión: al distribuirse en GGUF y ejecutarse en llama.cpp/Ollama/LM Studio, es adecuado para escenarios air-gapped con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia orientativa para un modelo de 4,02 B, Q8_0 ronda los 4,3-4,5 GB, Q6_K en torno a 3,4-3,6 GB, Q5_K_M cerca de 3,0 GB y Q4_K_M aproximadamente 2,5-2,8 GB (estimaciones basadas en el tamaño de parámetros, no publicadas en la ficha).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por el tamaño de las cuantizaciones, cabe previsiblemente en GPUs con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) usando Q4_K_M o Q5_K_M; no confirmado en la ficha.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (etiqueta `vllm` en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prism-4B-Flare-1213-GGUF | 4,02 B | 262.144 tokens | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3-4B-Instruct-2507 (línea upstream) | ~4 B | no disponible en la ficha | no disponible en la ficha | Hugging Face |
| saurabh4269/Prism-4B-Flare-1213 (modelo base) | 4,02 B | 262.144 tokens (heredado) | apache-2.0 | Hugging Face (pesos originales) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta evaluación específica; el uso con temperatura 0.0 reduce variabilidad pero no elimina alucinaciones.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe más allá del inglés implícito en los datasets de calibración.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base upstream (Qwen3-4B-Instruct-2507) si aplican.
- La plantilla Jinja embebida incluye lógica compleja específica para extracción de facturas; su comportamiento fuera de ese dominio no está documentado.
- Las cuantizaciones estáticas K-Quant pueden degradar ligeramente la calidad frente a los pesos originales; se recomienda validar en la tarea concreta.
- No se han publicado benchmarks que respalden el rendimiento del modelo afinado frente al base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-GGUF
- Modelo base: https://huggingface.co/saurabh4269/Prism-4B-Flare-1213
- Línea upstream Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/Prism-4B-Flare-1213-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
