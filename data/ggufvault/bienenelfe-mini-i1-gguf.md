# ggufvault/Bienenelfe-Mini-i1-GGUF

## Resumen

Bienenelfe-Mini-i1-GGUF es la coleccion de cuantizaciones GGUF en formato iMatrix del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault el 13 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. Se trata de una version optimizada para inferencia local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, pensada para desarrolladores que quieren ejecutar un modelo de arquitectura MoE de 11.924.513.024 parametros (11,92B) en hardware propio.

El modelo base es Bienenelfe-Mini, desarrollado por Aleph-Alpha, con arquitectura Bienenelfe1ForCausalLM y una ventana de contexto de 262.144 tokens. La ficha destaca por su procesado de plantilla de chat ChatML preparada para razonamiento (thinking-ready), una proteccion especial de las capas de salida y embeddings en Q8_0 durante la cuantizacion, y una calibracion multi-dominio orientada a conversacion, tool calling, razonamiento matematico y generacion de codigo.

La relevancia actual de esta ficha radica en que permite desplegar un modelo MoE de casi 12B con contexto largo de 256K en entornos locales, manteniendo la licencia permisiva apache-2.0 y la compatibilidad con los runtimes mas extendedos de la comunidad (llama.cpp, Ollama, vLLM), algo que facilita la evaluacion rapida y el desarrollo de prototipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (MoE, segun tag `moe`) |
| Parametros totales | 11.924.513.024 (11,92B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M disponibles en el repo ggufvault/Bienenelfe-Mini-GGUF |
| Idiomas soportados | de, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (proteccion Q8_0 en output/embedding), safetensors disponible en el modelo base |

## Arquitectura y entrenamiento

Bienenelfe-Mini se basa en una arquitectura de transformer con mezcla de expertos (MoE), como indica la etiqueta `moe` del repositorio y el identificador de arquitectura `Bienenelfe1ForCausalLM`. Cuenta con 11.924.513.024 parametros totales y una ventana de contexto de 262.144 tokens, lo que lo situa en el rango de modelos de contexto largo. La plantilla de chat es ChatML (Qwen / Thinking-Ready) heredada del modelo base Aleph-Alpha/Bienenelfe-Mini, con soporte para tool calling via etiquetas `<tool_call>` y control de razonamiento mediante parametros `reasoning_effort` y `enable_thinking`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

El proceso de cuantizacion i1-GGUF ha empleado iMatrix (quantization matrices) con un corpus de calibracion hibrido denominado `bartowski_v6`, que combina `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se aplicaron `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion) y una proteccion `sota_protect` sobre tensores sensibles (salida/embeddings en Q8_0). No se detalla informacion sobre el entrenamiento original (tokens, RLHF, DPO) ni sobre innovaciones tecnicas del modelo base mas alla de lo indicado.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento multi-paso activable mediante el parametro `reasoning_effort` con niveles `minimal`, `low`, `medium`, `high`, `xhigh` y `max`, o desactivable con `enable_thinking=false`.
- Tool calling / function calling con el formato `<tools>` y `<tool_call>` en la plantilla ChatML.
- Soporte para conversaciones multi-turno con contexto largo gracias a la ventana de 262.144 tokens.
- Generacion de codigo, con calibracion especifica sobre instrucciones de codigo Python.
- Resolucion de problemas matematicos y razonamiento numerico, con calibracion sobre GSM8K.
- Compatibilidad de despliegue con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el tag `vllm` sugiere compatibilidad tambien con vLLM.
- Capacidades multilingues limitadas a aleman e ingles.
- No se indican capacidades de vision, audio ni multimodalidad.
- Etiquetas think mencionadas en la model card base como parte de la plantilla "thinking-ready".

## Casos de uso

