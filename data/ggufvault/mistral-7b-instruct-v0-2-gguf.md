# ggufvault/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) del modelo Mistral-7B-Instruct-v0.2 original de Mistral AI, publicadas por el usuario ggufvault. El modelo base es un transformer decoder-only de 7.241.732.096 parámetros (7,24B) con una ventana de contexto de 32.768 tokens, pensado para generación de texto conversacional y ejecución local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo de 7B con contexto de 32K en hardware de consumo (GPU de 8-16 GB de VRAM o incluso CPU con cuantización Q4_K_M), sin depender de infraestructura en la nube. La cuantización se ha realizado con calibración híbrida (chat, tool calling, código y cadena de pensamiento) sobre el corpus `bartowski_v6`, lo que busca preservar calidad en múltiples dominios tras la compresión.

El repositorio ocupa 23,4 GB e incluye los ficheros GGUF de las cuatro cuantizaciones indicadas, además de la plantilla de chat Jinja2 embebida en el tokenizador para su uso con `--jinja` en llama.cpp. La licencia del modelo base es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 7.241.732.096 (7,24B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas); los iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) están en un repositorio separado |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también se referencia el modelo base en formato PyTorch/safetensors) |

## Arquitectura y entrenamiento

El modelo base es Mistral-7B-Instruct-v0.2, un transformer decoder-only denso de 7,24B parámetros con arquitectura MistralForCausalLM y ventana de contexto de 32.768 tokens. La versión Instruct ha sido ajustada para conversación siguiendo el formato de prompt de Mistral (`[INST] ... [/INST]`), con tokens de parada `[/INST]` y `</s>`. La información disponible no detalla el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO en el ajuste del modelo base.

Esta ficha corresponde específicamente a las cuantizaciones GGUF generadas con llama.cpp mediante K-Quants estáticas. El proceso de calibración empleó el corpus `bartowski_v6` (denominado GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, function/tool calling, razonamiento matemático y fragmentos de código. Los parámetros de calibración fueron `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibración. La plantilla de chat Jinja2 (9.320 caracteres) se ha copiado del modelo base y está embebida en el campo `tokenizer.chat_template` del GGUF, lista para `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat Mistral.
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K, orientado a problemas aritméticos).
- Generación de código (calibración con `python_code_instructions_18k_alpaca`).
- Soporte de tool calling / function calling mediante el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` documentado en la model card.
- Ventana de contexto de 32.768 tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible; el modelo base es exclusivamente de texto.

## Casos de uso

- Asistente conversacional local: desplegado con Ollama o LM Studio en un portátil con 8-16 GB de RAM/VRAM usando Q4_K_M o Q5_K_M, el modelo gestiona conversaciones multi-turno con la plantilla Mistral y hasta 32K tokens de contexto.
- Generación de código en editor local: integrado vía llama.cpp o extensiones tipo Continue/Open WebUI, el modelo completa fragmentos de código Python y otros lenguajes; la calibración con instrucciones de código ayuda a mantener calidad tras la cuantización.
- Automatización con tool calling: el formato `[AVAILABLE_TOOLS]`/`[TOOL_CALLS]` permite construir agentes que invocan funciones locales (consultas a bases de datos, APIs internas) sin salida a internet, útil en entornos con requisitos de privacidad.
- Análisis de documentos largos: con 32K tokens de contexto, se pueden resumir o extraer información de contratos, informes o transcripciones de hasta ~24.000 palabras en una sola pasada.
- Prototipado de chatbots de atención al cliente: para pruebas de concepto en las que no se quiere depender de APIs de pago, el modelo ofrece respuestas coherentes en castellano e inglés (siempre que el modelo base los soporte) con coste cero por token.
- Educación y tutoría matemática: la calibración con GSM8K favorece la resolución paso a paso de problemas aritméticos, útil en aplicaciones de apoyo al estudio offline.
- Evaluación comparativa de cuantizaciones: el repositorio incluye cuatro niveles (Q8_0 a Q4_K_M), lo que permite medir la degradación de calidad frente al modelo base en tareas concretas antes de elegir el nivel de compresión para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibración, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K, etc.) para las cuantizaciones publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 7,24B parámetros):
  - Q8_0: ~7,7 GB de pesos; ~9-10 GB de VRAM con overhead de contexto.
  - Q6_K: ~5,9 GB de pesos; ~7-8 GB de VRAM.
  - Q5_K_M: ~5,1 GB de pesos; ~6-7 GB de VRAM.
  - Q4_K_M: ~4,4 GB de pesos; ~5-6 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para servidores; RTX 4090, RTX 4080, RTX 3090 para estaciones de trabajo; RTX 4070/4060 Ti (16 GB) o RTX 3060 (12 GB) para uso en consumo.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con Q4_K_M; con Q8_0 se recomienda al menos 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es compatible con endpoints (etiqueta `endpoints_compatible`) y con la librería `transformers` para el modelo base.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF | Notas |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-GGUF (esta ficha) | 7,24B | 32.768 | Apache 2.0 | Sí (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantización con calibración híbrida bartowski_v6 |
| mistralai/Mistral-7B-Instruct-v0.2 (base) | 7,24B | 32.768 | Apache 2.0 | No (safetensors/PyTorch) | Modelo original; requiere cuantizar para uso local |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 | Apache 2.0 | Disponible en terceros | Añade soporte de tool calling nativo y tokenizador v3 |
| Llama 3.1 8B Instruct | 8B | 131.072 | Llama 3.1 Community License | Disponible en terceros | Contexto mucho mayor; licencia con restricciones comerciales |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al tratarse de un modelo base de 7B entrenado con datos web, es esperable sesgo de género, origen y sesgo cultural occidental, pero no hay datos concretos en esta ficha.
- Riesgo de alucinación: presente, como en cualquier LLM de 7B; la cuantización Q4_K_M puede incrementar ligeramente la tasa de errores frente a Q8_0.
- Limitaciones de contexto e idioma: el contexto es de 32.768 tokens, pero no hay información sobre idiomas soportados ni evaluación multilingüe en este repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y la referencia al modelo base `mistralai/Mistral-7B-Instruct-v0.2`.
- Caveats para producción: las cuantizaciones K-Quants estáticas pueden degradar tareas sensibles (matemáticas complejas, código de baja frecuencia) más que las iQuants; se recomienda validar con un conjunto propio antes de desplegar. El repositorio ocupa 23,4 GB, por lo que conviene descargar solo el fichero de la cuantización deseada. La plantilla de chat debe usarse con `--jinja` en llama.cpp para respetar el formato Mistral y el soporte de tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio de iQuants: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración Bartowski: https://huggingface.co/datasets/bartowski/calibration_datav5
- OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Python code instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
