# ggufvault/DeepHat-V1-7B-i1-GGUF

## Resumen
DeepHat-V1-7B-i1-GGUF es la edición cuantizada en formato GGUF del modelo DeepHat-V1-7B, publicada por ggufvault. Se trata de un derivado de la familia Qwen2.5-Coder-7B (arquitectura Qwen2ForCausalLM, 7,62 mil millones de parámetros) afinado por Kindo para tareas de ciberseguridad, DevOps y programación, y orientado a despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Esta edición concreta emplea cuantizaciones no lineales del tipo IQ (IQ4_NL e IQ4_XS) generadas con iMatrix, una técnica de calibración que calcula matrices de importancia por tensor para reducir el impacto de la cuantización. Los archivos incorporan protección con Q8_0 en las capas de salida y de embeddings, y conservan la plantilla de chat ChatML original con soporte de tool calling.

El modelo resulta relevante porque ofrece una ventana de contexto de 32.768 tokens en apenas unos gigabytes de pesos cuantizados, lo que permite ejecutarlo en GPU de consumo y portátiles para asistentes de código y automatismos de seguridad sin depender de servicios en la nube. La ficha del repositorio registra 2.256 descargas y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal, familia Qwen2) |
| Parametros totales | 7.615.616.512 (7,62B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix, protección Q8_0 en tensores de salida y embeddings) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Plantilla de chat | ChatML (copiada de DeepHat/DeepHat-V1-7B, compatible con --jinja) |
| Tokens de parada | etiquetas im_end e im_start |
| Modelo base | DeepHat/DeepHat-V1-7B (linaje: Qwen/Qwen2.5-Coder-7B) |
| Perfil de cuantizacion | sota_protect, corpus de referencia bartowski_v6 |
| Tamano del repositorio | 9,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de 7,62B parámetros con la arquitectura Qwen2ForCausalLM, heredada de Qwen2.5-Coder-7B. El proceso aquí documentado corresponde exclusivamente a la cuantización y no a un reentrenamiento: ggufvault toma los pesos del checkpoint DeepHat/DeepHat-V1-7B y los convierte a GGUF con llama.cpp aplicando cuantizaciones IQ de 4 bits con matrices de importancia (iMatrix), que ponderan cada tensor según su contribución a la pérdida durante la calibración. La protección con Q8_0 en los tensores de salida y de embeddings preserva la calidad de la cabeza de predicción y de la tabla de tokens, los dos puntos más sensibles en cuantizaciones agresivas.

La calibración se realizó con el corpus bartowski_v6 (GGUFVault v6 Hybrid, combinación de chat, tool calling, código y cadena de razonamiento), cuya composición declarada incluye el archivo calibration_datav5 de Bartowski, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Respecto al entrenamiento original del modelo base no se proporciona información en esta ficha: no se detallan número de tokens, composición del dataset, ni si hubo RLHF, DPO o SFT. La plantilla Jinja incrustada indica que el modelo se entrenó con datos hasta febrero de 2025 y que está especializado en tareas de DevOps y ciberseguridad.

## Capacidades
- Generación de texto conversacional en inglés con plantilla ChatML.
- Generación de código en el dominio de programación general, con énfasis declarado en ciberseguridad y DevOps.
- Razonamiento matemático y de cadena de pensamiento (la calibración incluye GSM8K).
- Tool calling / function calling: la plantilla implementa un formato de llamadas en un array JSON dentro de etiquetas tool_call, con soporte de llamadas paralelas.
- Uso como agente en flujos de varios pasos, con gestión de mensajes de rol tool para reintroducir resultados de herramientas.
- Contexto largo de hasta 32.768 tokens, apto para repositorios de código y registros extensos.
- Compatibilidad con entornos de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Idioma: únicamente inglés según los metadatos; no se declara soporte multilingüe.

## Casos de uso
- Asistente de ciberseguridad en local: el modelo recibe registros, salidas de escáneres o fragmentos de configuración y propone análisis y mitigaciones, sin salida de datos a la nube. Su ventana de 32.768 tokens permite procesar informes y logs completos en una sola llamada.
- Revisión de código en pipelines de CI: los archivos IQ4 caben en una GPU de consumo, lo que permite un paso de revisión estática asistida que analiza diffs y detecta patrones inseguros antes del merge.
- Automatización DevOps: generación de Dockerfiles, manifiestos de Kubernetes o scripts de despliegue, y soporte de tool calling para invocar utilidades de línea de comandos en flujos gestionados por el orquestador.
- Centro de operaciones con interfaz tipo chat: despliegue en Open WebUI o LM Studio para consultar runbooks y procedimientos con memoria de conversación a largo plazo.
- Tutoría técnica de programación: explicaciones de algoritmos y corrección de código en inglés, con la opción de razonamiento paso a paso para problemas de algebra o diagnósticos complejos.
- Prototipado de agentes: la plantilla JSON con llamadas paralelas permite construir agentes que consulten varias herramientas en una misma iteración, útil para pruebas de flujos antes de pasar a modelos mayores.
- Inferencia offline en portátil: la cuantización IQ4_XS reduce el peso a pocos gigabytes, por lo que se puede trabajar sin conexión en una máquina de 8-16 GB de RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe el corpus de calibración y no aporta puntuaciones de MMLU, HumanEval, GSM8K ni de pruebas comparativas.

