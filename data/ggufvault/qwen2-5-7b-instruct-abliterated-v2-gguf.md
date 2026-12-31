# ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF

## Resumen
Qwen2.5-7B-Instruct-abliterated-v2-GGUF es un repositorio de archivos cuantizados en formato GGUF del modelo huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2, que a su vez deriva de Qwen/Qwen2.5-7B-Instruct de Alibaba Cloud. La variante "abliterated" es un ajuste experimental que elimina (o reduce mediante "abliteration", un método de edición de pesos) el criterio interno de rechazo del modelo base, orientado a casos de uso que requieren menor censura en las respuestas. La cuantización la ha realizado el usuario ggufvault con llama.cpp mediante conversión estática de quants K (Q8_0, Q6_K, Q5_K_M, Q4_K_M).

El modelo resuelve el problema de ejecutar un GPT de 7.62 mil millones de parámetros con ventana de contexto de 32 768 tokens en hardware de consumo (Ollama, llama.cpp, LM Studio, Jan, Open WebUI). La relevancia ahora radica en que permite inferencia local sin GPU de datacenter y con un formato listo para usar, aunque con las advertencias propias de una versión "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM) |
| Parametros totales | 7 615 616 512 (~7.62B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (quants estáticos K; los IQ* están en otro repositorio) |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también etiquetado transformers; librería llama.cpp) |
| Plantilla de chat | ChatML (con soporte `--jinja`, ~2 508 caracteres) |
| Tokens EOS/stop | `<|im_end|>`, `<|im_start|>` |
| Parámetros de muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.05 |
| Tamaño del repositorio | 25.5 GB |

## Arquitectura y entrenamiento
Se trata de un transformer decoder-only convencional de 7.62B parámetros (arquitectura Qwen2ForCausalLM) con ventana de contexto de 32 768 tokens y plantilla ChatML. Los pesos cuantizados se generaron con llama.cpp mediante conversión estática de quants K sobre el checkpoint base de huihui-ai. No se detallan en la información disponible los datos de preentrenamiento del modelo original (número de tokens ni composición del dataset) ni si hubo RLHF/DPO; solo se indica que el linaje es Qwen/Qwen2.5-7B-Instruct.

