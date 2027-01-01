# ggufvault/MiniCPM5-2B-i1-GGUF

## Resumen

MiniCPM5-2B-i1-GGUF es la versión cuantizada en formato GGUF del modelo openbmb/MiniCPM5-2B, publicada por ggufvault el 20 de diciembre de 2026. Se trata de un modelo de lenguaje de 2.516.756.480 parámetros (2,52 B) orientado a generación de texto, con una ventana de contexto de 131.072 tokens, plantilla de chat ChatML compatible con razonamiento de tipo "thinking" y soporte de tool calling. La arquitectura declarada en los metadatos es LlamaForCausalLM, dentro de la familia MiniCPM5 de OpenBMB, un modelo diseñado para despliegue on-device y edge-ai.

El problema que resuelve esta distribución concreta es el de ofrecer pesos ya cuantizados con la técnica iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) listos para ejecutarse localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de reconvertir el modelo base. El repositorio ocupa 4,8 GB y acumula 2.983 descargas en el momento de esta ficha. Es relevante ahora porque permite ejecutar un modelo de contexto largo y con function calling en hardware de consumo, algo hasta hace poco reservado a modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM |
| Parametros totales | 2.516.756.480 (2,52 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con protección de tensores de output/embedding en Q8_0); los K-Quants estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M están en un repo aparte |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decodificador-only de tipo LlamaForCausalLM, con 2,52 B de parámetros y plantilla de chat ChatML embebida como `tokenizer.chat_template` (5.434 caracteres, lista para `--jinja`). La model card del cuantizador indica que la plantilla es "Qwen / Thinking-Ready", es decir, que admite etiquetas think para modo razonamiento, aunque no detalla el mecanismo exacto.

Los datos de entrenamiento del modelo base provienen de los conjuntos de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code y UltraData-SFT-2605. La model card menciona ganancias de RL + OPD (on-policy distillation) mediante una gráfica del repositorio de OpenBMB, pero no ofrece el número de tokens de entrenamiento ni el detalle de las fases de preentrenamiento, SFT, RLHF o DPO. Por parte de la distribución cuantizada, la calibración y los benchmarks del cuantizador se generaron con el corpus bartowski_v6 (mezcla de chat, tool calling, código y CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 128K tokens.
- Razonamiento en modo "thinking" mediante la plantilla ChatML con etiquetas think.
- Soporte de tool calling / function calling mediante XML con etiquetas `<function ...>` y `<tool_response>`, y llamadas multipaso (el template Jinja maneja respuestas de herramientas encadenadas).
- Generación de código y matemáticas, ya que el modelo base se entrenó con UltraData-Code y UltraData-Math.
- Capacidades multilingües limitadas: inglés y chino.
- Orientado a despliegue local y on-device (etiquetas edge-ai y on-device).
- Compatible con servidores tipo OpenAI (marcado como endpoints_compatible).

## Casos de uso

- **Asistente local en escritorio**: ejecución en Ollama o LM Studio para un chatbot offline sin enviar datos a la nube; el contexto de 128K permite mantener conversaciones largas con documentos adjuntos.
- **Agente de automatización con herramientas**: integración en pipelines que requieren que el modelo decide y solicita acciones mediante function calling (por ejemplo, consultar APIs internas), con capacidad multipaso gestionada por la plantilla ChatML.
- **Atención al cliente en el borde**: despliegue en dispositivos de bajo consumo (edge-ai) con respuestas en inglés o chino, ideal para puestos con restricción de conectividad.
- **Asistente de programación en IDE de recursos limitados**: uso con la distribución IQ3_M (la más pequeña) para autocompletar y explicar fragmentos de código sin GPU de gran memoria.
- **Procesamiento de documentos largos**: resúmenes y extracción sobre textos de hasta 128K tokens mediante llama.cpp o servidores compatibles con OpenAI.
- **Prototipado de agentes de razonamiento**: uso del modo "thinking" (etiquetas think) para generar cadenas de razonamiento en pruebas de investigación antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la gráfica "MiniCPM5-2B RL + OPD Gains" de OpenBMB, pero no incluye cifras tabuladas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización; con IQ3_M y 2,52 B de parámetros se sitúa en el rango de ~1,5–2 GB de pesos (más KV-cache, que crece con el contexto), IQ4_XS en torno a 2 GB y IQ4_NL ligeramente por encima; no se dan cifras exactas en la información disponible.
- GPU recomendadas: no especificadas para este modelo; por tamaño cabría en GPUs de consumo.
- Compatibilidad con GPU de consumo: previsiblemente sí en modelos como RTX 3060/4060/4090 o superiores, dado el tamaño de 2,52 B; no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con OpenAI (marcado endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-2B-i1-GGUF (este) | 2,52 B | 131.072 tokens | apache-2.0 | 3.026 archivos, 2.983 descargas (información del hub) |
| MiniCPM5-2B (base) | 2,52 B | 131.072 tokens | apache-2.0 | openbmb/MiniCPM5-2B |
| MiniCPM5-2B-GGUF (K-Quants estándar) | 2,52 B | 131.072 tokens | apache-2.0 | ggufvault/MiniCPM5-2B-GGUF |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados: el autor declara únicamente inglés y chino; el rendimiento en castellano no está acreditado.
- Riesgo de alucinación inherente a modelos de 2,52 B: los modelos pequeños tienden a inventar datos en contexto largo.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base (openbmb/MiniCPM5-2B) y de los datasets de entrenamiento por si imponen condiciones adicionales.
- Las cifras de benchmark y de hardware no están publicadas en esta model card; cualquier decisión de producción debería validarse con pruebas propias.
- La cuantización IQ3_M degrada la precisión respecto a Q8_0/Q6_K; para aplicaciones sensibles se recomienda usar las cuantizaciones mayores del repo estándar.
- No se detalla el mecanismo de "thinking" (etiquetas think) ni su estabilidad con la plantilla ChatML; puede requerir pruebas para verificar que el modo razonamiento se activa correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- K-Quants estándar: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Proyecto MiniCPM en GitHub: https://github.com/OpenBMB/MiniCPM
- Gráfica RL + OPD: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/minicpm5_2b_rl_opd_score_gains.png