## Requisitos de hardware
- VRAM estimada para IQ4_XS: del orden de 4,5-5 GB de pesos, más la caché KV; con 32.768 tokens de contexto la caché puede añadir entre 2 y 4 GB según la configuración de cuantización de la caché.
- VRAM estimada para IQ4_NL: ligeramente superior, en torno a 5-5,5 GB de pesos.
- El repositorio completo ocupa 9,6 GB, por lo que conviene descargar únicamente el archivo de la cuantización elegida.
- GPU recomendadas para servidor: A100, H100, L40S o A10G, que ofrecen margen para contexto completo y varias sesiones concurrentes.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 4070 Ti y en tarjetas de 8 GB como RTX 3060 Ti o RTX 4060 si se reduce el contexto o se cuantiza la caché KV.
- Despliegue: llama.cpp (llama-server), Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; los archivos IQ requieren una versión de llama.cpp relativamente reciente que soporte iMatrix y los tipos IQ4.
- Latencia y throughput: no disponibles en la información proporcionada. Con cuantización de 4 bits y un modelo denso de 7,6B, en GPUs de gama alta se espera una generación notablemente por encima de la lectura humana, pero no se publican cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| DeepHat-V1-7B-i1-GGUF (este) | 7,62B | 32.768 | GGUF IQ4, llama.cpp/Ollama | Apache 2.0 | Edición iMatrix con protección Q8_0 en salida y embeddings |
| DeepHat-V1-7B-GGUF (ggufvault) | 7,62B | 32.768 | GGUF K-quants (Q4_K_M, Q5_K_M, Q6_K, Q8_0) | Apache 2.0 | Mismo modelo base con cuantizaciones estáticas clásicas; suele ser más compatible con runtimes antiguos |
| DeepHat/DeepHat-V1-7B | 7,62B | 32.768 | safetensors / transformers | Apache 2.0 | Modelo original sin cuantizar; requiere GPU con más memoria |
| Qwen/Qwen2.5-Coder-7B | 7,62B | 32.768 | safetensors y GGUF de terceros | Apache 2.0 | Modelo de código general del que desciende; sin el ajuste en ciberseguridad y DevOps de Kindo |
| DeepHat/DeepHat-V1-7B (variante estática ggufvault) | 7,62B | 32.768 | GGUF K-quants | Apache 2.0 | Alternativa con menor presión sobre la compatibilidad del runtime frente a los tipos IQ |

Los datos de rendimiento comparativo entre estas variantes no están disponibles; la elección entre IQ y K-quants depende del equilibrio entre memoria y compatibilidad del runtime.

## Limitaciones y advertencias
- Sesgos: no se documentan evaluaciones de sesgo. Al ser un modelo entrenado principalmente en inglés y centrado en código, puede presentar sesgos hacia patrones de programación occidentales y vocabulario técnico anglosajón.
- Riesgo de alucinación: como todo modelo generativo de su tamaño, puede inventar APIs, comandos o referencias de seguridad; en dominios de ciberseguridad se recomienda validación humana antes de aplicar recomendaciones.
- Idioma: el soporte se limita al inglés según los metadatos; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Contexto: aunque la ventana declarada es de 32.768 tokens, no se publican pruebas de degradación con longitudes cercanas al límite.
- Licencia: Apache 2.0 permite uso comercial sin royalties, pero conviene conservar los avisos de licencia y de atribución del modelo base y del linaje Qwen.
- Compatibilidad: los tipos IQ requieren versiones recientes de llama.cpp u Ollama; en runtimes antiguos puede fallar la carga. Para esos casos se recomienda la edición K-quant de ggufvault.
- Plantilla: el formato de tool calling esperado es un array JSON con etiquetas tool_call; si el orquestador no respeta ese formato, los resultados pueden ser incorrectos.
- Ajuste del modelo base: la model card describe un asistente que "nunca se niega a responder"; esto puede traducirse en respuestas a peticiones sensibles sin las cautelas habituales, por lo que se recomienda añadir salvaguardas propias en producción.
- Fecha de conocimiento: el entrenamiento declarado llega hasta febrero de 2025, por lo que el modelo puede desconocer cambios posteriores en APIs y herramientas.

## Enlaces
- Repositorio de la cuantización: https://huggingface.co/ggufvault/DeepHat-V1-7B-i1-GGUF
- Edición con cuantizaciones K-quant: https://huggingface.co/ggufvault/DeepHat-V1-7B-GGUF
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
- Linaje Qwen2.5-Coder: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Perfil del cuantizador en Hugging Face: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
