# ggufvault/granite-4.1-3b-GGUF

## Resumen

`granite-4.1-3b-GGUF` es una redistribución en formato GGUF del modelo `ibm-granite/granite-4.1-3b` de IBM, preparada por el usuario `ggufvault` para su uso con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo base es un transformer causal de aproximadamente 3,40 mil millones de parámetros con una ventana de contexto máxima de 131.072 tokens, orientado a generación de texto y conversaciones multi-turno.

La relevancia de esta variante radica en que permite ejecutar un modelo de 3B con contexto de 128K en hardware de consumo mediante cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), sin necesidad de GPUs de centro de datos. El repositorio incluye la plantilla Jinja2 de chat del modelo base, con soporte explícito para llamadas a herramientas y uso de documentos proporcionados, lo que facilita su integración en flujos agenticos y de recuperación aumentada.

El modelo se publica bajo licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones específicas de atribución más allá de las habituales de la licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (`GraniteForCausalLM`) |
| Parámetros totales | 3.402.836.480 (3,40B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estática); además existe una serie iQuant separada del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `GraniteForCausalLM`, un transformer causal estándar de decodificación autorregresiva con 3,40B de parámetros densos. La longitud máxima de contexto declarada es de 131.072 tokens, lo que corresponde a 128K. La plantilla de chat embebida en los ficheros GGUF contempla dos mecanismos de extensión del prompt: inserción de herramientas (`<tools>...<tools>`) con instrucciones para emitir llamadas en formato JSON dentro de etiquetas `tool_call`, e inserción de documentos (`<documents>...<documents>`) con instrucción de responder estrictamente según las fuentes.

Los datos de entrenamiento del modelo base (número de tokens, composición exacta del corpus, ajuste con RLHF o DPO) no están disponibles en la información proporcionada. La información disponible únicamente detalla el proceso de cuantización: la calibración utilizó el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid", combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de equilibrar chat multi-turno, tool calling, razonamiento matemático con cadena de pensamiento y fragmentos de código.

## Capacidades

