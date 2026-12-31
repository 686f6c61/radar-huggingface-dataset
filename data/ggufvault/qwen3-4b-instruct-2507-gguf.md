# ggufvault/Qwen3-4B-Instruct-2507-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507, publicado por ggufvault bajo licencia Apache 2.0. Se trata de la conversión a formato GGML cuantizado en variantes estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo base Qwen/Qwen3-4B-Instruct-2507, realizada con llama.cpp. El objetivo es facilitar el despliegue local en entornos de consumo mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal de 4,02 mil millones de parámetros con arquitectura Qwen3ForCausalLM, ventana de contexto máxima de 262.144 tokens y plantilla de chat ChatML con soporte de tool calling mediante etiquetas XML `tool_call`. La cuantización permite ejecutar un modelo de 4B con contexto muy largo en GPU de consumo, lo que resulta relevante para aplicaciones de agentes, generación de código y razonamiento matemático sin depender de APIs externas.

La ficha refleja únicamente los datos publicados en el repositorio y en la model card; los detalles de entrenamiento del modelo base no están presentes en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parámetros totales | 4.022.468.096 (4,02 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estático); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 sigue la arquitectura Qwen3ForCausalLM, un transformer causal de 4,02 B de parámetros con una ventana de contexto máxima de 262.144 tokens. La plantilla de chat es ChatML, copiada del modelo base, y la configuración de generación por defecto del modelo fuente especifica `temperature=0.7`, `top_p=0.8` y `top_k=20`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`, y la plantilla Jinja2 embebida soporta el mecanismo de herramientas con bloques XML `tools` y `tool_call`, listo para `--jinja` en llama.cpp.

La cuantización se realizó mediante conversión K-Quant estática con llama.cpp. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, Chat + Tool + Code + CoT), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon los parámetros `--chunks 40` y `--chunk 512`, lo que supone unos 20.480 tokens de calibración. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición detallada del corpus ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multi-turno con plantilla ChatML.
- Tool calling y function calling mediante etiquetas XML `tool_call`, con esquema de herramientas en JSON.
- Soporte de agentes y razonamiento multi-paso, habilitado por la ventana de contexto de 262.144 tokens.
- Capacidad de matemáticas y chain-of-thought, evidenciada por la inclusión de GSM8K en el corpus de calibración.
- Generación de código, con datos de instrucciones de Python en la calibración.
- Multilingüe: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información del repositorio GGUF; no se documenta en esta cuantización.
- Capacidades de visión o audio: no disponibles.
- Compatibilidad de endpoints declarada en los tags del repositorio (`endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con un contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentación de producto en la misma ventana sin truncamientos agresivos.
- Asistentes de código locales: la cuantización Q4_K_M o Q5_K_M permite ejecutar un modelo de 4B en GPU de consumo para autocompletado y generación de funciones Python, con la ventaja de no enviar código a servicios externos.
- Agentes con tool calling: la plantilla incluye bloques XML `tools` y `tool_call`, lo que facilita integrar el modelo en frameworks de agentes que necesiten llamar a APIs, consultar bases de datos o ejecutar funciones.
- Razonamiento matemático en local: el modelo base está alineado con datos de GSM8K y el formato de cadena de pensamiento permite resolver problemas aritméticos paso a paso en entornos sin conexión.
- Sistemas de documentación y RAG: con 262K tokens de contexto se pueden incorporar manuales extensos o múltiples documentos recuperados en un único prompt, reduciendo la necesidad de pipelines de resumen previo.
- Despliegue en estaciones de trabajo con Ollama o LM Studio: el formato GGUF y las variantes K-Quant permiten arrancar el modelo con un solo comando, por lo que es adecuado para prototipado rápido y demostraciones a usuarios finales.
- Evaluación de cuantizaciones: el repositorio incluye la configuración de calibración y los parámetros de muestreo, lo que permite reproducir comparativas de calidad entre Q8_0, Q6_K, Q5_K_M y Q4_K_M en tareas de chat, código y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye el tag `eval-results` y documenta el corpus de calibración, pero no presenta tablas con métricas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en el repositorio; el tamaño total del repo es de 13,3 GB, que agrupa todas las variantes. Como referencia, un modelo de 4,02 B en Q4_K_M ocupa del orden de 2,5 GB de pesos, en Q8_0 del orden de 4,3 GB, más la memoria de contexto según la longitud de secuencia.
- GPU recomendadas: no disponibles en la información. Por tamaño del modelo, es apto para GPU de consumo con suficiente VRAM para los pesos y el KV cache; el contexto de 262.144 tokens implica un KV cache grande si se usa la ventana completa.
- Cabe en GPU de consumo: no se confirma en la información disponible; con cuantizaciones Q4_K_M y contextos moderados suele ser viable en GPU de consumo, pero el repositorio no publica requisitos específicos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Instruct-2507-GGUF | 4,02 B | 262.144 | Apache 2.0 | GGUF | Hugging Face (2.879 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | 262.144 | Apache 2.0 | safetensors | Hugging Face |
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF | 4,02 B | 262.144 | Apache 2.0 | GGUF (iQuants) | Hugging Face |

La comparativa de rendimiento con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información del repositorio.
- Riesgo de alucinación: inherente a los modelos de 4B; no se documenta una evaluación específica en esta cuantización.
- Idiomas soportados: no disponibles; no se puede confirmar el alcance multilingüe desde la información del repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de mantener el aviso de copyright y la licencia.
- La cuantización introduce pérdida de precisión frente al modelo base; no se publican métricas que cuantifiquen esa degradación.
- El contexto máximo de 262.144 tokens no implica calidad uniforme en toda la ventana; no hay datos de rendimiento para secuencias largas.
- La plantilla de chat requiere `--jinja` en llama.cpp para el manejo correcto de herramientas; sin ella, el formato de `tool_call` puede no procesarse.
- El repositorio tiene 0 likes y 2.879 descargas; es una cuantización comunitaria, no oficial de Qwen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizaciones iMatrix iQuants: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
