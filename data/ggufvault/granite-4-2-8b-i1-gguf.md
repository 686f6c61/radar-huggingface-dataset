# ggufvault/granite-4.2-8b-i1-GGUF

## Resumen

Granite-4.2-8b-i1-GGUF es una version cuantizada en formato GGUF del modelo ibm-granite/granite-4.2-8b, publicada por el usuario ggufvault el 20 de diciembre de 2026. El modelo base, desarrollado por IBM, es un transformer causal de 8,79 mil millones de parametros con arquitectura GraniteForCausalLM, ventana de contexto de 131.072 tokens y licencia Apache 2.0. Esta variante emplea cuantizacion no lineal IQ (IQ4_NL e IQ4_XS) generada con llama.cpp y protegida con tensores de salida/embedding en Q8_0, pensada para despliegue local.

El modelo cubre generacion de texto conversacional, razonamiento con etiquetas think, tool calling y soporte multilingue en ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo). Su relevancia ahora reside en que permite ejecutar un modelo de 8,8 B con contexto de 128K en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI, algo inusual para modelos de esta ventana de contexto.

La ficha se centra en los datos disponibles en la model card y los metadatos del Hub: no se publican resultados de benchmarks numericos en la informacion proporcionada, por lo que la evaluacion de rendimiento se limita a especificaciones y consideraciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 8.791.592.960 (8,79 B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizacion no lineal con proteccion de tensores Q8_0); la variante estandar K-Quants Q8_0, Q6_K, Q5_K_M y Q4_K_M se distribuye en repositorio separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 8,79 B de parametros identificado como GraniteForCausalLM, con una ventana de contexto maxima de 131.072 tokens y plantilla de chat ChatML de tipo Qwen con soporte de modo thinking. La plantilla incluye parametros `enable_thinking`, `low_effort` y `reasoning_effort` (con valores como "low"), y permite truncar el historial de razonamiento via `truncate_history_thinking`. Los tokens de parada y EOS son `<|im_start|>` e `<|im_end|>`.

Esta version no es un reentrenamiento, sino una cuantizacion del modelo de IBM realizada por ggufvault con llama.cpp. La calibracion se hizo con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantizacion es `sota_protect` con proteccion de tensores de salida y embedding a Q8_0. Los valores de muestreo recomendados en `generation_config.json` son `temperature=1.0` y `top_p=0.95`. No se han publicado detalles sobre datos de preentrenamiento del modelo base ni sobre uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento en modo thinking, controlable mediante etiquetas think y el parametro `reasoning_effort`.
- Tool calling y function calling con bloque `<tools>` y salida `<tool_call>` en JSON.
- Soporte multilingue en ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Generacion de codigo y resolucion de problemas matematicos (por la composicion del corpus de calibracion).
- Compatibilidad con flujos de agente y razonamiento multi-paso mediante tool calling.
- Despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints de la API de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Asistentes de codigo en local: el modelo puede integrarse en editores o terminales via llama.cpp u Ollama para autocompletado y generacion de codigo, aprovechando el corpus de calibracion con instrucciones de Python.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo gracias a la ventana de 128K y soporte multilingue en ocho idiomas, incluido espanol.
- Agentes con herramientas: uso del tool calling para consultar APIs, bases de datos o servicios web mediante la salida JSON de `<tool_call>`.
- Chat con documentos extensos: analisis de informes, contratos o codigos largos sin truncar gracias a los 131.072 tokens de contexto.
- Razonamiento con esfuerzo configurable: modo thinking activado o desactivado segun la tarea, ajustando el coste computacional mediante `reasoning_effort`.
- Despliegue en estaciones de trabajo sin GPU dedicada: cuantizacion IQ4_NL/IQ4_XS permite ejecucion en CPU con llama.cpp para prototipos y demos.
- Traduccion y tareas multilingues: uso en frances, aleman, japones, arabe, checo y portugues por los idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 10,7 GB, por lo que las cuantizaciones IQ4_NL/IQ4_XS (en torno a 4-5 bits por peso) rondan aproximadamente 5-6 GB de pesos efectivos; no se especifican tamanos por archivo en los datos disponibles.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo es viable en GPUs de consumo de 8-12 GB como RTX 4070/4080/4090, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, segun los datos de interferencia implicados por un modelo de 8,79 B en cuantizacion IQ4, aunque la ventana de 128K exige KV cache adicional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; plantilla Jinja integrada en el GGUF (`--jinja`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento comparativo en la informacion disponible. Como referencia estructural del mismo modelo y familia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite-4.2-8b-i1-GGUF (IQ4) | 8,79 B | 131.072 | Apache 2.0 | GGUF, llama.cpp/Ollama |
| Granite-4.2-8b-GGUF (K-Quants) | 8,79 B | 131.072 | Apache 2.0 | GGUF, llama.cpp/Ollama |
| ibm-granite/granite-4.2-8b (base) | 8,79 B | 131.072 | Apache 2.0 | Transformers/safetensors |

## Limitaciones y advertencias

- La cuantizacion IQ4_NL/IQ4_XS introduce perdida de precision frente al modelo base en FP32/BF16; no se publican evaluaciones de degradacion.
- La ventana de 131.072 tokens requiere KV cache considerable, lo que puede constituir un cuello de botella en GPUs de 8 GB.
- No se documentan sesgos conocidos, pero se heredan los sesgos del modelo base y del corpus de calibracion.
- Riesgo de alucinacion presente como en cualquier modelo de lenguaje; el modo thinking puede mitigarlo pero no eliminarlo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base ibm-granite/granite-4.2-8b.
- El modelo esta etiquetado con `text-generation` y no declara capacidades de vision ni audio.
- El comportamiento con los idiomas menos representados (arabe, checo, japones) no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face (cuantizacion IQ4): https://huggingface.co/ggufvault/granite-4.2-8b-i1-GGUF
- Hugging Face (cuantizacion K-Quants): https://huggingface.co/ggufvault/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Linea upstream: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