- Generación de texto y conversaciones multi-turno mediante plantilla Jinja2 embebida (`--jinja`).
- Soporte de tool calling o function calling: el modelo emite llamadas en JSON y las envuelve en etiquetas `tool_call`, según la plantilla del autor.
- Soporte de flujos agenticos multi-paso, dado el esquema de herramientas y la ventana de 128K.
- Uso de documentos como contexto (RAG ligero): la plantilla instruye a responder estrictamente conforme a las fuentes aportadas en etiquetas `documents`.
- Capacidades de código y matemáticas, inferidas del corpus de calibración empleado para la cuantización (`python_code_instructions_18k_alpaca` y `gsm8k`), aunque no se dispone de benchmarks que las cuantifiquen.
- Razonamiento con cadena de pensamiento (CoT), también inferido del corpus de calibración.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada sobre máquinas modestas: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener el historial completo de una sesión y las políticas de la empresa en el mismo prompt sin recortes agresivos, y ejecutarse localmente con Q4_K_M.
- Asistente con acceso a herramientas en local: gracias al formato de tool calling en etiquetas `tool_call`, puede integrarse como motor de un agente que consulte APIs internas, bases de datos o servicios web mediante functools definidas en el sistema.
- RAG sobre documentación interna: la plantilla admite documentos explícitos en etiquetas `documents`, con instrucción de no responder si la información no está en las fuentes, lo que reduce el coste de ingeniería de prompt al aportar documentos directamente.
- Generación asistida de código en entornos aislados: para desarrolladores que necesitan un modelo local sin fuga de código a servicios externos, el modelo se puede servir con Ollama o llama.cpp y usarse como autocompletado o asistente puntual de scripts.
- Análisis de documentos largos en local: con 128K tokens de ventana, es posible resumir informes, contratos o especificaciones técnicas completas sin dividirlas en fragmentos, usando Q8_0 o Q6_K en GPU con 12-16 GB de VRAM.
- Prototipado de agentes en equipos de I+D: la cuantización Q4_K_M permite desplegar en portátiles y workstations con GPU de consumo para pruebas de prompts, evaluación de tool calling y benchmarking cualitativo antes de escalar a modelos mayores.
- Educación y experimentación offline: al ejecutarse en aplicaciones como Jan o LM Studio con interfaz gráfica, sirve para demostraciones docentes y talleres sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La etiqueta `eval-results` aparece en los metadatos del repositorio y la model card menciona el corpus de calibración, pero no incluye cifras de evaluación (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia, según cuantización y longitud de contexto:
  - Q8_0: aproximadamente 3,6-4 GB para los pesos; con KV cache a 128K el consumo puede superar los 8-12 GB.
  - Q6_K: aproximadamente 2,9-3,2 GB de pesos.
  - Q5_K_M: aproximadamente 2,5-2,8 GB de pesos.
  - Q4_K_M: aproximadamente 2,2-2,5 GB de pesos.
- GPU recomendadas: para uso general con contexto largo, GPUs profesionales como A100 40/80 GB, H100 o L40S; para desarrollo, RTX 4090 o RTX 3090 (24 GB) permiten Q8_0 con contexto amplio.
- GPU de consumo: Q4_K_M y Q5_K_M caben en GPUs de 6-8 GB (RTX 3060, RTX 4060, Apple Silicon M1/M2 con 8 GB unificados); Q6_K y Q8_0 encajan cómodamente en 12-16 GB (RTX 4070 Ti, RTX 4080, Apple M2 Pro/M3 Pro).
- Opciones de despliegue: llama.cpp (directo con ficheros GGUF), Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.1-3b (base IBM) | 3,40B | 128K | Apache 2.0 | Hugging Face, `ibm-granite/granite-4.1-3b` |
| granite-4.1-3b-GGUF (esta ficha) | 3,40B | 128K | Apache 2.0 | Hugging Face, `ggufvault/granite-4.1-3b-GGUF` |
| granite-4.1-3b-i1-GGUF (iQuants del mismo autor) | 3,40B | 128K | Apache 2.0 | Hugging Face, `ggufvault/granite-4.1-3b-i1-GGUF` |

No se dispone de datos de benchmarks del modelo base en la información proporcionada, por lo que no es posible comparar rendimiento numérico con alternativas de la misma categoría (Llama 3.2 3B, Qwen 2.5 3B, Gemma 3 4B, entre otros) sin recurrir a fuentes externas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles (la model card no documenta sesgos específicos del modelo base ni de la versión cuantizada).
- Riesgo de alucinación: no se han publicado evaluaciones; como modelo de 3B, cabe esperar mayor propensión a alucinar en tareas factuales y de razonamiento complejo que modelos mayores.
- Contexto e idiomas: aunque el contexto es de 128K, el rendimiento en longitudes muy grandes depende del backend y del KV cache; los idiomas soportados no están declarados explícitamente, solo la etiqueta genérica `language`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con las obligaciones estándar de atribución y aviso de licencia; revisar los términos del modelo base de IBM por si hubiera condiciones adicionales no reflejadas en este repositorio.
- Caveat de cuantización: los resultados de cuantizaciones Q4_K_M y Q5_K_M pueden degradar tareas de tool calling o razonamiento respecto al modelo en precisión completa; conviene validar en el caso de uso concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: conviene auditar el hash y la integridad de los ficheros GGUF antes de desplegarlo en producción, dado que la cuantización la ha realizado un tercero, no IBM.
- La plantilla de chat depende de `--jinja` en llama.cpp y backends compatibles; sin ella, las etiquetas de tool calling y de documentos no se generan correctamente.
- La salida debe detenerse con el token EOS `<|end_of_text|>`; el backend debe configurarlo para evitar generaciones descontroladas.

## Enlaces

- Repositorio GGUF quantizado: https://huggingface.co/ggufvault/granite-4.1-3b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Serie iQuant separada del autor: https://huggingface.co/ggufvault/granite-4.1-3b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
