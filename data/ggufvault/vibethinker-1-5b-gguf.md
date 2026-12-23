# ggufvault/VibeThinker-1.5B-GGUF

## Resumen

VibeThinker-1.5B-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-1.5B, un modelo de lenguaje de 1.777 millones de parametros orientado a razonamiento matematico y generacion de codigo. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp, generando ficheros estaticos K-Quant en cuatro precisiones (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listos para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base deriva de Qwen/Qwen2.5-Math-1.5B y emplea la arquitectura Qwen2ForCausalLM, con una ventana de contexto de 131.072 tokens y una plantilla de chat ChatML con soporte para tool calling. Su relevancia actual radica en que ofrece capacidades de razonamiento y codigo en un tamano de 1,78B parametros que cabe en GPUs de consumo, con licencia MIT que permite uso comercial sin restricciones.

La ficha describe tanto las caracteristicas del modelo base como los detalles especificos de esta distribucion cuantizada, incluyendo el corpus de calibracion empleado y las opciones de despliegue disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-Quant); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base WeiboAI/VibeThinker-1.5B emplea la arquitectura Qwen2ForCausalLM, un transformer decoder-only con atencion causal estandar, derivado de Qwen/Qwen2.5-Math-1.5B. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Esta distribucion GGUF es una conversion cuantizada mediante llama.cpp con cuantizacion estatica K-Quant. El corpus de calibracion utilizado es `bartowski_v6` (GGUFVault v6 Hybrid), con una composicion estratificada que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla cubre conversacion multi-turno, tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. La plantilla de chat ChatML se copia directamente del modelo base y esta embebida en el tokenizer del GGUF con soporte `--jinja`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico, con instruccion por defecto de razonar paso a paso y devolver la respuesta final en `\boxed{}`.
- Generacion de codigo, respaldada por el corpus de calibracion con instrucciones de Python.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`.
- Capacidad de razonamiento multi-paso y resolucion de problemas tipo GPQA segun las etiquetas del modelo.
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).

## Casos de uso

- Tutoria matematica local: el modelo puede resolver problemas paso a paso y mostrar el razonamiento intermedio, util en entornos educativos sin conexion a internet donde la privacidad de los datos del estudiante es prioritaria.
- Asistente de codigo en IDE: con 1,78B parametros y cuantizacion Q4_K_M cabe en una GPU de consumo, permitiendo autocompletado y generacion de funciones Python en herramientas como LM Studio o continuacion de codigo en editores locales.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o responder preguntas sobre contratos, articulos o informes extensos en un unico pase sin chunking.
- Automatizacion con tool calling: la plantilla ChatML con soporte de `<tool_call>` permite integrar el modelo en pipelines de agentes que invoquen APIs externas, calculadoras o bases de datos.
- Prototipado de agentes en local: gracias a la licencia MIT y al bajo requisito de hardware, es adecuado para desarrollar y depurar flujos de agentes multi-paso en estaciones de trabajo sin GPU dedicada de datacenter.
- Clasificacion y extraccion de informacion estructurada: el modelo puede generar salidas JSON controladas mediante prompts y tool calling para tareas de extraccion de entidades o clasificacion de tickets.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece cuatro niveles de cuantizacion estatica y un repo separado con iQuants, lo que permite medir el impacto de la precision en tareas de matematicas y codigo.

## Benchmarks y rendimiento

La model card incluye dos imagenes con figuras de benchmarks copiadas del modelo base WeiboAI/VibeThinker-1.5B, pero los valores numericos no estan disponibles en formato textual en la informacion proporcionada. No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): Q8_0 ~2,0 GB, Q6_K ~1,5 GB, Q5_K_M ~1,3 GB, Q4_K_M ~1,1 GB, mas overhead de contexto KV cache (crece con la longitud de contexto; a 128K tokens puede requerir varios GB adicionales).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4_K_M/Q5_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque las GPU de datacenter son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Compatible con endpoints segun la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VibeThinker-1.5B-GGUF (este) | 1,78B | 131.072 | MIT | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | Cuantizacion de WeiboAI/VibeThinker-1.5B, orientado a matematicas y codigo |
| Qwen/Qwen2.5-Math-1.5B | 1,5B | no disponible | no disponible | safetensors | Modelo upstream de la linea; especializado en matematicas |
| WeiboAI/VibeThinker-1.5B | 1,78B | 131.072 | MIT | safetensors | Modelo base sin cuantizar |
| ggufvault/VibeThinker-1.5B-i1-GGUF | 1,78B | 131.072 | MIT | GGUF (iQuants IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizacion ponderada iMatrix |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo de 1,78B parametros, puede generar contenido plausible pero incorrecto, especialmente en dominios fuera de matematicas y codigo.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero el modelo hereda los del modelo base y su dataset de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las condiciones del modelo base WeiboAI/VibeThinker-1.5B y del upstream Qwen2.5-Math-1.5B.
- Contexto largo: aunque la ventana es de 131.072 tokens, el uso efectivo de contextos muy largos incrementa notablemente el consumo de VRAM por el KV cache y puede degradar la calidad.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M introducen perdida de precision que puede afectar tareas de razonamiento matematico sensible; para evaluacion rigurosa se recomienda Q8_0 o el modelo base en safetensors.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion de estas cuantizaciones.
- Etiquetas think: la model card no menciona etiquetas de razonamiento explicitas, pero la plantilla por defecto pide razonar paso a paso y encerrar la respuesta en `\boxed{}`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Upstream: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Variante iQuants: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