La innovación destacable del repositorio es el proceso de calibración usado para las cuantizaciones: corpus `bartowski_v6` con mezcla multi-dominio (chat, tool calling, código y cadena de razonamiento) compuesto por `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, ejecutado con `--chunks 40` y `--chunk 512` (~20 480 tokens de calibración). Esto busca preservar capacidad en código y matemáticas tras la cuantización, algo poco común en repositorios de terceros.

El ajuste "abliterated" del checkpoint base (huihui-ai) es una edición de pesos que reduce la alineación por seguridad; no se documentan aquí los detalles del método ni el conjunto de validación.

## Capacidades
- Generación de texto y conversación multi-turno en formato ChatML.
- Razonamiento y matemáticas de nivel moderado (calibrado con muestras de GSM8K).
- Generación y explicación de código (calibrado con instrucciones de código en Python).
- Tool / function calling mediante etiquetas XML `<tool_call>` y bloque `<tools>`, con plantilla Jinja lista para el parser de llama.cpp.
- Uso en agentes y razonamiento de varios pasos (cadena de pensamiento).
- Capacidades multilingües en chino, inglés, francés, español, portugués, alemán, italiano y ruso.
- Modo "uncensored"/"abliterated": respuestas con menor rechazo, orientado a contenido no filtrado.
- No se documentan capacidades de visión ni audio en la información disponible.
- Compatible con endpoints de API (etiqueta `endpoints_compatible`).

## Casos de uso
- Atención al cliente automatizada: gestión de conversaciones multi-turno con 32 768 tokens de contexto, suficiente para historiales extensos y base de conocimiento en el prompt.
- Generación de código en producción: soporte de tool calling y chat template con bloques de función, útil para integrarlo en pipelines de CI/CD y asistentes de código locales.
- Despliegue local en estaciones de trabajo: su cuantización Q4_K_M permite ejecutar el modelo en GPUs de consumo mediante Ollama o LM Studio sin conexión a la nube.
- Investigación sobre seguridad y alineación: disponer de una variante "abliterated" de Qwen2.5-7B-Instruct permite comparar comportamientos de rechazo frente al original.
- Asistentes de razonamiento matemático: las muestras de GSM8K en la calibración favorecen tareas de resolución de problemas paso a paso en entornos educativos o de prototipado.
- Aplicaciones multilingües: cobertura de ocho idiomas para soporte, traducción y resúmenes sin depender de un traductor externo.
- Prototipado de agentes con herramientas: se puede usar como cerebro de un agente que llama a APIs a través del formato `<tool_call>` y actúa sobre resultados.
- Evaluación de cuantizaciones: el repositorio permite comparar Q4_K_M frente a Q8_0 en el mismo modelo para medir trade-offs calidad/velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada de inferencia (7.62B parámetros, incluye cierta sobrecarga de contexto):
  - Q8_0: aproximadamente 8,5–9 GB.
  - Q6_K: aproximadamente 6,5–7 GB.
  - Q5_K_M: aproximadamente 5,5–6 GB.
  - Q4_K_M: aproximadamente 4,5–5 GB.
- GPU recomendadas: NVIDIA A100, H100, RTX 4090, RTX 3090 (24 GB holgados); RTX 4080/4070 Ti (16 GB) cómodos con Q4_K_M–Q6_K; RTX 3060 12 GB suficiente para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en tarjetas de 8–12 GB; también mediante descarga de pesos a CPU con llama.cpp.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; uso con endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-abliterated-v2 (original) | 7.62B | 32 768 | apache-2.0 | safetensors (transformers) | Alineado/censurado; versión no cuantizada, mayor huella de memoria |
| Qwen2.5-7B-Instruct (Qwen) | 7.61B | 32 768 | apache-2.0 | safetensors | Base oficial, con alineación de seguridad estándar |
| Llama-3.1-8B-Instruct | 8B | 131 072 | Llama 3.1 Community | safetensors/GGUF | Mayor contexto pero licencia más restrictiva |
| Gemma 2 9B Instruct | 9B | 8 192 | Gemma Terms | safetensors/GGUF | Contexto menor, uso comercial condicionado |

La comparación anterior es orientativa: los datos de rendimiento de benchmarks no están disponibles en la información suministrada, por lo que no se puede establecer una superioridad cuantitativa frente a estos modelos.

## Limitaciones y advertencias
- Al ser una variante "abliterated"/"uncensored", el modelo puede generar contenido sensible, sesgado o no apropiado para ciertos entornos; no se recomienda su uso en aplicaciones con requisitos de cumplimiento estrictos sin una capa de moderación adicional.
- Riesgo de alucinación inherente a modelos de 7B; la cuantización Q4_K_M puede incrementar ligeramente la pérdida de precisión frente a Q8_0.
- Ventana de contexto de 32 768 tokens: los prompts muy largos aumentan el coste de atención y el consumo de VRAM.
- Licencia apache-2.0 del checkpoint, pero la procedencia "abliterated" de un tercero (huihui-ai) y las modificaciones de pesos requieren revisar implicaciones legales/éticas antes de uso comercial.
- El modelo no está destinado (en principio) a tareas de visión ni audio.
- La información sobre datos de entrenamiento del modelo original no se detalla en la ficha del repositorio; conviene consultar la ficha de Qwen/Qwen2.5-7B-Instruct para conocer sesgos documentados.
- El tamaño del repositorio (25.5 GB) implica descargar varios archivos de cuantización; elegir un solo quant reduce el coste de almacenamiento.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de quants i1 (IQ*): https://huggingface.co/ggufvault/Qwen2.5-7B-Instruct-abliterated-v2-i1-GGUF
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