- **Asistente conversacional local en aleman e ingles**: el modelo puede gestionar dialogos multi-turno con ventanas de hasta 262.144 tokens, lo que permite mantener historiales largos sin truncar en aplicaciones de escritorio via Ollama o LM Studio.
- **Agente de tool calling en aplicaciones propias**: la plantilla ChatML con `<tools>` y `<tool_call>` permite integrar el modelo en flujos de automatizacion que invocan funciones externas (APIs, bases de datos, comandos).
- **Generacion de codigo asistida en IDE**: la calibracion sobre Python code instructions lo hace util para autocompletado y generacion de fragmentos de codigo en entornos locales con runtime llama.cpp.
- **Razonamiento matematico y CoT**: los niveles configurables de `reasoning_effort` permiten ajustar el coste computacional en tareas de resolucion de problemas numericos y verificacion de pasos intermedios.
- **Procesamiento de documentos extensos**: con 256K de contexto, el modelo puede resumir o analizar documentos largos (informes, contratos, log de servidores) sin necesidad de chunking agresivo.
- **Evaluacion experimental de cuantizaciones MoE**: el pack iMatrix (IQ3_M, IQ4_XS, IQ4_NL) permite comparar la perdida de calidad frente a cuantizaciones K-quant en un entorno controlado, util para investigadores que quieren caracterizar el compromiso calidad/memoria.
- **Prototipado de agentes multi-paso**: el modo de razonamiento activado y el soporte de tool calling permiten construir agentes que planifican y ejecutan acciones secuenciales en local.
- **Despliegue en entornos con requisitos de privacidad**: al ejecutarse de forma local con licencia apache-2.0, es adecuado para aplicaciones en las que los datos no pueden salir de la infraestructura del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio ggufvault/Bienenelfe-Mini-i1-GGUF no incluye metricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el tamaño del repositorio es de 22,8 GB, por lo que el modelo cuantizado en IQ4_XS o IQ4_NL ocupara aproximadamente ese rango en disco y en memoria durante la carga. En IQ3_M el peso deberia ser algo inferior; no se especifica el tamaño exacto por fichero en la informacion disponible.
- **GPU recomendadas**: no disponibles de forma explicita en la model card. Por el tamaño (11,92B parametros MoE con cuantizacion de 4 bits), se requiere al menos una GPU con 16-24 GB de VRAM para IQ4_XS/IQ4_NL; GPUs tipo A100 40/80 GB, H100 o RTX 4090 (24 GB) son las referencia habituales para este rango, pero no hay confirmacion en la documentacion proporcionada.
- **¿Cabe en GPU consumer?** Con cuantizacion IQ4 (4 bits) el modelo ronda los 22 GB, por lo que encaja ajustadamente en una RTX 4090 (24 GB). En GPUs de 16 GB habria que tirar de IQ3_M o de offloading parcial a CPU; no se dispone de datos de calidad por nivel de cuantizacion.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados explicitamente) y vLLM (segun el tag `vllm`). El formato GGUF es compatible con los primeros; vLLM requiere conversion a safetensors o uso de GGUF support dependiendo de la version.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos de la misma categoria ni se dispone de datos de rendimiento de los modelos alternativos (otros MoE de ~12B o modelos de contexto largo con licencia permisiva) en la informacion suministrada.

## Limitaciones y advertencias

- **Idiomas limitados**: solo aleman e ingles; el rendimiento en castellano no esta garantizado.
- **Riesgo de alucinacion**: no se documentan evaluaciones de fidelidad ni tasas de alucinacion en la model card.
- **Cuantizacion agresiva**: IQ3_M y IQ4_XS con iMatrix pueden degradar la calidad respecto al modelo base en FP8; no hay metricas de la perdida por nivel de cuantizacion.
- **Proteccion Q8_0 parcial**: solo se protegen las tensores de salida y embeddings; otras capas sensibles pueden perder precision.
- **Contexto largo**: aunque la ventana declarada es de 262.144 tokens, no se documenta el rendimiento efectivo (perdida de atencion, calidad del recall) en contextos extremos.
- **Licencia apache-2.0**: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base Aleph-Alpha/Bienenelfe-Mini y del corpus de calibracion empleado (OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca tienen sus propias condiciones que pueden afectar a la redistribucion).
- **Tamaño de repositorio**: 22,8 GB, lo que puede dificultar el despliegue en dispositivos con almacenamiento muy limitado.
- **Compatibilidad con vLLM**: el tag `vllm` aparecen en metadatos, pero no se documenta el soporte completo de la arquitectura Bienenelfe1ForCausalLM en vLLM.
- **Plantilla ChatML personalizada**: el Jinja2 embebido con control de `reasoning_effort` es especifico del modelo; los frameworks cliente deben respetar la plantilla para un funcionamiento correcto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Cuantizaciones K-quant del mismo autor: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
