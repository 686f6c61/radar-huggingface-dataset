# ggufvault/granite-4.2-3b-i1-GGUF

## Resumen

`ggufvault/granite-4.2-3b-i1-GGUF` es la distribucion cuantizada en formato GGUF del modelo `ibm-granite/granite-4.2-3b` de IBM, preparada por ggufvault mediante llama.cpp con la metodologia i1-GGUF basada en matrices de importancia (iMatrix). El modelo base es un transformer causal de 3.659.737.600 parametros (`GraniteForCausalLM`) con una ventana de contexto maxima de 131.072 tokens, orientado a generacion de texto conversacional, razonamiento con modo thinking y tool calling.

La relevancia de esta publicacion es practica: ofrece variantes de cuantizacion no lineal compactas (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) con proteccion de tensores de salida y embedding en `Q8_0`, lo que permite ejecutar un modelo de 3,66B y 128K de contexto en hardware de consumo mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El repositorio ocupa 6,6 GB y acumula 1.693 descargas desde su creacion el 22 de diciembre de 2026.

Los pesos se distribuyen bajo licencia Apache 2.0, cubren ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo) y conservan la plantilla de chat ChatML de Qwen (thinking-ready) copiada del modelo original, con plantilla Jinja2 embebida en el GGUF y lista para `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal decoder-only) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); K-quants estaticos Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizer y plantilla de chat Jinja2 embebidos) |

Datos adicionales de la model card: calibracion `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + codigo + CoT), perfil de cuantizacion con proteccion de tensores (`sota_protect`, corpus de referencia `bartowski_v6`), tokens de parada `<|im_end|>` y `<|im_start|>`, y valores por defecto de muestreo `temperature=1.0`, `top_p=0.95`. Tamano del repositorio en el Hub: 6,6 GB. La model card no detalla que subconjunto concreto de ficheros ocupa cada variante de cuantizacion.

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.2-3b`, integrado en la familia Granite de IBM y con linaje declarado en `ibm-granite/granite-4.1-3b-base`. La arquitectura es `GraniteForCausalLM`, un transformer causal decoder-only con 3,66B de parametros y soporte de contexto largo de hasta 131.072 tokens. La model card de esta distribucion no detalla el numero de capas, dimensiones de atencion, uso de GQA/MQA ni el regimen de atencion con contexto extendido; tampoco documenta el corpus de preentrenamiento, el numero de tokens vistos, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Toda esa informacion se considera no disponible en la documentacion proporcionada y debe consultarse en la model card del modelo original de IBM.

Lo que si documenta esta ficha es el proceso de cuantizacion: generacion de GGUF con llama.cpp aplicando cuantizacion no lineal de la familia `IQ*` (importancia-based quantization), con matrices de importancia derivadas de un corpus de calibracion hibrido denominado `bartowski_v6`. Ese corpus combina `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, de modo que la calibracion cubre conversacion multi-turno, llamada a herramientas, razonamiento matematico de tipo chain-of-thought y fragmentos de codigo. Los tensores de salida y de embedding se mantienen en `Q8_0` para limitar la degradacion en esos puntos sensibles. La plantilla de chat Jinja2 embebida incluye logica para `enable_thinking`, `reasoning_effort`, `low_effort` y `truncate_history_thinking`, ademas de serializacion de herramientas en formato JSON dentro de un bloque `<tools>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y tokens de parada propios.
- Modo de razonamiento explicito (thinking), controlable mediante las variables `enable_thinking`, `reasoning_effort` y `low_effort` de la plantilla Jinja2.
- Tool calling / function calling: la plantilla define un bloque `# Tools` con las funciones en JSON y el formato de respuesta `<tool_call>`, con los argumentos serializados como objeto JSON.
- Soporte para flujos de agentes y razonamiento multi-paso, al combinar modo thinking con llamada a herramientas.
- Capacidad multilingue en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Calibracion especifica para matematicas de tipo chain-of-thought (via `openai/gsm8k`) y codigo Python (via `iamtarun/python_code_instructions_18k_alpaca`), lo que no implica una evaluacion publicada de esas tareas.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos e historiales extensos.
- Compatibilidad de inferencia con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el autor etiqueta el repositorio como `endpoints_compatible`.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Asistente de atencion al cliente en local: el modelo gestiona conversaciones multi-turno con historial extenso gracias a la ventana de 131.072 tokens y emite llamadas a funciones estructuradas para consultar pedidos o abrir incidencias, sin salir del entorno del cliente.
- Agente de automatizacion de tareas internas: combinando el modo thinking con tool calling, puede planificar varios pasos y ejecutar llamadas a funciones en secuencia, por ejemplo consultar una API, resumir el resultado y generar una accion de seguimiento.
- Generacion asistida de codigo Python: la calibracion incluye instrucciones de codigo Python y el formato de conversacion admite system prompt, por lo que encaja en asistentes de editor que completan funciones, documentan APIs o proponen tests.
- Razonamiento matematico de apoyo educativo: el modo thinking permite exponer el razonamiento paso a paso antes de la respuesta final, util en tutoria de ejercicios de aritmetica y algebra de nivel escolar; la calibracion con GSM8K sugiere adaptacion previa a ese dominio, aunque no hay metricas publicadas.
- Procesamiento de documentos largos en local: con 128K de contexto puede resumir contratos, informes o expedientes completos en una sola pasada, manteniendo los datos dentro de la infraestructura propia.
- Despliegue en portatil o estacion de trabajo con Ollama o LM Studio: la variante `IQ4_XS` o `IQ4_NL` permite ofrecer un asistente privado y sin coste de API a equipos con GPU de consumo o incluso con CPU, usando la plantilla Jinja2 embebida (`--jinja`) sin configuración adicional.
- Atencion multilingue en europa: la cobertura de espanol, frances, aleman, portugues y checo permite clasificar y redactar respuestas en esos idiomas con un unico modelo desplegado.
- Enrutado y clasificacion dentro de pipelines de agentes: por su tamano reducido y su formato GGUF, es viable como modelo auxiliar que decide que herramienta invocar antes de delegar en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de `ggufvault/granite-4.2-3b-i1-GGUF` documenta el corpus de calibracion (`bartowski_v6`) y la metodologia de cuantizacion, pero no incluye tablas de evaluacion ni comparativas de perplejidad frente al modelo original en `safetensors` ni frente a los K-quants estaticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia de calculo, 3,66B de parametros en `IQ4_XS` o `IQ4_NL` se situan en torno a 2-2,3 GB de pesos, y en `IQ3_M` en torno a 1,6-1,8 GB; a esas cifras hay que sumar la cache KV, que crece de forma lineal con el contexto y puede dominar el consumo al acercarse a los 131.072 tokens.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es desplegable en GPUs de consumo (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) y en GPUs de数据中心 como A100, H100 o L40S, donde quedaria limitado por latencia mas que por memoria.
- Cabe en GPU de consumo: si, con cuantizaciones `IQ4_NL`/`IQ4_XS`/`IQ3_M`; para contexto muy largo conviene disponer de 16 GB o mas de VRAM, o activar offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien bibliotecas compatibles con GGUF como `llama-cpp-python`, y servidores tipo `llama-server` con soporte de `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de tokens por segundo ni de tiempo a primer token para ninguna de las cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.2-3b-i1-GGUF | 3,66B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Esta ficha; cuantizacion iMatrix |
| ggufvault/granite-4.2-3b-GGUF | 3,66B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base, K-quants estaticos |
| ibm-granite/granite-4.2-3b | 3,66B | 131.072 | Apache 2.0 | Pesos originales del Hub (formato no detallado aqui) | Modelo base sin cuantizar |
| ibm-granite/granite-4.1-3b-base | no disponible | no disponible | no disponible | no disponible | Linaje upstream citado por el autor |

No se dispone de datos de rendimiento comparado entre estas variantes, por lo que la comparativa se limita a parametros, contexto, licencia y formato de distribucion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el modelo base de IBM no incluye en esta ficha una seccion de evaluacion de sesgos.
- Riesgo de alulcinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad; en tareas de tool calling, un argumento JSON mal formado o un nombre de funcion inventado puede romper el flujo del agente.
- La cuantizacion introduce perdida de precision: las variantes `IQ4_NL`, `IQ4_XS` e `IQ3_M` son agresivas en comparacion con `Q8_0`, y el riesgo es mayor en `IQ3_M`, especialmente en tareas de razonamiento y codigo. No hay mediciones publicadas de esa degradacion.
- Contexto e idiomas: aunque la ventana es de 131.072 tokens, el consumo de memoria de la cache KV crece con el contexto y puede hacer inviable el uso completo en GPU de consumo; la cobertura multilingue declarada (en, de, es, fr, ja, pt, ar, cs) no viene acompanada de evaluaciones por idioma, por lo que el rendimiento en arabe, checo o japones puede ser sensiblemente inferior al del ingles.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene conservar el aviso de licencia y de cambios al redistribuir los GGUF.
- Produccion: la plantilla de chat requiere `--jinja` en llama.cpp para funcionar con el formato ChatML y las variables de thinking; el autor fija `temperature=1.0` y `top_p=0.95` como valores por defecto de muestreo, que no tienen por que ser optimos para tareas deterministas como extraccion de datos. La ficha del modelo base de IBM es la referencia para limitaciones de seguridad no recogidas aqui.
- Advertencia sobre el repositorio: el autor etiqueta este repo como cuantizado por un tercero (`ggufvault`), no por IBM; los ficheros GGUF y la calibracion son responsabilidad de ggufvault.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.2-3b-i1-GGUF
- Organizacion en Hugging Face: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Linaje upstream: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- K-quants estaticos del mismo modelo: https://huggingface.co/ggufvault/granite-4.2-3b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
