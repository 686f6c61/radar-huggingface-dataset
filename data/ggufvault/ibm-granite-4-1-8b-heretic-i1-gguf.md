# ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF

## Resumen

Esta ficha describe `ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF`, una coleccion de cuantizaciones GGUF en formato `IQ4_NL` e `IQ4_XS` generadas con llama.cpp a partir del modelo `heretic-org/IBM-granite-4.1-8b-heretic`. Ese modelo base es, a su vez, una variante "abliterated" o "decensored" del `ibm-granite/granite-4.1-8b` de IBM, en la que se ha reducido la tasa de rechazos (de 409/416 a 5/416 segun las cifras del autor) a costa de una divergencia KL de 0,0285 respecto al original.

El modelo tiene 8.380.551.168 parametros (8,38B), arquitectura `GraniteForCausalLM` y una ventana de contexto maxima de 131.072 tokens. La cuantizacion emplea un perfil con proteccion de tensores de salida y de embedding en `Q8_0` (`sota_protect`) y calibracion con el corpus `bartowski_v6`, que mezcla chat multi-turno, tool calling, razonamiento matematico y codigo.

Es relevante para desarrolladores que quieran ejecutar localmente un modelo conversacional de ~8B con contexto largo en hardware de consumo, sin las restricciones de rechazo del modelo original, usando Ollama, llama.cpp o LM Studio. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 8.380.551.168 (8,38B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (con tensores de salida y embedding en Q8_0); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano `IBM-granite-4.1-8b-heretic-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/transformers |
| Tamano del repositorio | 9,8 GB |
| Metodo de calibracion | iMatrix, corpus `bartowski_v6` (chat + tool + code + CoT) |
| Plantilla de chat | Jinja2 embebida en el GGUF, compatible con `--jinja` |
| Token EOS | `<|end_of_text|>` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `GraniteForCausalLM` de la familia Granite 4.1 de IBM: un transformer decoder-only de 8,38B parametros con ventana de contexto de 131.072 tokens. La variante "heretic" se obtiene mediante tecnicas de abliteracion o decensado que modifican los pesos para suprimir el comportamiento de rechazo, manteniendo el resto de capacidades del modelo original. El autor reporta una divergencia KL de 0,0285 frente al `granite-4.1-8b` original y una reduccion de rechazos de 409/416 a 5/416.

La cuantizacion de este repositorio se realiza con llama.cpp usando cuantizaciones no lineales `IQ*` calibradas con iMatrix. El corpus de calibracion `bartowski_v6` combina `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de preservar el rendimiento en chat multi-turno, tool calling, matematicas y codigo tras la cuantizacion. Los tensores de salida y de embedding se mantienen en `Q8_0` para limitar la degradacion.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 131.072 tokens.
- Tool calling y function calling mediante plantilla Jinja2 con etiquetas XML `<tools>` y `<tool_call>`.
- Uso de documentos externos en el prompt mediante etiquetas `<documents>`, orientado a respuestas ancladas a fuentes.
- Razonamiento matematico y resolucion de problemas de tipo chain-of-thought (el corpus de calibracion incluye GSM8K).
- Generacion y edicion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Comportamiento "decensored": baja tasa de rechazos ante peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito con etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener conversaciones multi-turno con hasta 131.072 tokens de contexto, lo que permite cargar historiales largos o documentos extensos en una sola sesion sin truncar.
- Agente con tool calling en local: la plantilla Jinja2 embebida define el formato de llamada a funciones, de modo que el modelo puede integrarse en bucles de agentes que invocan APIs o herramientas externas mediante `--jinja` en llama.cpp u Ollama.
- Generacion de codigo en entornos sin conexion: al incluir instrucciones de codigo Python en la calibracion y soportar tool calling, es adecuado para asistentes de programacion locales en equipos de desarrollo con GPU de consumo.
- Resolucion de problemas matematicos paso a paso: el entrenamiento y la calibracion con GSM8K favorecen respuestas con razonamiento intermedio, util para tutoria o generacion de explicaciones.
- Procesamiento de documentos largos con citas: el soporte de etiquetas `<documents>` permite pasar varios documentos en el prompt y pedir respuestas restringidas a su contenido, util para resumen o extraccion sobre contratos, informes o documentacion tecnica.
- Evaluacion de seguridad y red teaming: al ser una variante abliterated con muy baja tasa de rechazo, sirve para estudiar el comportamiento de modelos sin filtros y para generar datos adversarios en investigacion de alineamiento.
- Prototipado de chatbots de nicho sin restricciones de contenido: adecuado para entornos internos donde se necesita un asistente que no rechace peticiones legítimas pero sensibles (por ejemplo, ficcion o discusion de temas delicados).

## Benchmarks y rendimiento

Los unicos datos disponibles son los del modelo base antes de la cuantizacion, copiados por el autor:

| Metrica | Este modelo (base heretic) | Modelo original (ibm-granite/granite-4.1-8b) |
|---|---|---|
| Divergencia KL | 0,0285 | 0 (por definicion) |
| Rechazos | 5/416 | 409/416 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni mediciones del impacto de la cuantizacion `IQ4_NL`/`IQ4_XS` sobre el rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion de 4 bits (`IQ4_NL`/`IQ4_XS`) los pesos ocupan del orden de 4,5-5 GB; sumando cache KV para contexto largo (131.072 tokens) el consumo crece de forma significativa y puede superar los 8-12 GB segun la longitud efectiva de contexto.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 o superiores para contexto largo; A100 o H100 para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para contexto moderado; con 12-16 GB se manejan contextos mas largos con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags y la model card; tambien es compatible con endpoints de transformers para la version sin cuantizar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos / comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF (este) | 8,38B | 131.072 | 5/416 (decensored) | Apache 2.0 | GGUF en Hugging Face |
| ibm-granite/granite-4.1-8b | 8,38B | 131.072 | 409/416 (alineado) | Apache 2.0 | Hugging Face, safetensors |
| heretic-org/IBM-granite-4.1-8b-heretic | 8,38B | 131.072 | 5/416 (decensored) | Apache 2.0 | Hugging Face, safetensors |
| ggufvault/IBM-granite-4.1-8b-heretic-GGUF | 8,38B | 131.072 | 5/416 (decensored) | Apache 2.0 | GGUF con K-quants estandar |

La diferencia principal frente al modelo original de IBM es el comportamiento de rechazo; frente al modelo heretic sin cuantizar, la diferencia es el formato GGUF y la cuantizacion a 4 bits. Frente al repo hermano de K-quants, este usa cuantizaciones `IQ*` con iMatrix, que suelen ofrecer mejor relacion calidad/tamano a 4 bits.

## Limitaciones y advertencias

- La abliteracion reduce los rechazos pero puede degradar la coherencia en tareas sensibles y aumentar la probabilidad de generar contenido inapropiado; no es adecuado para productos orientados al publico sin filtros adicionales.
- La divergencia KL de 0,0285 respecto al original implica cambios medibles en la distribucion de salida; conviene validar en la tarea concreta antes de produccion.
- La cuantizacion a 4 bits introduce perdida adicional de precision; no se han publicado mediciones del impacto sobre benchmarks.
- Riesgo de alucinacion presente como en cualquier modelo de 8B; el soporte de documentos con `<documents>` mitiga pero no elimina el problema.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento multilingue fuera del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base heretic es una modificacion no oficial de IBM; revisar las condiciones de la licencia del modelo original antes de distribuirlo.
- El contexto de 131.072 tokens es el maximo declarado; el rendimiento efectivo en contextos muy largos no esta medido en la informacion disponible.
- No se dispone de informacion sobre sesgos especificos ni sobre evaluaciones de seguridad del modelo cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-i1-GGUF
- Modelo base heretic: https://huggingface.co/heretic-org/IBM-granite-4.1-8b-heretic
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-4.1-8b
- Repo hermano con K-quants: https://huggingface.co/ggufvault/IBM-granite-4.1-8b-heretic-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
